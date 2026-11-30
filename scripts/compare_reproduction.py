"""Compare a fresh-clone rerun of the pilot with the committed pilot, field by field.

Reads <rerun>/results/pilot/records.jsonl and summary.json and compares them with results/pilot/. Records are keyed
by dataset, question, model, retriever and k; every field of every record must be equal. summary.json must be equal
apart from its run metadata (commit, times, timing and cache counts). Writes results/reproduction.json.

Usage: uv run python scripts/compare_reproduction.py <rerun folder> --commit <cloned commit> --note "<how it ran>"
"""

import argparse
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
KEY = ("dataset", "qid", "model", "retriever", "k")


def records(path: Path) -> dict[tuple, dict]:
    rows = [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    keyed = {tuple(row[field] for field in KEY): row for row in rows}
    assert len(keyed) == len(rows), f"duplicate keys in {path}"
    return keyed


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("rerun", type=Path)
    parser.add_argument("--commit", required=True)
    parser.add_argument("--note", default="")
    args = parser.parse_args()
    committed = records(REPO / "results" / "pilot" / "records.jsonl")
    rerun = records(args.rerun / "results" / "pilot" / "records.jsonl")
    fields = sorted({field for row in committed.values() for field in row})
    differing = {}
    for key in committed.keys() | rerun.keys():
        a, b = committed.get(key), rerun.get(key)
        for field in fields if a and b else ["<missing record>"]:
            if a is None or b is None or a.get(field) != b.get(field):
                differing.setdefault(field, []).append(list(key))
    summary_a = json.loads((REPO / "results" / "pilot" / "summary.json").read_text())
    summary_b = json.loads((args.rerun / "results" / "pilot" / "summary.json").read_text())
    summary_diff = sorted(key for key in summary_a.keys() | summary_b.keys()
                          if key != "meta" and summary_a.get(key) != summary_b.get(key))
    result = {
        "rerun_commit": args.commit,
        "note": args.note,
        "records_committed": len(committed),
        "records_rerun": len(rerun),
        "records_identical": sum(1 for key in committed if rerun.get(key) == committed[key]),
        "fields_compared": len(fields),
        "differing_fields": {field: len(keys) for field, keys in differing.items()},
        "summary_keys_differing_outside_meta": summary_diff,
        "identical": not differing and not summary_diff,
    }
    (REPO / "results" / "reproduction.json").write_text(json.dumps(result, indent=1) + "\n")
    print(json.dumps(result, indent=1))
    return 0 if result["identical"] else 1


if __name__ == "__main__":
    sys.exit(main())
