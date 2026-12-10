# Document OCR and parsing (small VLMs)

*Family: [Documents & text](README.md) · 50 entries · maturity: moving-fast · researched 2026-12-02*

Turns a page image or PDF into structured text (Markdown, HTML tables, LaTeX math, sometimes JSON with boxes and reading order) using one compact vision-language model instead of a chain of separate OCR tools.

**Uses:** PDF to Markdown for RAG ingestion; digitising scanned books, contracts and forms; extracting tables and formulas from scientific papers; cleaning training data from PDFs; local replacement for cloud document-AI APIs

## State of play

This is the fastest-moving category in the catalog: since late 2025 almost every month brings a new sub-5B open model that reads whole pages. The 0.8B to 1.3B tier (PaddleOCR-VL, GLM-OCR, MiniCPM-OCR, Xiaomi-OCR-0, OvisOCR3, MinerU2.5-Pro, LightOnOCR) now runs on a 6 GB GPU or via GGUF on a laptop and covers tables, formulas and multi-column layout; the 3B to 5B tier (Unlimited-OCR, DeepSeek-OCR-2, dots.mocr, Chandra 2, OCRia-1) buys more robustness on messy scans, handwriting and charts. Two design families compete: single-pass models that emit the whole page, and two-stage models that run a layout detector first and then recognise each region in parallel (GLM-OCR, PaddleOCR-VL, MinerU). Practitioners repeat the same cautions: VLM OCR can hallucinate or loop on odd pages, footnotes and marginalia are often dropped, and non-Latin screenshots outside tidy A4 pages still fail, so many people keep a classic engine or a second model as a cross-check. Licences vary a lot (MIT and Apache for most, OpenRAIL-style revenue limits for Datalab models, AGPL for older MinerU weights, non-commercial for Jina), so check before shipping. Public leaderboards are crowded with vendor-run numbers and people say they are hard to trust.

## What's still missing

No open model yet reliably handles footnotes, margin notes and marks like underlines or circles; non-Latin screenshots outside clean pages (Korean, Urdu nastaliq) remain weak; and independent head-to-head evaluation is poor because most numbers come from the model makers.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Chandra OCR 2](#chandra-ocr-2) | neural-model | 5 GB | ≤16 GB | nvidia, apple | OpenRAIL-M style (modified); free for research, personal use and organisations under a revenue and funding threshold, not for competing with Datalab's API | active |
| [DeepSeek-OCR-2](#deepseek-ocr-2) | neural-model | 4 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | maintained |
| [Docling](#docling) | library | 3 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [Dolphin-v2](#dolphin-v2) | neural-model | 9 GB | ≤16 GB | nvidia | Qwen Research License Agreement (LICENSE file in the repository; research and non-commercial terms). No licence field on the model card. | active |
| [dots.mocr](#dotsmocr) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu | MIT | active |
| [Falcon-OCR](#falcon-ocr) | neural-model | 1.3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [FireRed-OCR](#firered-ocr) | neural-model | 2.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Gemma 3 27B-it QAT (Q4_0 / Q5_K_M)](#gemma-3-27b-it-qat-q4_0--q5_k_m) | neural-model | 19 GB | 32 GB class | nvidia, apple, amd, cpu | Gemma | active |
| [GLM-OCR](#glm-ocr) | neural-model | 1.5 GB | ≤16 GB | nvidia, amd, apple, cpu, browser | MIT | active |
| [Granite Docling V2 (500M and 2B)](#granite-docling-v2-500m-and-2b) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Granite-Docling-258M](#granite-docling-258m) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | maintained |
| [HunyuanOCR-1.5](#hunyuanocr-15) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu, npu | Tencent Hunyuan Community License (excludes the EU, UK and South Korea) | active |
| [Infinity-Parser2-Flash](#infinity-parser2-flash) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [InternVL3.5-38B (Q4_K_M)](#internvl35-38b-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Jina-OCR-v1](#jina-ocr-v1) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-4.0 (non-commercial) | active |
| [LightOnOCR-2-1B](#lightonocr-2-1b) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [LightOnOCR-3](#lightonocr-3) | neural-model | 1.5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [Marker](#marker) | library | 4 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 code; model weights under Datalab's OpenRAIL-M style terms | active |
| [MarkItDown](#markitdown) | library | 0.3 GB | ≤16 GB | cpu | MIT | active |
| [MinerU (toolkit)](#mineru-toolkit) | tool-app | 4 GB | ≤16 GB | nvidia, cpu, apple, npu | MinerU Open Source License (Apache-based with extra terms) | active |
| [MinerU2.5-Pro](#mineru25-pro) | neural-model | 2.5 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 (weights; the MinerU toolkit has its own extra terms) | active |
| [MiniCPM-OCR Jev](#minicpm-ocr-jev) | neural-model | 2.5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [MiniCPM-OCR-1.0](#minicpm-ocr-10) | neural-model | 1.5 GB | ≤16 GB | nvidia, apple, cpu, phone | Apache-2.0 | active |
| [Mistral Small 3.2 24B Instruct (Q8_0)](#mistral-small-32-24b-instruct-q8_0) | neural-model | 27 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [MonkeyOCR v2](#monkeyocr-v2) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [Nanonets-OCR2-3B](#nanonets-ocr2-3b) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | none stated on the model card | maintained |
| [Nemotron OCR v2](#nemotron-ocr-v2) | neural-model | 2 GB | ≤16 GB | nvidia | NVIDIA Open Model License | active |
| [Nemotron-3.5-Parse](#nemotron-35-parse) | neural-model | 2 GB | ≤16 GB | nvidia | OpenMDW-1.1 | active |
| [NVIDIA Nemotron Nano 12B v2 VL (BF16)](#nvidia-nemotron-nano-12b-v2-vl-bf16) | neural-model | 25 GB | 32 GB class | nvidia, apple | NVIDIA Open Model License | active |
| [OCRFlux-3B](#ocrflux-3b) | neural-model | 8 GB | ≤16 GB | nvidia | qwen-research (non-commercial; inherited from Qwen2.5-VL-3B) | maintained |
| [OCRia-1](#ocria-1) | neural-model | 4.5 GB | ≤16 GB | nvidia, apple, cpu | OCRia-1 licence (free for research, personal use and small organisations; commercial licence needed above thresholds or for competing parsing products) | active |
| [olmOCR-2-7B](#olmocr-2-7b) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [OpenThai2.2-OCR-Markdown](#openthai22-ocr-markdown) | neural-model | 1.5 GB | ≤16 GB | nvidia, apple | OpenMDW License v1.1 (derivative of Nemotron 3.5 Parse); tokenizer MIT | active |
| [OvisOCR3](#ovisocr3) | neural-model | 1.2 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [PaddleOCR-VL-1.6](#paddleocr-vl-16) | neural-model | 1.5 GB | ≤16 GB | nvidia, amd, apple, cpu, npu | Apache-2.0 | active |
| [Qianfan-OCR](#qianfan-ocr) | neural-model | 5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Qwen3-VL-30B-A3B-Instruct (Q4_K_M)](#qwen3-vl-30b-a3b-instruct-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3-VL-32B-Instruct (Q4_K_M)](#qwen3-vl-32b-instruct-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Surya OCR 2.5](#surya-ocr-25) | neural-model | 1.5 GB | ≤16 GB | nvidia, apple, cpu | OpenRAIL-M style (modified); code Apache-2.0 | active |
| [Typhoon OCR 2](#typhoon-ocr-2) | neural-model | 1.2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [Unlimited-OCR](#unlimited-ocr) | neural-model | 4 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT | maintained |
| [Unlimited-OCR-2](#unlimited-ocr-2) | neural-model | 4 GB | ≤16 GB | nvidia, cpu, apple | MIT | active |
| [Xiaomi-OCR-0](#xiaomi-ocr-0) | neural-model | 1.2 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [DeepSeek-OCR](#deepseek-ocr) | neural-model | 4 GB | ≤16 GB | nvidia, cpu, apple | MIT | superseded |
| [dots.ocr](#dotsocr) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu | MIT | superseded |
| [GOT-OCR2.0](#got-ocr20) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | superseded |
| [Nanonets-OCR-s](#nanonets-ocr-s) | neural-model | 8 GB | ≤16 GB | nvidia, apple, cpu | Not stated on card; base Qwen2.5-VL-3B is under the Qwen research licence, so check before commercial use | superseded |
| [Qari-OCR-0.1-VL-2B](#qari-ocr-01-vl-2b) | neural-model | 4 GB | ≤16 GB | nvidia, apple | Apache-2.0 on card, but card says it follows the Qwen2-VL terms | stale |
| [Qwen2.5-VL-32B-Instruct (Q4_K_M)](#qwen25-vl-32b-instruct-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | superseded |
| [SmolDocling-256M-preview](#smoldocling-256m-preview) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple, browser | CDLA-Permissive-2.0 | superseded |

## Entries

### Chandra OCR 2

**neural-model** · by Datalab · 5.3B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple · licence: OpenRAIL-M style (modified); free for research, personal use and organisations under a revenue and funding threshold, not for competing with Datalab's API · released 2026-03 · active

- **What it does:** Large-ish OCR VLM that outputs Markdown, HTML or JSON with layout, reconstructs forms and checkboxes, handles handwriting, math and tables, and describes images; 90+ languages.
- **Good at:** Handwriting, degraded scans, forms and long-tail languages; run with vLLM or Transformers via the chandra CLI.
- **Weak at:** Heaviest in the common shortlist (about 10.6 GB in BF16); licence limits for larger companies.
- **What people say:** HN users who tested many open and hosted models called it the most accurate on layouts, tables, handwriting and formulas, with GLM-OCR as the faster, slightly less accurate alternative.
- **Links:** [Hugging Face](https://huggingface.co/datalab-to/chandra-ocr-2) · [Repo](https://github.com/datalab-to/chandra)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49421088) · [2](https://news.ycombinator.com/item?id=47370066)
- **Popularity:** 12,791 GitHub stars · 611 Hugging Face likes · 1,096,875 recent downloads · licence on record: openrail

### DeepSeek-OCR-2

**neural-model** · by DeepSeek · 3.4B params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2026-01 · maintained

- **What it does:** Follow-up that replaces the encoder with a causal visual flow so visual tokens follow a human-like reading order; variable token count per page.
- **Good at:** Efficient on dense scans; GGUF and MLX conversions exist; Apache licence.
- **Weak at:** No longer the outright leader; same footnote omission reported for both DeepSeek versions; Ollama and llama.cpp mainly support v1 officially.
- **What people say:** An HN tester says both DeepSeek versions skip footnotes; another commenter notes DeepSeek-OCR is no longer state of the art and points to dots and olmOCR.
- **Links:** [Hugging Face](https://huggingface.co/deepseek-ai/DeepSeek-OCR-2) · [Repo](https://github.com/deepseek-ai/DeepSeek-OCR-2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46924075) · [2](https://news.ycombinator.com/item?id=47034720)
- **Popularity:** 3,569 GitHub stars · 1,135 Hugging Face likes · 131,304 recent downloads · licence on record: apache-2.0

### Docling

**library** · by IBM Research / Docling project · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-07 · active

- **What it does:** Document conversion toolkit that chains layout, TableFormer, OCR engines and optional VLMs (Granite-Docling and others) and exports Markdown, HTML, JSON or DocTags; supports many input formats including LaTeX.
- **Good at:** Reliable tables in classic pipeline mode, rich export, permissive licence, very frequent releases, widely used in self-hosted RAG stacks.
- **Weak at:** Cyrillic text issues reported, and the default pipeline is slower than the tiny VLMs on GPU.
- **What people say:** Commonly recommended on HN for tables and self-hosted RAG; one commenter says it handles tables but fails on Cyrillic text.
- **Links:** [Repo](https://github.com/docling-project/docling) · [Paper](https://arxiv.org/pdf/2501.17887)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44266456) · [2](https://news.ycombinator.com/item?id=46087167)
- **Popularity:** 71,363 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Docling simplifies document processing by parsing diverse formats — including advanced PDF understanding — and providing seamless integrations with the generative AI ecosystem.” [source](https://github.com/docling-project/docling)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50711685) · [2](https://news.ycombinator.com/item?id=50232417) · [3](https://github.com/docling-project/docling/issues/3910)

### Dolphin-v2

**neural-model** · by ByteDance · 3.8B params · needs about 9 GB of memory (estimate) · runs on nvidia · licence: Qwen Research License Agreement (LICENSE file in the repository; research and non-commercial terms). No licence field on the model card. · released 2025-12 · active

- **What it does:** A universal document parsing vision-language model built on a Qwen2.5-VL architecture. It classifies a page as digital-born or photographed, lays out its elements, and parses text, tables, formulas and code blocks into structured output.
- **Good at:** Mixed digital and photographed pages in one model, with a two-stage layout-then-parse design; the model card lists 21 element categories, including code blocks and formulas.
- **Weak at:** Licence terms are unclear for commercial use. The model card does not report independent evaluation, and no local test was run for this entry.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance/Dolphin-v2)

### dots.mocr

**neural-model** · by dots studio (rednote-hilab) · 3.0B params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2026-03 · active

- **What it does:** Successor to dots.ocr that also converts charts, UI layouts and scientific figures straight to SVG code and keeps grounding and dialogue abilities; an svg-only variant is released too.
- **Good at:** Multilingual layout parsing with boxes and reading order; charts and diagrams to SVG; clean MIT licence; GGUF and MLX builds.
- **Weak at:** About 6 GB in BF16; flash-attention version pinning caused install pain for the original dots.ocr.
- **What people say:** A model gateway lists it next to GLM-OCR and DeepSeek-OCR-2 as the three popular ones to host. Earlier HN commenters called dots.ocr crazy good, and wished the team were as open about training as DeepSeek.
- **Links:** [Hugging Face](https://huggingface.co/dots-studio/dots.mocr) · [Repo](https://github.com/rednote-hilab/dots.mocr) · [Paper](https://arxiv.org/abs/2603.13032v1)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49365625) · [2](https://news.ycombinator.com/item?id=45640594)
- **Popularity:** 427 GitHub stars · 204 Hugging Face likes · 58,491 recent downloads · licence on record: mit

### Falcon-OCR

**neural-model** · by Technology Innovation Institute (TII) · 270M params · needs about 1.3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-02 · maintained

- **What it does:** A 270M-parameter early-fusion vision-language model for document OCR. Given a page image it outputs plain text, LaTeX for formulas or HTML for tables, and switches task by prompt.
- **Good at:** Very small footprint for a document VLM. The model card says version 1.5 (updated 2026-09) targets complex tables, handwriting and degraded or historical scans.
- **Weak at:** Multi-page and layout-heavy pages are not described on the model card. Figures come from the model card only; no local test was run for this entry.
- **What people say:** Users ask whether the Arabic variant can be run on premises under its license, and ask for fine-tuning scripts, which the maintainers say are coming. One thread from a PaddleOCR researcher asks the project to credit the PP-DocLayoutV3 layout model it builds on.
- **Links:** [Hugging Face](https://huggingface.co/tiiuae/Falcon-OCR) · [Paper](https://arxiv.org/pdf/2603.27365)
- **Discussion:** [1](https://huggingface.co/tiiuae/Falcon-OCR/discussions/17) · [2](https://huggingface.co/tiiuae/Falcon-OCR/discussions/10) · [3](https://huggingface.co/tiiuae/Falcon-OCR/discussions/11)
- **Popularity:** 180 Hugging Face likes · 5,250 recent downloads · licence on record: apache-2.0

### FireRed-OCR

**neural-model** · by FireRed Team · 2.1B (Qwen3-VL-2B fine-tune) params · needs about 2.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-02 · maintained

- **What it does:** Framework that specialises a general VLM for structural parsing, aiming to cut structural hallucination such as scrambled table rows or invented formulas.
- **Good at:** Familiar Qwen3-VL architecture, easy to evaluate and fine-tune.
- **Weak at:** Lacks the community profile of the leaders.
- **Research note (no link, unverified):** A guide lists it as an easy-to-evaluate option.
- **Links:** [Hugging Face](https://huggingface.co/FireRedTeam/FireRed-OCR)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-VL-2B-Instruct](../documents-text/document-question-answering-legacy.md#qwen3-vl-2b-instruct)
- **Popularity:** 167 Hugging Face likes · 2,707 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FireRed-OCR is a systematic framework designed to specialize general Large Vision-Language Models (LVLMs) into high-performance, pixel-precise structural document parsing experts.” [source](https://huggingface.co/FireRedTeam/FireRed-OCR)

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

### GLM-OCR

**neural-model** · by Zhipu AI (Z.ai) · 0.9B (1.3B on the Hub) params · needs about 1.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu, browser · licence: MIT · released 2026-01 · active

- **What it does:** Two-stage parser: PP-DocLayoutV3 finds regions, then a CogViT encoder with a 0.5B GLM decoder reads them in parallel; can also fill a JSON schema for key-information extraction.
- **Good at:** Best size-to-capability ratio for tables and formulas on small GPUs; many serving options (vLLM, SGLang, Ollama, GGUF, ONNX); schema-driven field extraction.
- **Weak at:** Drops footnotes and similar margin text from academic works; some images hang under vLLM with speculative decoding; weak on Korean screenshots and QR codes.
- **What people say:** On HN it is the model people suggest first to get started quickly and several run it next to Chandra. A tester says footnote extraction fails; another found Qwen3 VL better for Korean screenshots. A GitHub issue reports about 5% of requests stalling on fixed images.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/GLM-OCR) · [Repo](https://github.com/zai-org/GLM-OCR)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46924075) · [2](https://github.com/zai-org/GLM-OCR/issues/42) · [3](https://news.ycombinator.com/item?id=47370066)
- **Popularity:** 7,622 GitHub stars · 2,225 Hugging Face likes · 2,520,495 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49421088) · [2](https://news.ycombinator.com/item?id=48937089) · [3](https://news.ycombinator.com/item?id=49577756)

### Granite Docling V2 (500M and 2B)

**neural-model** · by IBM · 0.5B / 2B params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Second Granite Docling generation built on Granite 4.0 350M and 1B; emits DocLang markup with element types, positions, reading order, merged-cell tables, LaTeX formulas, code and picture captions, with extra vision tokens only where the page needs them.
- **Good at:** Structured output that Docling converts to Markdown, HTML and JSON; MLX builds exist.
- **Weak at:** Weeks old; few independent reports.
- **What people say:** Posted to HN in November 2026 with a one-line positive reaction.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-docling-v2-500m) · [Paper](https://arxiv.org/abs/2611.37727)
- **Family** (as declared on Hugging Face): fine-tuned from [Granite 4.0 (350M, H-Micro 3B)](../documents-text/summarization.md#granite-40-350m-h-micro-3b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50719796)
- **Popularity:** 173 Hugging Face likes · 4,700 recent downloads · licence on record: apache-2.0

### Granite-Docling-258M

**neural-model** · by IBM · 258M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2025-09 · maintained

- **What it does:** Tiny SigLIP2 plus Granite vision-language model that converts a page to DocTags, which Docling exports to Markdown, HTML or JSON.
- **Good at:** Smallest full-page converter; runs in browsers (ONNX), MLX and llama.cpp; native inside the Docling converter.
- **Weak at:** Quality sits below the 2026 1B-class parsers; Cyrillic and some languages fail through Docling; LM Studio integration produced shutdown errors in one issue.
- **What people say:** An HN commenter said Granite-Docling is quite far below the best and that dots-ocr and PaddleOCR were better; others use it as a small and good option that cannot do JSON.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-docling-258M) · [Repo](https://github.com/docling-project/docling)
- **Family** (as declared on Hugging Face): others here built on it: [chart-to-table-multilingual-small](../documents-text/chart-and-figure-to-data-table.md#chart-to-table-multilingual-small)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45643580) · [2](https://github.com/docling-project/docling/issues/3910)
- **Popularity:** 71,363 GitHub stars · 1,304 Hugging Face likes · 626,831 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Granite Docling is a multimodal Image-Text-to-Text model engineered for efficient document conversion.” “Granite Docling 258M builds upon the Idefics3 architecture, but introduces two key modifications: it replaces the vision encoder with siglip2-base-patch16-512 and substitutes the language model with a Granite 165M LLM.” [source](https://huggingface.co/ibm-granite/granite-docling-258M)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “However, Granite-Docling is not intended for general image understanding.” [source](https://huggingface.co/ibm-granite/granite-docling-258M)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45643298)

### HunyuanOCR-1.5

**neural-model** · by Tencent · 1.1B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu, npu · licence: Tencent Hunyuan Community License (excludes the EU, UK and South Korea) · released 2025-11 · active

- **What it does:** Lightweight OCR VLM covering page parsing, text spotting, information extraction, layout, charts, formulas and image-text translation; v1.5 adds DFlash speculative decoding for speed.
- **Good at:** Broad task coverage in about 2 GB, popular in Chinese-language workflows; GGUF builds and an RK182X NPU port exist.
- **Weak at:** Territorial restrictions in the licence rule it out for some teams.
- **What people say:** The comments are all GitHub issues, mostly about deployment trouble with vLLM: processor errors, a server crash from a tensor shape mismatch, and concurrent requests occasionally returning mixed-up text. One user found vLLM output less accurate than Transformers, saying it described the image instead of returning formatted text coordinates. Another ran the model on OmniDocBench and got metrics that differ from the paper's.
- **Links:** [Hugging Face](https://huggingface.co/tencent/HunyuanOCR) · [Repo](https://github.com/Tencent-Hunyuan/HunyuanOCR) · [Paper](https://arxiv.org/pdf/2607.04884)
- **Discussion:** [1](https://github.com/Tencent-Hunyuan/HunyuanOCR/issues/55) · [2](https://github.com/Tencent-Hunyuan/HunyuanOCR/issues/60) · [3](https://github.com/Tencent-Hunyuan/HunyuanOCR/issues/35) · [4](https://github.com/Tencent-Hunyuan/HunyuanOCR/issues/72) · [5](https://github.com/Tencent-Hunyuan/HunyuanOCR/issues/64)
- **Popularity:** 2,100 GitHub stars · 642 Hugging Face likes · 598,069 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “HunyuanOCR-1.5 is a lightweight, end-to-end OCR-specialized vision-language model.” “HunyuanOCR-1.5 adapts a speculative-decoding framework based on DFlash: a lightweight block-diffusion draft model drafts multiple candidate tokens in parallel, which are then verified by the target model in a single pass.” [source](https://huggingface.co/tencent/HunyuanOCR)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It targets a broad range of text-centric visual tasks and unifies document parsing, text spotting, information extraction, text-image translation within a single end-to-end VLM.” [source](https://huggingface.co/tencent/HunyuanOCR)

### Infinity-Parser2-Flash

**neural-model** · by infly · 2.2B params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Low-latency document parser trained on millions of parsing samples with multi-task RL; the Pro sibling is a 35B MoE and does not fit this catalog. Typhoon-OCR 2 builds on it for Thai.
- **Good at:** Speed on English and Chinese, tables, formulas and reading order.
- **Weak at:** Mainly English and Chinese; weaker on complex charts, rotated tables and fine formatting such as bold or strikethrough.
- **Research note (no link, unverified):** A guide positions it as the fast high-volume option.
- **Links:** [Hugging Face](https://huggingface.co/infly/Infinity-Parser2-Flash)
- **Family** (as declared on Hugging Face): others here built on it: [Typhoon OCR 2](../documents-text/document-ocr-and-parsing-small-vlms.md#typhoon-ocr-2)
- **Popularity:** 43 Hugging Face likes · 4,256 recent downloads · licence on record: apache-2.0

### InternVL3.5-38B (Q4_K_M)

**neural-model** · by OpenGVLab · 38B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** Large open VLM with strong document and chart handling.
- **Good at:** Charts, OCR-heavy images, multi-page reasoning.
- **Weak at:** Llama.cpp vision support lags; Q4_K_M 19.8 GB.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/bartowski/OpenGVLab_InternVL3_5-38B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [OpenGVLab/InternVL3_5-38B](https://huggingface.co/OpenGVLab/InternVL3_5-38B)
- **Popularity:** 2,094 recent downloads

### Jina-OCR-v1

**neural-model** · by Jina AI · 3.4B (about 570M active) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-4.0 (non-commercial) · released 2026-09 · active

- **What it does:** DeepSeek-OCR derivative with speculative decoding and reward-dense post-training aimed at fast parsing on small GPUs.
- **Good at:** Speed on low-budget GPUs.
- **Weak at:** Non-commercial licence blocks product use.
- **Research note (no link, unverified):** Guides flag the non-commercial licence.
- **Links:** [Hugging Face](https://huggingface.co/jinaai/jina-ocr-v1) · [Paper](https://arxiv.org/abs/2609.03181)
- **Popularity:** 209 Hugging Face likes · 915 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The model builds on DeepSeek-OCR and inherits two of its efficiency-oriented components: a DeepEncoder vision tower that represents a 1024×1024 global view with 256 visual tokens and augments it with dynamic local tiles, and a 3B-parameter mixture-of-experts decoder with approximately 570M active parameters per token.” [source](https://huggingface.co/jinaai/jina-ocr-v1)

### LightOnOCR-2-1B

**neural-model** · by LightOn · 1B params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-01 · maintained

- **What it does:** 1B Mistral3-based end-to-end OCR model for PDFs, scans, receipts, forms and multi-column pages in natural reading order; 11 languages with strong French.
- **Good at:** Low-memory general parser, runs on CUDA, MPS or CPU; easy to serve; GGUF available.
- **Weak at:** Superseded in its family by LightOnOCR-3 for grounding; needs Transformers v5.
- **What people say:** Named in the GLM-OCR HN thread as a very good small model.
- **Links:** [Hugging Face](https://huggingface.co/lightonai/LightOnOCR-2-1B)
- **Family** (as declared on Hugging Face): superseded by [LightOnOCR-3](../documents-text/document-ocr-and-parsing-small-vlms.md#lightonocr-3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46924075)
- **Popularity:** 848 Hugging Face likes · 375,665 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “LightOnOCR-2 is an efficient end-to-end 1B-parameter vision-language model for converting documents (PDFs, scans, images) into clean, naturally ordered text without relying on brittle pipelines.” [source](https://huggingface.co/lightonai/LightOnOCR-2-1B)

### LightOnOCR-3

**neural-model** · by LightOn · 0.8B / 1B / 4B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Family of end-to-end OCR VLMs (0.8B, 1B, 4B) that output text with bounding boxes and labels for visual elements, short image descriptions, and turn charts into tables.
- **Good at:** Provenance via boxes, low token use, handwriting, French and European languages; 0.8B has an official GGUF.
- **Weak at:** High-DPI pages cost thousands of image tokens; newest family so less track record.
- **What people say:** HN users singled out LightOnOCR-2-1B as a very good small model; a commenter notes LightOnOCR and similar are Qwen-VL fine-tunes with adapters.
- **Links:** [Hugging Face](https://huggingface.co/lightonai/LightOnOCR-3-4B) · [Repo](https://github.com/lightonai/LightOnOCR) · [Paper](https://arxiv.org/pdf/2601.14251)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46924075) · [2](https://news.ycombinator.com/item?id=50721018)
- **Popularity:** 95 GitHub stars · 157 Hugging Face likes · 24,777 recent downloads · licence on record: apache-2.0

### Marker

**library** · by Datalab · needs about 4 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 code; model weights under Datalab's OpenRAIL-M style terms · released 2023-10 · active

- **What it does:** Pipeline that converts PDFs, images and Office files to Markdown, JSON or HTML using Surya models for layout, OCR and tables, with optional LLM cleanup.
- **Good at:** Fast on GPU, broad format input, one of the most used PDF-to-Markdown tools.
- **Weak at:** Cyrillic text and some layouts need checking; weight licence has revenue limits.
- **What people say:** The original HN launch thread was hugely positive (hundreds of points) with requests for image extraction and other outputs; a later HN thread lists Docling, Marker and Nougat as the three tools people reach for.
- **Links:** [Repo](https://github.com/datalab-to/marker)
- **Discussion:** [1](https://news.ycombinator.com/item?id=38482007) · [2](https://news.ycombinator.com/item?id=44936870)
- **Popularity:** 41,166 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/datalab-to/marker/issues/755) · [2](https://github.com/datalab-to/marker/issues/442)

### MarkItDown

**library** · by Microsoft · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2024-12 · active

- **What it does:** Lightweight converter from Office files, PDFs, HTML and more to Markdown, using pdfminer for PDFs and optional OCR or LLM plugins.
- **Good at:** Instant, dependency-light conversion of digital (not scanned) documents.
- **Weak at:** No built-in strong OCR; reported to miss Cyrillic text because of the pdfminer base.
- **What people say:** An HN commenter found it could not read Cyrillic PDFs because of pdfminer limits.
- **Links:** [Repo](https://github.com/microsoft/markitdown)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44266456)
- **Popularity:** 199,537 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/microsoft/markitdown/pull/2538)

### MinerU (toolkit)

**tool-app** · by OpenDataLab · needs about 4 GB of memory (estimate) · runs on nvidia, cpu, apple, npu · licence: MinerU Open Source License (Apache-based with extra terms) · released 2024-07 · active

- **What it does:** End-to-end PDF and Office-document converter with CLI, API and web UI that produces Markdown or JSON; now also parses HTML, RTF, OpenDocument and OFD.
- **Good at:** Turn-key pipeline with its own models and VLM backends, good for batch ingestion and RAG.
- **Weak at:** Licence is not plain Apache or MIT; heavy dependency tree.
- **What people say:** The Show HN post drew about 60 points; GitHub issues show crashes (exit code 139) and requests for multi-GPU serving.
- **Links:** [Repo](https://github.com/opendatalab/MinerU)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41274578)
- **Popularity:** 84,665 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49298968) · [2](https://news.ycombinator.com/item?id=48670682) · [3](https://news.ycombinator.com/item?id=48133090)

### MinerU2.5-Pro

**neural-model** · by OpenDataLab (Shanghai AI Lab) · 1.2B params · needs about 2.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 (weights; the MinerU toolkit has its own extra terms) · released 2026-05 · active

- **What it does:** Coarse-to-fine parser: reads a thumbnail for layout, then recognises each region at native resolution. The Pro releases (2604, 2605) clean layout labels and improve chart and flow-chart reading; the older 2509 weights were AGPL-3.0.
- **Good at:** Long PDFs to Markdown, tables that span pages, charts; strong with Chinese documents; GGUF builds exist.
- **Weak at:** The surrounding MinerU toolkit carries commercial-use conditions at very large scale and attribution rules for online services; segfault reports on some installs.
- **What people say:** Guides list it with Tesseract and OCRmyPDF among CPU-capable choices and next to PaddleOCR-VL for long PDFs. One guide flags the older 2.5 weights' AGPL-3.0 licence as a possible blocker; the Pro line is Apache-2.0.
- **Links:** [Hugging Face](https://huggingface.co/opendatalab/MinerU2.5-Pro-2605-1.2B) · [Repo](https://github.com/opendatalab/MinerU)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41274578) · [2](https://github.com/opendatalab/MinerU/issues/5045)
- **Popularity:** 84,665 GitHub stars · 120 Hugging Face likes · 30,915 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50720906)

### MiniCPM-OCR Jev

**neural-model** · by OpenBMB · 2.2B params · needs about 2.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Not an OCR model but a correctness judge: given a region image and a candidate OCR result for text, formula or table, it returns a 0 to 1 confidence so you can auto-accept, send to review or pick the best of several engines.
- **Good at:** Quality-gating an OCR pipeline and routing hard regions to humans or a bigger model; trained from Qwen3.5-2B; GGUF and AWQ builds.
- **Weak at:** Only judges regions, you still need an OCR engine.
- **What people say:** Discussed alongside GLiNER2.5-Decide in an HN post about running a small decision model versus calling a hosted one.
- **Links:** [Hugging Face](https://huggingface.co/openbmb/MiniCPM-OCR-Jev)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.5-2B (general VLM for document QA)](../documents-text/document-question-answering-legacy.md#qwen35-2b-general-vlm-for-document-qa)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49864950)
- **Popularity:** 104 Hugging Face likes · 121,566 recent downloads · licence on record: apache-2.0

### MiniCPM-OCR-1.0

**neural-model** · by OpenBMB · 1.3B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, apple, cpu, phone · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** First OCR-specific MiniCPM model, built on MiniCPM-V-4.6, covering text, tables, formulas, charts, seals and structured extraction with DSpark decoding acceleration; an iOS app does document parsing on-device.
- **Good at:** Real-world captures (curved, skewed, photographed and recaptured pages) in Chinese and English; GGUF, vLLM, SGLang, Ollama and a Docker image.
- **Weak at:** Mostly Chinese and English; weeks old.
- **What people say:** Early GitHub issues are mostly about deployment friction: the Docker image still tries to download weights from Hugging Face at startup, SGLang support depends on an unmerged PR and fails with a weight-shape error, and users ask for a Transformers-based serving path and for help installing on older Ubuntu. Quality complaints include tables with scribbles producing extra columns, multi-number cells split into separate columns, text outside a table being pulled into it, and handwriting misreads. One user on an A100 saw the DSpark speedup over MinerU 2.5-pro come in well below the README's claim.
- **Links:** [Hugging Face](https://huggingface.co/openbmb/MiniCPM-OCR-1.0) · [Repo](https://github.com/OpenBMB/MiniCPM-OCR)
- **Family** (as declared on Hugging Face): fine-tuned from [openbmb/MiniCPM-V-4.6](https://huggingface.co/openbmb/MiniCPM-V-4.6)
- **Discussion:** [1](https://github.com/OpenBMB/MiniCPM-OCR/issues/62) · [2](https://github.com/OpenBMB/MiniCPM-OCR/issues/47) · [3](https://github.com/OpenBMB/MiniCPM-OCR/issues/40) · [4](https://github.com/OpenBMB/MiniCPM-OCR/issues/56) · [5](https://github.com/OpenBMB/MiniCPM-OCR/issues/39) · [6](https://github.com/OpenBMB/MiniCPM-OCR/issues/60)
- **Popularity:** 1,164 GitHub stars · 253 Hugging Face likes · 477,081 recent downloads · licence on record: apache-2.0

### Mistral Small 3.2 24B Instruct (Q8_0)

**neural-model** · by Mistral AI · 24B params · needs about 27 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** 24B vision-capable instruct model; Q8_0 is 25.1 GB, Q5_K_M 16.8 GB fits a 24 GB card with long context.
- **Good at:** Clean JSON/function-call output, document Q&A, summarisation.
- **Weak at:** Q8 leaves almost no context room on 32 GB.
- **What people say:** One commenter building a streaming voice pipeline says they use this model as the LLM and that it works well for their use case. Another comment says it works well as the LLM after switching from Nemotron 3.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Mistral-Small-3.2-24B-Instruct-2506-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Mistral Small 3.2 24B Instruct (vision)](../mid-size-single-job-llms/mid-size-vision-language-models.md#mistral-small-32-24b-instruct-vision)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46752256) · [2](https://news.ycombinator.com/item?id=46742667)
- **Popularity:** 201 Hugging Face likes · 87,583 recent downloads · licence on record: apache-2.0

### MonkeyOCR v2

**neural-model** · by zenosai (MonkeyOCR team) · 0.7B to 0.9B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** Compact multilingual parser (17 languages) with a 0.1B ViT and 0.6B LLM exposed through a /parse endpoint; the B model has DFlash acceleration and CPU inference was added in August.
- **Good at:** Very small, Apache licence, CLI plus FastAPI server.
- **Weak at:** Self-reported results only; little third-party testing.
- **What people say:** One thread asks whether it can be served with vLLM or SGLang, and a reply says yes, after registering the model with the server.
- **Links:** [Hugging Face](https://huggingface.co/zenosai/MonkeyOCRv2-B-Parsing)
- **Discussion:** [1](https://huggingface.co/zenosai/MonkeyOCRv2-B-Parsing/discussions/4)
- **Popularity:** 21 Hugging Face likes · 47,950 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “The current release has been evaluated on document parsing, document understanding, text recognition, formula recognition, text detection, document tampering detection, and overlapping-text segmentation.” “Beyond these evaluated tasks, the encoder may also be useful for text-rich scenarios such as scientific papers, historical documents, medical reports, charts and tables, and remote-sensing maps or reports.” [source](https://huggingface.co/zenosai/MonkeyOCRv2-B-Parsing)

### Nanonets-OCR2-3B

**neural-model** · by Nanonets · 3.8B (Qwen2.5-VL-3B fine-tune) params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: none stated on the model card · released 2025-10 · maintained

- **What it does:** Image-to-Markdown model with semantic tags for equations, tables, signatures, watermarks, checkboxes and image descriptions, built to feed LLMs.
- **Good at:** Signatures, watermarks, checkboxes, handwriting and semantic tagging for downstream LLMs; can be tuned to emit JSON with constrained decoding.
- **Weak at:** No licence published, so deployment rights are unclear.
- **What people say:** The vendor pushes it on HN as better than Gemini on its own benchmark; commenters mostly cite it for the tagging idea and note the missing licence.
- **Links:** [Hugging Face](https://huggingface.co/nanonets/Nanonets-OCR2-3B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-VL-3B](../vision/video-question-answering-small-video-llms.md#qwen25-vl-3b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45613369) · [2](https://news.ycombinator.com/item?id=46699784)
- **Popularity:** 518 Hugging Face likes · 580,120 recent downloads

### Nemotron OCR v2

**neural-model** · by NVIDIA · unknown (card gives no count) params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: NVIDIA Open Model License · released 2026-04 · active

- **What it does:** NVIDIA text-detection and recognition OCR (not a VLM) for en, zh, ja, ko, ru, es, fr, de, it, nl, pt, with layout analysis for ingestion pipelines. v1 (2025-10) is the English-first predecessor.
- **Good at:** Fast GPU text spotting with boxes across 11 languages.
- **Weak at:** Needs an NVIDIA GPU; weights are .pth files with no parameter count published on the card; not a full document-to-Markdown parser.
- **Research note (no link, unverified):** Low community discussion so far.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/nemotron-ocr-v2)
- **Popularity:** 273 Hugging Face likes · 1,310 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “It integrates three core neural network modules: a detector for text region localization, a recognizer for transcription of detected regions, and a relational model for layout and structure analysis.” [source](https://huggingface.co/nvidia/nemotron-ocr-v2)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is optimized for a wide variety of OCR tasks, including multi-line, multi-block, and natural scene text, and it supports advanced reading order analysis via its relational model component.” “Nemotron OCR v2 supports multiple languages and has been developed to be production-ready and commercially usable, with a focus on speed and accuracy on both document and natural scene images.” “Nemotron OCR v2 is designed for high-accuracy and high-speed extraction of textual information from images across multiple languages, making it ideal for powering multimodal retrieval systems, Retrieval-Augmented Generation (RAG) pipelines, and agentic applications that require seamless integration of visual and language understanding.” [source](https://huggingface.co/nvidia/nemotron-ocr-v2)

### Nemotron-3.5-Parse

**neural-model** · by NVIDIA · 0.63B params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: OpenMDW-1.1 · released 2026-10 · active

- **What it does:** Sub-1B parser that returns text, classes, boxes and reading order; adds single, double and triple parse modes, an MTP head and a DFlash2 drafter, with large gains on Indic and CJK scripts. Nemotron-Parse 2.0 (0.9B, 2026-08) is the predecessor.
- **Good at:** Multilingual OCR across many scripts, structured output with boxes; vLLM supported.
- **Weak at:** Reference hardware is H100 class on Linux; no cross-page table or document-wide reading order; triple-pass output needs a merge policy.
- **Research note (no link, unverified):** The card itself warns that language coverage does not guarantee quality on handwriting or degraded scans.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Nemotron-3.5-Parse)
- **Family** (as declared on Hugging Face): others here built on it: [OpenThai2.2-OCR-Markdown](../documents-text/document-ocr-and-parsing-small-vlms.md#openthai22-ocr-markdown)
- **Popularity:** 250 Hugging Face likes · 22,449 recent downloads · licence on record: openmdw-1.1

### NVIDIA Nemotron Nano 12B v2 VL (BF16)

**neural-model** · by NVIDIA · 12B params · needs about 25 GB of memory (estimate) · runs on nvidia, apple · licence: NVIDIA Open Model License · released 2025-10 · active

- **What it does:** Document-focused vision-language model (hybrid Mamba-Transformer) for OCR, charts and video.
- **Good at:** Document and chart understanding; BF16 is the full-quality path.
- **Weak at:** BF16 ~24 GB; FP8/NVFP4 builds are smaller (under 16 GB band).
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-12B-v2-VL-BF16)
- **Popularity:** 90 Hugging Face likes · 15,526 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “It would be used by individuals or businesses that need to process documents such as invoices, receipts, and manuals.” “The expected use is for tasks like summarization and Visual Question Answering (VQA).” [source](https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-12B-v2-VL-BF16)

### OCRFlux-3B

**neural-model** · by ChatDOC · 3B (Hub lists 4B) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: qwen-research (non-commercial; inherited from Qwen2.5-VL-3B) · released 2025-06 · maintained

- **What it does:** Qwen2.5-VL-3B fine-tune that converts PDFs and images to Markdown and, uniquely, merges tables and paragraphs that are split across pages. Runs with its own vLLM-based toolkit.
- **Good at:** Cross-page table and paragraph merging; the card says it runs on a 24 GB GTX 3090 class card (smaller cards untested by the authors).
- **Weak at:** Non-commercial licence; vendor-reported quality claims only; few downloads.
- **Research note (no link, unverified):** Not widely discussed; The card itself claims it is the first open project with native cross-page merging.
- **Links:** [Hugging Face](https://huggingface.co/ChatDOC/OCRFlux-3B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-VL-3B](../vision/video-question-answering-small-video-llms.md#qwen25-vl-3b)
- **Popularity:** 367 Hugging Face likes · 638 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “OCRFlux is a multimodal large language model based toolkit for converting PDFs and images into clean, readable, plain Markdown text.” [source](https://huggingface.co/ChatDOC/OCRFlux-3B)

### OCRia-1

**neural-model** · by LlamaIndex · 5.2B (Qwen3.5-4B base) params · needs about 4.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: OCRia-1 licence (free for research, personal use and small organisations; commercial licence needed above thresholds or for competing parsing products) · released 2026-11 · active

- **What it does:** 4B document VLM that writes Markdown with HTML tables and specialises in merged cells, huge tables, charts read off the plot, formatting like strikethrough and visual grounding; the teacher for the CPU OCRia-nano-1 stack.
- **Good at:** Hard tables and charts; GGUF and NVFP4 builds appeared within weeks.
- **Weak at:** Custom licence; brand new.
- **Research note (no link, unverified):** The OCRia-nano-1 distillation story is the main talking point.
- **Links:** [Hugging Face](https://huggingface.co/llamaindex/OCRia-1)
- **Family** (as declared on Hugging Face): fine-tuned from [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Popularity:** 133 Hugging Face likes · 86,356 recent downloads · licence on record: other

### olmOCR-2-7B

**neural-model** · by Allen Institute for AI · 8.3B (Qwen2.5-VL-7B fine-tune) params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-10 · maintained

- **What it does:** Qwen2.5-VL-7B tuned on olmOCR-mix and then reinforced with unit-test style rewards for math, tables and tricky cases; used with the olmocr toolkit that renders, batches and retries pages.
- **Good at:** English documents, math, tables, old scans and batch jobs of hundreds of thousands of pages; FP8, GGUF and MLX builds cut memory to roughly 6 to 9 GB.
- **Weak at:** Largest model in this group, needs a real GPU for throughput; toolkit assumes NVIDIA; skips text inside diagrams.
- **What people say:** In the original HN thread people praised correct reading order on multi-column PDFs and handwriting, and flagged hallucination risk for important papers. A forensic-PDF thread found olmOCR-2 handled garbled half-redacted scans well.
- **Links:** [Hugging Face](https://huggingface.co/allenai/olmOCR-2-7B-1025-FP8) · [Repo](https://github.com/allenai/olmocr)
- **Family** (as declared on Hugging Face): quantized from [Qwen2.5-VL 3B / 7B](../vision/small-vision-language-models-image-chat.md#qwen25-vl-3b--7b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43174298) · [2](https://news.ycombinator.com/item?id=46887306) · [3](https://github.com/allenai/olmocr/issues/33)
- **Popularity:** 19,870 GitHub stars · 261 Hugging Face likes · 128,124 recent downloads · licence on record: apache-2.0

### OpenThai2.2-OCR-Markdown

**neural-model** · by iApp Technology (formerly OpenThai) · 0.6B (630.8M, plus 89M drafter) params · needs about 1.5 GB of memory (estimate) · runs on nvidia, apple · licence: OpenMDW License v1.1 (derivative of Nemotron 3.5 Parse); tokenizer MIT · released 2026-11 · active

- **What it does:** Thai-and-English page-to-Markdown model derived from NVIDIA Nemotron-3.5-Parse; tables as HTML, formulas as LaTeX, each block with a box and class.
- **Good at:** Thai documents, which most Western OCR models handle poorly.
- **Weak at:** Language scope limited to Thai and English; very new.
- **Research note (no link, unverified):** MLX 8-bit conversions appeared within weeks of release.
- **Links:** [Hugging Face](https://huggingface.co/iapp/OpenThai2.2-OCR-Markdown-20261127)
- **Family** (as declared on Hugging Face): quantized from [Nemotron-3.5-Parse](../documents-text/document-ocr-and-parsing-small-vlms.md#nemotron-35-parse)
- **Popularity:** 71 Hugging Face likes · 159,538 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “Thai and English document pages to Markdown, with tables as HTML.” [source](https://huggingface.co/iapp/OpenThai2.2-OCR-Markdown-20261127)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Handwriting only at text-line level; full handwritten pages are not a target.” [source](https://huggingface.co/iapp/OpenThai2.2-OCR-Markdown-20261127)

### OvisOCR3

**neural-model** · by ATH-MaaS · 0.85B params · needs about 1.2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** 0.8B Qwen3.5-based model that does page parsing, plain OCR, key-information extraction, figure captioning and cross-page table reconstruction, chosen by prompt.
- **Good at:** Many tasks in one tiny model; trained with distillation and reinforcement learning; GGUF builds already exist.
- **Weak at:** Little track record beyond the model card and a guide.
- **Research note (no link, unverified):** A 2026 guide ranked its predecessor OvisOCR2 second for accuracy per parameter.
- **Links:** [Hugging Face](https://huggingface.co/ATH-MaaS/OvisOCR3)
- **Family** (as declared on Hugging Face): fine-tuned from [Same-family small draft models (Qwen3-0.6B for Qwen3, Qwen3.5-0.8B for Qwen3.5, Llama-3.2-1B for Llama-3.1-8B)](../agents-safety/speculative-decoding-drafters.md#same-family-small-draft-models-qwen3-06b-for-qwen3-qwen35-08b-for-qwen35-llama-32-1b-for-llama-31-8b)
- **Popularity:** 141 Hugging Face likes · 718,429 recent downloads · licence on record: apache-2.0

### PaddleOCR-VL-1.6

**neural-model** · by Baidu / PaddlePaddle · 0.96B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu, npu · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** ERNIE-4.5-0.3B-based document parser paired with a layout model; reads text, tables, formulas, charts and seals across 100+ languages. Versions 1.0 (2025-10) and 1.5 are superseded by 1.6, with official GGUF builds.
- **Good at:** Scans, photos, skewed and mixed layouts; the most mature surrounding ecosystem (PaddleOCR toolkit, SDKs, MLX 4-bit builds, a manga fine-tune); cheap to serve.
- **Weak at:** Best results need the Paddle layout stage; handwriting quality is not established (an HN commenter asked and nobody answered); custom serving stack is less familiar than vLLM-only models.
- **What people say:** Guides and an HN Show HN call it the most consistent top open pick and one operator reports serving it at roughly a dollar per thousand pages; a commenter asked how well it handles handwriting and got no answer. People also like that it is commercially usable under Apache-2.0.
- **Links:** [Hugging Face](https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6) · [Repo](https://github.com/PaddlePaddle/PaddleOCR) · [Paper](https://arxiv.org/pdf/2606.03264)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45607613) · [2](https://news.ycombinator.com/item?id=49041317)
- **Popularity:** 93,646 GitHub stars · 592 Hugging Face likes · 111,792 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “PaddleOCR-VL-1.6 introduces a region-aware data optimization framework that identifies weak regions from the previous model, applies targeted enhancement to those regions, and improves the reliability of supervision signals.” [source](https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49066823) · [2](https://github.com/PaddlePaddle/PaddleOCR/pull/17690)

### Qianfan-OCR

**neural-model** · by Baidu Qianfan · 4.7B params · needs about 5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-03 · maintained

- **What it does:** 4B-class end-to-end model that goes beyond transcription to chart understanding, document QA and key-information extraction in 192 languages from one prompt-driven backbone.
- **Good at:** Understanding tasks (charts, KIE, DocQA) in the same model as parsing; GGUF builds from llama.cpp maintainers.
- **Weak at:** Heavier than the 1B-class leaders; about 9.5 GB in BF16.
- **What people say:** Users ask which transformers and vLLM versions to pin, and a maintainer explains that vLLM's default skip_special_tokens setting drops the grounding coordinate tokens from the output. One serve run fails with a tuple-division TypeError that a newer vLLM release resolves. Users also ask how to run it under Ollama or llama.cpp, one thread reports that a GGUF build does not accept images, and another reports weak Hindi and English recognition on handwriting-style images.
- **Links:** [Hugging Face](https://huggingface.co/baidu/Qianfan-OCR) · [Paper](https://arxiv.org/abs/2603.13398)
- **Discussion:** [1](https://huggingface.co/baidu/Qianfan-OCR/discussions/8) · [2](https://huggingface.co/baidu/Qianfan-OCR/discussions/15) · [3](https://huggingface.co/baidu/Qianfan-OCR/discussions/2) · [4](https://huggingface.co/baidu/Qianfan-OCR/discussions/7)
- **Popularity:** 881 Hugging Face likes · 15,737 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Qianfan-OCR is a 4B-parameter end-to-end document intelligence model developed by the Baidu Qianfan Team.” “It unifies document parsing, layout analysis, and document understanding within a single vision-language architecture.” [source](https://huggingface.co/baidu/Qianfan-OCR)

### Qwen3-VL-30B-A3B-Instruct (Q4_K_M)

**neural-model** · by Alibaba Qwen · 30B (3B active) params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** MoE vision-language model; only 3B parameters active so it reads pages much faster than a dense 32B at similar memory.
- **Good at:** Fast page-to-Markdown and table extraction on 24 GB cards or 32 GB Macs.
- **Weak at:** Less accurate than the dense 32B on hard layouts.
- **What people say:** One commenter reports very accurate bounding-box grounding from this model, noting that its coordinates come back normalised to a 0 to 1000 range rather than pixels. Another says that under llama.cpp, on their machine, it runs about 1.5 times faster than a comparable setup.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-VL-30B-A3B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-VL-30B-A3B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46130801) · [2](https://news.ycombinator.com/item?id=46008969)
- **Popularity:** 123 Hugging Face likes · 37,886 recent downloads · licence on record: apache-2.0

### Qwen3-VL-32B-Instruct (Q4_K_M)

**neural-model** · by Alibaba Qwen · 32B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** General vision-language model that reads scanned pages, tables, charts and screenshots and answers in text or Markdown.
- **Good at:** Dense-layout page reading, multi-language OCR, chart questions, following extraction instructions.
- **Weak at:** Slow on CPU; Q4_K_M weights 19.8 GB plus image tokens leave little headroom on 24 GB.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-VL-32B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct)
- **Popularity:** 23 Hugging Face likes · 65,107 recent downloads · licence on record: apache-2.0

### Surya OCR 2.5

**neural-model** · by Datalab · 689M params · needs about 1.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: OpenRAIL-M style (modified); code Apache-2.0 · released 2026-10 · active

- **What it does:** Sub-1B OCR VLM covering text, layout with reading order and tables as HTML in 91 languages, plus small line-detection and OCR-error-detection models; GGUF builds run on CPU and Apple Silicon.
- **Good at:** Fast batch throughput for its size, layout plus tables plus OCR in one model, multilingual, also the engine inside the Marker converter.
- **Weak at:** Revenue-threshold licence; row and column geometry for tables needs an older checkpoint; handwriting and complex tables lag the bigger Chandra.
- **What people say:** An HN commenter rated surya-v2 or nougat as the best open handwriting reader they tested; earlier GitHub issues show word-box bugs and batch-versus-single inconsistencies in the 0.x line.
- **Links:** [Hugging Face](https://huggingface.co/datalab-to/surya-ocr-2.5) · [Repo](https://github.com/datalab-to/surya)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46058154) · [2](https://github.com/datalab-to/surya/issues/373)
- **Popularity:** 21,638 GitHub stars · 60 Hugging Face likes · 185,274 recent downloads · licence on record: openrail
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46333378) · [2](https://github.com/datalab-to/surya/issues/450) · [3](https://github.com/datalab-to/surya/issues/388)

### Typhoon OCR 2

**neural-model** · by Typhoon (typhoon-ai) · 0.8B / 2.2B params · needs about 1.2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Thai and English document OCR models; the 2B is fine-tuned from Infinity-Parser2-Flash and a 0.8B GGUF exists.
- **Good at:** Thai documents, which general OCR models handle poorly.
- **Weak at:** Language-specific.
- **What people say:** One thread reports that a Thai abbreviation is read as a different word when it follows Thai text, because the language prior overrides the image.
- **Links:** [Hugging Face](https://huggingface.co/typhoon-ai/typhoon-ocr2-2b)
- **Family** (as declared on Hugging Face): fine-tuned from [Infinity-Parser2-Flash](../documents-text/document-ocr-and-parsing-small-vlms.md#infinity-parser2-flash)
- **Discussion:** [1](https://huggingface.co/typhoon-ai/typhoon-ocr2-2b/discussions/1)
- **Popularity:** 20 Hugging Face likes · 3,058 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Typhoon OCR V2 2B is a document parser for Thai and English.” [source](https://huggingface.co/typhoon-ai/typhoon-ocr2-2b)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model answers free-form questions about a document and also handles document classification, key-information extraction to JSON and chart-to-data tasks.” [source](https://huggingface.co/typhoon-ai/typhoon-ocr2-2b)

### Unlimited-OCR

**neural-model** · by Baidu · 3.3B params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT · released 2026-06 · maintained

- **What it does:** A DeepSeek-OCR-style model that parses several pages in one request using sparse reference sliding-window attention, so cost per step stays near constant as a document gets longer. Supports Transformers, SGLang and vLLM, with community GGUF and ROCm ports.
- **Good at:** Dense Markdown for long multi-page documents, books and PDFs in one pass; popular as a default local parser in 2026 guides.
- **Weak at:** Multi-page mode encodes each page at lower detail, so complex scanned tables degrade; some pages (newspapers, dense formulas) make it loop and repeat text until the token limit; Apple MPS had empty-output bugs.
- **What people say:** Users in HN threads report good luck with it and pair it with Baidu's SVG model for charts. GitHub issues describe repetition loops on a small share of pages and poor results on multi-page scanned tables in base mode.
- **Links:** [Hugging Face](https://huggingface.co/baidu/Unlimited-OCR) · [Repo](https://github.com/baidu/Unlimited-OCR) · [Paper](https://arxiv.org/abs/2606.23050)
- **Discussion:** [1](https://github.com/baidu/Unlimited-OCR/issues/55) · [2](https://github.com/baidu/Unlimited-OCR/issues/16) · [3](https://news.ycombinator.com/item?id=50711771)
- **Popularity:** 33,061 GitHub stars · 4,941 Hugging Face likes · 5,007,649 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50727802) · [2](https://github.com/baidu/Unlimited-OCR/issues/18)

### Unlimited-OCR-2

**neural-model** · by Baidu · 3.3B params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2026-10 · active

- **What it does:** Second release of Unlimited-OCR with a reworked sparse-reference sliding-window attention for unlimited-horizon parsing; same size and licence, now also on Baidu's cloud as TextMind.
- **Good at:** Long documents parsed in one session; GGUF builds already on the Hub.
- **Weak at:** Very new; the same custom-SGLang serving requirement and memory sensitivity as v1; community reports are still thin.
- **What people say:** Users on GitHub call it excellent work and run it on a 24GB GPU through SGLang, but report weaker results on complex tables in scanned PDFs. Others report that certain pages make it loop and repeat the same phrase until max length, which makes inference very slow and risks running out of memory. On Apple Silicon the official path returned empty output because of an MPS masked_scatter bug, and a community PR adds Mac support that was tested on an M4 Pro.
- **Links:** [Hugging Face](https://huggingface.co/baidu/Unlimited-OCR-2) · [Repo](https://github.com/baidu/Unlimited-OCR) · [Paper](https://arxiv.org/abs/2610.39308)
- **Discussion:** [1](https://github.com/baidu/Unlimited-OCR/issues/16) · [2](https://github.com/baidu/Unlimited-OCR/issues/55) · [3](https://github.com/baidu/Unlimited-OCR/issues/18) · [4](https://github.com/baidu/Unlimited-OCR/pull/57)
- **Popularity:** 33,061 GitHub stars · 709 Hugging Face likes · 517,882 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Sparse Reference Sliding Window Attention (SR-SWA): Compresses text-visual attention interactions from ultra-long sequences down to a fixed-size set of working references (e.g., 512 tokens).” [source](https://huggingface.co/baidu/Unlimited-OCR-2)
- **Discussions that name it:** [1](https://github.com/baidu/Unlimited-OCR/issues/60)

### Xiaomi-OCR-0

**neural-model** · by Xiaomi Research · 0.87B params · needs about 1.2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** Unified 0.8B model (Qwen3.5-0.8B base) for page parsing and OCR-centric question answering, including historical handwriting and calligraphy in Chinese scripts.
- **Good at:** Tiny footprint with formula and table recognition; community GGUF and other conversions appeared within days of release.
- **Weak at:** Little independent testing yet.
- **Research note (no link, unverified):** Community fine-tunes (CORD LoRA) already exist on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/xiaomi-research/Xiaomi-OCR-0)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-0.8B-Base](https://huggingface.co/Qwen/Qwen3.5-0.8B-Base)
- **Popularity:** 322 Hugging Face likes · 57,413 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A unified 0.8B model for document parsing and OCR-related understanding.” “Xiaomi-OCR-0 is a unified 0.8B OCR-specialized vision-language model for both document parsing and OCR-centric understanding.” [source](https://huggingface.co/xiaomi-research/Xiaomi-OCR-0)

### DeepSeek-OCR

**neural-model** · by DeepSeek · 3B MoE (about 570M active) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2025-10 · superseded

- **What it does:** Explored optical context compression: a DeepEncoder turns a page into a few hundred vision tokens and a small MoE decoder writes Markdown. Sparked the wave of 2026 OCR VLMs.
- **Good at:** Dense scanned pages with few visual tokens; prompt-selectable output modes; broad inference support including Ollama and llama.cpp GGUF.
- **Weak at:** Painful install (flash-attn builds, nightly vLLM, Blackwell GPUs); drops footnotes; newer models passed it for accuracy.
- **What people say:** The HN launch thread (1000+ points) was split between excitement about vision-text compression and a view that OCR is basically solved by general LLMs. GitHub issues are full of RTX 5090 and 5080 install workarounds. Later threads say it is no longer state of the art.
- **Links:** [Hugging Face](https://huggingface.co/deepseek-ai/DeepSeek-OCR) · [Repo](https://github.com/deepseek-ai/DeepSeek-OCR)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45640594) · [2](https://github.com/deepseek-ai/DeepSeek-OCR/issues/240)
- **Popularity:** 24,212 GitHub stars · 3,348 Hugging Face likes · 1,901,935 recent downloads · licence on record: mit

### dots.ocr

**neural-model** · by dots studio (rednote-hilab) · 3.0B (1.7B LLM) params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2025-07 · superseded

- **What it does:** Single vision-language model that does layout detection, content recognition and reading order in one pass for multilingual documents.
- **Good at:** Explicit layout boxes with categories, tables, formulas, low-resource languages; official GGUF (ggml-org) and MLX 8-bit exist.
- **Weak at:** Overtaken on raw accuracy by 2026 models; flash-attn and vLLM version conflicts; Mac M1 support was a long-running ask.
- **What people say:** In the DeepSeek-OCR launch thread several people named dots-ocr and PaddleOCR as the best they had tested. GitHub issues show recurring flash-attention and vLLM version errors and requests for Apple Silicon and NPU support.
- **Links:** [Hugging Face](https://huggingface.co/dots-studio/dots.ocr) · [Repo](https://github.com/rednote-hilab/dots.ocr)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45643580) · [2](https://github.com/studio-dots-ai/dots.ocr/issues/1) · [3](https://github.com/studio-dots-ai/dots.ocr/issues/31)
- **Popularity:** 9,256 GitHub stars · 1,337 Hugging Face likes · 182,411 recent downloads · licence on record: mit

### GOT-OCR2.0

**neural-model** · by StepFun · 0.7B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-09 · superseded

- **What it does:** General OCR theory model that reads plain text, formatted documents, tables, sheet music, charts and math in one 0.7B network.
- **Good at:** Historic reference for unified OCR; HF Transformers support; GGUF and CTranslate2 ports.
- **Weak at:** Guides now drop it from local shortlists as no longer competitive.
- **Research note (no link, unverified):** Appears in older recommendation lists and is described in 2026 guides as no longer competitive.
- **Links:** [Hugging Face](https://huggingface.co/stepfun-ai/GOT-OCR2_0)
- **Popularity:** 1,563 Hugging Face likes · 115,318 recent downloads · licence on record: apache-2.0

### Nanonets-OCR-s

**neural-model** · by Nanonets · 4B (Qwen2.5-VL-3B base) params · needs about 8 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Not stated on card; base Qwen2.5-VL-3B is under the Qwen research licence, so check before commercial use · released 2025-06 · superseded

- **What it does:** First-generation Nanonets page-to-Markdown model; emits tables as HTML, equations as LaTeX, signatures, watermarks, page numbers as tags, checkboxes as unicode boxes and image descriptions in img tags.
- **Good at:** Reading structure marks (signatures, checkboxes, watermarks) that plain OCR drops; GGUF builds exist (unsloth).
- **Weak at:** Superseded by Nanonets-OCR2; licence is unclear.
- **Research note (no link, unverified):** Still one of the most-liked OCR repos and widely quantised.
- **Links:** [Hugging Face](https://huggingface.co/nanonets/Nanonets-OCR-s)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-VL-3B](../vision/video-question-answering-small-video-llms.md#qwen25-vl-3b)
- **Popularity:** 1,587 Hugging Face likes · 5,897 recent downloads

### Qari-OCR-0.1-VL-2B

**neural-model** · by NAMAA · 2B (Qwen2-VL-2B base) params · needs about 4 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 on card, but card says it follows the Qwen2-VL terms · released 2025-02 · stale

- **What it does:** Arabic full-page OCR fine-tune of Qwen2-VL-2B trained on a 5,000-page synthetic set.
- **Good at:** Clean printed Arabic pages, noticeably better than the base model and Tesseract per the author.
- **Weak at:** No diacritics (Tashkeel), no handwriting, weak on cropped text, tables and multi-column pages, five training fonts only.
- **Research note (no link, unverified):** Author-reported only.
- **Links:** [Hugging Face](https://huggingface.co/NAMAA-Space/Qari-OCR-0.1-VL-2B-Instruct)
- **Family** (as declared on Hugging Face): adapter on [unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit](https://huggingface.co/unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit)
- **Popularity:** 45 Hugging Face likes · 196 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It is optimized to perform Arabic Optical Character Recognition (OCR) for full-page text.” [source](https://huggingface.co/NAMAA-Space/Qari-OCR-0.1-VL-2B-Instruct)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “As a result, its accuracy may degrade when processing text in other fonts, particularly decorative or stylized typefaces.” [source](https://huggingface.co/NAMAA-Space/Qari-OCR-0.1-VL-2B-Instruct)

### Qwen2.5-VL-32B-Instruct (Q4_K_M)

**neural-model** · by Alibaba Qwen · 32B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-03 · superseded

- **What it does:** Earlier 32B vision-language model with document parsing and structured JSON output trained in.
- **Good at:** Invoices, forms, charts to JSON.
- **Weak at:** Superseded by Qwen3-VL-32B.
- **What people say:** One commenter ran the MLX 4-bit build locally with mlx-vlm and called its image description output very impressive.
- **Links:** [Hugging Face](https://huggingface.co/bartowski/Qwen_Qwen2.5-VL-32B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen2.5-VL-32B-Instruct](../mid-size-single-job-llms/mid-size-vision-language-models.md#qwen25-vl-32b-instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43466028)
- **Popularity:** 8 Hugging Face likes · 76,358 recent downloads · licence on record: apache-2.0

### SmolDocling-256M-preview

**neural-model** · by Hugging Face and IBM Research · 256M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: CDLA-Permissive-2.0 · released 2025-02 · superseded

- **What it does:** The first tiny end-to-end page converter in the Docling line, built on SmolVLM-256M and emitting DocTags.
- **Good at:** Very small; ONNX builds for browser and edge.
- **Weak at:** Preview quality, replaced by Granite-Docling.
- **Research note (no link, unverified):** Mostly referenced as the ancestor of Granite-Docling.
- **Links:** [Hugging Face](https://huggingface.co/docling-project/SmolDocling-256M-preview)
- **Family** (as declared on Hugging Face): quantized from [SmolVLM-256M](../tiny-tinyml-on-device/tiny-image-backbones-and-zero-shot.md#smolvlm-256m)
- **Popularity:** 1,631 Hugging Face likes · 26,030 recent downloads · licence on record: cdla-permissive-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SmolDocling is a multimodal Image-Text-to-Text model designed for efficient document conversion.” [source](https://huggingface.co/docling-project/SmolDocling-256M-preview)

## Where to watch

- huggingface.co/baidu and huggingface.co/PaddlePaddle
- huggingface.co/datalab-to
- huggingface.co/lightonai
- huggingface.co/ibm-granite and docling-project
- github.com/opendatalab/OmniDocBench
- ocrarena.ai community arena
- HN threads on each new OCR release
- r/LocalLLaMA (not reachable from this research run)
