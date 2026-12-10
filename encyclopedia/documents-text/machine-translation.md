# Machine translation

*Family: [Documents & text](README.md) · 34 entries · maturity: moving-fast · researched 2026-12-02*

Translates text from one language to another on your own hardware, either with dedicated sequence-to-sequence models or with translation-tuned small LLMs.

**Uses:** Offline browser and app translation; Localising UI strings and documents; Subtitle and transcript translation; Private translation of sensitive text; Chat and meeting interpreting; Low-resource-language access

## State of play

Two generations coexist. Dedicated encoder-decoder models (Opus-MT/Marian per language pair, NLLB-200, M2M100, MADLAD-400, IndicTrans2) are small and fast but have licence traps (NLLB is non-commercial) and uneven quality; runtimes like CTranslate2 and Bergamot make them cheap on CPU. Since late 2025 the momentum is in 0.8B-9B translation-tuned LLMs shipped as GGUF: Tencent's Hy-MT line (1.5, 2 and 3, now 102 languages), Google's TranslateGemma (55 languages, Gemma terms), PFN's PLaMo-3-translate, Index-Translate (150 languages, with image translation), Xiaomi GemmaX2, ByteDance Seed-X and a flood of small fine-tunes. Practitioners in 2026 local benchmarks favour the Hy-MT family for balance of quality and practicality, say NLLB via CTranslate2 is reliable but sometimes awkward, and report that short UI-style strings and single words are where small and older models fail. Open issues: licences (non-commercial or territorial terms), thinking-mode leakage in LLM-based translators, document-level consistency, terminology control, and very low-resource languages. Hosted engines (Google, DeepL, Qwen-MT) are out of scope. NVIDIA's Riva-Translate and the EU-built EuroLLM are further open options near 4-9B, and several tiny 2026 on-device models appear (Wren 270M, Hy-MT3 1.8B quantised); many of these carry non-commercial or custom licences.

## What's still missing

No open small model matches frontier systems on long documents, rare languages and terminology at once, and short-string translation (UI labels, single words) remains unreliable in most small models; licence clarity (NLLB, Tower, territorial limits) is a recurring blocker.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Apertium](#apertium) | classical-method | 0.1 GB | ≤16 GB | cpu, browser, phone | GPL-2.0 | active |
| [Argos Translate](#argos-translate) | library | 0.3 GB | ≤16 GB | cpu | MIT | active |
| [Aya Expanse 32B (Q4_K_M)](#aya-expanse-32b-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | CC-BY-NC-4.0 | maintained |
| [Bergamot / Firefox Translations / TranslateLocally (Marian)](#bergamot--firefox-translations--translatelocally-marian) | tool-app | 0.2 GB | ≤16 GB | cpu, browser | MPL-2.0 (bergamot-translator, Mozilla translations); MIT (translateLocally) | active |
| [CTranslate2](#ctranslate2) | library | 0.2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [EuroLLM-9B-Instruct](#eurollm-9b-instruct) | neural-model | 6 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 (gated download) | maintained |
| [Gemma 3 27B-it QAT (Q4_0 / Q5_K_M)](#gemma-3-27b-it-qat-q4_0--q5_k_m) | neural-model | 19 GB | 32 GB class | nvidia, apple, amd, cpu | Gemma | active |
| [GemmaX2-28 (2B, 9B)](#gemmax2-28-2b-9b) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu | Gemma terms | maintained |
| [Hy-MT2 (1.8B, 7B, 30B-A3B)](#hy-mt2-18b-7b-30b-a3b) | neural-model | 1.3 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | maintained |
| [Hy-MT3 (1.8B, 7B, 30B-A3B)](#hy-mt3-18b-7b-30b-a3b) | neural-model | 1.3 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | active |
| [Index-Translate (2B, 9B, omni-9B)](#index-translate-2b-9b-omni-9b) | neural-model | 1.3 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | active |
| [IndicTrans2 (distilled 200M, 1B)](#indictrans2-distilled-200m-1b) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia | MIT (repo gated: accept access conditions) | active |
| [LFM2-350M-ENJP-MT](#lfm2-350m-enjp-mt) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone | LFM Open License (custom; check commercial terms) | maintained |
| [LibreTranslate](#libretranslate) | tool-app | 1 GB | ≤16 GB | cpu | AGPL-3.0 | active |
| [MADLAD-400 (3B, 7B, 10B MT)](#madlad-400-3b-7b-10b-mt) | neural-model | 1.7 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [MADLAD-400 10B MT (bf16)](#madlad-400-10b-mt-bf16) | neural-model | 21 GB | 32 GB class | nvidia, apple, cpu | Apache-2.0 | maintained |
| [MiniTranslator-2B](#minitranslator-2b) | neural-model | 1.6 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | active |
| [NLLB-200 (distilled 600M, 1.3B, 3.3B)](#nllb-200-distilled-600m-13b-33b) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | CC-BY-NC-4.0 (non-commercial; code MIT) | maintained |
| [Opus-MT (Marian models per language pair)](#opus-mt-marian-models-per-language-pair) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, browser, phone | Apache-2.0 or CC-BY-4.0 depending on the pair | maintained |
| [PLaMo-3-translate (0.8B, 2B, 8B)](#plamo-3-translate-08b-2b-8b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | PLaMo Community License (free for personal, non-commercial and academic use; commercial use needs registration under a revenue threshold, otherwise a separate agreement) | active |
| [QuickMT](#quickmt) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (code); CC-BY-4.0 models | active |
| [Riva-Translate-4B-Instruct (v1, v1.1, v2)](#riva-translate-4b-instruct-v1-v11-v2) | neural-model | 3 GB | ≤16 GB | nvidia, cpu, apple | NVIDIA Open Model License (card also cites Apache-2.0) | active |
| [RTranslator](#rtranslator) | tool-app | 2 GB | ≤16 GB | phone | Apache-2.0 (code); NLLB models inside are non-commercial | active |
| [SeamlessM4T v2 large](#seamlessm4t-v2-large) | neural-model | 4.6 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-4.0 (non-commercial) | maintained |
| [Seed-X (Instruct and PPO 7B)](#seed-x-instruct-and-ppo-7b) | neural-model | 4.7 GB | ≤16 GB | nvidia, apple, cpu | custom (listed as 'other' on the Hub; read the model card) | maintained |
| [Tower-Plus (2B, 9B)](#tower-plus-2b-9b) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | CC-BY-NC-SA-4.0 (non-commercial) | maintained |
| [TranslateGemma (4B, 12B)](#translategemma-4b-12b) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu, browser | Gemma Terms of Use (gated: log in and accept) | active |
| [TranslateGemma 27B-it (Q4_K_M / Q5_K_M)](#translategemma-27b-it-q4_k_m--q5_k_m) | neural-model | 18 GB | 32 GB class | nvidia, apple, amd, cpu | Gemma | active |
| [Wren-Translate-270M-6L](#wren-translate-270m-6l) | neural-model | 0.2 GB | ≤16 GB | phone, cpu, apple | wren-non-commercial-gemma (non-commercial; commercial use needs written licence; Gemma terms apply) | active |
| [Hunyuan-MT-7B](#hunyuan-mt-7b) | neural-model | 19.3 GB | 32 GB class | nvidia, cpu | Tencent Hunyuan Community License. Excludes the European Union, the United Kingdom and South Korea. | superseded |
| [HY-MT1.5 (1.8B, 7B)](#hy-mt15-18b-7b) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple, phone | not stated on the model card (check the repository licence file; Tencent models often carry territorial limits) | superseded |
| [M2M100 (418M, 1.2B) and SMaLL-100](#m2m100-418m-12b-and-small-100) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, browser | MIT | superseded |
| [mBART-50 many-to-many](#mbart-50-many-to-many) | neural-model | 1.3 GB | ≤16 GB | cpu, nvidia, apple | not shown in Hub metadata (check repo) | superseded |
| [TowerInstruct-7B-v0.2](#towerinstruct-7b-v02) | neural-model | 4.5 GB | ≤16 GB | nvidia, apple, cpu | CC-BY-NC-4.0 (non-commercial) | stale |

## Entries

### Apertium

**classical-method** · by Apertium community · n/a (hand-written dictionaries and transfer rules) params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser, phone · licence: GPL-2.0 · released 2005 · active

- **What it does:** A free rule-based machine-translation platform with hand-built dictionaries and transfer rules, especially useful for closely related and minority languages where parallel data is scarce.
- **Good at:** Predictable, editable and tiny; covers some languages neural models handle poorly.
- **Weak at:** Rigid, language-pair engineering heavy; less fluent than neural output.
- **What people say:** Users cite Apertium as the free rule-based system behind Catalan-Spanish translation, and Unix-pipe users pair it with translate-shell to translate text in place.
- **Links:** [Repo](https://github.com/apertium/apertium)
- **Discussion:** [1](https://news.ycombinator.com/item?id=8046735) · [2](https://news.ycombinator.com/item?id=47946050)
- **Popularity:** 118 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9137365) · [2](https://github.com/apertium/apertium/issues/107)

### Argos Translate

**library** · by Argos Open Technologies · about 100 MB per direction (OpenNMT/CTranslate2 models) params · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020 · active

- **What it does:** An offline Python translation library and GUI using OpenNMT models, SentencePiece and Stanza for sentence boundaries; pivots through English for pairs without a direct model.
- **Good at:** Simple pip-installable offline translation; powers LibreTranslate.
- **Weak at:** Quality is mediocre for many pairs; pivoting compounds errors; Chinese and short single-word translations are known weak spots.
- **What people say:** Its Show HN author said the core limitation is one direction per ~100 MB model with English as hub; later commenters called the quality 'pretty awful' for some pairs.
- **Links:** [Repo](https://github.com/argosopentech/argos-translate)
- **Discussion:** [1](https://news.ycombinator.com/item?id=25477301) · [2](https://news.ycombinator.com/item?id=37849744)
- **Popularity:** 6,709 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Argos Translate uses OpenNMT for translations and can be used as either a Python library, command-line, or GUI application.” [source](https://github.com/argosopentech/argos-translate)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37851640) · [2](https://news.ycombinator.com/item?id=42160221) · [3](https://github.com/argosopentech/argos-translate/issues/522) · [4](https://github.com/argosopentech/argos-translate/issues/197) · [5](https://github.com/argosopentech/argos-translate/issues/191)

### Aya Expanse 32B (Q4_K_M)

**neural-model** · by Cohere Labs · 32B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: CC-BY-NC-4.0 · released 2024-10 · maintained

- **What it does:** Multilingual instruct model for 23 languages, usable as a translator and summariser.
- **Good at:** Multilingual writing and translation.
- **Weak at:** Non-commercial licence.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/bartowski/aya-expanse-32b-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Aya Expanse 32B (Q4_K_M)](../mid-size-single-job-llms/multilingual-small-chat.md#aya-expanse-32b-q4_k_m)
- **Popularity:** 24 Hugging Face likes · 2,262 recent downloads · licence on record: cc-by-nc-4.0

### Bergamot / Firefox Translations / TranslateLocally (Marian)

**tool-app** · by Mozilla and the Bergamot consortium (Univ. of Edinburgh and partners) · per-pair Marian student models (tens of MB) params · needs about 0.2 GB of memory (estimate) · runs on cpu, browser · licence: MPL-2.0 (bergamot-translator, Mozilla translations); MIT (translateLocally) · released 2022 · active

- **What it does:** Client-side translation engine built on a Marian fork compiled to WASM, powering Firefox's built-in page translation; translateLocally is a desktop and add-on frontend that imports Marian models.
- **Good at:** Truly offline, small and fast; ships inside a mainstream browser; trained from open data.
- **Weak at:** Limited language list compared with NLLB or LLM translators; needs SSE4.1 SIMD; the standalone bergamot-translator repo has had little recent activity.
- **What people say:** Reviews of the Firefox feature praise on-device privacy; the Mozilla docs note the SSE4.1 requirement.
- **Links:** [Repo](https://github.com/mozilla/translations) · [Home](https://firefox-source-docs.mozilla.org/toolkit/components/translations/resources/03_bergamot.html)
- **Discussion:** [1](https://news.ycombinator.com/item?id=28915325)
- **Popularity:** 385 GitHub stars · licence on record: MPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=31599231) · [2](https://news.ycombinator.com/item?id=33796852)

### CTranslate2

**library** · by OpenNMT · n/a (inference engine) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2019 · active

- **What it does:** A fast C++ inference engine with int8 quantisation for Marian, NLLB, M2M100, MADLAD-style, Whisper and some LLM architectures; the runtime under QuickMT, Argos and many NLLB conversions.
- **Good at:** Makes NLLB and Opus-MT practical on CPU.
- **Weak at:** Model conversion step; not every new LLM translator is supported.
- **What people say:** A 2026 test found an NLLB CTranslate2 int8 build reliable on CPU though sometimes awkward.
- **Links:** [Repo](https://github.com/OpenNMT/CTranslate2)
- **Discussion:** [1](https://github.com/kargnas/cctrans/blob/main/docs/local-translation-benchmark-2026.md)
- **Popularity:** 4,776 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47306614) · [2](https://news.ycombinator.com/item?id=43884238) · [3](https://news.ycombinator.com/item?id=43899254)

### EuroLLM-9B-Instruct

**neural-model** · by UTTER project · 9.2B params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 (gated download) · released 2024-12 · maintained

- **What it does:** An open European multilingual LLM covering all official EU languages plus Catalan, Galician, Chinese, Russian, Korean, Japanese, Arabic, Hindi and others, used for translation and chat.
- **Good at:** Broad European language coverage under Apache-2.0; usable at Q4 on a 8 GB card.
- **Weak at:** General chat model, not translation-specialised; older than Hy-MT and TranslateGemma. Card not read (fetch blocked), details from Hub metadata.
- **Research note (no link, unverified):** Hub shows about 500k downloads and 230 likes; widely used as a European-language baseline.
- **Links:** [Hugging Face](https://huggingface.co/utter-project/EuroLLM-9B-Instruct)
- **Family** (as declared on Hugging Face): fine-tuned from [utter-project/EuroLLM-9B](https://huggingface.co/utter-project/EuroLLM-9B)
- **Popularity:** 231 Hugging Face likes · 8,153 recent downloads · licence on record: apache-2.0

### Gemma 3 27B-it QAT (Q4_0 / Q5_K_M)

**neural-model** · by Google · 27B params · needs about 19 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Gemma · released 2025-03 · active

- **What it does:** Multimodal Gemma with image input; QAT build keeps quality at 4-bit.
- **Good at:** Multilingual page reading and summarising scanned documents.
- **Weak at:** Not tuned for OCR bounding boxes or strict layout output.
- **What people say:** One commenter uses this quantised build for README generation and likes it. In an MLX speed comparison on Apple silicon it ran noticeably slower than the other models listed.
- **Links:** [Hugging Face](https://huggingface.co/bartowski/google_gemma-3-27b-it-qat-GGUF)
- **Family** (as declared on Hugging Face): quantized from [google/gemma-3-27b-it-qat-q4_0-unquantized](https://huggingface.co/google/gemma-3-27b-it-qat-q4_0-unquantized)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45778011) · [2](https://news.ycombinator.com/item?id=45775449)
- **Popularity:** 37 Hugging Face likes · 29,980 recent downloads · licence on record: gemma

### GemmaX2-28 (2B, 9B)

**neural-model** · by Xiaomi · 2B (3.2B listed) / 9B (10.2B listed) params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Gemma terms · released 2024-11 · maintained

- **What it does:** Gemma 2 continually pretrained on parallel data for 28 languages and tuned with translation instructions; the card points to a newer MiLMMT-46 model.
- **Good at:** Strong small multilingual LLM translator in its time.
- **Weak at:** Only 28 languages; superseded by newer small translators.
- **Research note (no link, unverified):** Mentioned mostly in papers.
- **Links:** [Hugging Face](https://huggingface.co/xiaomi-research/GemmaX2-28-2B-v0.1)
- **Family** (as declared on Hugging Face): fine-tuned from [xiaomi-research/GemmaX2-28-2B-Pretrain](https://huggingface.co/xiaomi-research/GemmaX2-28-2B-Pretrain)
- **Popularity:** 115 Hugging Face likes · 145 recent downloads · licence on record: gemma
- **When not to use it, from the project's page** (picked by a model, not rewritten): “GemmaX2-28-2B-v0.1 only supports the 28 languages listed above and does not guarantee strong translation performance for other languages.” [source](https://huggingface.co/xiaomi-research/GemmaX2-28-2B-v0.1)

### Hy-MT2 (1.8B, 7B, 30B-A3B)

**neural-model** · by Tencent Hunyuan · 1.8B / 7B / 30B-A3B MoE params · needs about 1.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2026-05 · maintained

- **What it does:** 38-language translation models with terminology, style and structured-data prompts; the 1.8B can be squeezed to about 440 MB with AngelSlim 1.25-bit quantisation. Superseded for new projects by Hy-MT3.
- **Good at:** Good balance of quality, short-input handling and speed in MLX and GGUF.
- **Weak at:** Fewer languages than Hy-MT3; llama.cpp support depended on an unmerged branch for some quantisations.
- **What people say:** A single-developer 2026 benchmark on consumer hardware picked Hy-MT2 (MLX or GGUF) as the best overall for English-to-Korean, noting it handled short inputs correctly where others did not.
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hy-MT2-1.8B) · [Paper](https://arxiv.org/pdf/2605.22064)
- **Family** (as declared on Hugging Face): others here built on it: [Hy-MT2 / HY-MT1.5 (earlier Tencent MT)](../long-tail-domains/subtitle-translation-and-matching.md#hy-mt2--hy-mt15-earlier-tencent-mt)
- **Discussion:** [1](https://github.com/kargnas/cctrans/blob/main/docs/local-translation-benchmark-2026.md)
- **Popularity:** 472 Hugging Face likes · 21,363 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48991840)

### Hy-MT3 (1.8B, 7B, 30B-A3B)

**neural-model** · by Tencent Hunyuan · 1.8B / 7B / 30B-A3B MoE params · needs about 1.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Translation LLMs covering 102 languages with terminology control, style and context instructions, delimiter and structured-data preservation, and an 8,192-token context; FP8, GGUF and MLX builds exist. The 30B-A3B only fits 16 GB at roughly 3-bit quantisation.
- **Good at:** Instruction-following translation, game and OCR text, keeping placeholders intact; Apache licence.
- **Weak at:** Needs recent transformers (5.6+) and does not support the translation pipeline; no default system prompt; the 30B-A3B is borderline for 16 GB.
- **What people say:** Newest of the line; the immediate predecessor Hy-MT2 was the top pick in one developer's 2026 local en-ko shootout, so expectations are high, but Hy-MT3 itself is too new for threads.
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hy-MT3-1.8B)
- **Family** (as declared on Hugging Face): others here built on it: [Hy-MT3-1.8B](../long-tail-domains/subtitle-translation-and-matching.md#hy-mt3-18b)
- **Discussion:** [1](https://github.com/kargnas/cctrans/blob/main/docs/local-translation-benchmark-2026.md)
- **Popularity:** 61 Hugging Face likes · 2,614 recent downloads · licence on record: apache-2.0

### Index-Translate (2B, 9B, omni-9B)

**neural-model** · by IndexTeam · 2B / 9B params · needs about 1.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** Translation LLMs for 150 languages with glossary and format-constrained translation, long documents, controlled dubbing translation and image-to-text translation using an mmproj; the 2B Q4_K_M GGUF is 1.3 GB.
- **Good at:** Language breadth, glossary control and OCR-free image translation under Apache-2.0.
- **Weak at:** 2- and 3-bit quantisations lose noticeable quality; dubbing control needs separate Index-Homura checkpoints; new.
- **Research note (no link, unverified):** Heavily downloaded within weeks of release.
- **Links:** [Hugging Face](https://huggingface.co/IndexTeam/Index-Translate-2B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [IndexTeam/Index-Translate-2B](https://huggingface.co/IndexTeam/Index-Translate-2B)
- **Popularity:** 27 Hugging Face likes · 33,964 recent downloads · licence on record: apache-2.0

### IndicTrans2 (distilled 200M, 1B)

**neural-model** · by AI4Bharat · 0.2-0.3B distilled; 1B params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (repo gated: accept access conditions) · released 2023-09 · active

- **What it does:** Translation between English and all 22 scheduled Indian languages, with distilled English-to-Indic and Indic-to-English models; needs IndicTransToolkit for pre/post-processing.
- **Good at:** The reference open model for Indian languages with a permissive licence.
- **Weak at:** Gated access; needs trust_remote_code and a toolkit; 256-token default windows.
- **What people say:** Downloads show steady use, and a Hub thread for NLLB singles out Indian languages as its strongest area, which IndicTrans2 competes with under a permissive licence.
- **Links:** [Hugging Face](https://huggingface.co/ai4bharat/indictrans2-en-indic-dist-200M)
- **Discussion:** [1](https://huggingface.co/facebook/nllb-200-distilled-600M/discussions/43)
- **Popularity:** 106 Hugging Face likes · 352,834 recent downloads · licence on record: mit

### LFM2-350M-ENJP-MT

**neural-model** · by Liquid AI · 0.35B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: LFM Open License (custom; check commercial terms) · released 2025-09 · maintained

- **What it does:** A tiny English-Japanese translator from the LFM2 family; a sibling Korean-English build was strong in one 2026 CPU test.
- **Good at:** Fast on CPU and phones for one language pair.
- **Weak at:** Single pair; custom licence flagged in one developer's review.
- **What people say:** A developer benchmark rated the LFM2 Korean-English GGUF as strong and fast on CPU, with licence review the main open issue.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2-350M-ENJP-MT)
- **Family** (as declared on Hugging Face): fine-tuned from [LFM2-350M / LFM2-700M](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#lfm2-350m--lfm2-700m)
- **Discussion:** [1](https://github.com/kargnas/cctrans/blob/main/docs/local-translation-benchmark-2026.md)
- **Popularity:** 99 Hugging Face likes · 695 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Based on the LFM2-350M model, this checkpoint has been fine-tuned for near real-time bi-directional Japanese/English translation of short-to-medium inputs.” [source](https://huggingface.co/LiquidAI/LFM2-350M-ENJP-MT)

### LibreTranslate

**tool-app** · by LibreTranslate community · n/a (Argos models behind a server) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2021 · active

- **What it does:** A self-hosted translation API and web UI built on Argos Translate, with a Swagger interface and Docker deployment.
- **Good at:** Drop-in self-hosted API with a recognisable interface.
- **Weak at:** AGPL; underlying model quality; single-word translations can be wrong or gibberish.
- **What people say:** HN users report wrong or gibberish single-word output and variance from tiny input changes (a one-letter change in a name dropped a clause), but others call it irreplaceable for self-hosting.
- **Links:** [Repo](https://github.com/LibreTranslate/LibreTranslate) · [Home](https://libretranslate.com)
- **Discussion:** [1](https://news.ycombinator.com/item?id=26048800) · [2](https://news.ycombinator.com/item?id=37849744)
- **Popularity:** 17,906 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/LibreTranslate/LibreTranslate/issues/344) · [2](https://news.ycombinator.com/item?id=47322742) · [3](https://news.ycombinator.com/item?id=46050158)

### MADLAD-400 (3B, 7B, 10B MT)

**neural-model** · by Google Research · 2.9B / 8.3B / 10.7B params · needs about 1.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023-11 · maintained

- **What it does:** T5-based translation into more than 400 languages with target-language tokens like <2pt>; a 4-bit GGUF of the 3B is about 1.65 GB.
- **Good at:** Language breadth with a commercial-friendly licence.
- **Weak at:** General-domain only, not assessed for production by the authors; quality varies by language; web-crawl data can cause toxic output; MLX and Swift loading failed in one developer test.
- **What people say:** Licence guides recommend it as the commercially safe counterpart to NLLB. A Hub thread asks for licence clarification on offline commercial redistribution, and a 2026 test could not get it running on MLX or Swift.
- **Links:** [Hugging Face](https://huggingface.co/google/madlad400-3b-mt)
- **Discussion:** [1](https://huggingface.co/google/madlad400-3b-mt/discussions/16) · [2](https://www.smartling.com/questions/open-source-translation-llms) · [3](https://github.com/kargnas/cctrans/blob/main/docs/local-translation-benchmark-2026.md)
- **Popularity:** 234 Hugging Face likes · 260,271 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40133979) · [2](https://news.ycombinator.com/item?id=38717319) · [3](https://news.ycombinator.com/item?id=44380230)

### MADLAD-400 10B MT (bf16)

**neural-model** · by Google · 10.7B params · needs about 21 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2023-11 · maintained

- **What it does:** T5-style translation model covering 400+ languages including rare ones.
- **Good at:** Rare-language coverage.
- **Weak at:** Older; bf16 is 21 GB, quantised GGUF exists (cstr) but smaller.
- **What people say:** Users ask how to run the published GGUF files with llama.cpp, and one reply says the files lacked required metadata and that converting and quantizing the model locally worked. Users also ask how to set the source and target languages, and a reply says only the target is set, through a leading token, with no source-language option.
- **Links:** [Hugging Face](https://huggingface.co/google/madlad400-10b-mt)
- **Discussion:** [1](https://huggingface.co/google/madlad400-10b-mt/discussions/3) · [2](https://huggingface.co/google/madlad400-10b-mt/discussions/2)
- **Popularity:** 138 Hugging Face likes · 5,640 recent downloads · licence on record: apache-2.0

### MiniTranslator-2B

**neural-model** · by Caldalis · about 3B (MiniCPM5-2B base) params · needs about 1.6 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A 22-language translator fine-tuned from MiniCPM5-2B with GGUF builds (Q4_K_M 1.56 GB). Disable thinking or it may emit a think block first.
- **Good at:** Tiny and permissive.
- **Weak at:** Thinking-mode leakage unless disabled; evaluation lives in the author's repo, not the card.
- **Research note (no link, unverified):** Included for how quickly small translation fine-tunes now appear.
- **Links:** [Hugging Face](https://huggingface.co/Caldalis/MiniTranslator-2B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Caldalis/MiniTranslator-2B](https://huggingface.co/Caldalis/MiniTranslator-2B)
- **Popularity:** 52 Hugging Face likes · 3,435 recent downloads · licence on record: apache-2.0

### NLLB-200 (distilled 600M, 1.3B, 3.3B)

**neural-model** · by Meta AI · 0.6B / 1.3B / 3.3B params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: CC-BY-NC-4.0 (non-commercial; code MIT) · released 2022-07 · maintained

- **What it does:** Many-to-many translation among 200 languages including many low-resource ones, runnable on CPU through CTranslate2 int8.
- **Good at:** Breadth: one model for 200 languages; Hub users single out Indian languages as a strength.
- **Weak at:** Non-commercial licence; short inputs can be imprecise; output can read awkwardly; no new release since the 2022 launch apart from card updates.
- **What people say:** HN debated whether CC-BY-NC counts as open source; a developer of an offline translator app was told to switch to Opus-MT to avoid a licence problem and conceded NLLB is imprecise on short inputs. Hub users praise it for Indian languages but ask how to deploy it in production given the licence.
- **Links:** [Hugging Face](https://huggingface.co/facebook/nllb-200-distilled-600M) · [Repo](https://github.com/facebookresearch/fairseq/tree/nllb)
- **Discussion:** [1](https://news.ycombinator.com/item?id=32001751) · [2](https://news.ycombinator.com/item?id=40722317) · [3](https://huggingface.co/facebook/nllb-200-distilled-600M/discussions/43)
- **Popularity:** 32,207 GitHub stars · 1,013 Hugging Face likes · 621,249 recent downloads · licence on record: cc-by-nc-4.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Primary intended uses: NLLB-200 is a machine translation model primarily intended for research in machine translation, - especially for low-resource languages.” [source](https://huggingface.co/facebook/nllb-200-distilled-600M)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Out-of-scope use cases: NLLB-200 is a research model and is not released for production deployment.” “NLLB-200 is trained on general domain text data and is not intended to be used with domain specific texts, such as medical domain or legal domain.” “The model is not intended to be used for document translation.” [source](https://huggingface.co/facebook/nllb-200-distilled-600M)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48903099) · [2](https://news.ycombinator.com/item?id=44384757) · [3](https://news.ycombinator.com/item?id=49286971)

### Opus-MT (Marian models per language pair)

**neural-model** · by Helsinki-NLP · about 75M per pair params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, browser, phone · licence: Apache-2.0 or CC-BY-4.0 depending on the pair · released 2020 · maintained

- **What it does:** Hundreds of small Marian transformer models, one per language pair or multilingual group, trained on OPUS data; with many CTranslate2 and ONNX conversions in circulation.
- **Good at:** Tiny, fast, commercial-friendly for popular pairs; easy to batch.
- **Weak at:** Quality is very uneven by pair; weak on short or unusual inputs; the transformers translation pipeline broke in v5 so load the model directly.
- **What people say:** A 2026 developer test found several Opus-MT conversions (ONNX, CTranslate2, int8) produced unusable output for English-Korean; licence guides still recommend it for fixed pairs because it is truly open. Newer QuickMT models aim to beat it.
- **Links:** [Hugging Face](https://huggingface.co/Helsinki-NLP/opus-mt-mul-en) · [Repo](https://github.com/Helsinki-NLP/Opus-MT)
- **Discussion:** [1](https://github.com/kargnas/cctrans/blob/main/docs/local-translation-benchmark-2026.md) · [2](https://news.ycombinator.com/item?id=40722317)
- **Popularity:** 882 GitHub stars · 89 Hugging Face likes · 67,894 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=25995828) · [2](https://github.com/Helsinki-NLP/Opus-MT/issues/65) · [3](https://github.com/Helsinki-NLP/Opus-MT/issues/44) · [4](https://github.com/Helsinki-NLP/Opus-MT/issues/20) · [5](https://github.com/Helsinki-NLP/Opus-MT/issues/14) · [6](https://github.com/Helsinki-NLP/Opus-MT/issues/30)

### PLaMo-3-translate (0.8B, 2B, 8B)

**neural-model** · by Preferred Networks (with NICT) · 0.8B / 2B / 8B (31B also exists) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: PLaMo Community License (free for personal, non-commercial and academic use; commercial use needs registration under a revenue threshold, otherwise a separate agreement) · released 2026-10 · active

- **What it does:** Translation-specialised models for 53 languages with emphasis on Japanese, with BF16, FP8, 4-bit, GGUF and MLX builds; the 2B Q4_K_M GGUF is 1.8 GB.
- **Good at:** Japanese-English quality at small sizes; many runtimes.
- **Weak at:** Custom licence; 32K-token window; small sizes less proven.
- **Research note (no link, unverified):** Downloads show quick uptake of the GGUF builds.
- **Links:** [Hugging Face](https://huggingface.co/pfnet/plamo-3-translate-2b-GGUF)
- **Family** (as declared on Hugging Face): quantized from [pfnet/plamo-3-translate-2b](https://huggingface.co/pfnet/plamo-3-translate-2b)
- **Popularity:** 35 Hugging Face likes · 97,429 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “PLaMo 3 Translate 2B supports translation among 53 languages (see Supported Languages).” [source](https://huggingface.co/pfnet/plamo-3-translate-2b-GGUF)

### QuickMT

**neural-model** · by quickmt project · small per-pair models (CTranslate2) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (code); CC-BY-4.0 models · released 2025-02 · active

- **What it does:** A fast NMT system with per-pair models on the Hub (en-ru, en-zh, en-ko, ja-en and more), trained with eole, run with CTranslate2, with a REST server, language detection and automatic downloads.
- **Good at:** Very fast and light; aims to beat Opus-MT while staying permissive.
- **Weak at:** Tiny project; it failed on an isolated short word in one test, so risky for UI strings.
- **What people say:** A 2026 developer shootout rated the en-ko model medium-high on sentences, very fast and light, but flagged the short-word failure.
- **Links:** [Hugging Face](https://huggingface.co/quickmt/quickmt-en-ko) · [Repo](https://github.com/quickmt/quickmt)
- **Discussion:** [1](https://github.com/kargnas/cctrans/blob/main/docs/local-translation-benchmark-2026.md)
- **Popularity:** 17 GitHub stars · 1 Hugging Face likes · 366 recent downloads · licence on record: cc-by-4.0
- **Discussions that name it:** [1](https://github.com/quickmt/quickmt/issues/21) · [2](https://github.com/quickmt/quickmt/issues/18)

### Riva-Translate-4B-Instruct (v1, v1.1, v2)

**neural-model** · by NVIDIA · 4.2B (Mistral-NeMo-derived) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: NVIDIA Open Model License (card also cites Apache-2.0) · released 2025-06 (v2 trained Nov 2025 to May 2026) · active

- **What it does:** NVIDIA's translation-tuned 4B LLM covering English plus 36 languages in both directions, sentence and document level; language pair is chosen with a tag in the system prompt. GGUF community builds exist.
- **Good at:** Document-level translation from a 4B model; runs with Transformers or vLLM; quantized GGUFs fit about 3 GB.
- **Weak at:** Quality varies by language pair (the card shows Arabic and Thai from English as weakest); grammar and meaning errors possible; NVIDIA licence terms.
- **Research note (no link, unverified):** Hub shows about 8.7k downloads and 25 likes on v2, plus community GGUF builds with thousands of downloads. The card says results vary by domain and noise.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Riva-Translate-4B-Instruct-v2)
- **Family** (as declared on Hugging Face): fine-tuned from [nvidia/Mistral-NeMo-12B-Base](https://huggingface.co/nvidia/Mistral-NeMo-12B-Base)
- **Popularity:** 25 Hugging Face likes · 2,675 recent downloads

### RTranslator

**tool-app** · by niedev · NLLB plus Whisper under the hood params · needs about 2 GB of memory (estimate) · runs on phone · licence: Apache-2.0 (code); NLLB models inside are non-commercial · released 2024 · active

- **What it does:** An open-source Android app for offline conversation and text translation using NLLB and Whisper.
- **Good at:** Offline real-time interpreting on a phone.
- **Weak at:** NLLB licence limits reuse; short utterances can come out wrong.
- **What people say:** In its Show HN thread a user reported 'Bonjour' translated oddly and licence questions led the author to relabel the project 'almost open source'.
- **Links:** [Repo](https://github.com/niedev/RTranslator)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40722317)
- **Popularity:** 10,753 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “If conversation mode is useful for having a long conversation with someone, this mode instead is designed for quick conversations, such as asking for information on the street or talking to a shop assistant.” [source](https://github.com/niedev/RTranslator)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41947829) · [2](https://news.ycombinator.com/item?id=40730722) · [3](https://github.com/niedev/RTranslator/issues/8) · [4](https://github.com/niedev/RTranslator/issues/28)

### SeamlessM4T v2 large

**neural-model** · by Meta · 2.3B params · needs about 4.6 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-4.0 (non-commercial) · released 2023-11 · maintained

- **What it does:** A multitask model covering text-to-text translation plus speech-to-text, speech-to-speech and ASR across roughly 100 languages. Useful when the same model must cover text and audio input.
- **Good at:** One model for text and speech translation; very wide language coverage.
- **Weak at:** Non-commercial licence; heavier than NLLB distilled for text-only work; fp16 needs ~5 GB.
- **What people say:** One commenter points to SeamlessM4T v2 large as a counterexample to the claim that no open-source audio-to-audio models exist. They note it isn't general purpose like GPT-4o, but still see it as pretty useful for translation.
- **Links:** [Hugging Face](https://huggingface.co/facebook/seamless-m4t-v2-large) · [Paper](https://arxiv.org/abs/2312.05187)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40752351)
- **Popularity:** 1,032 Hugging Face likes · 440,569 recent downloads · licence on record: cc-by-nc-4.0

### Seed-X (Instruct and PPO 7B)

**neural-model** · by ByteDance Seed · 7.5B params · needs about 4.7 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: custom (listed as 'other' on the Hub; read the model card) · released 2025-07 · maintained

- **What it does:** A 7B translation LLM family with GGUF community quantisations.
- **Good at:** Large-model-like translation at 7B.
- **Weak at:** Custom licence terms; heavier than 2B options.
- **Research note (no link, unverified):** Liked on the Hub (hundreds of likes).
- **Links:** [Hugging Face](https://huggingface.co/ByteDance-Seed/Seed-X-PPO-7B)
- **Popularity:** 302 Hugging Face likes · 709 recent downloads · licence on record: other

### Tower-Plus (2B, 9B)

**neural-model** · by Unbabel · 2.6B / 9.2B (Gemma 2) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2025-06 · maintained

- **What it does:** Unbabel's translation-focused Gemma 2 fine-tunes for 22 languages, successors to TowerInstruct, aimed at translation plus instruction following.
- **Good at:** Translation tuned with post-editing in mind; 2B size runs on CPU.
- **Weak at:** Non-commercial licence; 22 languages only.
- **Research note (no link, unverified):** Hub shows 122k downloads on 9B, 39k on 2B.
- **Links:** [Hugging Face](https://huggingface.co/Unbabel/Tower-Plus-9B) · [Paper](https://arxiv.org/abs/2506.17080)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-2-9b](https://huggingface.co/google/gemma-2-9b)
- **Popularity:** 43 Hugging Face likes · 8,413 recent downloads · licence on record: cc-by-nc-sa-4.0

### TranslateGemma (4B, 12B)

**neural-model** · by Google · 4B / 12B / 27B (27B exceeds 16 GB comfortably) params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu, browser · licence: Gemma Terms of Use (gated: log in and accept) · released 2026-01 · active

- **What it does:** Gemma 3 fine-tuned for translation across 55 languages with a strict chat template (ISO language codes), plus image-text translation; runs in the browser on WebGPU via Transformers.js.
- **Good at:** Strongest first-party small translator; image translation; many GGUF and MLX builds.
- **Weak at:** 2K-token context; every request needs source and target codes; Gemma licence and gating; one tester found the MLX build heavy and slow to load and it mistranslated a short word.
- **What people say:** HN reactions: a fully offline Google Translate, but one reader wished it had T5Gemma-style fine-tuning support and another disliked having to know the ISO source language code. A developer's local shootout rejected it as too heavy.
- **Links:** [Hugging Face](https://huggingface.co/google/translategemma-4b-it) · [Home](https://blog.google/innovation-and-ai/technology/developers-tools/translategemma/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46679430) · [2](https://news.ycombinator.com/item?id=46637252) · [3](https://github.com/kargnas/cctrans/blob/main/docs/local-translation-benchmark-2026.md)
- **Popularity:** 932 Hugging Face likes · 10,293 recent downloads · licence on record: gemma
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49311345) · [2](https://news.ycombinator.com/item?id=47851124) · [3](https://news.ycombinator.com/item?id=47585755)

### TranslateGemma 27B-it (Q4_K_M / Q5_K_M)

**neural-model** · by Google · 27B params · needs about 18 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Gemma · released 2026-01 · active

- **What it does:** Gemma 3 fine-tuned for translation across about 55 languages; accepts images so it can translate text inside pictures.
- **Good at:** Highest-quality open translation that fits 24 GB; image text translation.
- **Weak at:** Needs its specific prompt format; larger than Hy-MT2 7B.
- **What people say:** Users ask which languages are supported, and maintainers point to the chat template file for the list. Requests recur for an FP8 build for vLLM and for smaller MoE or E3B variants. One user asks for a step-by-step way to run it with mlx-lm on a Mac, and a reply describes the required single-message template format.
- **Links:** [Hugging Face](https://huggingface.co/google/translategemma-27b-it)
- **Family** (as declared on Hugging Face): others here built on it: [TranslateGemma 27B-it (Q4_K_M)](../long-tail-domains/subtitle-translation-and-matching.md#translategemma-27b-it-q4_k_m)
- **Discussion:** [1](https://huggingface.co/google/translategemma-27b-it/discussions/1) · [2](https://huggingface.co/google/translategemma-27b-it/discussions/5) · [3](https://huggingface.co/google/translategemma-27b-it/discussions/4) · [4](https://huggingface.co/google/translategemma-27b-it/discussions/7)
- **Popularity:** 415 Hugging Face likes · 4,724 recent downloads · licence on record: gemma

### Wren-Translate-270M-6L

**neural-model** · by ELEJOAI · 270M (T5Gemma 2, 18-layer encoder, 6-layer decoder) params · needs about 0.2 GB of memory (estimate) · runs on phone, cpu, apple · licence: wren-non-commercial-gemma (non-commercial; commercial use needs written licence; Gemma terms apply) · released 2026-12 · active

- **What it does:** On-device translation across 70 languages with a built-in hallucination and omission self-check that adds no weights; the mobile INT8 pack is about 187 MB.
- **Good at:** Very small phone-ready translator with a self-check.
- **Weak at:** Non-commercial licence; the card shows it behind NLLB-3.3B on some directions and behind Hy-MT2 7B; a 12-layer variant is still in training.
- **Research note (no link, unverified):** Hub shows 0 downloads (published 2026-12-02). Watch only.
- **Links:** [Hugging Face](https://huggingface.co/ELEJOAI/Wren-Translate-270M-6L)
- **Family** (as declared on Hugging Face): fine-tuned from [google/t5gemma-2-270m-270m](https://huggingface.co/google/t5gemma-2-270m-270m)
- **Popularity:** 1 Hugging Face likes · 27 recent downloads · licence on record: other

### Hunyuan-MT-7B

**neural-model** · by Tencent · 7B params · needs about 19.3 GB of memory (estimate) · runs on nvidia, cpu · licence: Tencent Hunyuan Community License. Excludes the European Union, the United Kingdom and South Korea. · released 2025-08 · superseded

- **What it does:** A translation model from Tencent that covers mutual translation among 33 languages, including five ethnic minority languages of China. It is the first release of the Hunyuan-MT line.
- **Good at:** Broad multilingual coverage in a single 7B model, as described on its model card.
- **Weak at:** Licence excludes several regions. Newer releases in the same Tencent line (HY-MT1.5 and later) supersede it, so new projects should start from those.
- **What people say:** One thread reports a GGUF conversion failure with llama.cpp, an assertion about RoPE scaling, which was resolved after the maintainers updated max_position_embeddings in config.json. Users also complain that the license excludes people in the EU, and ask for ONNX weights, which a commenter answered with an export script.
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hunyuan-MT-7B) · [Home](https://hunyuan.tencent.com)
- **Discussion:** [1](https://huggingface.co/tencent/Hunyuan-MT-7B/discussions/1) · [2](https://huggingface.co/tencent/Hunyuan-MT-7B/discussions/3) · [3](https://huggingface.co/tencent/Hunyuan-MT-7B/discussions/5)

### HY-MT1.5 (1.8B, 7B)

**neural-model** · by Tencent Hunyuan · 1.8B / 7B params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: not stated on the model card (check the repository licence file; Tencent models often carry territorial limits) · released 2025-12 · superseded

- **What it does:** The first public Hunyuan MT pair, with GGUF builds (1.8B Q4_K_M is about 1.1 GB) covering 33 languages plus dialects.
- **Good at:** Small enough for a phone; widely downloaded as GGUF.
- **Weak at:** Licence not stated on the card; weaker terminology than Hy-MT2 in one developer test.
- **What people say:** One tester found the HY-MT1.5 MLX build worked but had weaker terminology than its successor.
- **Links:** [Hugging Face](https://huggingface.co/tencent/HY-MT1.5-1.8B-GGUF) · [Paper](https://arxiv.org/html/2512.24092v1)
- **Discussion:** [1](https://github.com/kargnas/cctrans/blob/main/docs/local-translation-benchmark-2026.md)
- **Popularity:** 116 Hugging Face likes · 299,696 recent downloads
- **When to use it, from the project's page** (picked by a model, not rewritten): “Both models focus on supporting mutual translation across 33 languages and incorporating 5 ethnic and dialect variations.” “HY-MT1.5-1.8B supports deployment on edge devices and real-time translation scenarios, offering broad applicability.” [source](https://huggingface.co/tencent/HY-MT1.5-1.8B-GGUF)

### M2M100 (418M, 1.2B) and SMaLL-100

**neural-model** · by Meta AI / Alireza Mohammadshahi · 418M / 1.2B / SMaLL-100 333M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: MIT · released 2020 · superseded

- **What it does:** Many-to-many translation across 100 languages without pivoting through English; SMaLL-100 is a compact distilled version aimed at low-resource languages with ONNX and CoreML conversions.
- **Good at:** MIT licence and direct non-English pairs.
- **Weak at:** Superseded by NLLB and MADLAD for quality; large for what it gives.
- **What people say:** A long-running HN comparison of NLLB, M2M100 and Opus-MT exists; most newer guidance prefers NLLB, MADLAD or the LLM translators.
- **Links:** [Hugging Face](https://huggingface.co/facebook/m2m100_418M)
- **Discussion:** [1](https://news.ycombinator.com/item?id=32307750)
- **Popularity:** 356 Hugging Face likes · 209,970 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “M2M100 is a multilingual encoder-decoder (seq-to-seq) model trained for Many-to-Many multilingual translation.” [source](https://huggingface.co/facebook/m2m100_418M)

### mBART-50 many-to-many

**neural-model** · by Meta · 611M params · needs about 1.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: not shown in Hub metadata (check repo) · released 2020 · superseded

- **What it does:** A 50-language multilingual seq2seq translation model; mostly superseded by NLLB and LLM translators but still downloaded in huge volume as a fine-tuning base.
- **Good at:** Easy to fine-tune; small.
- **Weak at:** Dated quality; language-pair coverage limited versus NLLB.
- **Research note (no link, unverified):** Hub shows about 9.5M downloads and 412 likes.
- **Links:** [Hugging Face](https://huggingface.co/facebook/mbart-large-50-many-to-many-mmt) · [Paper](https://arxiv.org/abs/2008.00401)
- **Popularity:** 412 Hugging Face likes · 280,449 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “The model can translate directly between any pair of 50 languages.” [source](https://huggingface.co/facebook/mbart-large-50-many-to-many-mmt)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model can translate directly between any pair of 50 languages.” [source](https://huggingface.co/facebook/mbart-large-50-many-to-many-mmt)

### TowerInstruct-7B-v0.2

**neural-model** · by Unbabel · 6.7B params · needs about 4.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: CC-BY-NC-4.0 (non-commercial) · released 2024-02 · stale

- **What it does:** A translation-specialised Mistral-7B variant covering ten languages and several translation-related tasks (post-editing, named-entity recognition, grammar correction).
- **Good at:** Multi-task translation workflows.
- **Weak at:** Non-commercial licence; superseded by newer open translators.
- **What people say:** Cited in licence guides as a non-commercial trap alongside NLLB.
- **Links:** [Hugging Face](https://huggingface.co/Unbabel/TowerInstruct-7B-v0.2)
- **Discussion:** [1](https://www.smartling.com/questions/open-source-translation-llms)
- **Popularity:** 40 Hugging Face likes · 1,315 recent downloads · licence on record: cc-by-nc-4.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model is trained to handle several translation-related tasks, such as general machine translation (e.g., sentence- and paragraph/document-level translation, terminology-aware translation, context-aware translation), automatic post edition, named-entity recognition, gramatical error correction, and paraphrase generation.” [source](https://huggingface.co/Unbabel/TowerInstruct-7B-v0.2)

## Where to watch

- tencent, google, IndexTeam, pfnet on the Hub for translation LLMs
- CTranslate2 and llama.cpp translation support
- WMT shared-task papers (translation quality)
- kargnas/cctrans-style local benchmarks
- mozilla/translations model releases
