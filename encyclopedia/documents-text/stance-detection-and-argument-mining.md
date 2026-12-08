# Stance detection and argument mining

*Family: [Documents & text](README.md) · 9 entries · maturity: early · researched 2026-12-02*

Stance detection labels whether text is for, against or neutral toward a target; argument mining finds claims, premises and their support or attack relations.

**Uses:** Tracking public opinion on topics from social posts; Fact-checking pipelines; Debate and essay analysis tools; Finding supporting and opposing evidence

## State of play

There is no dominant maintained package. Stance is usually done with a small fine-tuned encoder (the Cardiff NLP TweetEval stance models) or with zero-shot NLI classifiers such as MoritzLaurer's DeBERTa zeroshot v2.0 series, where stance is framed as a hypothesis. Argument mining has older tools like TARGER (BiLSTM-CNN-CRF tagger) and scattered task-specific BERT checkpoints (argument type, quality, German argument spans). Recent Hub uploads fine-tune small Llama and Qwen models on stance data. Domain shift is the standing problem: models trained on one topic or platform transfer poorly.

## What's still missing

No maintained general-purpose, multilingual stance or argument-structure model with a clear permissive licence; most checkpoints are topic-specific or research uploads.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [argument-analyst (DebateLabKIT)](#argument-analyst-debatelabkit) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | CC-BY-SA-4.0 | maintained |
| [ArgumentMining AIF RoBERTa and German gbert argument models](#argumentmining-aif-roberta-and-german-gbert-argument-models) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-SA-4.0 (AIF); unlisted (gbert) | maintained |
| [Cardiff NLP twitter-roberta stance models](#cardiff-nlp-twitter-roberta-stance-models) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | not stated on Hub listing | maintained |
| [deberta-v3-large-zeroshot-v2.0](#deberta-v3-large-zeroshot-v20) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | MIT (training data licences vary; -c variants use commercially friendly data) | maintained |
| [debertav3-stance-detection](#debertav3-stance-detection) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [Fine-tuned small LLMs for stance (Llama-3.2-1B stance fine-tunes)](#fine-tuned-small-llms-for-stance-llama-32-1b-stance-fine-tunes) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | Llama 3.1 / 3.2 community licences | maintained |
| [roberta-argument (chkla)](#roberta-argument-chkla) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | not listed | stale |
| [SetFit stance for Spanish news headlines](#setfit-stance-for-spanish-news-headlines) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | not listed | stale |
| [TARGER](#targer) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | not stated in repo | stale |

## Entries

### argument-analyst (DebateLabKIT)

**neural-model** · by DebateLab KIT · T5-class params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-SA-4.0 · released 2024 · maintained

- **What it does:** Text-to-text model for reconstructing arguments from text, from a group working on computational argument analysis.
- **Good at:** Argument reconstruction research.
- **Weak at:** Small user base; scope narrow.
- **Research note (no link, unverified):** Few downloads and 4 likes.
- **Links:** [Hugging Face](https://huggingface.co/DebateLabKIT/argument-analyst)
- **Popularity:** 4 Hugging Face likes · 13 recent downloads · licence on record: cc-by-sa-4.0

### ArgumentMining AIF RoBERTa and German gbert argument models

**neural-model** · by community (raruidol, samirmsallem) · 125M to 335M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-SA-4.0 (AIF); unlisted (gbert) · released 2024 · maintained

- **What it does:** Argument relation classification in the AIF scheme (English) and argument-component classification for German text.
- **Good at:** Argument relations and German argument spans.
- **Weak at:** Non-commercial licence for the AIF model; few users.
- **Research note (no link, unverified):** Small downloads; no discussion found.
- **Links:** [Hugging Face](https://huggingface.co/raruidol/ArgumentMining-EN-ARI-AIF-RoBERTa_L)
- **Popularity:** 5 Hugging Face likes · 54 recent downloads · licence on record: cc-by-nc-sa-4.0

### Cardiff NLP twitter-roberta stance models

**neural-model** · by Cardiff NLP · about 125M (RoBERTa-base) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: not stated on Hub listing · released 2022 · maintained

- **What it does:** RoBERTa and BERTweet classifiers for favour/neutral/against stance on five SemEval-2016 targets (abortion, atheism, climate change, feminism, Hillary Clinton), one model per target.
- **Good at:** Tweet stance on those five topics; tiny.
- **Weak at:** One model per target topic; tweets only; stance task released late in the TweetEval repo (README said coming soon).
- **Research note (no link, unverified):** Hundreds of downloads each; the TweetEval README notes licensing of its source datasets and Twitter terms still apply.
- **Links:** [Hugging Face](https://huggingface.co/cardiffnlp/twitter-roberta-base-stance-climate) · [Repo](https://github.com/cardiffnlp/tweeteval)
- **Popularity:** 407 GitHub stars · 2 Hugging Face likes · 274 recent downloads

### deberta-v3-large-zeroshot-v2.0

**neural-model** · by Moritz Laurer · 0.4B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (training data licences vary; -c variants use commercially friendly data) · released 2024 · maintained

- **What it does:** NLI-based zero-shot classifier: each class becomes a hypothesis, so stance toward a target can be tested with a template such as the author supports X. Base, ModernBERT, bge-m3 and ONNX variants exist.
- **Good at:** Stance or argument labels without any labelled data; swappable class lists.
- **Weak at:** 512-token window; English-focused; prompt wording changes results; the card does not discuss stance itself.
- **Research note (no link, unverified):** Very high Hub use (hundreds of thousands of monthly downloads); the card says hypothesis wording works like prompt engineering.
- **Links:** [Hugging Face](https://huggingface.co/MoritzLaurer/deberta-v3-large-zeroshot-v2.0)
- **Family** (as declared on Hugging Face): quantized from [microsoft/deberta-v3-large](https://huggingface.co/microsoft/deberta-v3-large)
- **Popularity:** 146 Hugging Face likes · 235,617 recent downloads · licence on record: mit

### debertav3-stance-detection

**neural-model** · by community (yassine-mhirsi) · about 0.2B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2026 · active

- **What it does:** General DeBERTa-v3 stance classifier fine-tuned from public stance datasets.
- **Good at:** Quick general stance baseline.
- **Weak at:** Little documentation read; unknown domain coverage.
- **Research note (no link, unverified):** Under 500 downloads; no feedback found.
- **Links:** [Hugging Face](https://huggingface.co/yassine-mhirsi/debertav3-stance-detection)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/deberta-v3-large](https://huggingface.co/microsoft/deberta-v3-large)
- **Popularity:** 481 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “This model detects whether an argument supports (PRO) or opposes (CON) a given topic.” [source](https://huggingface.co/yassine-mhirsi/debertav3-stance-detection)

### Fine-tuned small LLMs for stance (Llama-3.2-1B stance fine-tunes)

**neural-model** · by community (yanggangu) · 1B and 8B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Llama 3.1 / 3.2 community licences · released 2025 · maintained

- **What it does:** Instruction-tuned Llama models fine-tuned on stance data, in plain and multi-task variants.
- **Good at:** Stance as generated text with explanation.
- **Weak at:** Llama licence terms; unclear evaluation.
- **Research note (no link, unverified):** Only about a hundred downloads each.
- **Links:** [Hugging Face](https://huggingface.co/yanggangu/Llama-3.2-1B-Instruct-FT-C-STANCE)
- **Family** (as declared on Hugging Face): fine-tuned from [Llama 3.2 1B Instruct](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#llama-32-1b-instruct)
- **Popularity:** 125 recent downloads · licence on record: llama3.2

### roberta-argument (chkla)

**neural-model** · by community (chkla) · about 125M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: not listed · released 2021 · stale

- **What it does:** RoBERTa classifier that tags a sentence as an argument type.
- **Good at:** Quick sentence-level argument detection.
- **Weak at:** Training data domain unknown from listing.
- **Research note (no link, unverified):** Modest use with 16 likes.
- **Links:** [Hugging Face](https://huggingface.co/chkla/roberta-argument)
- **Popularity:** 16 Hugging Face likes · 883 recent downloads
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Therefore, the model may perform less well on different topics and text types not included in the training set.” [source](https://huggingface.co/chkla/roberta-argument)

### SetFit stance for Spanish news headlines

**neural-model** · by community (IsaacRodgz) · sentence-transformer sized params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: not listed · released 2023 · stale

- **What it does:** SetFit few-shot models for stance toward news headlines in Spanish.
- **Good at:** Spanish stance with a few examples.
- **Weak at:** Narrow domain; undocumented limits.
- **Research note (no link, unverified):** Low use.
- **Links:** [Hugging Face](https://huggingface.co/IsaacRodgz/setfit-stance-prediction-spanish-news-headlines)
- **Popularity:** 150 recent downloads

### TARGER

**neural-model** · by Chernodub et al. (Hamburg) · BiLSTM-CNN-CRF; small params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: not stated in repo · released 2019 · stale

- **What it does:** Neural sequence tagger for argument mining that labels claims and premises, trained on Persuasive Essays and Web Discourse.
- **Good at:** Research baseline for token-level argument span tagging.
- **Weak at:** Python 3.5 and PyTorch 0.4.1 era requirements; no licence stated.
- **Research note (no link, unverified):** About 250 stars; 5 open issues; people use it as a reference implementation.
- **Links:** [Repo](https://github.com/achernodub/targer)
- **Popularity:** 247 GitHub stars
- **Discussions that name it:** [1](https://github.com/achernodub/targer/issues/2)

## Where to watch

- Cardiff NLP (huggingface.co/cardiffnlp)
- ArgMining workshop at ACL
- r/LanguageTechnology
- SemEval stance tasks
