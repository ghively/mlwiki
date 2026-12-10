# On-device translation

*Family: [Tiny, TinyML & on-device](README.md) · 26 entries · maturity: moving-fast · researched 2026-12-02*

Translates text or speech fully offline on a laptop, phone, browser or small board using compact neural machine translation models or small LLMs.

**Uses:** offline translation in a browser or phone; private document translation; subtitle and chat translation; travel and field devices without connectivity

## State of play

Two generations coexist. The older stack is small per-language-pair neural machine translation models (Marian/Bergamot in Firefox, Opus-MT, Argos Translate on CTranslate2), a few tens of megabytes each and CPU-friendly. Since 2025 specialist translation LLMs have taken over the interesting end: Tencent's Hy-MT line (1.8B and 7B under Apache-2.0 in generations 2 and 3), Google's TranslateGemma (4B and 12B under the Gemma licence), Liquid AI's 350M English-Japanese model, and EuroLLM. Older multilingual models like NLLB are still very widely used but non-commercial, and MADLAD-400 3B and M2M100 are the permissive big-multilingual options. Licence traps are common (NLLB CC-BY-NC, Tower and Tiny Aya non-commercial, Hy-MT 1.5 excluding the EU, UK and South Korea). Common complaints are source-language handling, chat-template breakage in llama.cpp, and uneven low-resource language quality. Two gaps in the first pass: Indian-language translation (IndicTrans2 distilled models, MIT, about 200M) and classical rule-based Apertium, which still serves related language pairs offline. Hy-MT3 1.8B was checked on Hugging Face and is Apache-2.0 with a 2026-11 release.

## What's still missing

No small, permissively licensed speech-to-speech translator; few good small models for low-resource languages that are commercially usable (NLLB is non-commercial); automatic source-language detection remains awkward in TranslateGemma-style templates.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Apertium](#apertium) | classical-method | 0.1 GB | ≤16 GB | cpu, phone | GPL-2.0 / GPL-3.0 (varies by repo; check each language pair) | maintained |
| [Argos Translate](#argos-translate) | library | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [Bergamot translator and Firefox Translations models](#bergamot-translator-and-firefox-translations-models) | neural-model | 0.3 GB | ≤16 GB | cpu, browser | MPL-2.0 (engine and model files) | active |
| [CTranslate2](#ctranslate2) | library | 0.2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [EuroLLM (1.7B and 9B Instruct)](#eurollm-17b-and-9b-instruct) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | maintained |
| [Gemma Translator (offline voice translator appliance)](#gemma-translator-offline-voice-translator-appliance) | tool-app | 4 GB | ≤16 GB | cpu, phone | Apache-2.0 (code) | active |
| [Hy-MT2 (1.8B and 7B)](#hy-mt2-18b-and-7b) | neural-model | 1.3 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | maintained |
| [Hy-MT3 (1.8B and 7B)](#hy-mt3-18b-and-7b) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | active |
| [IndicTrans2 (AI4Bharat)](#indictrans2-ai4bharat) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | MIT (code and checkpoints) | active |
| [LFM2-350M-ENJP-MT](#lfm2-350m-enjp-mt) | neural-model | 0.3 GB | ≤16 GB | cpu, phone, apple, browser | LFM Open License v1.0 (free for organisations under US$10M annual revenue) | maintained |
| [LibreTranslate](#libretranslate) | tool-app | 1.5 GB | ≤16 GB | cpu | AGPL-3.0 | active |
| [MADLAD-400 (3B MT)](#madlad-400-3b-mt) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Marian NMT](#marian-nmt) | library | 0.3 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [NLLB-200 distilled (600M and 1.3B)](#nllb-200-distilled-600m-and-13b) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | CC-BY-NC-4.0 (non-commercial) | maintained |
| [Opus-MT (Helsinki-NLP)](#opus-mt-helsinki-nlp) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 or CC-BY-4.0 depending on the pair | maintained |
| [RTranslator (Android real-time conversation translator)](#rtranslator-android-real-time-conversation-translator) | tool-app | 3 GB | ≤16 GB | phone | Apache-2.0 (app code); a Hacker News commenter notes the NLLB models it uses are CC-BY-NC | maintained |
| [SalamandraTA-7B](#salamandrata-7b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | GPL-3.0 | maintained |
| [SeamlessM4T v2 large (speech and text translation)](#seamlessm4t-v2-large-speech-and-text-translation) | neural-model | 5 GB | ≤16 GB | nvidia, cpu, apple | CC-BY-NC-4.0 (non-commercial) | maintained |
| [Seed-X-PPO-7B](#seed-x-ppo-7b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | custom 'other' licence on the model card; read before commercial use | maintained |
| [Tiny Aya (global, earth, fire, water)](#tiny-aya-global-earth-fire-water) | neural-model | 2.2 GB | ≤16 GB | cpu, nvidia, apple, phone | CC-BY-NC-4.0 (non-commercial, gated automatic) | active |
| [Tower-Plus-9B](#tower-plus-9b) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-SA-4.0 (non-commercial) | maintained |
| [TranslateGemma (4B and 12B)](#translategemma-4b-and-12b) | neural-model | 2.6 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | Gemma Terms of Use (gated, manual approval) | active |
| [translateLocally](#translatelocally) | tool-app | 0.3 GB | ≤16 GB | cpu | no licence file detected in the repo; check the releases | maintained |
| [HY-MT1.5 (1.8B and 7B)](#hy-mt15-18b-and-7b) | neural-model | 1.3 GB | ≤16 GB | cpu, nvidia, apple, phone | Tencent HY Community Licence, which does NOT apply in the EU, UK or South Korea | superseded |
| [M2M100 (418M)](#m2m100-418m) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, browser | MIT | superseded |
| [mBART-50 many-to-many](#mbart-50-many-to-many) | neural-model | 1.3 GB | ≤16 GB | cpu, nvidia, apple | not stated on the Hugging Face card (fairseq release is MIT); check before commercial use | superseded |

## Entries

### Apertium

**classical-method** · by Apertium community · n/a (rule-based) params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: GPL-2.0 / GPL-3.0 (varies by repo; check each language pair) · released 2005 · maintained

- **What it does:** A free rule-based, shallow-transfer machine translation platform: hand-written dictionaries and rules per language pair, run as a pipeline of small modules.
- **Good at:** Closely related and low-resource language pairs, fully offline, tiny footprint, predictable output.
- **Weak at:** Coverage is limited to pairs volunteers have built; fluency on distant pairs is far below neural models.
- **Research note (no link, unverified):** Documentation and papers describe use for Wikipedia content translation and crisis translation for under-resourced languages.
- **Links:** [Repo](https://github.com/apertium/apertium) · [Home](https://en.wikipedia.org/wiki/Apertium)
- **Popularity:** 118 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8046735) · [2](https://news.ycombinator.com/item?id=9137365) · [3](https://news.ycombinator.com/item?id=753438)

### Argos Translate

**library** · by community (argosopentech) · tens of millions per pair params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020 · active

- **What it does:** Open-source offline translation library, CLI and GUI using OpenNMT and CTranslate2 with downloadable .argosmodel packs; it pivots through English to link pairs.
- **Good at:** Easy pip install and a growing package index of languages.
- **Weak at:** Quality trails LLM translators; early model downloads were hosted awkwardly.
- **What people say:** At launch on HN people praised a local-only app with a native GUI; one could not download models from Google Drive and another asked for quality metrics per language.
- **Links:** [Repo](https://github.com/argosopentech/argos-translate) · [Home](https://www.argosopentech.com)
- **Discussion:** [1](https://news.ycombinator.com/item?id=25477301)
- **Popularity:** 6,709 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37851640) · [2](https://news.ycombinator.com/item?id=42160221)

### Bergamot translator and Firefox Translations models

**neural-model** · by Mozilla (Bergamot project) · tens of millions per language pair params · needs about 0.3 GB of memory (estimate) · runs on cpu, browser · licence: MPL-2.0 (engine and model files) · released 2021 · active

- **What it does:** CPU-optimised Marian-based models and a WebAssembly or native engine that power Firefox's built-in page translation (Firefox 118 onward); the training pipeline and model registry are public.
- **Good at:** Small, fast, private, one model per language direction; fully open pipeline.
- **Weak at:** Quality below larger LLM translators for hard text; one model per pair; the original extension had awkward UX.
- **What people say:** On Hacker News, a user who tried the extension found it good for what it is but with odd UX decisions, and others asked for a standalone command-line engine and an Android version.
- **Links:** [Repo](https://github.com/mozilla/translations) · [Home](https://github.com/browsermt/bergamot-translator)
- **Discussion:** [1](https://news.ycombinator.com/item?id=32384307)
- **Popularity:** 385 GitHub stars · licence on record: MPL-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The pipeline is capable of training a translation model for a language pair end to end.” [source](https://github.com/mozilla/translations)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=32384615) · [2](https://news.ycombinator.com/item?id=31606045) · [3](https://news.ycombinator.com/item?id=49724514)

### CTranslate2

**library** · by OpenNMT · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019 · active

- **What it does:** A fast C++ and Python inference engine for Transformer models with int8 quantisation and layer fusion, used under Argos, faster-whisper and many NLLB and M2M100 int8 conversions.
- **Good at:** Makes NLLB, M2M100 and MADLAD models fit and run fast on ordinary CPUs.
- **Weak at:** Not a model; conversion step needed.
- **Research note (no link, unverified):** Hugging Face is full of community ct2-int8 conversions of NLLB and MADLAD, which shows it is the default way to shrink them.
- **Links:** [Repo](https://github.com/OpenNMT/CTranslate2) · [Home](https://opennmt.net/CTranslate2/)
- **Popularity:** 4,776 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43899254) · [2](https://news.ycombinator.com/item?id=43884238) · [3](https://news.ycombinator.com/item?id=43150499)

### EuroLLM (1.7B and 9B Instruct)

**neural-model** · by UTTER / EuroLLM consortium · 1.7B and 9B params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2024-08 · maintained

- **What it does:** A multilingual LLM family trained for all EU languages and more, with translation as a core strength; 22B models also exist.
- **Good at:** Apache licence and strong European language coverage at small sizes.
- **Weak at:** General LLM, not a translation-only model.
- **What people say:** A commenter noted EuroLLM-22B among the open non-US models in the roughly 22B class. Someone reading the EuroLLM paper pointed out that its pretraining filter drops any page containing the word javascript or curly brackets. A user testing a model built on EuroLLM pretraining got a generic 'complex and sensitive' answer on Taiwan but descriptions of the Tiananmen protests and the tank man photo.
- **Links:** [Hugging Face](https://huggingface.co/utter-project/EuroLLM-1.7B-Instruct)
- **Family** (as declared on Hugging Face): fine-tuned from [utter-project/EuroLLM-1.7B](https://huggingface.co/utter-project/EuroLLM-1.7B)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49223622) · [2](https://news.ycombinator.com/item?id=48568699) · [3](https://news.ycombinator.com/item?id=48751823)
- **Popularity:** 104 Hugging Face likes · 9,685 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “The EuroLLM project has the goal of creating a suite of LLMs capable of understanding and generating text in all European Union languages as well as some additional relevant languages.” [source](https://huggingface.co/utter-project/EuroLLM-1.7B-Instruct)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “EuroLLM-1.7B-Instruct has not been aligned to human preferences, so the model may generate problematic outputs (e.g., hallucinations, harmful content, or false statements).” [source](https://huggingface.co/utter-project/EuroLLM-1.7B-Instruct)

### Gemma Translator (offline voice translator appliance)

**tool-app** · by Google (google-gemma GitHub) · Gemma 4 E2B (about 2B effective) params · needs about 4 GB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 (code) · released 2026-08 · active

- **What it does:** A reference project for a fully offline handheld voice translator on a Raspberry Pi 5 (8 GB) using Gemma 4 E2B through LiteRT-LM and Moonshine for speech.
- **Good at:** Shows an end-to-end hardware recipe for private offline translation.
- **Weak at:** Demo-quality software; Pi 5 with 8 GB recommended.
- **What people say:** Posted to Hacker News without comments so far.
- **Links:** [Repo](https://github.com/google-gemma/gemma-translator)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49202123)
- **Popularity:** 1,680 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Best for one-handed / single-operator use.” [source](https://github.com/google-gemma/gemma-translator)

### Hy-MT2 (1.8B and 7B)

**neural-model** · by Tencent · 2.0B and 7B params · needs about 1.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2026-05 · maintained

- **What it does:** Second-generation Tencent translation models covering 38 languages, with official GGUF files, now superseded by Hy-MT3.
- **Good at:** Proven fast on CPU; Apache licence.
- **Weak at:** Fewer languages than Hy-MT3 and superseded by it; source-language handling is done through the prompt rather than a language-code field.
- **What people say:** A user measured about 40 tokens per second on 24 CPU cores with under 25 percent utilisation and 4 GB of RAM; another said it competes with models several times its size.
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hy-MT2-1.8B)
- **Family** (as declared on Hugging Face): others here built on it: [Hy-MT2 / HY-MT1.5 (earlier Tencent MT)](../long-tail-domains/subtitle-translation-and-matching.md#hy-mt2--hy-mt15-earlier-tencent-mt)
- **Discussion:** [1](https://huggingface.co/tencent/Hy-MT2-1.8B/discussions/2)
- **Popularity:** 472 Hugging Face likes · 21,363 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48991840)

### Hy-MT3 (1.8B and 7B)

**neural-model** · by Tencent · 1.8B and 7.5B params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Third-generation Tencent translation models covering 102 languages with terminology, context and format control; GGUF builds are published officially, and a 30B-A3B MoE sibling exists but is too big for 16 GB at useful quality.
- **Good at:** Apache-licensed, very small 1.8B option, and instruction-level control over terms and style.
- **Weak at:** Brand new, little independent testing; vendor claims are benchmark-based.
- **What people say:** For its predecessor Hy-MT2, a user reported it ran on CPU with llama.cpp using under 4 GB RAM and a good speed, and another said it competes with models 3 to 4x larger and is the only one with built-in term and style control.
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hy-MT3-1.8B) · [Home](https://huggingface.co/tencent/Hy-MT3-1.8B-GGUF)
- **Family** (as declared on Hugging Face): others here built on it: [Hy-MT3-1.8B](../long-tail-domains/subtitle-translation-and-matching.md#hy-mt3-18b)
- **Discussion:** [1](https://huggingface.co/tencent/Hy-MT2-1.8B/discussions/2) · [2](https://huggingface.co/tencent/Hy-MT2-1.8B/discussions/4)
- **Popularity:** 61 Hugging Face likes · 2,614 recent downloads · licence on record: apache-2.0

### IndicTrans2 (AI4Bharat)

**neural-model** · by AI4Bharat · 200M distilled / 1B base params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (code and checkpoints) · released 2023 · active

- **What it does:** Translation between English and the 22 scheduled Indian languages, in several scripts. Distilled models of about 200M (English-Indic, Indic-English) and 320M (Indic-Indic) sit beside the 1B base models; CTranslate2 ports are provided for fast inference.
- **Good at:** Indic-language coverage that general multilingual models handle poorly; small distilled sizes run on CPU.
- **Weak at:** Narrow to Indic languages plus English; the Hugging Face checkpoints are gated and need custom code.
- **What people say:** Users report setup and fine-tuning trouble: fairseq training errors (an MMapIndexedDataset AttributeError and a --user-dir argument failure), a missing vocab directory after fine-tuning, and a Hugging Face example that would not run. One report says numbers changed in translated output.
- **Links:** [Hugging Face](https://hf.co/ai4bharat/indictrans2-en-indic-dist-200M) · [Repo](https://github.com/AI4Bharat/IndicTrans2)
- **Discussion:** [1](https://github.com/AI4Bharat/IndicTrans2/issues/45) · [2](https://github.com/AI4Bharat/IndicTrans2/issues/26) · [3](https://github.com/AI4Bharat/IndicTrans2/issues/107) · [4](https://github.com/AI4Bharat/IndicTrans2/issues/49) · [5](https://github.com/AI4Bharat/IndicTrans2/issues/106) · [6](https://github.com/AI4Bharat/IndicTrans2/issues/24)
- **Popularity:** 502 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “IndicTrans2 is the first open-source transformer-based multilingual NMT model that supports high-quality translations across all the 22 scheduled Indic languages — including multiple scripts for low-resouce languages like Kashmiri, Manipuri and Sindhi.” [source](https://github.com/AI4Bharat/IndicTrans2)

### LFM2-350M-ENJP-MT

**neural-model** · by Liquid AI · 350M params · needs about 0.3 GB of memory (estimate) · runs on cpu, phone, apple, browser · licence: LFM Open License v1.0 (free for organisations under US$10M annual revenue) · released 2025-09 · maintained

- **What it does:** A 350-million-parameter model fine-tuned for near real-time two-way English and Japanese translation of short to medium text, with GGUF, ONNX, MLX and MNN ports.
- **Good at:** Tiny enough for phones and browsers; fast for English-Japanese.
- **Weak at:** Only one language pair; revenue-threshold licence; vendor claims comparison to much larger models.
- **Research note (no link, unverified):** Mostly housekeeping on its Hugging Face page.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2-350M-ENJP-MT)
- **Family** (as declared on Hugging Face): fine-tuned from [LFM2-350M / LFM2-700M](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#lfm2-350m--lfm2-700m)
- **Popularity:** 99 Hugging Face likes · 695 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Based on the LFM2-350M model, this checkpoint has been fine-tuned for near real-time bi-directional Japanese/English translation of short-to-medium inputs.” [source](https://huggingface.co/LiquidAI/LFM2-350M-ENJP-MT)

### LibreTranslate

**tool-app** · by LibreTranslate community · needs about 1.5 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2021-02 · active

- **What it does:** A self-hosted translation web app and API built on Argos Translate models.
- **Good at:** Drop-in self-hostable alternative to commercial translation APIs.
- **Weak at:** AGPL; same quality limits as Argos models.
- **Research note (no link, unverified):** Launched on Hacker News in 2021 as an open-source translation API.
- **Links:** [Repo](https://github.com/LibreTranslate/LibreTranslate) · [Home](https://libretranslate.com)
- **Popularity:** 17,906 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47365711) · [2](https://news.ycombinator.com/item?id=47322742) · [3](https://news.ycombinator.com/item?id=46050158)

### MADLAD-400 (3B MT)

**neural-model** · by Google · 2.9B (7B and 10B siblings) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023-11 · maintained

- **What it does:** T5-style multilingual translation model trained on 419 languages, available as GGUF and int8 CTranslate2 builds.
- **Good at:** Huge language coverage under a permissive licence.
- **Weak at:** Older design; the model card discussion shows users asking for licence clarification for offline redistribution.
- **What people say:** A Hugging Face thread asks for licence clarification for commercial offline redistribution; another reports a llama.cpp server EOF error with the GGUF build.
- **Links:** [Hugging Face](https://huggingface.co/google/madlad400-3b-mt)
- **Discussion:** [1](https://huggingface.co/google/madlad400-3b-mt/discussions/16)
- **Popularity:** 234 Hugging Face likes · 260,271 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44380230) · [2](https://news.ycombinator.com/item?id=40133979) · [3](https://news.ycombinator.com/item?id=38717319)

### Marian NMT

**library** · by Microsoft Translator and community · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2018 · active

- **What it does:** A C++ neural machine translation framework for training and fast GPU or CPU decoding of RNN and Transformer models. It is the engine under Opus-MT-style models and Bergamot.
- **Good at:** Fast, dependency-light inference and training of small translation models.
- **Weak at:** A toolkit rather than a model; most people reach it through Opus-MT, Bergamot or CTranslate2 conversions.
- **Research note (no link, unverified):** The dev repo has over 5,000 commits and about 110 open issues; it is a working engine more than a community talking point.
- **Links:** [Repo](https://github.com/marian-nmt/marian-dev)
- **Popularity:** 292 GitHub stars

### NLLB-200 distilled (600M and 1.3B)

**neural-model** · by Meta · 600M and 1.3B params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: CC-BY-NC-4.0 (non-commercial) · released 2022-07 · maintained

- **What it does:** A single model that translates among 200 languages including many low-resource ones; the distilled versions are the practical local sizes, often run as int8 via CTranslate2.
- **Good at:** Coverage of low-resource languages that other small models lack.
- **Weak at:** Non-commercial licence; older quality; known language-code issues.
- **What people say:** A Hugging Face user praised it for Indian languages 'with restrictive license' and another asked how to deploy it in production given the licence. On HN, a commenter warned a local translation app of the CC-BY-NC problem.
- **Links:** [Hugging Face](https://huggingface.co/facebook/nllb-200-distilled-600M)
- **Discussion:** [1](https://huggingface.co/facebook/nllb-200-distilled-600M/discussions/43) · [2](https://news.ycombinator.com/item?id=40722317)
- **Popularity:** 1,013 Hugging Face likes · 621,249 recent downloads · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49286971) · [2](https://news.ycombinator.com/item?id=48903099) · [3](https://news.ycombinator.com/item?id=44384757)

### Opus-MT (Helsinki-NLP)

**neural-model** · by University of Helsinki · about 75M per pair params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 or CC-BY-4.0 depending on the pair · released 2020 · maintained

- **What it does:** Hundreds of per-language-pair Marian translation models trained on OPUS data, widely mirrored for ONNX, CTranslate2 and Transformers.js.
- **Good at:** Small, cheap, permissively licensed, ideal for pipelines and browsers.
- **Weak at:** One model per direction; weaker than modern LLM translators on idiom and long context.
- **What people say:** An HN commenter recommended Opus-MT as truly open compared to NLLB when a local translation app was criticised for NLLB's non-commercial terms.
- **Links:** [Hugging Face](https://huggingface.co/Helsinki-NLP/opus-mt-en-de) · [Repo](https://github.com/Helsinki-NLP/Opus-MT)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40722317)
- **Popularity:** 882 GitHub stars · 47 Hugging Face likes · 311,283 recent downloads · licence on record: cc-by-4.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model can be used for translation and text-to-text generation.” [source](https://huggingface.co/Helsinki-NLP/opus-mt-en-de)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=31106812) · [2](https://news.ycombinator.com/item?id=25995828)

### RTranslator (Android real-time conversation translator)

**tool-app** · by niedev · needs about 3 GB of memory (estimate) · runs on phone · licence: Apache-2.0 (app code); a Hacker News commenter notes the NLLB models it uses are CC-BY-NC · released 2024 · maintained

- **What it does:** An open Android app that listens, translates and speaks in real time between two phones over Bluetooth headsets, with offline models.
- **Good at:** A rare open, working conversation-mode translator app.
- **Weak at:** Quality and TTS initialisation problems reported; NLLB models are non-commercial; last commit mid-2024.
- **What people say:** HN reactions: nice clean UI, but a first test (Bonjour to English) was wrong, TTS failed to initialise for some users, F-Droid was requested, and one commenter flagged the NLLB non-commercial licence.
- **Links:** [Repo](https://github.com/niedev/RTranslator)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40722317)
- **Popularity:** 10,753 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41947829) · [2](https://news.ycombinator.com/item?id=40730722) · [3](https://news.ycombinator.com/item?id=40730927)

### SalamandraTA-7B

**neural-model** · by Barcelona Supercomputing Center · 7.8B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: GPL-3.0 · released 2025-01 · maintained

- **What it does:** A 7B translation specialist for Iberian and European languages with GGUF builds.
- **Good at:** Strong for Catalan, Spanish, Portuguese and other Iberian languages.
- **Weak at:** GPL-3.0 copyleft; small user base.
- **What people say:** One thread reports that the model repeats the user's messages when run in LM Studio and GPT4All. The maintainers say it was tested with Transformers and vLLM and suspect the chat template in the local app; a later reply says LM Studio on macOS gave correct results.
- **Links:** [Hugging Face](https://huggingface.co/BSC-LT/salamandraTA-7B-instruct)
- **Family** (as declared on Hugging Face): fine-tuned from [BSC-LT/salamandra-7b](https://huggingface.co/BSC-LT/salamandra-7b)
- **Discussion:** [1](https://huggingface.co/BSC-LT/salamandraTA-7B-instruct/discussions/4)
- **Popularity:** 30 Hugging Face likes · 1,399 recent downloads · licence on record: gpl-3.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It lacks chat capabilities and has not been trained with any chat instructions.” [source](https://huggingface.co/BSC-LT/salamandraTA-7B-instruct)

### SeamlessM4T v2 large (speech and text translation)

**neural-model** · by Meta · 2.3B params · needs about 5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2023-11 · maintained

- **What it does:** One model for speech-to-speech, speech-to-text and text translation across about 100 languages.
- **Good at:** Direct speech translation without a separate ASR step.
- **Weak at:** Non-commercial; bigger than text-only options.
- **What people say:** A Hacker News commenter pushed back on the claim that no open-source audio-to-audio models exist, pointing to SeamlessM4T v2 large and saying translation still seems useful even though it is not general purpose.
- **Links:** [Hugging Face](https://huggingface.co/facebook/seamless-m4t-v2-large)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40752351)
- **Popularity:** 1,032 Hugging Face likes · 440,569 recent downloads · licence on record: cc-by-nc-4.0

### Seed-X-PPO-7B

**neural-model** · by ByteDance Seed · 7.5B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: custom 'other' licence on the model card; read before commercial use · released 2025-07 · maintained

- **What it does:** 7B multilingual translation model tuned with reinforcement learning, with GGUF builds.
- **Good at:** High interest (hundreds of likes) as a dedicated translator.
- **Weak at:** Custom licence terms.
- **What people say:** Several threads report vLLM compatibility trouble, including PyTorch version conflicts and a BeamSearchParams error on a recent vLLM release. Other threads say that long inputs produce only a short output and that chain-of-thought output cannot be switched off through the prompt; the maintainers advise keeping inputs near 1k tokens. One thread asks which data the model was trained on.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance-Seed/Seed-X-PPO-7B)
- **Discussion:** [1](https://huggingface.co/ByteDance-Seed/Seed-X-PPO-7B/discussions/20) · [2](https://huggingface.co/ByteDance-Seed/Seed-X-PPO-7B/discussions/17) · [3](https://huggingface.co/ByteDance-Seed/Seed-X-PPO-7B/discussions/10) · [4](https://huggingface.co/ByteDance-Seed/Seed-X-PPO-7B/discussions/8)
- **Popularity:** 302 Hugging Face likes · 709 recent downloads · licence on record: other

### Tiny Aya (global, earth, fire, water)

**neural-model** · by Cohere Labs · 3.35B params · needs about 2.2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: CC-BY-NC-4.0 (non-commercial, gated automatic) · released 2026-02 · active

- **What it does:** A 3.35B-parameter multilingual model family with regional variants and GGUF builds aimed at on-device use.
- **Good at:** Broad language coverage in a phone-sized package.
- **Weak at:** Non-commercial licence.
- **Research note (no link, unverified):** Popular on Hugging Face (hundreds of likes).
- **Links:** [Hugging Face](https://huggingface.co/CohereLabs/tiny-aya-global)
- **Family** (as declared on Hugging Face): fine-tuned from [CohereLabs/tiny-aya-base](https://huggingface.co/CohereLabs/tiny-aya-base); others here built on it: [SushiOrbit tinyaya-global-medical](../mid-size-single-job-llms/medical-llms.md#sushiorbit-tinyaya-global-medical)
- **Popularity:** 213 Hugging Face likes · 30,896 recent downloads · licence on record: cc-by-nc-4.0

### Tower-Plus-9B

**neural-model** · by Unbabel · 9.2B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2025-06 · maintained

- **What it does:** Open translation and multilingual LLM for translation-related tasks such as post-editing, with GGUF builds.
- **Good at:** Strong translation-focused fine-tune that fits a 16 GB machine when quantised.
- **Weak at:** Non-commercial and share-alike licence.
- **What people say:** One thread praises the open translation-focused model and says small LLMs often underperform on targets other than English or Chinese. A later post reports promising first results on a long passage.
- **Links:** [Hugging Face](https://huggingface.co/Unbabel/Tower-Plus-9B)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-2-9b](https://huggingface.co/google/gemma-2-9b)
- **Discussion:** [1](https://huggingface.co/Unbabel/Tower-Plus-9B/discussions/1)
- **Popularity:** 43 Hugging Face likes · 8,413 recent downloads · licence on record: cc-by-nc-sa-4.0

### TranslateGemma (4B and 12B)

**neural-model** · by Google · 4.3B and 12.2B params · needs about 2.6 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: Gemma Terms of Use (gated, manual approval) · released 2026-01 · active

- **What it does:** Open translation models fine-tuned from Gemma with explicit source and target language codes; 4B and 12B fit consumer hardware (a 27B sibling does not fit 16 GB comfortably) and run in the browser through WebGPU.
- **Good at:** A fully offline Google-Translate-style model with strong ecosystem support (GGUF, vLLM, WebGPU).
- **Weak at:** Needs the exact ISO source code in the template (no auto-detect); gated; llama.cpp's stricter template parsing broke loading until users supplied a custom Jinja template.
- **What people say:** HN: someone said this finally gives a fully offline Google Translate; another asked why it was not a T5Gemma and wanted fine-tuning use cases. Hugging Face threads cover missing language codes, llama.cpp template breakage and context passing.
- **Links:** [Hugging Face](https://huggingface.co/google/translategemma-4b-it) · [Home](https://huggingface.co/spaces/webml-community/TranslateGemma-WebGPU)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46637252) · [2](https://news.ycombinator.com/item?id=46679430) · [3](https://huggingface.co/google/translategemma-4b-it/discussions/15) · [4](https://huggingface.co/google/translategemma-4b-it/discussions/19)
- **Popularity:** 932 Hugging Face likes · 10,293 recent downloads · licence on record: gemma
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49311345) · [2](https://news.ycombinator.com/item?id=47585755)

### translateLocally

**tool-app** · by community (XapaJIaMnu, Bergamot-based) · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: no licence file detected in the repo; check the releases · released 2021 · maintained

- **What it does:** A native desktop GUI on Windows, Linux and macOS that runs Bergamot and Marian models locally.
- **Good at:** Fast, secure, standalone offline translation with no browser.
- **Weak at:** Language coverage follows Mozilla's model set.
- **What people say:** HN readers asked for a standalone way to call the Firefox translation engine offline; this is the community answer.
- **Links:** [Repo](https://github.com/XapaJIaMnu/translateLocally) · [Home](https://translatelocally.com)
- **Discussion:** [1](https://news.ycombinator.com/item?id=32384307)
- **Popularity:** 649 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Fast and secure translation on your local machine with a GUI, powered by marian and Bergamot.” [source](https://github.com/XapaJIaMnu/translateLocally)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42790203) · [2](https://news.ycombinator.com/item?id=40031320) · [3](https://news.ycombinator.com/item?id=40027867) · [4](https://news.ycombinator.com/item?id=37663229)

### HY-MT1.5 (1.8B and 7B)

**neural-model** · by Tencent · 2.0B and 7B params · needs about 1.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Tencent HY Community Licence, which does NOT apply in the EU, UK or South Korea · released 2025-12 · superseded

- **What it does:** First Tencent MT release in this line with terminology, contextual and formatted translation, covering 33 languages plus dialects; the 1.8B can be quantised for edge devices.
- **Good at:** Proven small multilingual translator with a large like count.
- **Weak at:** Territory-limited licence; superseded by Hy-MT2 and Hy-MT3.
- **What people say:** A user reported a clearly poor Japanese-to-Vietnamese result in a Hugging Face discussion.
- **Links:** [Hugging Face](https://huggingface.co/tencent/HY-MT1.5-1.8B)
- **Discussion:** [1](https://huggingface.co/tencent/HY-MT1.5-1.8B/discussions/6)
- **Popularity:** 607 Hugging Face likes · 5,335 recent downloads
- **When to use it, from the project's page** (picked by a model, not rewritten): “Both models focus on supporting mutual translation across 33 languages and incorporating 5 ethnic and dialect variations.” “After quantization, the 1.8B model can be deployed on edge devices and support real-time translation scenarios, making it widely applicable.” “HY-MT1.5-1.8B supports deployment on edge devices and real-time translation scenarios, offering broad applicability.” [source](https://huggingface.co/tencent/HY-MT1.5-1.8B)

### M2M100 (418M)

**neural-model** · by Meta · 418M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: MIT · released 2020 · superseded

- **What it does:** Many-to-many multilingual translation across 100 languages without pivoting through English; MIT-licensed, with CTranslate2 and Transformers.js conversions.
- **Good at:** Permissive licence for a multilingual model.
- **Weak at:** Superseded by NLLB and newer LLM translators on quality.
- **Research note (no link, unverified):** Hugging Face shows heavy usage and ct2 int8 conversions.
- **Links:** [Hugging Face](https://huggingface.co/facebook/m2m100_418M)
- **Popularity:** 356 Hugging Face likes · 209,970 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “M2M100 is a multilingual encoder-decoder (seq-to-seq) model trained for Many-to-Many multilingual translation.” [source](https://huggingface.co/facebook/m2m100_418M)

### mBART-50 many-to-many

**neural-model** · by Meta · 611M params · needs about 1.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: not stated on the Hugging Face card (fairseq release is MIT); check before commercial use · released 2020-08 · superseded

- **What it does:** A single 611M multilingual model translating directly between 50 languages.
- **Good at:** One model covers many directions; still a common baseline and fine-tuning start.
- **Weak at:** Older and weaker than NLLB, MADLAD and the 2025-2026 small LLM translators.
- **Research note (no link, unverified):** Still shows roughly 9.5 million Hugging Face downloads and many demo Spaces, mostly from legacy pipelines.
- **Links:** [Hugging Face](https://hf.co/facebook/mbart-large-50-many-to-many-mmt) · [Paper](https://arxiv.org/abs/2008.00401)

## Where to watch

- Mozilla translations repo and model registry
- Hugging Face tencent, google (translategemma, madlad), LiquidAI and utter-project orgs
- Argos Translate and LibreTranslate community forum
- r/LocalLLaMA translation threads
- WMT shared tasks
- webml-community Spaces for in-browser translation
