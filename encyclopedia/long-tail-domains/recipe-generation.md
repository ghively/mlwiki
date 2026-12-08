# Recipe generation

*Family: [Long-tail domains](README.md) · 8 entries · maturity: early · researched 2026-12-02*

Writes a recipe (title, ingredients, steps) from ingredients, a dish name or a photo, or adapts one by scaling or substituting.

**Uses:** Suggest a recipe from the contents of the fridge; Scale or adapt a recipe for diets; Chat about a pasted recipe in a local assistant

## State of play

There is no strong dedicated small recipe-generation model. The 2021-22 era T5 and GPT-2 fine-tunes on RecipeNLG (Chef Transformer and others) still get the most downloads of the dedicated ones, but they invent quantities and steps. Since 2025 hobbyists fine-tune Qwen3, Gemma 4, Falcon and Llama into cooking assistants, and the best of them (the Qwen3-8B Cooking Assistant) are careful rather than creative: they answer about a pasted recipe, scale it and refuse to invent when none is given. In practice people use a general small instruct model with their own recipe database, and reserve dedicated models for structured tasks like image-to-recipe or substitution. Reliability and food safety are the main open problems.

## What's still missing

No open small model that generates safe, grounded recipes with correct quantities and has an independent evaluation; image-to-recipe is limited to a 2019 baseline and a few hobby fine-tunes.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [chef-gemma (Gemma 4 26B-A4B culinary)](#chef-gemma-gemma-4-26b-a4b-culinary) | neural-model | 15.5 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [gemma4-E2B-recipe-vision](#gemma4-e2b-recipe-vision) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple, phone | unspecified (base Gemma 4 is Apache-2.0) | maintained |
| [Qwen3-8B Cooking Assistant](#qwen3-8b-cooking-assistant) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [recipe-lens-4b](#recipe-lens-4b) | neural-model | 3.5 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | maintained |
| [Chef Transformer (t5-recipe-generation)](#chef-transformer-t5-recipe-generation) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | unspecified | stale |
| [GISMo ingredient substitution](#gismo-ingredient-substitution) | neural-model | ? | ? | cpu, nvidia | unclear (GitHub detection none) | stale |
| [Inverse Cooking (im2recipe)](#inverse-cooking-im2recipe) | neural-model | ? | ? | nvidia, cpu | MIT | superseded |
| [RecipeNLG GPT-2](#recipenlg-gpt-2) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia | unspecified | stale |

## Entries

### chef-gemma (Gemma 4 26B-A4B culinary)

**neural-model** · by hazejulianhaze · 26B-A4B MoE (Q4_K_S 14.4 GB) params · needs about 15.5 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Gemma 4 26B-A4B fine-tune built for cookbook processing: segmenting recipes, categorising them and compiling structured recipe cards for the Beebo library app.
- **Good at:** Structured cookbook digitisation
- **Weak at:** Barely fits 16 GB; narrow app-specific task; data source not stated
- **Research note (no link, unverified):** Under 800 downloads; no threads.
- **Links:** [Hugging Face](https://huggingface.co/hazejulianhaze/chef-gemma-v3.2-GGUF)
- **Popularity:** 1 Hugging Face likes · 793 recent downloads · licence on record: apache-2.0

### gemma4-E2B-recipe-vision

**neural-model** · by Cruxial · E2B (Q4_K_M 3.4 GB plus mmproj) params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: unspecified (base Gemma 4 is Apache-2.0) · released 2026-04 · maintained

- **What it does:** Gemma 4 E2B vision model fine-tuned on about 10k image-to-recipe lines to name a dish from a photo and write a recipe.
- **Good at:** Photo-to-recipe on small hardware
- **Weak at:** Inconsistent formatting; no benchmark; unknown data source
- **Research note (no link, unverified):** Author says it works fine in his own tests; nothing outside.
- **Links:** [Hugging Face](https://huggingface.co/Cruxial/gemma4-E2B-recipe-vision-gguf)
- **Family** (as declared on Hugging Face): quantized from [unsloth/gemma-4-E2B-it](https://huggingface.co/unsloth/gemma-4-E2B-it)
- **Popularity:** 166 recent downloads
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is finetuned on ~10k lines of image-to-recipe data to help it identify and provide recipes from pictures of a dish.” [source](https://huggingface.co/Cruxial/gemma4-E2B-recipe-vision-gguf)

### Qwen3-8B Cooking Assistant

**neural-model** · by HumanjavaEnterprises · 8B (Q4_K_M 5.0 GB) params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Qwen3-8B tuned on openly licensed cooking text in 26 languages; answers questions about a pasted recipe, scales it with checked arithmetic, and asks for the recipe instead of inventing one. Sister builds exist on Olmo-3-7B, GLM-4-9B and EuroLLM-9B.
- **Good at:** Scaling and substitutions with a cautious, refuse-to-invent bias
- **Weak at:** Still invents details on about one in nine recipe-less questions; weak on food safety and on lower-resource languages; not a recipe database
- **Research note (no link, unverified):** Fresh release (over 1,200 downloads); evaluation uses model judges and the author admits scores shift between reruns.
- **Links:** [Hugging Face](https://huggingface.co/HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant-GGUF)
- **Family** (as declared on Hugging Face): quantized from [HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant](https://huggingface.co/HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant)
- **Popularity:** 1,376 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Answers general cooking questions in full: food safety, substitutions, why a dish failed.” [source](https://huggingface.co/HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant-GGUF)

### recipe-lens-4b

**neural-model** · by sanidhya1910 · 4B (Q4_K_M 2.6 GB) params · needs about 3.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2026-08 · maintained

- **What it does:** Qwen3-4B-Instruct-2507 fine-tuned on a recipe dataset for structured recipe output.
- **Good at:** Small enough for a laptop or phone-class device
- **Weak at:** Card does not explain task or evaluation
- **Research note (no link, unverified):** Low adoption (hundreds of downloads); no threads.
- **Links:** [Hugging Face](https://huggingface.co/sanidhya1910/recipe-lens-4b) · [Home](https://huggingface.co/mradermacher/recipe-lens-4b-GGUF)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-4B-Instruct-2507](../documents-text/summarization.md#qwen3-4b-instruct-2507)
- **Popularity:** 116 recent downloads · licence on record: apache-2.0

### Chef Transformer (t5-recipe-generation)

**neural-model** · by Flax community · 0.22B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: unspecified · released 2022-03 · stale

- **What it does:** T5 fine-tuned on RecipeNLG (about 2.2 million recipes) that turns an 'items:' ingredient list into title, ingredients and directions.
- **Good at:** Tiny; format is predictable and parseable
- **Weak at:** Quantities and steps are generated, not grounded; card evaluates only the best of five samples on a small subset
- **Research note (no link, unverified):** Popular (about 77 likes) but the only user discussion is a request for help fine-tuning on a custom dataset.
- **Links:** [Hugging Face](https://huggingface.co/flax-community/t5-recipe-generation)
- **Popularity:** 77 Hugging Face likes · 632 recent downloads

### GISMo ingredient substitution

**neural-model** · by Facebook Research · graph model, size not stated params · memory need unknown · runs on cpu, nvidia · licence: unclear (GitHub detection none) · released 2023-08 · stale

- **What it does:** Companion code for 'Learning to Substitute Ingredients in Recipes': suggests replacements for an ingredient given the rest of the recipe.
- **Good at:** Research baseline for substitution, a recipe task that needs structure
- **Weak at:** Research code, last updated in 2023
- **Research note (no link, unverified):** No community threads found.
- **Links:** [Repo](https://github.com/facebookresearch/gismo)
- **Popularity:** 27 GitHub stars
- **Discussions that name it:** [1](https://github.com/facebookresearch/gismo/issues/2) · [2](https://github.com/facebookresearch/gismo/issues/3)

### Inverse Cooking (im2recipe)

**neural-model** · by Facebook Research (CVPR 2019) · ResNet plus transformer, size not stated params · memory need unknown · runs on nvidia, cpu · licence: MIT · released 2019-02 · superseded

- **What it does:** Predicts ingredients from a food photo then generates a recipe, trained on Recipe1M.
- **Good at:** Original open baseline for image-to-recipe
- **Weak at:** Archived and read-only; needs very old PyTorch and CUDA; Recipe1M needs registration
- **Research note (no link, unverified):** Still cloned in student projects (about 630 stars).
- **Links:** [Repo](https://github.com/facebookresearch/inversecooking)
- **Popularity:** 628 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/facebookresearch/inversecooking/issues/10) · [2](https://github.com/facebookresearch/inversecooking/issues/13) · [3](https://github.com/facebookresearch/inversecooking/issues/5) · [4](https://github.com/facebookresearch/inversecooking/issues/2)

### RecipeNLG GPT-2

**neural-model** · by mbien (INLG 2020) · 0.18B params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia · licence: unspecified · released 2022-03 · stale

- **What it does:** GPT-2-class model released with the RecipeNLG dataset paper for semi-structured recipe text generation.
- **Good at:** Baseline tied to the standard recipe corpus
- **Weak at:** No licence; dated; free-form output
- **Research note (no link, unverified):** Many community GPT-2 and distilGPT-2 clones exist; none stand out.
- **Links:** [Hugging Face](https://huggingface.co/mbien/recipenlg)
- **Popularity:** 8 Hugging Face likes · 230 recent downloads

## Where to watch

- huggingface.co search for cooking, recipe and recipenlg
- recipenlg.cs.put.poznan.pl dataset
- github.com/mealie-recipes/mealie and Tandoor AI features
- r/Cooking and r/LocalLLaMA (not searched this run)
