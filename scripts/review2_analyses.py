"""Analyses asked for by the second internal review (of the preprint, 2026-11-29). Post hoc, not pre-registered.

From the committed records only, with no model calls:
- accuracy given no gold retrieved, counted by question (pooled records are correlated), and the hybrid-only counts;
- Holm over a smaller family: drop McNemar tests with no discordant pairs (they can't reject) and the lucky_pass_all
  tests on single-gold datasets (identical to lucky_pass there);
- exact memory-lucky intervals for the core grid and the k-sweep;
- question counts behind the UTM lucky-pass records, and the pooled UTM rate without boilerplate per threshold;
- the error sample by question, and its share of label or question artifacts;
- how many public-benchmark lucky passes have the answer in a retrieved passage;
- the k decomposition: misses at k = 1 times accuracy given a miss at k = 5.

Usage: uv run python scripts/review2_analyses.py  ->  results/review2_analyses.json
"""

import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

from lp.config import REPO_ROOT
from lp.stats import clopper_pearson, holm

sys.path.insert(0, str(REPO_ROOT / "scripts"))
from utm_sensitivity import answer_frequency, chunk_texts  # noqa: E402

RESULTS = REPO_ROOT / "results"
SINGLE_GOLD = {"nq", "utm", "invented"}


def records(run: str) -> list[dict]:
    return [json.loads(line) for line in (RESULTS / run / "records.jsonl").open()]


def no_gold_by_question(recs: list[dict]) -> dict:
    out = {}
    for dataset in ("hotpotqa", "nq", "utm"):
        miss = [r for r in recs if r["dataset"] == dataset and not r["hit_any"]]
        questions = {r["qid"] for r in miss}
        correct = {r["qid"] for r in miss if r["correct_rag"]}
        hybrid = [r for r in miss if r["retriever"] == "hybrid"]
        out[dataset] = {
            "records": len(miss),
            "records_bm25": sum(r["retriever"] == "bm25" for r in miss),
            "questions": len(questions),
            "questions_answered_correctly_at_least_once": clopper_pearson(len(correct), len(questions)),
            "hybrid_records": len(hybrid),
            "hybrid_records_correct": sum(r["correct_rag"] for r in hybrid),
        }
    return out


def public_lucky_in_context() -> dict:
    extra = json.loads((RESULTS / "extra_analyses.json").read_text())
    out = {}
    for dataset in ("hotpotqa", "nq"):
        cells = [c for c in extra["core"]["cells"] if c["dataset"] == dataset]
        out[dataset] = {
            "lucky": sum(round(c["lucky_pass_exact"]["value"] * c["n"]) for c in cells),
            "answer_in_context": sum(c["lucky_answer_in_context"] for c in cells),
        }
    return out


def reduced_holm() -> dict:
    comparisons = json.loads((RESULTS / "comparisons.json").read_text())
    tests = []
    for family in ("h2_k", "h2_retriever", "h3_size"):
        for row in comparisons[family]:
            for metric, block in row.items():
                if not isinstance(block, dict) or "mcnemar" not in block:
                    continue
                test = block["mcnemar"]
                if test["b01"] + test["b10"] == 0:
                    continue
                if metric == "lucky_pass_all" and row["dataset"] in SINGLE_GOLD:
                    continue
                label = {k: row[k] for k in ("dataset", "model", "a", "b") if k in row}
                tests.append({"family": family, "metric": metric, **label, "p": test["p"],
                              "discordant": [test["b01"], test["b10"]]})
    for test, adjusted in zip(tests, holm([t["p"] for t in tests])):
        test["p_holm_reduced"] = adjusted
    return {"family_size": len(tests), "tests": tests}


def memory_lucky_exact(recs: list[dict], keys: tuple[str, ...]) -> list[dict]:
    cells = defaultdict(list)
    for r in recs:
        cells[tuple(r[k] for k in keys)].append(r)
    return [
        {**dict(zip(keys, key)), "memory_lucky_exact": clopper_pearson(
            sum(r["lucky_kind"] == "memory_lucky" for r in group), len(group))}
        for key, group in sorted(cells.items())
    ]


def utm_questions(recs: list[dict]) -> dict:
    sensitivity = json.loads((RESULTS / "core" / "utm_sensitivity.json").read_text())
    texts = chunk_texts(Path(json.loads((RESULTS / "core" / "summary.json").read_text())["meta"]["config"]))
    utm = [r for r in recs if r["dataset"] == "utm"]
    lucky = [r for r in utm if r["outcome"] == "lucky_pass"]
    lucky_questions = {r["qid"]: r["answers"] for r in lucky}
    freq = {q: answer_frequency(answers, texts) for q, answers in lucky_questions.items()}
    pooled = {}
    for threshold, block in sensitivity["thresholds"].items():
        cells = block["cells_without_boilerplate"]
        lucky_n = sum(c["counts"]["lucky_pass"] for c in cells)
        pooled[threshold] = clopper_pearson(lucky_n, sum(c["n"] for c in cells))
    return {
        "lucky_records": len(lucky),
        "lucky_questions": len(lucky_questions),
        "lucky_questions_boilerplate_at_10": sum(f >= 10 for f in freq.values()),
        "pooled_without_boilerplate": pooled,
    }


def error_sample() -> dict:
    rows = list(csv.DictReader((RESULTS / "core" / "error_sample.csv").open()))
    artifacts = sum(r["category_claude"] in ("bad question", "answer in a non-gold retrieved chunk") for r in rows)
    return {"rows": len(rows), "questions": len({r["qid"] for r in rows}),
            "label_or_question_artifact": clopper_pearson(artifacts, len(rows))}


def k_decomposition(recs: list[dict]) -> dict:
    utm = [r for r in recs if r["dataset"] == "utm"]
    k5_miss = [r for r in utm if r["k"] == 5 and not r["hit_any"]]
    accuracy_k5 = sum(r["correct_rag"] for r in k5_miss) / len(k5_miss)
    k1 = [r for r in utm if r["k"] == 1]
    misses_k1 = sum(not r["hit_any"] for r in k1)
    return {"misses_k1": misses_k1, "accuracy_given_miss_k5": accuracy_k5,
            "predicted_lucky_k1": misses_k1 * accuracy_k5,
            "observed_lucky_k1": sum(r["outcome"] == "lucky_pass" for r in k1)}


def main() -> int:
    core, ksweep = records("core"), records("ksweep")
    out = {
        "note": "post hoc, from the second internal review; see the docstring of scripts/review2_analyses.py",
        "no_gold_by_question": no_gold_by_question(core),
        "public_lucky_in_context": public_lucky_in_context(),
        "holm_reduced": reduced_holm(),
        "memory_lucky_exact_core": memory_lucky_exact(core, ("dataset", "model", "retriever")),
        "memory_lucky_exact_ksweep": memory_lucky_exact(ksweep, ("dataset", "k")),
        "utm": utm_questions(core),
        "error_sample": error_sample(),
        "k_decomposition_utm": k_decomposition(ksweep),
    }
    path = RESULTS / "review2_analyses.json"
    path.write_text(json.dumps(out, indent=1))
    print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
