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

| Mode | First result fits | Any of top 5 fits | Share of top 5 that fits |
|---|---|---|---|
| keyword | 43% | 60% | 28% |
| vector | 57% | 83% | 52% |
| hybrid | 57% | 77% | 47% |
| graph | 73% | 80% | 71% |

## Results without embeddings

The index built with the standard library alone.

| Mode | First result fits | Any of top 5 fits | Share of top 5 that fits |
|---|---|---|---|
| keyword | 43% | 60% | 28% |
| graph | 57% | 63% | 55% |

## What this shows

- With the graph, the first answer fits more often and the top 5 is much less noisy.
- Plain embeddings do better at getting at least one fitting result into the top 5. The graph concentrates on a few categories, so when it picks the wrong ones, all its results suffer.

## What it does not show

- It is a small test. The questions and accepted categories were written by the same AI agent that built the search, before it saw any results, and the search settings were not tuned afterward.
- It measures whether results come from a fitting category, not whether they are the best choice within it.
- It does not measure whether a model's description or community summary is true.

## Question by question

How many of the top 5 fit, with embeddings.

| Question | keyword | vector | hybrid | graph |
|---|---|---|---|---|
| I need to turn recordings of meetings into text without the cloud | 2/5 | 5/5 | 3/5 | 5/5 |
| figure out who is talking at each point in a podcast | 0/5 | 0/5 | 0/5 | 3/5 |
| read text out loud in a natural voice on a laptop | 2/5 | 1/5 | 2/5 | 5/5 |
| make a gadget wake up when I say a special phrase | 2/5 | 4/5 | 3/5 | 5/5 |
| get the words off a scanned page using only a processor | 0/5 | 2/5 | 4/5 | 5/5 |
| pull totals and vendor names from a photo of a shop receipt | 1/5 | 4/5 | 3/5 | 4/5 |
| hide names, emails and phone numbers before sharing logs | 0/5 | 0/5 | 0/5 | 0/5 |
| spot when someone tries to trick my chatbot with hidden instructions | 0/5 | 0/5 | 0/5 | 0/5 |
| check if an answer is actually supported by the source documents | 3/5 | 1/5 | 0/5 | 0/5 |
| find passages that mean the same thing as a search question | 0/5 | 1/5 | 0/5 | 0/5 |
| reorder search results so the best one comes first | 0/5 | 2/5 | 2/5 | 5/5 |
| cut a person out of a photo and make the backdrop see-through | 1/5 | 3/5 | 2/5 | 5/5 |
| how far away is each pixel in a single picture | 0/5 | 1/5 | 1/5 | 1/5 |
| count cars in a parking lot camera | 1/5 | 3/5 | 2/5 | 3/5 |
| notice scratches on parts coming off a factory line when I only have good examples | 0/5 | 0/5 | 0/5 | 0/5 |
| make a blurry low resolution image bigger and sharper | 2/5 | 4/5 | 3/5 | 4/5 |
| separate the singer from the instruments in a song | 0/5 | 3/5 | 2/5 | 4/5 |
| tell which bird is singing in my garden | 0/5 | 4/5 | 2/5 | 5/5 |
| predict next month's sales from past numbers | 0/5 | 4/5 | 2/5 | 5/5 |
| flag unusual transactions in a spreadsheet of payments | 0/5 | 0/5 | 0/5 | 0/5 |
| plan delivery routes for several vans | 5/5 | 5/5 | 5/5 | 5/5 |
| merge customer records that refer to the same person but are spelled differently | 1/5 | 2/5 | 2/5 | 4/5 |
| autocomplete code inside my editor | 2/5 | 4/5 | 4/5 | 4/5 |
| let a small model call functions in my app | 5/5 | 3/5 | 5/5 | 5/5 |
| stop an agent from running dangerous terminal commands | 2/5 | 4/5 | 4/5 | 5/5 |
| find leaked passwords and API keys in a repository | 2/5 | 1/5 | 2/5 | 5/5 |
| make a 3D model from one photograph | 1/5 | 4/5 | 3/5 | 4/5 |
| create seamless textures for a game | 5/5 | 4/5 | 5/5 | 5/5 |
| translate a web page into another language offline | 3/5 | 4/5 | 5/5 | 5/5 |
| detect if someone has fallen using a wearable sensor | 2/5 | 5/5 | 5/5 | 5/5 |

Reproduce with `uv run lookup/evaluate.py --write`.
