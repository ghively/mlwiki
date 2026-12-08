# Ingredient parsing

*Family: [Long-tail domains](README.md) · 14 entries · maturity: mature · researched 2026-12-02*

Splits an ingredient line such as '2 tbsp finely chopped fresh parsley' into quantity, unit, food, preparation and notes.

**Uses:** Import recipes into Mealie or Tandoor with structured ingredients; Build shopping lists and scale recipes; Link ingredient names to nutrition databases

## State of play

A small CRF-style sequence tagger is still the practical answer: ingredient-parser-nlp is trained on over 88,000 labelled sentences and is what Mealie ships. Small LLM extractors are the other path, such as NuExtract-tiny with a Mealie LoRA, but they are slower and need constrained output. Hosted-API parsers remain the default in many apps, which is why local gateways like mealie-local-ai exist. Edge cases still trip tools: ranges, alternatives, parenthetical metric amounts and non-English lines. The NYT ingredient tagger that started all of this has been archived since 2018.

## What's still missing

Non-English and mixed-language ingredient lines remain weak; no open small LLM parser has a published, independent test; nothing small both parses and maps to a nutrition or food-ontology ID in one step.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Bielik-1.5B-Ingredient-Parser](#bielik-15b-ingredient-parser) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | unspecified | maintained |
| [FoodExtract Gemma-3-270M](#foodextract-gemma-3-270m) | neural-model | 0.6 GB | ≤16 GB | cpu, phone, browser | Gemma terms | maintained |
| [ingredient-parser-nlp](#ingredient-parser-nlp) | library | 0.1 GB | ≤16 GB | cpu, mcu | MIT | active |
| [ingreedy / parse-ingredient / ingredient-slicer](#ingreedy--parse-ingredient--ingredient-slicer) | library | 50 MB | ≤16 GB | cpu, browser, mcu | MIT | maintained |
| [Mealie brute-force and rule parser](#mealie-brute-force-and-rule-parser) | classical-method | 0.1 GB | ≤16 GB | cpu | AGPL-3.0 | maintained |
| [mealie-local-ai](#mealie-local-ai) | tool-app | 1.5 GB | ≤16 GB | cpu | AGPL-3.0 | active |
| [NuExtract-1.5-tiny Mealie LoRA](#nuextract-15-tiny-mealie-lora) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [potion-retrieval-32M](#potion-retrieval-32m) | neural-model | 0.2 GB | ≤16 GB | cpu, mcu, browser | MIT | active |
| [bert-fda-nutrition-ner](#bert-fda-nutrition-ner) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [FoodBaseBERT-NER](#foodbasebert-ner) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [ingredient-scanner (German GGUF)](#ingredient-scanner-german-gguf) | neural-model | ? | ? | cpu, nvidia | unknown | stale |
| [NYT ingredient-phrase-tagger](#nyt-ingredient-phrase-tagger) | classical-method | 0.1 GB | ≤16 GB | cpu | unspecified on GitHub (Apache-style) | superseded |
| [nyt-ingredient-tagger (napsternxg)](#nyt-ingredient-tagger-napsternxg) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [xlm-roberta-base-finetuned-recipe-all](#xlm-roberta-base-finetuned-recipe-all) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### Bielik-1.5B-Ingredient-Parser

**neural-model** · by Micflo · 1.5B (Q4_K_M 973 MB) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: unspecified · released 2026-03 · maintained

- **What it does:** GGUF ingredient parser built on a Polish Bielik base; no model card.
- **Good at:** Probably useful for Polish ingredient lines
- **Weak at:** No documentation, licence or evaluation
- **Research note (no link, unverified):** About 10 downloads; nothing to report.
- **Links:** [Hugging Face](https://huggingface.co/Micflo/Bielik-1.5B-Ingredient-Parser-GGUF)
- **Popularity:** 10 recent downloads

### FoodExtract Gemma-3-270M

**neural-model** · by ferozk0333 · 0.27B params · needs about 0.6 GB of memory (estimate) · runs on cpu, phone, browser · licence: Gemma terms · released 2026-10 · maintained

- **What it does:** Fine-tune of Gemma 3 270M on the FoodExtract-1k dataset to list foods and drinks mentioned in free text.
- **Good at:** Smallest LLM-style extractor I found
- **Weak at:** Finds food mentions, not quantities and units; output formatting is loosely documented
- **Research note (no link, unverified):** No threads found.
- **Links:** [Hugging Face](https://huggingface.co/ferozk0333/Text-Extraction-NER-FoodExtract-Gemma-3-270M-Fine-Tuned-v1)
- **Family** (as declared on Hugging Face): fine-tuned from [Gemma 3 270M and T5Gemma 2](../documents-text/summarization.md#gemma-3-270m-and-t5gemma-2)
- **Popularity:** 1 Hugging Face likes · 419 recent downloads · licence on record: gemma

### ingredient-parser-nlp

**library** · by strangetom · sequence tagger (CRF-style), tiny params · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu · licence: MIT · released 2023 · active

- **What it does:** Python package that tags each token and returns name, amount (with ranges, unit, unit system), size, preparation, comment and purpose, with confidence scores and foundation-food matching. Includes a web tool for labelling and training your own model.
- **Good at:** Fast on CPU, handles ranges and approximate amounts, has per-field confidence
- **Weak at:** English focus in the docs; the model is trained on web-recipe style phrases
- **What people say:** Mealie bumps it regularly (v2.10.0 in its pyproject) and one issue shows an extra-amounts-only note scoring zero so '1 tbsp oil (15ml)' always needs review.
- **Links:** [Repo](https://github.com/strangetom/ingredient-parser)
- **Discussion:** [1](https://github.com/mealie-recipes/mealie/issues/9205) · [2](https://github.com/mealie-recipes/mealie/pull/9151)
- **Popularity:** 175 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The Ingredient Parser package is a Python package for parsing structured information out of recipe ingredient sentences.” “The core of the library is a sequence labelling model that is used to label each token in the sentence with the part of the sentence it belongs to.” [source](https://github.com/strangetom/ingredient-parser)
- **Discussions that name it:** [1](https://github.com/strangetom/ingredient-parser/pull/66) · [2](https://github.com/strangetom/ingredient-parser/pull/49) · [3](https://github.com/strangetom/ingredient-parser/issues/12)

### ingreedy / parse-ingredient / ingredient-slicer

**library** · by iancanderson, jakeboone02, anguswg-ucsb · grammar and regex rules params · needs about 50 MB of memory (estimate) · runs on cpu, browser, mcu · licence: MIT · released 2011 · maintained

- **What it does:** Rule and grammar parsers in Ruby (ingreedy, last pushed 2022), JavaScript (parse-ingredient, actively updated) and Python (ingredient-slicer) that extract quantity, unit and name without a model.
- **Good at:** Run anywhere including the browser; deterministic
- **Weak at:** Break on unusual phrasing; no learned notion of preparation or comments
- **What people say:** Contributors reported and fixed bugs in parse-ingredient, such as exponential backtracking on a long word after a unit and a slashed amount like '2 cups/10 ounces' parsing with no unit. Recent work adds unit conversion, configurable rounding and internationalization.
- **Links:** [Repo](https://github.com/jakeboone02/parse-ingredient) · [Home](https://github.com/iancanderson/ingreedy)
- **Discussion:** [1](https://github.com/jakeboone02/parse-ingredient/pull/60) · [2](https://github.com/jakeboone02/parse-ingredient/pull/58) · [3](https://github.com/jakeboone02/parse-ingredient/pull/41)
- **Popularity:** 25 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/jakeboone02/parse-ingredient/pull/46) · [2](https://github.com/jakeboone02/parse-ingredient/pull/56)

### Mealie brute-force and rule parser

**classical-method** · by Mealie · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2021 · maintained

- **What it does:** Mealie's built-in rule-based parser, kept beside the NLP and OpenAI parsers as a no-dependency fallback.
- **Good at:** Zero model download
- **Weak at:** Less accurate than the NLP parser on complex lines
- **What people say:** Mealie users hitting Ollama or vision-model JSON errors point out small models rarely follow Mealie's recipe schema, while the NLP parser just works.
- **Links:** [Repo](https://github.com/mealie-recipes/mealie)
- **Discussion:** [1](https://github.com/mealie-recipes/mealie/issues/5292)
- **Popularity:** 14,074 GitHub stars · licence on record: AGPL-3.0

### mealie-local-ai

**tool-app** · by abyrne55 · NuExtract-tiny plus a 32M embedding resolver params · needs about 1.5 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2026-05 · active

- **What it does:** OpenAI-compatible gateway for Mealie that parses ingredients locally and proxies everything else upstream; resolves food names to your Mealie database with the model2vec potion-retrieval-32M embeddings.
- **Good at:** Keeps ingredient parsing private and cheap without changing Mealie
- **Weak at:** Only ingredient parsing is local; sequential processing; prompt-matching can miss changed Mealie prompts
- **Research note (no link, unverified):** Three stars; no outside threads.
- **Links:** [Repo](https://github.com/abyrne55/mealie-local-ai)
- **Popularity:** 3 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenAI-compatible API gateway for Mealie that intercepts ingredient parsing requests and processes them locally using a fine-tuned NuExtract-tiny-v1.5 model with GBNF grammar-enforced JSON output and embedding-based food matching.” [source](https://github.com/abyrne55/mealie-local-ai)

### NuExtract-1.5-tiny Mealie LoRA

**neural-model** · by abyrne55 · 0.5B (Q8_0 GGUF 531 MB) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2026-05 · active

- **What it does:** LoRA fine-tune of NuExtract-1.5-tiny (Qwen2.5-0.5B) that outputs quantity, unit, food and note as JSON; the default extractor in mealie-local-ai.
- **Good at:** Small enough for CPU and Mealie-shaped output
- **Weak at:** Only four fields; card reports no evaluation; about 1.8 seconds per ingredient on CPU
- **Research note (no link, unverified):** Author reports a large improvement over the unmodified base on his own test cases, but these are self-run.
- **Links:** [Hugging Face](https://huggingface.co/abyrne55/nuextract-1.5-tiny-mealie-ingredient-parser) · [Repo](https://github.com/abyrne55/mealie-local-ai)
- **Family** (as declared on Hugging Face): adapter on [numind/NuExtract-1.5-tiny](https://huggingface.co/numind/NuExtract-1.5-tiny)
- **Popularity:** 3 GitHub stars · 222 recent downloads · licence on record: mit

### potion-retrieval-32M

**neural-model** · by minishlab · 32M params · needs about 0.2 GB of memory (estimate) · runs on cpu, mcu, browser · licence: MIT · released 2025-01 · active

- **What it does:** Static model2vec embedding model, used here to match extracted food names to a recipe app's food database.
- **Good at:** Embeds in milliseconds on CPU
- **Weak at:** Static embeddings miss word order nuance
- **What people say:** One user recommends it for retrieval tasks, while preferring potion-base-8M for classification and clustering.
- **Links:** [Hugging Face](https://huggingface.co/minishlab/potion-retrieval-32M)
- **Family** (as declared on Hugging Face): fine-tuned from [minishlab/potion-base-32M](https://huggingface.co/minishlab/potion-base-32M)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44023356)
- **Popularity:** 34 Hugging Face likes · 167,206 recent downloads · licence on record: mit

### bert-fda-nutrition-ner

**neural-model** · by community (sgarbi) · 109M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-12 · stale

- **What it does:** BERT token classifier that tags ingredient and nutrient mentions in text.
- **Good at:** Pulling food and nutrient entities out of English product text.
- **Weak at:** Trained for ingredient-list analysis, not quantity/unit/prep parsing for recipes.
- **Research note (no link, unverified):** Small following with several demo Spaces built on it; no active maintenance.
- **Links:** [Hugging Face](https://huggingface.co/sgarbi/bert-fda-nutrition-ner)
- **Popularity:** 14 Hugging Face likes · 20 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “This is a BERT model that is specifically designed for Named Entity Recognition (NER) in the field of nutrition labeling.” [source](https://huggingface.co/sgarbi/bert-fda-nutrition-ner)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The tool only extracts nutritional entities from text; it should not be used for nutrition or health recommendations.” [source](https://huggingface.co/sgarbi/bert-fda-nutrition-ner)

### FoodBaseBERT-NER

**neural-model** · by Dizex · 0.11B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-10 · stale

- **What it does:** BERT NER model that tags food entities in text from the FoodBase corpus.
- **Good at:** Finds food mentions in free text
- **Weak at:** Does not give quantities or units
- **Research note (no link, unverified):** 21 likes; no threads found.
- **Links:** [Hugging Face](https://huggingface.co/Dizex/FoodBaseBERT-NER)
- **Popularity:** 21 Hugging Face likes · 128 recent downloads · licence on record: mit

### ingredient-scanner (German GGUF)

**neural-model** · by community (lenamerkli) · unknown params · memory need unknown · runs on cpu, nvidia · licence: unknown · released 2024-07 · stale

- **What it does:** Image-to-text GGUF model for reading ingredient labels, tagged German.
- **Good at:** German-language label reading.
- **Weak at:** Single-language, undocumented licence, no updates since 2024.
- **Research note (no link, unverified):** Few downloads; a niche example rather than a go-to tool.
- **Links:** [Hugging Face](https://huggingface.co/lenamerkli/ingredient-scanner)
- **Popularity:** 6 Hugging Face likes · 32 recent downloads

### NYT ingredient-phrase-tagger

**classical-method** · by New York Times · CRF params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: unspecified on GitHub (Apache-style) · released 2016-02 · superseded

- **What it does:** The original conditional-random-field ingredient tagger from the NYT Cooking team; archived in 2018.
- **Good at:** Historical baseline and training data format still copied by others
- **Weak at:** Archived, Python 2 era
- **Research note (no link, unverified):** Modern parsers (ingredient-parser-nlp, Mealie's older CRF) descend from it.
- **Links:** [Repo](https://github.com/nytimes/ingredient-phrase-tagger)
- **Popularity:** 803 GitHub stars
- **Discussions that name it:** [1](https://github.com/nytimes/ingredient-phrase-tagger/issues/13) · [2](https://github.com/nytimes/ingredient-phrase-tagger/issues/9) · [3](https://github.com/nytimes/ingredient-phrase-tagger/pull/7)

### nyt-ingredient-tagger (napsternxg)

**neural-model** · by napsternxg · small encoders (MiniLM, gte-small, gte-base) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-10 · stale

- **What it does:** Token-classification models on NYT ingredient data built from MiniLM, GTE-small and GTE-base encoders, with CRF variants.
- **Good at:** Drop-in transformer taggers for the NYT label scheme
- **Weak at:** Low adoption (about 100 downloads each) and no recent updates
- **Research note (no link, unverified):** No threads found.
- **Links:** [Hugging Face](https://huggingface.co/napsternxg/nyt-ingredient-tagger-gte-small)
- **Family** (as declared on Hugging Face): fine-tuned from [gte-small and bge-small-en-v1.5 (baselines)](../retrieval-embeddings/command-line-embeddings.md#gte-small-and-bge-small-en-v15-baselines)
- **Popularity:** 109 recent downloads · licence on record: mit

### xlm-roberta-base-finetuned-recipe-all

**neural-model** · by edwardjross · ~0.28B (XLM-R base) params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-04 · stale

- **What it does:** Multilingual token-classification model for recipe ingredient and instruction entities.
- **Good at:** Multilingual NER baseline
- **Weak at:** Not updated since 2022
- **Research note (no link, unverified):** No threads found.
- **Links:** [Hugging Face](https://huggingface.co/edwardjross/xlm-roberta-base-finetuned-recipe-all)
- **Popularity:** 14 Hugging Face likes · 507 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “Predicts tag of each token in an ingredient string.” [source](https://huggingface.co/edwardjross/xlm-roberta-base-finetuned-recipe-all)

## Where to watch

- github.com/strangetom/ingredient-parser releases
- github.com/mealie-recipes/mealie parser issues
- github.com/TandoorRecipes/recipes
- r/selfhosted and r/mealie (not searched this run)
