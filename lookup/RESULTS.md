# Retrieval results

## How it is scored

30 plain-language questions, each with a list of categories a good answer would come from ([questions.json](questions.json)). Each search mode returns its top 5 entries, and an entry "fits" if its category is on the list.

| Measure | Meaning | Why it matters |
|---|---|---|
| First result fits | The top entry fits | What an agent that takes one answer would get |
| Any of top 5 fits | At least one of the 5 fits | Whether a good answer is on the page at all |
| Share of top 5 that fits | Average fraction that fit | How much noise comes with the answer |

Each number is the average over all questions.

## Results with embeddings

From an earlier run on a slightly older catalog, like the question-by-question table below.

| Mode | First result fits | Any of top 5 fits | Share of top 5 that fits |
|---|---|---|---|
| keyword | 40% | 60% | 28% |
| vector | 57% | 83% | 51% |
| hybrid | 53% | 80% | 46% |
| graph | 70% | 77% | 57% |

## Results without embeddings

The index built with the standard library alone, on the catalog of 22 December 2026.

| Mode | First result fits | Any of top 5 fits | Share of top 5 that fits |
|---|---|---|---|
| keyword | 40% | 57% | 27% |
| graph | 63% | 73% | 46% |

## A larger test: 3,121 questions nobody wrote for it

Each category's `uses` field (which is not indexed) lists jobs it is for. Read as questions whose answer is that one
category, they make a "silver" set of 3,121 questions. Only the exact category counts, so a result from a close
sibling ("Tiny rerankers" for "Rerankers") is a miss, and the numbers are lower than above.

With embeddings (the earlier run, on the 3,069 questions the catalog gave then):

| Mode | First result fits | Any of top 5 fits | Share of top 5 that fits | Category in top 3 of find_categories |
|---|---|---|---|---|
| keyword | 33% | 52% | 21% | 36% |
| vector | 22% | 41% | 16% | 36% |
| hybrid | 30% | 50% | 21% | 36% |
| graph | 28% | 44% | 22% | 36% |

Without embeddings (all 3,121):

| Mode | First result fits | Any of top 5 fits | Share of top 5 that fits | Category in top 3 of find_categories |
|---|---|---|---|---|
| keyword | 33% | 53% | 21% | 33% |
| graph | 23% | 35% | 21% | 33% |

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

How many of the top 5 fit, with embeddings.

| Question | keyword | vector | hybrid | graph |
|---|---|---|---|---|
| I need to turn recordings of meetings into text without the cloud | 2/5 | 5/5 | 3/5 | 4/5 |
| figure out who is talking at each point in a podcast | 0/5 | 0/5 | 0/5 | 0/5 |
| read text out loud in a natural voice on a laptop | 2/5 | 1/5 | 2/5 | 5/5 |
| make a gadget wake up when I say a special phrase | 2/5 | 4/5 | 3/5 | 5/5 |
| get the words off a scanned page using only a processor | 0/5 | 2/5 | 4/5 | 5/5 |
| pull totals and vendor names from a photo of a shop receipt | 1/5 | 4/5 | 3/5 | 3/5 |
| hide names, emails and phone numbers before sharing logs | 0/5 | 0/5 | 0/5 | 0/5 |
| spot when someone tries to trick my chatbot with hidden instructions | 0/5 | 0/5 | 0/5 | 0/5 |
| check if an answer is actually supported by the source documents | 3/5 | 1/5 | 1/5 | 0/5 |
| find passages that mean the same thing as a search question | 0/5 | 1/5 | 0/5 | 0/5 |
| reorder search results so the best one comes first | 0/5 | 2/5 | 2/5 | 3/5 |
| cut a person out of a photo and make the backdrop see-through | 1/5 | 3/5 | 2/5 | 4/5 |
| how far away is each pixel in a single picture | 0/5 | 1/5 | 1/5 | 1/5 |
| count cars in a parking lot camera | 1/5 | 3/5 | 2/5 | 4/5 |
| notice scratches on parts coming off a factory line when I only have good examples | 0/5 | 0/5 | 0/5 | 0/5 |
| make a blurry low resolution image bigger and sharper | 2/5 | 4/5 | 3/5 | 3/5 |
| separate the singer from the instruments in a song | 0/5 | 3/5 | 2/5 | 3/5 |
| tell which bird is singing in my garden | 0/5 | 4/5 | 3/5 | 3/5 |
| predict next month's sales from past numbers | 0/5 | 4/5 | 2/5 | 4/5 |
| flag unusual transactions in a spreadsheet of payments | 0/5 | 0/5 | 0/5 | 0/5 |
| plan delivery routes for several vans | 5/5 | 5/5 | 5/5 | 5/5 |
| merge customer records that refer to the same person but are spelled differently | 1/5 | 2/5 | 2/5 | 2/5 |
| autocomplete code inside my editor | 2/5 | 3/5 | 2/5 | 2/5 |
| let a small model call functions in my app | 5/5 | 3/5 | 5/5 | 5/5 |
| stop an agent from running dangerous terminal commands | 2/5 | 3/5 | 2/5 | 2/5 |
| find leaked passwords and API keys in a repository | 2/5 | 1/5 | 2/5 | 4/5 |
| make a 3D model from one photograph | 1/5 | 4/5 | 3/5 | 4/5 |
| create seamless textures for a game | 5/5 | 4/5 | 5/5 | 5/5 |
| translate a web page into another language offline | 3/5 | 4/5 | 5/5 | 5/5 |
| detect if someone has fallen using a wearable sensor | 2/5 | 5/5 | 5/5 | 5/5 |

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
