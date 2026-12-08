# OCR quality estimation and post-correction

*Family: [Documents & text](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-02*

Scores how trustworthy OCR text is and, where needed, repairs recognition errors with language models or dictionaries.

**Uses:** Deciding which pages to re-OCR; Cleaning historical newspaper text for search; Filtering noisy PDF text out of training corpora; Fixing Tesseract output with a small language model

## State of play

Quality estimation is split between classical signals (Tesseract word confidence, dictionary and unigram hit rates as in the Impresso Bloom-filter assessor) and small classifiers such as the BERT-tiny OCR-quality models and FineWeb's FinePDFs OCR-quality classifier. Post-correction has gone from toolkits like OCHRE, PICCL/TICCL and sbb_ocr_postcorrection to fine-tuned seq2seq models (ByT5, T5) per language and a few LLM fine-tunes. A recurring concern is that a language model can fluently rewrite text that was correct, so correction models are usually validated against ground truth with tools like ocreval or dinglehopper. Modern VLM OCR has reduced the need for correction on clean prints but not for historic material.

## What's still missing

No general multilingual open post-correction model with trustworthy validation; LLM-based clean-up risks silent rewriting and is rarely evaluated on held-out ground truth.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [arabic-ocr-post-correction-0.5b](#arabic-ocr-post-correction-05b) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [FinePDFs OCR quality classifier (English)](#finepdfs-ocr-quality-classifier-english) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [impresso OCR quality assessor (unigram)](#impresso-ocr-quality-assessor-unigram) | classical-method | 0.5 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [KBLab swedish-ocr-correction](#kblab-swedish-ocr-correction) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [OCR-quality classifiers (pszemraj)](#ocr-quality-classifiers-pszemraj) | neural-model | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [ocreval (ISRI tools) and dinglehopper](#ocreval-isri-tools-and-dinglehopper) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Tesseract word confidence and hOCR scores](#tesseract-word-confidence-and-hocr-scores) | classical-method | 0.2 GB | ≤16 GB | cpu, phone | Apache-2.0 | maintained |
| [ByT5 OCR correction models (English, Dutch)](#byt5-ocr-correction-models-english-dutch) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia | not stated on cards | stale |
| [llama-3.1-8b-ocr-correction](#llama-31-8b-ocr-correction) | neural-model | 5.5 GB | ≤16 GB | nvidia, apple, cpu | Llama 3.1 community licence | stale |
| [OCHRE](#ochre) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [ocr-post-correction (Rijhwani et al.)](#ocr-post-correction-rijhwani-et-al) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | not clearly stated | stale |
| [PICCL / TICCL](#piccl--ticcl) | tool-app | 2 GB | ≤16 GB | cpu | GPL-style (repo shows other) | stale |
| [sbb_ocr_postcorrection](#sbb_ocr_postcorrection) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [swedish-ocr-correction (viklofg)](#swedish-ocr-correction-viklofg) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | not stated on card | superseded |

## Entries

### arabic-ocr-post-correction-0.5b

**neural-model** · by community (Sheeda) · 0.5B params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2026-09 · active

- **What it does:** Small causal language model fine-tuned to fix Arabic OCR errors.
- **Good at:** Fills a language gap with a model small enough for CPU.
- **Weak at:** New with unknown validation.
- **Research note (no link, unverified):** No community feedback found.
- **Links:** [Hugging Face](https://huggingface.co/Sheeda/arabic-ocr-post-correction-0.5b)
- **Family** (as declared on Hugging Face): adapter on [Qwen2.5-0.5B-Instruct](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#qwen25-05b-instruct)
- **Popularity:** 2 Hugging Face likes · 69 recent downloads · licence on record: mit

### FinePDFs OCR quality classifier (English)

**neural-model** · by Hugging Face FineWeb team · 0.4B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** Classifier used to decide whether PDF-extracted English text is clean enough to keep when building the FinePDFs corpus.
- **Good at:** Large-scale filtering of PDF-derived text.
- **Weak at:** English only; tuned to the FinePDFs pipeline.
- **Research note (no link, unverified):** Little discussion outside dataset-building circles.
- **Links:** [Hugging Face](https://huggingface.co/HuggingFaceFW/finepdfs_ocr_quality_classifier_eng_Latn)
- **Popularity:** 46 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It is tuned on common, printed materials and may be less reliable on handwriting-heavy documents, highly technical notation, or unconventional orthography.” [source](https://huggingface.co/HuggingFaceFW/finepdfs_ocr_quality_classifier_eng_Latn)

### impresso OCR quality assessor (unigram)

**classical-method** · by Impresso project (UZH) · Bloom filters of known words params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2025-04 · maintained

- **What it does:** Scores OCR text for French and German by the share of words found in Bloom filters of known unigrams; a lighter pipeline version is on the Hub.
- **Good at:** Fast and CPU-only; good for filtering historical newspaper segments.
- **Weak at:** Only French and German; the card warns scores are approximate and best at line or segment level; Bloom filters allow false positives.
- **Research note (no link, unverified):** Used in the Impresso historical newspaper pipeline; low download count outside that project.
- **Links:** [Hugging Face](https://huggingface.co/impresso-project/ocr-quality-assessor-unigram-light)
- **Popularity:** 32 recent downloads · licence on record: gpl-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This model is a lightweight OCR quality assessor for historical French and German texts.” “It uses Bloom filters containing known word unigrams to evaluate text quality by measuring the proportion of known vs. unknown words in OCR outputs.” [source](https://huggingface.co/impresso-project/ocr-quality-assessor-unigram-light)

### KBLab swedish-ocr-correction

**neural-model** · by KBLab (National Library of Sweden) · 0.3B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024 · active

- **What it does:** T5-based model trained on Swedish newspaper OCR from 1818 to 2018 that corrects Abbyy and Tesseract output.
- **Good at:** Cuts character and word error on Swedish newspaper OCR per the card; small enough for CPU or a modest GPU.
- **Weak at:** Only Swedish newspapers; accuracy on other documents is not reported.
- **Research note (no link, unverified):** Reported as improving over the earlier community version after longer training; a clear example of per-language correction models.
- **Links:** [Hugging Face](https://huggingface.co/KBLab/swedish-ocr-correction)
- **Popularity:** 1 Hugging Face likes · 32 recent downloads · licence on record: apache-2.0

### OCR-quality classifiers (pszemraj)

**neural-model** · by community (Peter Szemraj) · 4.8M (bert-L-4) up to MiniLM size params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2024-05 · maintained

- **What it does:** Tiny BERT-family text classifiers trained to flag noisy OCR text, for cleaning scraped PDF corpora.
- **Good at:** Very cheap per-chunk filter that runs on CPU at high throughput.
- **Weak at:** English-oriented; trained on a specific noisy-text dataset.
- **Research note (no link, unverified):** Low download counts; mostly used by dataset builders.
- **Links:** [Hugging Face](https://huggingface.co/pszemraj/bert-L-4_H-128_A-2-OCR-quality)
- **Family** (as declared on Hugging Face): fine-tuned from [google/bert_uncased_L-4_H-128_A-2](https://huggingface.co/google/bert_uncased_L-4_H-128_A-2)
- **Popularity:** 15 recent downloads · licence on record: apache-2.0

### ocreval (ISRI tools) and dinglehopper

**library** · by ISRI / UNLV update by Eddie Antonio Santos; OCR-D · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2015 / 2018 · maintained

- **What it does:** Evaluation tools that measure character and word errors between OCR output and ground truth, used to check whether post-correction actually helped.
- **Good at:** Quantifying whether a correction model improves or damages text.
- **Weak at:** Need ground truth; they do not correct anything.
- **What people say:** Users report that ocreval's accuracy and wordacc tools fail with 'text stream is too long' on large files, such as documents over 20,000 words or Devanagari text, and one hit a segfault in its binary search. Others ask how to report accuracy for specific letters like ä, ö and å, or how to run the tools on UTF-8 input.
- **Links:** [Repo](https://github.com/eddieantonio/ocreval) · [Home](https://github.com/OCR-D/dinglehopper)
- **Discussion:** [1](https://github.com/eddieantonio/ocreval/issues/28) · [2](https://github.com/eddieantonio/ocreval/issues/22) · [3](https://github.com/eddieantonio/ocreval/issues/10) · [4](https://github.com/eddieantonio/ocreval/issues/14) · [5](https://github.com/eddieantonio/ocreval/issues/2)
- **Popularity:** 60 GitHub stars · licence on record: Apache-2.0

### Tesseract word confidence and hOCR scores

**classical-method** · by Tesseract OCR community · needs about 0.2 GB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2006 · maintained

- **What it does:** Tesseract reports per-word confidence in TSV and hOCR output; averages of these are used as a cheap OCR quality signal.
- **Good at:** Free signal already produced by the engine.
- **Weak at:** Confidence is often overconfident on wrong words and varies across engines.
- **Research note (no link, unverified):** Standard first filter before sending pages to a stronger OCR or a person.
- **Links:** [Repo](https://github.com/tesseract-ocr/tesseract)
- **Popularity:** 77,771 GitHub stars · licence on record: Apache-2.0

### ByT5 OCR correction models (English, Dutch)

**neural-model** · by community (yelpfeast, ml6team) · ByT5-base (about 0.6B) params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia · licence: not stated on cards · released 2022 · stale

- **What it does:** Byte-level T5 fine-tunes that map noisy OCR text to corrected text for English and Dutch.
- **Good at:** Byte-level input avoids vocabulary issues with garbled words.
- **Weak at:** Slow for long text; no licence stated; little validation outside the authors' data.
- **Research note (no link, unverified):** Typical tutorial-level community models with a few hundred downloads.
- **Links:** [Hugging Face](https://huggingface.co/ml6team/byt5-base-dutch-ocr-correction)
- **Popularity:** 9 Hugging Face likes · 23 recent downloads

### llama-3.1-8b-ocr-correction

**neural-model** · by community (pbevan11) · 8B params · needs about 5.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Llama 3.1 community licence · released 2024-07 · stale

- **What it does:** Llama-3.1-8B fine-tuned for OCR post-correction; fits in about 5-6 GB when quantized.
- **Good at:** Handles context-dependent fixes better than small seq2seq models.
- **Weak at:** Can rewrite correct text; heavy compared with T5; custom licence.
- **Research note (no link, unverified):** Few downloads; little evidence of validation beyond the author's samples.
- **Links:** [Hugging Face](https://huggingface.co/pbevan11/llama-3.1-8b-ocr-correction)
- **Family** (as declared on Hugging Face): adapter on [meta-llama/Llama-3.1-8B](https://huggingface.co/meta-llama/Llama-3.1-8B)
- **Popularity:** 3 Hugging Face likes · 142 recent downloads · licence on record: llama3.1
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model was intended to be used to restore historical documents that have been imperfectly digitalised using OCR.” [source](https://huggingface.co/pbevan11/llama-3.1-8b-ocr-correction)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Reconstructions should not be taken as the truth, the model is likely to make some things up to fill in the gaps, and so some things may not be perfectly histoically acurate.” [source](https://huggingface.co/pbevan11/llama-3.1-8b-ocr-correction)

### OCHRE

**library** · by KB Netherlands research (KBNLresearch) · LSTM seq2seq params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2018 · stale

- **What it does:** Toolbox for training OCR post-correction models with character-level neural networks.
- **Good at:** Documented workflow from the National Library of the Netherlands.
- **Weak at:** Last updated 2019; TensorFlow-1-era code.
- **Research note (no link, unverified):** Cited in the post-correction literature; little current use.
- **Links:** [Repo](https://github.com/KBNLresearch/ochre)
- **Popularity:** 122 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Ochre is a toolbox for OCR post-correction.” “Ochre contains ready-to-use data processing workflows (based on CWL).” [source](https://github.com/KBNLresearch/ochre)
- **Discussions that name it:** [1](https://github.com/KBNLresearch/ochre/issues/19) · [2](https://github.com/KBNLresearch/ochre/issues/18) · [3](https://github.com/KBNLresearch/ochre/issues/16)

### ocr-post-correction (Rijhwani et al.)

**neural-model** · by Carnegie Mellon University · seq2seq with attention params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: not clearly stated · released 2020 · stale

- **What it does:** Post-correction toolkit for endangered-language documents using multi-source transfer from the high-resource translation.
- **Good at:** Works with very little in-language training data.
- **Weak at:** Research code from 2020; last pushed 2024-03.
- **Research note (no link, unverified):** Frequently cited for low-resource OCR post-correction.
- **Links:** [Repo](https://github.com/shrutirij/ocr-post-correction)
- **Popularity:** 141 GitHub stars
- **Discussions that name it:** [1](https://github.com/shrutirij/ocr-post-correction/issues/4) · [2](https://github.com/shrutirij/ocr-post-correction/issues/3) · [3](https://github.com/shrutirij/ocr-post-correction/issues/2)

### PICCL / TICCL

**tool-app** · by Language Machines (Radboud University / KNAW) · dictionary and edit-distance statistics params · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-style (repo shows other) · released 2013 · stale

- **What it does:** Workflow for corpus building: OCR, then correction using lexicon and corpus-driven variant detection (TICCL), then normalisation.
- **Good at:** Statistical correction without neural nets; strong for Dutch historical text.
- **Weak at:** Complicated installation; last pushed in 2022.
- **Research note (no link, unverified):** A reference approach in Dutch digital humanities.
- **Links:** [Repo](https://github.com/LanguageMachines/PICCL)
- **Popularity:** 51 GitHub stars
- **Discussions that name it:** [1](https://github.com/LanguageMachines/PICCL/issues/39) · [2](https://github.com/LanguageMachines/PICCL/issues/51) · [3](https://github.com/LanguageMachines/PICCL/issues/23)

### sbb_ocr_postcorrection

**neural-model** · by Staatsbibliothek zu Berlin (qurator-spk) · seq2seq params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2021 · stale

- **What it does:** Two-step approach to OCR post-correction (error detection then correction) for German historical texts.
- **Good at:** Fits into the OCR-D workflow.
- **Weak at:** Not updated since 2024; German only.
- **Research note (no link, unverified):** No community threads found.
- **Links:** [Repo](https://github.com/qurator-spk/sbb_ocr_postcorrection)
- **Popularity:** 14 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/qurator-spk/sbb_ocr_postcorrection/issues/7) · [2](https://github.com/qurator-spk/sbb_ocr_postcorrection/issues/4) · [3](https://github.com/qurator-spk/sbb_ocr_postcorrection/issues/2)

### swedish-ocr-correction (viklofg)

**neural-model** · by community · about 0.3B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: not stated on card · released 2023-12 · superseded

- **What it does:** Earlier Swedish OCR correction T5 that KBLab's model updates.
- **Good at:** Established the approach.
- **Weak at:** Replaced by the KBLab version.
- **Research note (no link, unverified):** Referenced by KBLab as the predecessor.
- **Links:** [Hugging Face](https://huggingface.co/viklofg/swedish-ocr-correction)
- **Popularity:** 5 Hugging Face likes · 111 recent downloads
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model accepts input sequences of at most 128 UTF-8 bytes, longer sequences are truncated to this limit.” [source](https://huggingface.co/viklofg/swedish-ocr-correction)

## Where to watch

- Impresso project (impresso-project on the Hub)
- KBLab
- OCR-D project
- ICDAR competition on post-OCR text correction
