# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["fastembed==0.9.1", "numpy==2.5.5"]
# ///
"""Does the graph help? For plain-language questions, check whether the top results come from a fitting category.

questions.json was written, with its accepted categories, before any search results were looked at.
design_questions.json holds multi-step questions: how many of a job's steps does one search reach?
Usage: uv run lookup/evaluate.py [--write | --gate | --design]
"""
import json
import sys
import tempfile
from pathlib import Path

import index
import search

HERE = Path(__file__).resolve().parent
K = 5
# Regression floor for the graph search without embeddings (fast, standard library only): first, any, share.
FLOOR = (0.50, 0.55, 0.45)
NAMES = ("first result fits", f"any of top {K} fits", f"share of top {K} that fits")


def judge(db, mode, item):
    """For one question: does each of the top results come from an accepted category?"""
    got = [r["category"].lower() for r in search.search(db, item["q"], mode=mode, k=K)]
    return [any(c.lower() in g for c in item["categories"]) for g in got]


def run(db, mode, questions):
    marks = [judge(db, mode, q) for q in questions]
    n = len(questions)
    return (sum(bool(m and m[0]) for m in marks) / n, sum(any(m) for m in marks) / n, sum(sum(m) / K for m in marks) / n)


def table(db, modes, questions):
    rows = [f"| {m} | " + " | ".join(f"{v:.0%}" for v in run(db, m, questions)) + " |" for m in modes]
    return "\n".join([f"| Mode | First result fits | Any of top {K} fits | Share of top {K} that fits |", "|---|---|---|---|", *rows])


def per_question(db, modes, questions):
    rows = [f"| {q['q']} | " + " | ".join(f"{sum(judge(db, m, q))}/{K}" for m in modes) + " |" for q in questions]
    return "\n".join(["| Question | " + " | ".join(modes) + " |", "|---" * (len(modes) + 1) + "|", *rows])


REPORT = """# Retrieval results

## How it is scored

{n} plain-language questions, each with a list of categories a good answer would come from ([questions.json](questions.json)). Each search mode returns its top {k} entries, and an entry "fits" if its category is on the list.

| Measure | Meaning | Why it matters |
|---|---|---|
| First result fits | The top entry fits | What an agent that takes one answer would get |
| Any of top {k} fits | At least one of the {k} fits | Whether a good answer is on the page at all |
| Share of top {k} that fits | Average fraction that fit | How much noise comes with the answer |

Each number is the average over all questions.

## Results with embeddings

{full}

## Results without embeddings

The index built with the standard library alone.

{quick}

## What this shows

- With the graph, the first answer fits more often and the top {k} is much less noisy.
- Plain embeddings do better at getting at least one fitting result into the top {k}. The graph concentrates on a few categories, so when it picks the wrong ones, all its results suffer.

## What it does not show

- It is a small test. The questions and accepted categories were written by the same AI agent that built the search, before it saw any results, and the search settings were not tuned afterward.
- It measures whether results come from a fitting category, not whether they are the best choice within it.
- It does not measure whether a model's description or community summary is true.

## Question by question

How many of the top {k} fit, with embeddings.

{detail}

Reproduce with `uv run lookup/evaluate.py --write`.
"""


def steps_covered(item, categories):
    """How many steps of a multi-step question have at least one accepted category among these."""
    got = [c.lower() for c in categories]
    return sum(any(p.lower() in g for p in step for g in got) for step in item["needs"])


def design(db):
    """The baseline the category map has to beat: one search for the whole question, top 8."""
    covered = total = 0
    for item in json.loads((HERE / "design_questions.json").read_text()):
        n = steps_covered(item, [r["category"] for r in search.search(db, item["q"], k=8)])
        covered, total = covered + n, total + len(item["needs"])
        print(f"{n}/{len(item['needs'])}  {item['q']}")
    print(f"one search reaches {covered} of {total} steps")


def shortfalls(scores):
    return [f"{n}: {v:.0%} is below the floor of {f:.0%}" for n, v, f in zip(NAMES, scores, FLOOR) if v < f]


def gate(questions):
    """Run in CI on every change: builds the quick index and fails if search quality drops."""
    with tempfile.TemporaryDirectory() as d:
        db = search.connect(index.build(path=Path(d) / "quick.db"))
        print(table(db, ("keyword", "graph"), questions))
        problems = shortfalls(run(db, "graph", questions))
        db.close()
    for p in problems:
        print(f"- {p}", file=sys.stderr)
    sys.exit(1 if problems else 0)


def main():
    questions = json.loads((HERE / "questions.json").read_text())
    if "--gate" in sys.argv:
        gate(questions)
    modes = ("keyword", "vector", "hybrid", "graph")
    db = search.connect(index.build(embed=True))
    if "--design" in sys.argv:
        design(db)
        return
    full = table(db, modes, questions)
    print(full)
    if "--write" in sys.argv:
        with tempfile.TemporaryDirectory() as d:
            quick_db = search.connect(index.build(path=Path(d) / "quick.db"))
            quick = table(quick_db, ("keyword", "graph"), questions)
            quick_db.close()
        (HERE / "RESULTS.md").write_text(REPORT.format(n=len(questions), k=K, full=full, quick=quick,
                                                       detail=per_question(db, modes, questions)))


if __name__ == "__main__":
    main()
