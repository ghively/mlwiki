# Text normalisation, inverse text normalisation and truecasing

*Family: [Speech & audio](README.md) · 11 entries · maturity: mature · researched 2026-12-02*

Turns written text into speakable words before TTS (normalisation), turns ASR output like twenty twenty six into 2026 (inverse normalisation), and restores capitalisation and punctuation.

**Uses:** TTS front end reading numbers, dates and money; Cleaning ASR transcripts for display; Adding punctuation and case to raw CTC output; Preparing text for subtitles

## State of play

Rule-based weighted finite-state grammars (WFST) are still the production standard: NVIDIA NeMo-text-processing and WeTextProcessing both build on pynini, and Google Sparrowhawk is the archived ancestor. They are predictable but need pynini builds and per-language rules, and issue trackers show endless edge-case reports such as Chinese measure words. For punctuation and casing, small BERT/XLM-R token classifiers (fullstop, punctuators, recasepunc, FunASR CT-Transformer) are what people use, and sherpa-onnx packages several for on-device use. Newer ASR models like Parakeet and Canary emit punctuation and case directly, shrinking the need for a separate step. Open problems are code-switched Chinese-English ITN and languages with no WFST grammars.

## What's still missing

No open learned ITN model that handles many languages and code-switching; the maintained options are rule grammars. Casing and punctuation models exist for only a few languages.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [fullstop-punctuation (deepmultilingualpunctuation)](#fullstop-punctuation-deepmultilingualpunctuation) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [FunASR CT-Transformer punctuation (and sherpa-onnx exports)](#funasr-ct-transformer-punctuation-and-sherpa-onnx-exports) | neural-model | 0.3 GB | ≤16 GB | cpu, phone, nvidia | Apache-2.0 (HF card) | active |
| [NeMo-text-processing](#nemo-text-processing) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [num2words](#num2words) | library | 10 MB | ≤16 GB | cpu, phone | LGPL-2.1 | maintained |
| [punctuators (xlm-roberta punctuation, full-stop and true-case)](#punctuators-xlm-roberta-punctuation-full-stop-and-true-case) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [pynini and OpenGrm](#pynini-and-opengrm) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [WeTextProcessing](#wetextprocessing) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Moses truecaser](#moses-truecaser) | classical-method | 0.1 GB | ≤16 GB | cpu | LGPL-2.1 | stale |
| [recasepunc](#recasepunc) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | stale |
| [Sparrowhawk](#sparrowhawk) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | superseded |
| [truecase (Python)](#truecase-python) | classical-method | 50 MB | ≤16 GB | cpu | Apache-2.0 | stale |

## Entries

### fullstop-punctuation (deepmultilingualpunctuation)

**neural-model** · by Oliver Guhr · 0.56B (large), smaller base and sonar variants params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-03 · maintained

- **What it does:** XLM-RoBERTa token classifiers that insert punctuation (not casing) for English, German, French and Italian, plus a pip wrapper; one variant covers Dutch.
- **Good at:** Extremely widely used: about 665k downloads for the large model.
- **Weak at:** Punctuation only; four main languages; large model is 0.56B parameters; users ask for more languages and punctuation marks.
- **What people say:** Issues ask for more languages and more punctuation options and for loading the model from a local folder.
- **Links:** [Hugging Face](https://huggingface.co/oliverguhr/fullstop-punctuation-multilang-large) · [Repo](https://github.com/oliverguhr/deepmultilingualpunctuation)
- **Discussion:** [1](https://github.com/oliverguhr/deepmultilingualpunctuation/issues/3) · [2](https://github.com/oliverguhr/deepmultilingualpunctuation/issues/19)
- **Popularity:** 172 GitHub stars · 182 Hugging Face likes · 670,429 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/oliverguhr/deepmultilingualpunctuation/issues/13)

### FunASR CT-Transformer punctuation (and sherpa-onnx exports)

**neural-model** · by Alibaba DAMO / FunASR, exported by k2-fsa · small transformer params · needs about 0.3 GB of memory (estimate) · runs on cpu, phone, nvidia · licence: Apache-2.0 (HF card) · released 2024-02 · active

- **What it does:** Controllable-time transformer that adds punctuation to Chinese and English ASR text; sherpa-onnx publishes ONNX and INT8 exports that run on CPU and phones.
- **Good at:** Fast on CPU; the standard punctuation step for Chinese pipelines and on-device ASR.
- **Weak at:** Chinese and English focus; no casing.
- **Research note (no link, unverified):** sherpa-onnx lists dedicated punctuation and casing models, including zipformer models that emit punctuated cased English directly.
- **Links:** [Hugging Face](https://huggingface.co/funasr/ct-punc) · [Repo](https://github.com/k2-fsa/sherpa-onnx)
- **Popularity:** 16,401 GitHub stars · 14 Hugging Face likes · 2,617 recent downloads · licence on record: apache-2.0

### NeMo-text-processing

**library** · by NVIDIA · n/a (WFST grammars) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2022-11 · active

- **What it does:** Python package for text normalisation and inverse text normalisation using pynini FST grammars across several languages, usable standalone without the rest of NeMo.
- **Good at:** Deterministic output; both TN (for TTS) and ITN (for ASR); Colab tutorials and docs.
- **Weak at:** pynini install is painful; grammars need per-language upkeep; no learned fallback.
- **What people say:** The repo's issue list returned not found when checked, so discussion is scattered; the install pain around pynini is documented in the sister WeTextProcessing tracker.
- **Links:** [Repo](https://github.com/NVIDIA/NeMo-text-processing)
- **Discussion:** [1](https://github.com/wenet-e2e/WeTextProcessing/issues/317)
- **Popularity:** 520 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/NVIDIA/NeMo-text-processing/pull/480) · [2](https://github.com/NVIDIA/NeMo-text-processing/pull/112) · [3](https://github.com/NVIDIA/NeMo-text-processing/pull/449) · [4](https://github.com/NVIDIA/NeMo-text-processing/pull/222)

### num2words

**library** · by community (Savoir-faire Linux) · needs about 10 MB of memory (estimate) · runs on cpu, phone · licence: LGPL-2.1 · released 2013-05 · maintained

- **What it does:** Converts numbers to words in many languages; used inside Misaki for English number expansion.
- **Good at:** Trivial dependency, handles ordinals and currency in many languages.
- **Weak at:** Only numbers; no context for dates, units or abbreviations.
- **Research note (no link, unverified):** Appears as a dependency in TTS front ends such as Misaki.
- **Links:** [Repo](https://github.com/savoirfairelinux/num2words)
- **Popularity:** 973 GitHub stars · licence on record: LGPL-2.1
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44748433) · [2](https://news.ycombinator.com/item?id=44741722) · [3](https://news.ycombinator.com/item?id=44712737) · [4](https://github.com/savoirfairelinux/num2words/pull/506) · [5](https://github.com/savoirfairelinux/num2words/pull/139) · [6](https://github.com/savoirfairelinux/num2words/pull/198)

### punctuators (xlm-roberta punctuation, full-stop and true-case)

**neural-model** · by community (1-800-BAD-CODE) · XLM-R base-sized params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-03 · maintained

- **What it does:** ONNX-exported models that add punctuation, true-casing and sentence boundaries in a single pass; English, Romance-language and multilingual variants.
- **Good at:** Does casing and punctuation together; ONNX inference with no heavy framework.
- **Weak at:** Small project (about 30 stars); less documented than fullstop.
- **What people say:** One GitHub issue reports that loading the pcs_en ONNX model fails on Python 3.9 with a torch error, "module 'torch' has no attribute 'inference_mode'".
- **Links:** [Hugging Face](https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase) · [Repo](https://github.com/1-800-BAD-CODE/punctuators)
- **Discussion:** [1](https://github.com/1-800-BAD-CODE/punctuators/issues/1)
- **Popularity:** 33 GitHub stars · 71 Hugging Face likes · 269,565 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/1-800-BAD-CODE/punctuators/issues/2)

### pynini and OpenGrm

**library** · by Kyle Gorman / Google (OpenGrm) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2017-12 · maintained

- **What it does:** Python library for building weighted finite-state grammars; the engine under NeMo and WeText TN and ITN.
- **Good at:** Lets you write your own normalisation grammar for a new language.
- **Weak at:** Steep learning curve and difficult binary installs.
- **What people say:** Downstream issue trackers repeatedly show pynini installation as the first obstacle.
- **Links:** [Repo](https://github.com/kylebgorman/pynini)
- **Discussion:** [1](https://github.com/wenet-e2e/WeTextProcessing/issues/317)
- **Popularity:** 177 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/kylebgorman/pynini/issues/90) · [2](https://github.com/kylebgorman/pynini/issues/58) · [3](https://github.com/kylebgorman/pynini/issues/41) · [4](https://github.com/kylebgorman/pynini/issues/95) · [5](https://github.com/kylebgorman/pynini/issues/54)

### WeTextProcessing

**library** · by WeNet community · n/a (WFST grammars) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2022-08 · active

- **What it does:** Text normalisation and inverse text normalisation, strongest for Mandarin, built on pynini FSTs with a TSV-driven rule set.
- **Good at:** Best open Chinese TN and ITN; rules are editable TSV files so users can fix bad cases.
- **Weak at:** Edge cases such as measure words and numeric ranges; no mixed Chinese-English ITN; pynini install on macOS.
- **What people say:** Its longest thread (45 comments) is a running list of bad cases, with maintainers explaining how adding a unit to a TSV fixes them; others ask for mixed Chinese-English ITN and report macOS pynini install errors.
- **Links:** [Repo](https://github.com/wenet-e2e/WeTextProcessing)
- **Discussion:** [1](https://github.com/wenet-e2e/WeTextProcessing/issues/10) · [2](https://github.com/wenet-e2e/WeTextProcessing/issues/49) · [3](https://github.com/wenet-e2e/WeTextProcessing/issues/317)
- **Popularity:** 846 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/wenet-e2e/WeTextProcessing/issues/244) · [2](https://github.com/wenet-e2e/WeTextProcessing/issues/121)

### Moses truecaser

**classical-method** · by Moses SMT community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: LGPL-2.1 · released 2011-08 · stale

- **What it does:** Perl scripts that train and apply a frequency-based truecasing model, a classic step in machine-translation pipelines.
- **Good at:** Language-agnostic, trivial to train on your own text.
- **Weak at:** Legacy tooling; frequency-based so it cannot use context.
- **Research note (no link, unverified):** Still used inside old MT toolchains.
- **Links:** [Repo](https://github.com/moses-smt/mosesdecoder)
- **Popularity:** 1,625 GitHub stars · licence on record: LGPL-2.1

### recasepunc

**neural-model** · by community (benob) · BERT-sized params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2021-09 · stale

- **What it does:** Transformer tagger that recases and repunctuates ASR transcripts for a few languages.
- **Good at:** Pairs with Kaldi and Vosk pipelines that output lower-case text.
- **Weak at:** Few languages; last updated 2024.
- **Research note (no link, unverified):** Used alongside Vosk-style outputs.
- **Links:** [Repo](https://github.com/benob/recasepunc)
- **Popularity:** 142 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “This system converts a sequence of lowercase tokens without punctuation to a sequence of cased tokens with punctuation.” [source](https://github.com/benob/recasepunc)
- **Discussions that name it:** [1](https://github.com/benob/recasepunc/issues/20) · [2](https://github.com/benob/recasepunc/issues/6) · [3](https://github.com/benob/recasepunc/issues/5) · [4](https://github.com/benob/recasepunc/issues/4)

### Sparrowhawk

**library** · by Google · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2016-04 · superseded

- **What it does:** C++ runtime for Thrax-compiled text-normalisation grammars used in Google's TTS front end research.
- **Good at:** Historical reference implementation of FST-based TN.
- **Weak at:** Archived since 2018; grammars not included; replaced by pynini-based toolkits.
- **Research note (no link, unverified):** Archived repo; people now point to NeMo-text-processing as the maintained route.
- **Links:** [Repo](https://github.com/google/sparrowhawk)
- **Popularity:** 216 GitHub stars · licence on record: Apache-2.0

### truecase (Python)

**classical-method** · by community (daltonfury42) · n/a (statistical model from NLTK corpora) params · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019-04 · stale

- **What it does:** Restores capitalisation in lower-cased English text using a Naive Bayes style model built from NLTK corpora.
- **Good at:** Zero-GPU, one-line fix for upper- or lower-case ASR output.
- **Weak at:** English only; no punctuation; stale since 2022.
- **What people say:** Small issue tracker; the one active thread asks for a callback for out-of-vocabulary tokens.
- **Links:** [Repo](https://github.com/daltonfury42/truecase)
- **Discussion:** [1](https://github.com/daltonfury42/truecase/issues/23)
- **Popularity:** 88 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/daltonfury42/truecase/pull/21) · [2](https://github.com/daltonfury42/truecase/pull/8) · [3](https://github.com/daltonfury42/truecase/issues/16)

## Where to watch

- NVIDIA/NeMo-text-processing
- wenet-e2e/WeTextProcessing
- k2-fsa/sherpa-onnx
- oliverguhr and 1-800-BAD-CODE on the Hub
- r/speechtech
