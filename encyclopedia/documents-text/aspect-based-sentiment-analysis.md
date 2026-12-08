# Aspect-based sentiment analysis

*Family: [Documents & text](README.md) · 7 entries · maturity: mature · researched 2026-12-02*

Finds the aspects or features mentioned in a review or comment and labels the sentiment toward each, sometimes with the opinion words and categories as triplets or quadruples.

**Uses:** Mining product and restaurant reviews; Support ticket triage by feature; Brand and survey analysis; Financial headline analysis per company

## State of play

The workhorse is a small encoder (DeBERTa or BERT) fine-tuned for aspect polarity, often wrapped by PyABSA, plus few-shot SetFit-ABSA for when you only have a handful of labelled reviews. Seq2seq and instruction-tuned T5 variants (InstructABSA) cover extraction plus polarity, and some people now fine-tune tiny LLMs such as Phi-3 on quadruple extraction. Most public checkpoints are trained on SemEval restaurant and laptop data, so transfer to other domains needs retraining. Triplet and quadruple extraction (ASTE, ASQP) are still research-grade with few maintained packages.

## What's still missing

Few maintained open models for triplet and quadruple extraction outside the SemEval domains, and little multilingual ABSA beyond claims on model cards.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [deberta-v3-base-absa-v1.1](#deberta-v3-base-absa-v11) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [deberta-v3-large-absa-v1.1](#deberta-v3-large-absa-v11) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Dependency-rule aspect extraction with a sentiment lexicon](#dependency-rule-aspect-extraction-with-a-sentiment-lexicon) | classical-method | 0.1 GB | ≤16 GB | cpu | n/a (method) | maintained |
| [InstructABSA](#instructabsa) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [PyABSA](#pyabsa) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [SetFit-ABSA](#setfit-absa) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [phi-3-mini-4k-instruct ABSA-QUAD (GGUF)](#phi-3-mini-4k-instruct-absa-quad-gguf) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple | unknown (derived from Phi-3, MIT base) | stale |

## Entries

### deberta-v3-base-absa-v1.1

**neural-model** · by Heng Yang (yangheng) · about 0.2B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · maintained

- **What it does:** DeBERTa-v3 aspect-polarity classifier: give it a sentence and an aspect term, get negative, neutral or positive. A large variant also exists.
- **Good at:** Plug-and-play aspect polarity with an easily downloaded checkpoint; trained on a few ABSA datasets augmented to about 180k examples.
- **Weak at:** You must supply the aspect (extraction needs PyABSA); the card shows no held-out evaluation and promotional language; multilingual claims are barely demonstrated.
- **Research note (no link, unverified):** By far the most-downloaded ABSA checkpoint on the Hub; the card itself is promotional and hedges its download claims.
- **Links:** [Hugging Face](https://huggingface.co/yangheng/deberta-v3-base-absa-v1.1)
- **Popularity:** 74 Hugging Face likes · 45,049 recent downloads · licence on record: mit

### deberta-v3-large-absa-v1.1

**neural-model** · by Heng Yang (yangheng) · about 0.4B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · maintained

- **What it does:** Larger sibling of the base ABSA classifier, same task and interface.
- **Good at:** Higher-capacity aspect polarity.
- **Weak at:** Slower on CPU; same data-source caveats.
- **Research note (no link, unverified):** Far fewer downloads than the base model on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/yangheng/deberta-v3-large-absa-v1.1)
- **Popularity:** 26 Hugging Face likes · 534 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “Intelligent Customer Support: Automatically route tickets based on the sentiment towards different aspects of a complaint.” [source](https://huggingface.co/yangheng/deberta-v3-large-absa-v1.1)

### Dependency-rule aspect extraction with a sentiment lexicon

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: n/a (method) · released unknown · maintained

- **What it does:** Classic pipeline: extract noun-phrase aspects with a dependency parser, attach nearby opinion words from a sentiment lexicon such as VADER or SentiWordNet, and score polarity by rule.
- **Good at:** No training data needed; explainable; runs anywhere.
- **Weak at:** Brittle to implicit aspects, sarcasm and negation; precision lags trained models.
- **Research note (no link, unverified):** Common first approach in tutorials; I did not read specific threads.

### InstructABSA

**neural-model** · by Kevin Scaria et al. · base-size Tk-Instruct (about 0.2B) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · maintained

- **What it does:** Instruction-tuned Tk-Instruct models for aspect term extraction, aspect sentiment classification and a joint task, trained on SemEval 2014 laptops and restaurants.
- **Good at:** One seq2seq model handling extraction and polarity via prompts; small.
- **Weak at:** Planned task extensions and LoRA support were announced but not delivered on the page; domain transfer needs retraining.
- **What people say:** Users find they cannot reproduce the paper's aspect-term extraction results, and the gap traces to differing true-positive matching rules in the metrics code. Others hit an evaluation dataset error in the Trainer and a separator mismatch between the data formatter and the metrics function.
- **Links:** [Repo](https://github.com/kevinscaria/InstructABSA) · [Paper](https://arxiv.org/abs/2302.08624)
- **Discussion:** [1](https://github.com/kevinscaria/InstructABSA/issues/8) · [2](https://github.com/kevinscaria/InstructABSA/issues/22) · [3](https://github.com/kevinscaria/InstructABSA/issues/7) · [4](https://github.com/kevinscaria/InstructABSA/issues/23)
- **Popularity:** 169 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/kevinscaria/InstructABSA/issues/15)

### PyABSA

**library** · by Heng Yang (yangheng95) · varies; base to large encoders params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021 · maintained

- **What it does:** Framework with a model zoo for aspect polarity (APC), aspect term extraction (ATEPC), triplet extraction (ASTE) and quadruple extraction (ASQP/ACOS), with training and evaluation tooling.
- **Good at:** Covers the full ABSA task range in one package with pretrained checkpoints.
- **Weak at:** Breaking API changes in v2; 68 open issues; heavy dependency set.
- **What people say:** Users training the ATEPC aspect extraction model report an IndexError during training on the T-shirt dataset, and a Chinese-language checkpoint uploaded to Google Drive was missing its model file. Others ask whether extracting multiple opinions per sentence is supported.
- **Links:** [Repo](https://github.com/yangheng95/PyABSA)
- **Discussion:** [1](https://github.com/yangheng95/PyABSA/issues/59) · [2](https://github.com/yangheng95/PyABSA/issues/26) · [3](https://github.com/yangheng95/PyABSA/issues/27)
- **Popularity:** 1,104 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/yangheng95/PyABSA/issues/93) · [2](https://github.com/yangheng95/PyABSA/issues/189)

### SetFit-ABSA

**neural-model** · by Hugging Face (Tom Aarsen et al.) · sentence-transformer backbone (e.g. bge-small about 33M) plus spaCy model params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** Few-shot ABSA in three stages: spaCy proposes aspect candidates, a SetFit model filters them, and a second SetFit model labels polarity. Pretrained restaurant models exist on the Hub.
- **Good at:** Training with very few labelled examples; running on CPU; small models.
- **Weak at:** Needs a spaCy model (English-focused); the docs example used only 128 training examples and a small polarity set; aspect candidate quality is limited by spaCy chunking.
- **Research note (no link, unverified):** The Hub shows modest use of the restaurant checkpoints; the docs themselves flag a typo in the example and the extra spaCy dependency.
- **Links:** [Hugging Face](https://huggingface.co/tomaarsen/setfit-absa-bge-small-en-v1.5-restaurants-aspect) · [Home](https://huggingface.co/docs/setfit/how_to/absa)
- **Family** (as declared on Hugging Face): fine-tuned from [bge-small-en-v1.5](../ecosystems-hubs-catalogs/hugging-face-hub.md#bge-small-en-v15)
- **Popularity:** 4 Hugging Face likes · 735 recent downloads · licence on record: apache-2.0

### phi-3-mini-4k-instruct ABSA-QUAD (GGUF)

**neural-model** · by community (benjaminzwhite, quantised by RichardErkhov) · 3.8B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: unknown (derived from Phi-3, MIT base) · released 2024 · stale

- **What it does:** Phi-3-mini fine-tuned to emit aspect-category-opinion-sentiment quadruples, shared as GGUF files for llama.cpp.
- **Good at:** Quadruple extraction in a single local LLM call.
- **Weak at:** Single-author fine-tune with no documentation read; needs an LLM runtime.
- **Research note (no link, unverified):** Low download count on the Hub; no discussion found.
- **Links:** [Hugging Face](https://huggingface.co/RichardErkhov/benjaminzwhite_-_phi-3-mini-4k-instruct-ABSA-QUAD-gguf)
- **Popularity:** 142 recent downloads

## Where to watch

- github.com/yangheng95/PyABSA
- huggingface.co/tomaarsen
- SemEval ABSA shared-task pages
- r/LanguageTechnology
