"""Build every figure and table of the preprint (paper/preprint/figures, tables, generated) from results/.

Nothing here is typed by hand: rates come from results/core/summary.json, results/ksweep/summary.json,
results/extra_analyses.json, results/comparisons.json, results/review2_analyses.json,
results/core/utm_sensitivity.json and the judge-selection summaries; the Figure 1 examples are read from
results/core/records.jsonl; the prompts are read from lp/generate.py and lp/judge.py. Never edit the outputs.

All figures share one restrained palette: the first three categorical slots of the reference palette (blue,
orange, aqua; validated all-pairs for colour-vision deficiency), plus neutral inks. Percentages carry one decimal.

Usage: uv run python scripts/make_preprint_assets.py
"""

import json
import sys
import textwrap

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

from lp import generate, judge  # noqa: E402
from lp.config import REPO_ROOT  # noqa: E402

RESULTS = REPO_ROOT / "results"
OUT = REPO_ROOT / "paper" / "preprint"
BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
INK, INK_2, GRID, NEUTRAL = "#0b0b0b", "#52514e", "#e4e3df", "#f2f1ee"
RETRIEVERS = [("bm25", "BM25", BLUE), ("dense", "Dense", ORANGE), ("hybrid", "Hybrid", AQUA)]
DATASETS = [("hotpotqa", "HotpotQA"), ("nq", "NQ"), ("utm", "Calendar"), ("invented", "Invented")]
MODELS = [("qwen2.5:7b", "Qwen2.5 7B"), ("llama3.1:8b", "Llama 3.1 8B"), ("llama3.2:3b", "Llama 3.2 3B")]
SHORT = {"qwen2.5:7b": "Qwen 7B", "llama3.1:8b": "Llama 8B", "llama3.2:3b": "Llama 3B"}  # tables
EXAMPLE_MODEL = "qwen2.5:7b"
# Figure 1: one real record per outcome class (qwen2.5:7b), picked by question text and retriever.
EXAMPLES = {
    "true_pass": ("Into the Woods", "hybrid"),
    "grounding_failure": ("Into the Woods", "bm25"),
    "lucky_pass": ("conquest of the incas", "bm25"),
    "miss": ("voiced He-Man", "bm25"),
}

plt.rcParams.update(
    {
        "font.family": "sans-serif",
        "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"],
        "font.size": 7.5,
        "axes.edgecolor": INK_2,
        "axes.labelcolor": INK,
        "axes.linewidth": 0.6,
        "xtick.color": INK_2,
        "ytick.color": INK_2,
        "xtick.major.width": 0.6,
        "ytick.major.width": 0.6,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "legend.frameon": False,
        "pdf.fonttype": 42,
        "svg.fonttype": "none",
    }
)
COLUMN, PAGE = 3.15, 6.5  # inches: ACL column and text width


def load(path: str) -> dict:
    return json.loads((RESULTS / path).read_text())


def find(cells: list[dict], **match) -> dict:
    (cell,) = [c for c in cells if all(c.get(k) == v for k, v in match.items())]
    return cell


def pval(p: float) -> str:
    return "$<$0.001" if p < 0.0005 else f"{p:.3f}"


def pct(x: float) -> str:
    return f"{100 * x:.1f}"


def ci(rate: dict, size: str = "scriptsize") -> str:
    return f"{pct(rate['value'])} {{\\{size}[{pct(rate['lo'])}, {pct(rate['hi'])}]}}"


def save(fig, name: str) -> None:
    path = OUT / "figures" / f"{name}.pdf"
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, bbox_inches="tight", pad_inches=0.02, metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)


def write(name: str, text: str) -> None:
    path = OUT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def bar_style(ax, ylabel: str, ymax: float) -> None:
    ax.set_ylabel(ylabel)
    ax.set_ylim(0, ymax)
    ax.yaxis.grid(True, color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", length=0)


def grouped_bars(ax, groups: list[str], series: list[tuple[str, str]], values) -> None:
    """values(group_index, series_key) -> exact-interval dict, drawn as a bar with its interval."""
    width = 0.8 / len(series)
    for j, (key, colour) in enumerate(series):
        for i in range(len(groups)):
            rate = values(i, key)
            x = i + (j - (len(series) - 1) / 2) * width
            v, lo, hi = 100 * rate["value"], 100 * rate["lo"], 100 * rate["hi"]
            ax.bar(x, v, width * 0.92, color=colour, linewidth=0)
            ax.errorbar(x, v, yerr=[[v - lo], [hi - v]], fmt="none", ecolor=INK_2, elinewidth=0.6, capsize=1.5)
            if v == 0:  # a short tick on the baseline, so a zero reads as data, not as a missing bar
                ax.plot([x - width * 0.4, x + width * 0.4], [0, 0], color=colour, linewidth=2.2,
                        solid_capstyle="butt", clip_on=False, zorder=3)
    ax.set_xticks(range(len(groups)))
    ax.set_xticklabels(groups)


# ---------------------------------------------------------------- Figure 1: outcome classes with real examples
def figure_outcomes(records: list[dict]) -> None:
    def example(outcome: str) -> dict:
        text, retriever = EXAMPLES[outcome]
        (record,) = [
            r for r in records
            if r["model"] == EXAMPLE_MODEL and r["retriever"] == retriever and text.lower() in r["question"].lower()
        ]
        assert record["outcome"] == outcome, (outcome, record["outcome"])
        return record

    cells = {
        "true_pass": (0, 1, "True pass", BLUE),
        "lucky_pass": (1, 1, "Lucky pass", ORANGE),
        "grounding_failure": (0, 0, "Grounding failure", None),
        "miss": (1, 0, "Wrong, no gold", None),
    }
    fig, ax = plt.subplots(figsize=(COLUMN, 3.15))
    ax.set_xlim(-0.28, 2)
    ax.set_ylim(0, 2.22)
    ax.axis("off")
    for outcome, (col, row, name, colour) in cells.items():
        record = example(outcome)
        x, y = col, row
        face = NEUTRAL if colour is None else matplotlib.colors.to_rgba(colour, 0.13)
        edge = GRID if colour is None else colour
        ax.add_patch(FancyBboxPatch((x + 0.03, y + 0.03), 0.94, 0.94, boxstyle="round,pad=0,rounding_size=0.04",
                                    facecolor=face, edgecolor=edge, linewidth=0.8))
        ax.text(x + 0.07, y + 0.9, name, fontsize=8, fontweight="bold", color=INK, va="top")
        question = record["question"].strip()
        while '"' in question:  # typographic quotes
            question = question.replace('"', "\u201c", 1).replace('"', "\u201d", 1)
        lines = [f"Q: {question}", f"Gold: {record['answers'][0]}", f"Model: {record['pred_rag']}"]
        body = "\n".join(textwrap.fill(line, 25, subsequent_indent="   ") for line in lines)
        ax.text(x + 0.08, y + 0.75, body, fontsize=6, color=INK_2, va="top", linespacing=1.18)
    for col, label in ((0, "Gold passage\nin top $k$"), (1, "No gold passage\nin top $k$")):
        ax.text(col + 0.5, 2.06, label, ha="center", va="center", fontsize=7, color=INK)
    for row, label in ((1, "Judged\ncorrect"), (0, "Judged\nwrong")):
        ax.text(-0.04, row + 0.5, label, ha="right", va="center", fontsize=7, color=INK)
    save(fig, "outcomes")


# ---------------------------------------------------------------- Figure 2: rates by dataset and retriever
def figure_rates(extra: dict) -> None:
    cells = extra["core"]["cells"]
    fig, (left, right) = plt.subplots(1, 2, figsize=(PAGE, 2.0), gridspec_kw={"width_ratios": [1.25, 1]})
    grouped_bars(
        left, [label for _, label in DATASETS], [(k, c) for k, _, c in RETRIEVERS],
        lambda i, r: find(cells, dataset=DATASETS[i][0], model=EXAMPLE_MODEL, retriever=r)["lucky_pass_exact"],
    )
    bar_style(left, "Lucky passes (% of questions)", 35)
    left.set_title("(a) No gold passage retrieved, answer correct (Qwen2.5 7B)", fontsize=7.5, loc="left", color=INK)
    grouped_bars(
        right, [label for _, label in MODELS], [(k, c) for k, _, c in RETRIEVERS],
        lambda i, r: find(cells, dataset="hotpotqa", model=MODELS[i][0], retriever=r)["accuracy_given_not_all_gold"],
    )
    bar_style(right, "Correct (% of those questions)", 70)
    right.set_title("(b) HotpotQA, one of two gold paragraphs missing", fontsize=7.5, loc="left", color=INK)
    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for _, _, c in RETRIEVERS]
    fig.legend(handles, [label for _, label, _ in RETRIEVERS], loc="upper center", ncol=3,
               bbox_to_anchor=(0.5, 1.1), handlelength=1, columnspacing=1.2)
    fig.tight_layout(w_pad=2)
    save(fig, "rates")


# ---------------------------------------------------------------- Figure 3: what the calendar lucky passes are
def figure_calendar(extra: dict, review2: dict) -> None:
    cells = extra["core"]["cells"]
    fig, (top, bottom) = plt.subplots(2, 1, figsize=(COLUMN, 3.1), gridspec_kw={"height_ratios": [1.15, 1]})
    for i, (key, label, _) in enumerate(RETRIEVERS):
        cell = find(cells, dataset="utm", model=EXAMPLE_MODEL, retriever=key)
        total = 100 * cell["lucky_pass_exact"]["value"]
        absent = 100 * cell["lucky_answer_not_in_context_exact"]["value"]
        top.bar(i, absent, 0.55, color=BLUE, linewidth=0)
        top.bar(i, total - absent, 0.55, bottom=absent, color=matplotlib.colors.to_rgba(BLUE, 0.3), linewidth=0)
        top.text(i, total + 0.6, f"{total:.1f}", ha="center", va="bottom", fontsize=6.5, color=INK)
        top.text(i + 0.31, absent / 2, f"{absent:.1f}", ha="left", va="center", fontsize=6.5, color=INK_2)
    top.set_xticks(range(3))
    top.set_xticklabels([label for _, label, _ in RETRIEVERS])
    bar_style(top, "Lucky passes (%)", 44)
    top.set_xlim(-0.6, 2.9)
    top.set_title("(a) Calendar lucky passes (Qwen2.5 7B)", fontsize=7.5, loc="left", color=INK)
    top.legend(
        [plt.Rectangle((0, 0), 1, 1, color=matplotlib.colors.to_rgba(BLUE, 0.3)),
         plt.Rectangle((0, 0), 1, 1, color=BLUE)],
        ["answer in a non-gold passage", "answer not retrieved"],
        loc="upper left", fontsize=7, handlelength=1, borderaxespad=0.2,
    )
    rows = list(csv_counts().items())
    bottom.barh(range(len(rows)), [n for _, n in rows], 0.6, color=BLUE, linewidth=0)
    for i, (_, n) in enumerate(rows):
        bottom.text(n + 0.2, i, str(n), va="center", fontsize=6.5, color=INK)
    bottom.set_yticks(range(len(rows)))
    bottom.set_yticklabels([label for label, _ in rows])
    bottom.invert_yaxis()
    bottom.set_xlabel(f"Records (of {review2['error_sample']['rows']} sampled)")
    bottom.set_xlim(0, 13)
    bottom.xaxis.grid(True, color=GRID, linewidth=0.6)
    bottom.set_axisbelow(True)
    bottom.tick_params(axis="y", length=0)
    bottom.set_title("(b) Sample of lucky passes, categorised", fontsize=7.5, loc="left", color=INK)
    fig.tight_layout(h_pad=1.2)
    save(fig, "calendar")


def csv_counts() -> dict[str, int]:
    import csv

    labels = {
        "bad question": "No course named",
        "answer in a non-gold retrieved chunk": "Answer in non-gold chunk",
        "judge error": "Partial answer accepted",
        "memory": "Memory",
        "guess": "Guess",
    }
    rows = list(csv.DictReader((RESULTS / "core" / "error_sample.csv").open()))
    return {label: sum(r["category_claude"] == key for r in rows) for key, label in labels.items()}


# ---------------------------------------------------------------- Appendix figure: lucky passes against k
def figure_ksweep(ksweep: dict) -> None:
    fig, ax = plt.subplots(figsize=(COLUMN, 2.1))
    # Datasets are not retrievers: a neutral encoding (ink and greys, distinct markers), not the retriever hues.
    styles = {"hotpotqa": ("#9a9893", "s"), "nq": ("#b9b7b1", "^"), "utm": (INK, "o"), "invented": ("#6f6d68", "D")}
    for key, label in DATASETS:
        cells = sorted((c for c in ksweep["cells"] if c["dataset"] == key), key=lambda c: c["k"])
        colour, marker = styles[key]
        ax.plot([c["k"] for c in cells], [100 * c["rates"]["lucky_pass"]["value"] for c in cells], color=colour,
                linewidth=1.4, marker=marker, markersize=4, label=label)
    ax.set_xticks([1, 3, 5])
    ax.set_xlabel("$k$ (passages retrieved)")
    bar_style(ax, "Lucky passes (%)", 32)
    ax.tick_params(axis="x", length=3)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=4, handlelength=1.6, columnspacing=1.0)
    save(fig, "ksweep")


# ---------------------------------------------------------------- Tables
def table_main(summary: dict, extra: dict) -> None:
    rows = []
    for key, label in DATASETS:
        rows.append(f"\\multicolumn{{6}}{{@{{}}l}}{{\\textit{{{label}}}}} \\\\")
        for model, _ in MODELS:
            match = {"dataset": key, "model": model, "retriever": "hybrid"}
            rates = find(summary["cells"], **match)["rates"]
            more = find(extra["core"]["cells"], **match)
            rows.append(" & ".join([
                f"\\quad {SHORT[model]}", pct(rates["accuracy"]["value"]), str(more["no_gold_retrieved"]),
                pct(more["lucky_pass_exact"]["value"]), pct(more["lucky_answer_not_in_context_exact"]["value"]),
                pct(rates["lucky_pass_all"]["value"]),
            ]) + r" \\")
    write("tables/main.tex",
          "% Generated by scripts/make_preprint_assets.py (hybrid, k = 5; point estimates). Do not edit by hand.\n"
          "\\begin{tabular}{@{}lrrrrr@{}}\n\\toprule\n"
          " & & No gold & & Lucky, ans. & Partial \\\\\n"
          "Model & Acc. & retr. ($n$) & Lucky & not in ctx. & evid. \\\\\n\\midrule\n"
          + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")


def table_full(summary: dict, extra: dict) -> None:
    rows = []
    for key, label in DATASETS:
        for retriever, retriever_label, _ in RETRIEVERS:
            for model, model_label in MODELS:
                match = {"dataset": key, "model": model, "retriever": retriever}
                rates = find(summary["cells"], **match)["rates"]
                more = find(extra["core"]["cells"], **match)
                rows.append(" & ".join([
                    label, retriever_label, SHORT[model], str(rates["accuracy"]["n"]), ci(rates["accuracy"], "tiny"),
                    pct(rates["hit_any"]["value"]), ci(more["lucky_pass_exact"], "tiny"),
                    ci(rates["lucky_pass_all"], "tiny"), ci(more["memory_lucky_exact"], "tiny"),
                    ci(rates["closed_accuracy"], "tiny"),
                ]) + r" \\")
        rows.append(r"\midrule")
    rows[-1] = r"\bottomrule"
    write("tables/full.tex",
          "% Generated by scripts/make_preprint_assets.py (core grid, k = 5). Do not edit by hand.\n"
          "\\begin{tabular}{@{}lllrlrllll@{}}\n\\toprule\n"
          "Data & Retr. & Model & $n$ & Accuracy & Hit@5 & Lucky pass$^{e}$ & Partial evidence$^{b}$ "
          "& Memory lucky$^{e}$ & Closed-book$^{b}$ \\\\\n\\midrule\n" + "\n".join(rows) + "\n\\end{tabular}\n")


def table_tests(comparisons: dict, review2: dict) -> None:
    reduced = {(t["family"], t["metric"], t["dataset"], t.get("model"), t["a"]): t["p_holm_reduced"]
               for t in review2["holm_reduced"]["tests"]}
    rows = []
    names = {"h2_k": "H2, $k$ = 1 vs 5", "h2_retriever": "H2, BM25 vs hybrid", "h3_size": "H3, 8B vs 3B"}
    for family in ("h2_k", "h2_retriever", "h3_size"):
        for row in comparisons[family]:
            for metric, metric_label in (("lucky_pass", "lucky"), ("lucky_pass_all", "partial")):
                if metric == "lucky_pass_all" and row["dataset"] != "hotpotqa":
                    continue
                block = row[metric]
                test = block["mcnemar"]
                key = (family, metric, row["dataset"], row.get("model"), row["a"])
                model = SHORT.get(row.get("model"), "Qwen 7B" if family == "h2_k" else "Llama")
                rows.append(" & ".join([
                    names[family], dict(DATASETS)[row["dataset"]], model, metric_label,
                    f"{100 * block['diff']['value']:+.1f}", f"{test['b10']}/{test['b01']}",
                    pval(test["p"]), pval(test["p_holm"]),
                    pval(reduced[key]) if key in reduced else "--",
                ]) + r" \\")
    write("tables/tests.tex",
          "% Generated by scripts/make_preprint_assets.py from results/comparisons.json and "
          "results/review2_analyses.json. Do not edit by hand.\n"
          "\\begin{tabular}{@{}lllllrrrr@{}}\n\\toprule\n"
          "Comparison & Data & Model & Rule & Diff. & Disc. & $p$ & Holm (60) & Holm (27) \\\\\n\\midrule\n"
          + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")


def table_judges() -> None:
    short = {"llama3.1:8b": "Llama 8B", "gemma2:9b": "Gemma 9B", "qwen2.5:7b": "Qwen 7B"}
    rows = []
    for path, prompt in (("judge_selection/summary.json", "v2"), ("judge_selection_v3/summary.json", "v3")):
        for name, result in load(path)["results"].items():
            if "v1 prompt" in name and prompt == "v3":
                continue  # the first pilot's judge is listed once, with the v2 file
            judges = name.replace(" (v1 prompt, pilot)", "").split("+")
            rows.append(" & ".join([
                " + ".join(short[j] for j in judges), "v1" if "v1 prompt" in name else prompt,
                ci(result["agreement"]), ci(result["false_accept_rate"]), ci(result["false_reject_rate"]),
            ]) + r" \\")
    write("tables/judges.tex",
          "% Generated by scripts/make_preprint_assets.py from results/judge_selection*/summary.json. "
          "Do not edit by hand.\n"
          "\\begin{tabular}{@{}llrrr@{}}\n\\toprule\n"
          "Judge & Prompt & Agreement & False accept & False reject \\\\\n\\midrule\n"
          + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")


def table_thresholds(sensitivity: dict, review2: dict) -> None:
    rows = []
    for threshold, block in sensitivity["thresholds"].items():
        values = [c["rates"]["lucky_pass"]["value"] for c in block["cells_without_boilerplate"]]
        pooled = review2["utm"]["pooled_without_boilerplate"][threshold]
        rows.append(" & ".join([
            threshold, str(block["boilerplate_questions"]),
            f"{block['lucky_records_boilerplate']}/{block['lucky_records']}",
            f"{pct(min(values))}--{pct(max(values))}", ci(pooled),
        ]) + r" \\")
    write("tables/thresholds.tex",
          "% Generated by scripts/make_preprint_assets.py from results/core/utm_sensitivity.json and "
          "results/review2_analyses.json. Do not edit by hand.\n"
          "\\begin{tabular}{@{}rrrll@{}}\n\\toprule\n"
          "Chunks & Dropped & Lucky records & Per setting & Pooled \\\\\n\\midrule\n"
          + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")


def latex_text(text: str) -> str:
    for char, latex in (("\\", r"\textbackslash{}"), ("{", r"\{"), ("}", r"\}"), ("%", r"\%"), ("&", r"\&"),
                        ("#", r"\#"), ("_", r"\_"), ("$", r"\$"), ("~", r"\textasciitilde{}"), ("^", r"\^{}")):
        text = text.replace(char, latex)
    return text.replace("\n", r"\newline ")


def prompts() -> None:
    blocks = [
        ("Answering, system prompt (all conditions)", generate.SYSTEM_PROMPT),
        ("Answering, user prompt (RAG and oracle; closed-book omits the passages and the instruction line)",
         generate.passages_prompt("<question>", []).replace("Passages:\n\n\n", "Passages:\n[1] <title>\n<text> ...\n\n")),
        ("Judging, system prompt", judge.JUDGE_SYSTEM_PROMPT),
        ("Judging, user prompt v2 (worked examples omitted)",
         judge.judge_prompt("<question>", ["<gold>"], "<prediction>", "v2").split("Examples:")[0].strip()),
        ("Extra rules added in prompt v3 (used for the Llama models' answers)", judge.V3_EXTRA_RULES.strip()),
    ]
    out = ["% Generated by scripts/make_preprint_assets.py from lp/generate.py and lp/judge.py. Do not edit by hand."]
    for title, text in blocks:
        out.append(f"\\noindent\\textrm{{\\textbf{{{title}.}}}}\\par\\nopagebreak\n"
                   f"{{\\small\\ttfamily\\raggedright {latex_text(text)}\\par}}\\medskip")
    write("generated/prompts.tex", "\n\n".join(out) + "\n")


def main() -> int:
    summary, ksweep = load("core/summary.json"), load("ksweep/summary.json")
    extra, review2 = load("extra_analyses.json"), load("review2_analyses.json")
    records = [json.loads(line) for line in (RESULTS / "core" / "records.jsonl").open()]
    figure_outcomes(records)
    figure_rates(extra)
    figure_calendar(extra, review2)
    figure_ksweep(ksweep)
    table_main(summary, extra)
    table_full(summary, extra)
    table_tests(load("comparisons.json"), review2)
    table_judges()
    table_thresholds(load("core/utm_sensitivity.json"), review2)
    prompts()
    print(f"wrote figures, tables and prompts under {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
