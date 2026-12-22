# /// script
# requires-python = ">=3.12,<3.14"
# dependencies = ["fastembed==0.9.1", "numpy==2.5.5"]
# ///
"""Does the graph help? For plain-language questions, check whether the top results come from a fitting category.

questions.json was written, with its accepted categories, before any search results were looked at.
design_questions.json holds multi-step questions: how many of a job's steps does one search reach?
silver: every category's "uses" field (not indexed) read as a question whose answer is that category: 3,000 questions
nobody wrote for this test. Harder than the gold set, since only one category counts.
Usage: uv run lookup/evaluate.py [--write | --gate | --design | --silver [--quick]]
"""
import ast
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

## A larger test: {silver_n} questions nobody wrote for it

Each category's `uses` field (which is not indexed) lists jobs it is for. Read as questions whose answer is that one
category, they make a "silver" set of {silver_n} questions. Only the exact category counts, so a result from a close
sibling ("Tiny rerankers" for "Rerankers") is a miss, and the numbers are lower than above.

With embeddings:

{silver_full}

Without embeddings:

{silver_quick}

## What this shows

- With embeddings, the graph puts a fitting entry first more often than any other mode on the gold set.
- On the silver set, plain keywords do best. Those `uses` phrases were written by the same research agents, in the same
  words as the entry descriptions, which favours word matching; the gold questions are worded the way a person asks.
- The graph concentrates on a few categories, so when it picks the wrong ones, all its results suffer. The silver set
  showed this clearly at the old setting (category weight 2): the graph then did worse than keywords alone. The weight
  was lowered to 0.5. The trade as measured then, graph mode, first fits / any of top 5 / share of top 5, old weight then new:

  | Test | Weight 2 | Weight 0.5 |
  |---|---|---|
  | gold, with embeddings | 70% / 73% / 67% | 70% / 77% / 57% |
  | gold, without | 57% / 60% / 51% | 63% / 73% / 47% |
  | silver, with embeddings | 25% / 34% / 23% | 28% / 44% / 22% |
  | silver, without | 20% / 23% / 19% | 22% / 34% / 20% |

  The first answer fits as often or more often, and a fitting answer is in the top 5 more often everywhere; the price
  is a less concentrated top 5, mostly on the gold set.

## What it does not show

- The gold set is small, and its questions and accepted categories were written by the same AI agent that built the
  search. The category weight was chosen on a sample of the silver set and checked on the gold set, so the gold set
  is no longer untouched.
- Neither set is neutral: the silver set favours keywords, the gold set favours meaning.
- It measures whether results come from a fitting category, not whether they are the best choice within it.
- It does not measure whether a model's description or community summary is true.

## Question by question

How many of the top {k} fit, with embeddings.

{detail}

## Tried and not adopted: PageRank and a reranker

Two common graph-RAG additions were tested against the current graph search with embeddings, on the 30 gold questions
and 800 silver questions picked at random (December 2026; script not kept in the repository). Each cell is first hit /
any in top 5 / share of top 5 in the right category.

| Method | Gold | Silver |
|---|---|---|
| graph (current) | 70% / 77% / 57% | 28% / 43% / 22% |
| Personalized PageRank from the search hits, over category, maker, lineage and cross-listing edges | 50% / 73% / 44% | 28% / 48% / 21% |
| graph and PageRank fused | 63% / 77% / 51% | 29% / 46% / 22% |
| cross-encoder reranker ([ms-marco-MiniLM-L-6-v2](https://huggingface.co/Xenova/ms-marco-MiniLM-L-6-v2)) on the top 30, fused with graph | 63% / 77% / 52% | 30% / 48% / 22% |
| reranker order only | 53% / 73% / 46% | 30% / 52% / 21% |

Both find a relevant category in the top five more often on silver questions, but both put the right answer first
less often on the gold questions, and the reranker adds seconds per query on a CPU. Neither was adopted. A larger
reranker ([bge-reranker-base](https://huggingface.co/BAAI/bge-reranker-base)) was started and stopped unfinished
because it was too slow on CPU to be worth serving.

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


def silver_questions(catalog_path=index.CATALOG):
    out = []
    for cats in json.loads(Path(catalog_path).read_text()).values():
        for name, c in cats.items():
            uses = c.get("uses") or []
            if isinstance(uses, str):
                try:
                    uses = ast.literal_eval(uses)
                except (ValueError, SyntaxError):
                    uses = [uses]
            out += [{"q": str(u), "categories": [name]} for u in uses if str(u).strip()]
    return out


def exact(db, mode, item, k=K):
    got = [r["category"] for r in search.search(db, item["q"], mode=mode, k=k)]
    return [g == item["categories"][0] for g in got]


def silver(db, modes, questions):
    """First fits, any of top K fits, share that fits, and whether the category search puts the category in its top 3."""
    rows = []
    for mode in modes:
        marks = [exact(db, mode, q) for q in questions]
        cat_hits = sum(q["categories"][0] in [c["name"] for c in search.categories(db, q["q"], 3)] for q in questions)
        n = len(questions)
        rows.append(f"| {mode} | {sum(bool(m and m[0]) for m in marks) / n:.0%} | {sum(any(m) for m in marks) / n:.0%} | "
                    f"{sum(sum(m) / K for m in marks) / n:.0%} | {cat_hits / n:.0%} |")
    head = f"| Mode | First result fits | Any of top {K} fits | Share of top {K} that fits | Category in top 3 of find_categories |"
    return "\n".join([head, "|---|---|---|---|---|", *rows])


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
    if "--silver" in sys.argv and "--quick" in sys.argv:
        with tempfile.TemporaryDirectory() as d:
            quick_db = search.connect(index.build(path=Path(d) / "quick.db"))
            print(silver(quick_db, ("keyword", "graph"), silver_questions()))
            quick_db.close()
        return
    db = search.connect(index.build(embed=True))
    if "--silver" in sys.argv:
        print(silver(db, modes, silver_questions()))
        return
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
        silver_qs = silver_questions()
        with tempfile.TemporaryDirectory() as d:
            quick_db = search.connect(index.build(path=Path(d) / "quick.db"))
            silver_quick = silver(quick_db, ("keyword", "graph"), silver_qs)
            quick_db.close()
        (HERE / "RESULTS.md").write_text(REPORT.format(n=len(questions), k=K, full=full, quick=quick,
                                                       silver_n=f"{len(silver_qs):,}", silver_full=silver(db, modes, silver_qs),
                                                       silver_quick=silver_quick, detail=per_question(db, modes, questions)))


if __name__ == "__main__":
    main()
