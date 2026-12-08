# Ingredient substitution and food pairing

*Family: [Long-tail domains](README.md) · 7 entries · maturity: early · researched 2026-12-02*

Suggests what can replace an ingredient in a recipe, or which ingredients taste good together, using recipe statistics, flavour-chemistry data or language models.

**Uses:** Swapping out an allergen or missing pantry item in a recipe; Suggesting pairings from flavour-compound overlap; Parsing recipe ingredient lines into structured data before substituting or scaling

## State of play

This is a thin area for open models. The research baselines are graph models: FlavorGraph learns ingredient embeddings from recipes plus flavour-compound chemistry, and GISMo learns substitutions from the Recipe1M corpus, but both are research code with old or archived repos (GISMo is archived and its code is non-commercial). Practical tooling is mostly the supporting pieces: ingredient-line parsers and recipe NER taggers, recipe-generation models fine-tuned on RecipeNLG, and plain general-purpose chat models asked for a swap. FlavorDB2 is a large web database of flavour molecules but the page I read offers browsing, not a bulk download, and is CC BY-NC-SA. Nothing here is a well-maintained, validated substitution model.

## What's still missing

No maintained, openly licensed model trained to propose and rank ingredient substitutions with dietary constraints. The substitution research code is archived or non-commercial, and the flavour-chemistry database I found does not offer a bulk download.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ingredient-parser](#ingredient-parser) | library | 0.3 GB | ≤16 GB | cpu | MIT | active |
| [t5-small-recipes-ingredients](#t5-small-recipes-ingredients) | neural-model | 0.5 GB | ≤16 GB | cpu | CC-BY-NC-4.0 (gated: access requires emailing the author) | maintained |
| [Chef Transformer (t5-recipe-generation)](#chef-transformer-t5-recipe-generation) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | unknown (not stated on the card) | stale |
| [FlavorGraph (FlavorGraph2Vec)](#flavorgraph-flavorgraph2vec) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [GISMo (InverseCooking 2.0 substitution module)](#gismo-inversecooking-20-substitution-module) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | CC-BY-NC for most of the substitution code (non-commercial) | stale |
| [simcse_recipe_ingredients](#simcse_recipe_ingredients) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [xlm-roberta-base-finetuned-recipe-all](#xlm-roberta-base-finetuned-recipe-all) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### ingredient-parser

**library** · by community (strangetom) · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** Python package (ingredient-parser-nlp) that splits a recipe ingredient line into name, amount, unit and preparation using a trained sequence-labelling model.
- **Good at:** The first step of any substitution or scaling pipeline: turning free-text lines into structured fields on CPU.
- **Weak at:** It does not suggest substitutes; language coverage is not listed on the page.
- **What people say:** A developer says they use the parser in a recipe project and thanks its maintainer for the rebooted version. Others note that ingredient lines are harder to parse than they look, and that a regex-based approach with heavy cleanup is a common alternative.
- **Links:** [Repo](https://github.com/strangetom/ingredient-parser)
- **Discussion:** [1](https://news.ycombinator.com/item?id=32180029) · [2](https://news.ycombinator.com/item?id=35579268) · [3](https://news.ycombinator.com/item?id=22925679)
- **Popularity:** 175 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The Ingredient Parser package is a Python package for parsing structured information out of recipe ingredient sentences.” “The core of the library is a sequence labelling model that is used to label each token in the sentence with the part of the sentence it belongs to.” [source](https://github.com/strangetom/ingredient-parser)
- **Discussions that name it:** [1](https://github.com/strangetom/ingredient-parser/issues/12) · [2](https://github.com/strangetom/ingredient-parser/pull/49)

### t5-small-recipes-ingredients

**neural-model** · by community (AdamCodd) · 0.06B params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: CC-BY-NC-4.0 (gated: access requires emailing the author) · released unknown · maintained

- **What it does:** T5-small fine-tune that suggests recipe names from a comma-separated list of leftover ingredients.
- **Good at:** Tiny and fast leftovers-to-ideas suggestions.
- **Weak at:** Gated and non-commercial; outputs recipe names, not full recipes or swaps; coherence drops at high temperature.
- **Research note (no link, unverified):** The author describes it as a leftovers helper; no outside discussion found.
- **Links:** [Hugging Face](https://huggingface.co/AdamCodd/t5-small-recipes-ingredients)
- **Family** (as declared on Hugging Face): fine-tuned from [google-t5/t5-small](https://huggingface.co/google-t5/t5-small)
- **Popularity:** 2 Hugging Face likes · 47 recent downloads · licence on record: cc-by-nc-4.0

### Chef Transformer (t5-recipe-generation)

**neural-model** · by community (Flax/JAX community week team) · 0.22B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: unknown (not stated on the card) · released 2021 · stale

- **What it does:** T5 model fine-tuned on RecipeNLG (about 2.2 million recipes) that writes a recipe from a list of ingredients.
- **Good at:** Ingredient-list to recipe drafts; the most-liked recipe model I found on the Hub.
- **Weak at:** Generates recipes, not substitutions; trained on one scraped dataset with no stated licence.
- **Research note (no link, unverified):** Popular as a demo (a Space exists) but old; I did not read user threads.
- **Links:** [Hugging Face](https://huggingface.co/flax-community/t5-recipe-generation) · [Repo](https://github.com/Glorf/recipenlg)
- **Popularity:** 629 GitHub stars · 77 Hugging Face likes · 632 recent downloads
- **Discussions that name it:** [1](https://github.com/Glorf/recipenlg/issues/2)

### FlavorGraph (FlavorGraph2Vec)

**neural-model** · by research authors (lamypark repo) · n/a (300-dimensional embeddings over about 8K nodes) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021 · stale

- **What it does:** Graph embedding of ingredients and chemical compounds, trained on recipe co-occurrence plus compound data, used to recommend plausible ingredient pairings. Pre-computed embeddings are downloadable.
- **Good at:** Nearest-neighbour pairing suggestions and chemistry-aware ingredient similarity.
- **Weak at:** Old environment (Python 3.5, PyTorch 1.0, CUDA 9 listed), placeholders in the README, no substitution logic as such.
- **Research note (no link, unverified):** Modest community use; the repo shows one open issue and the README itself has unfilled paper and demo links.
- **Links:** [Repo](https://github.com/lamypark/FlavorGraph)
- **Popularity:** 259 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/lamypark/FlavorGraph/issues/1)

### GISMo (InverseCooking 2.0 substitution module)

**neural-model** · by Meta AI research (facebookresearch) · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC for most of the substitution code (non-commercial) · released unknown · stale

- **What it does:** Graph-based model that learns to propose ingredient substitutions from Recipe1M, with code to measure how substitutions change recipe likelihood and image-to-recipe output.
- **Good at:** A published reference for data-driven substitution.
- **Weak at:** Archived and read-only (Nov 2024); needs the registration-gated Recipe1M data; non-commercial code licence.
- **Research note (no link, unverified):** No community threads found; the archived repo has few stars.
- **Links:** [Repo](https://github.com/facebookresearch/gismo)
- **Popularity:** 27 GitHub stars
- **Discussions that name it:** [1](https://github.com/facebookresearch/gismo/issues/2) · [2](https://github.com/facebookresearch/gismo/issues/3)

### simcse_recipe_ingredients

**neural-model** · by community (Shengtao) · unknown params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released unknown · stale

- **What it does:** Feature-extraction model whose name suggests SimCSE-style embeddings of recipe ingredients, which could be used for nearest-neighbour substitution.
- **Good at:** Possible ingredient similarity search.
- **Weak at:** The model card is empty, so training data, base model and intended use are undocumented.
- **Research note (no link, unverified):** No discussion found.
- **Links:** [Hugging Face](https://huggingface.co/Shengtao/simcse_recipe_ingredients)
- **Popularity:** 108 recent downloads · licence on record: mit

### xlm-roberta-base-finetuned-recipe-all

**neural-model** · by community (edwardjross) · 0.28B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-04 · stale

- **What it does:** XLM-RoBERTa tagger for ingredient strings: marks name, state, unit, quantity, size, temperature and dry/fresh.
- **Good at:** Multilingual ingredient tagging (the card shows English and French examples).
- **Weak at:** Only trained on ingredient strings; tags subtokens so you must propagate tags to whole words; needs symbols and numbers split first.
- **Research note (no link, unverified):** The card says it is slightly above the CRF baseline from the source paper; no forum threads found.
- **Links:** [Hugging Face](https://huggingface.co/edwardjross/xlm-roberta-base-finetuned-recipe-all)
- **Popularity:** 14 Hugging Face likes · 507 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “Predicts tag of each token in an ingredient string.” [source](https://huggingface.co/edwardjross/xlm-roberta-base-finetuned-recipe-all)

## Where to watch

- Open Food Facts (openfoodfacts on GitHub and Hugging Face)
- RecipeNLG and Recipe1M dataset pages
- Mealie and other self-hosted recipe managers (ingredient parsing)
- r/Cooking and r/MealPrepSunday for what people want from substitution tools
