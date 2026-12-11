# CPU-only OCR

*Family: [Documents & text](README.md) · 19 entries · maturity: mature · researched 2026-12-02*

Reads text out of images and scans with small detector and recogniser networks (or classic LSTM engines) that run fast on an ordinary CPU, a phone or a browser, without a GPU or a vision-language model.

**Uses:** searchable-PDF creation for archives; screen and screenshot text grabbing; OCR stage inside self-hosted document managers; edge, kiosk and embedded text reading; cheap first pass before a VLM parser; browser-side OCR with no upload

## State of play

The workhorses are still Tesseract for clean printed pages and the PaddleOCR family (PP-OCRv6, released June 2026, from about 1.5M to 34.5M parameters in three tiers) for everything else; RapidOCR wraps the Paddle models in ONNX Runtime, OpenVINO or MNN so they run without the Paddle framework. Autumn 2026 added a new class of ultra-small distilled stacks, Datalab's Indra OCR (about 1.25M-parameter recogniser) and LlamaIndex's OCRia-nano-1 (about 8M parameters with a table-and-layout model), plus the 270M Falcon-OCR for people who still want a single learned model. Practitioners say classic engines are fast, cheap, predictable and fail visibly rather than inventing text, so they keep one in the pipeline next to a VLM. Their weak spots are handwriting, complex layouts, tables and formulas, and non-Latin scripts with heavy ligatures such as Urdu nastaliq. Older Python libraries (EasyOCR, keras-ocr, MMOCR) have gone quiet and are mostly kept for legacy code.

## What's still missing

Handwriting, tables and formulas on CPU are still poorly served by tiny models; there is no standard CPU benchmark run by a neutral party, and almost all speed claims come from the makers.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [docTR](#doctr) | library | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Falcon-OCR](#falcon-ocr) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Indra OCR](#indra-ocr) | neural-model | 0.2 GB | ≤16 GB | cpu | Code Apache-2.0; model under Datalab OpenRAIL-M style terms (free for research, personal use and qualifying small startups) | active |
| [Kervyn-OCR-130M-Preview](#kervyn-ocr-130m-preview) | neural-model | 0.6 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [manga-ocr](#manga-ocr) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [OCRia-nano-1 with LiteParse](#ocria-nano-1-with-liteparse) | neural-model | 0.3 GB | ≤16 GB | cpu, browser | OCRia-nano-1 licence (free for research, personal use and orgs under a revenue and funding threshold; not for competing parsers); LiteParse runner is Apache-2.0 | active |
| [OCRmyPDF](#ocrmypdf) | tool-app | 0.5 GB | ≤16 GB | cpu | MPL-2.0 | active |
| [ocrs](#ocrs) | library | 0.1 GB | ≤16 GB | cpu, browser | Apache-2.0 or MIT | maintained |
| [OnnxTR](#onnxtr) | library | 0.4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [PaddleOCR (toolkit)](#paddleocr-toolkit) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple, npu | Apache-2.0 | active |
| [PP-OCRv6](#pp-ocrv6) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, phone, npu, browser | Apache-2.0 | active |
| [RapidOCR](#rapidocr) | library | 0.3 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | active |
| [Tesseract](#tesseract) | library | 0.2 GB | ≤16 GB | cpu, phone, browser | Apache-2.0 | active |
| [tesseract.js](#tesseractjs) | library | 0.1 GB | ≤16 GB | browser, cpu | Apache-2.0 | maintained |
| [Umi-OCR](#umi-ocr) | tool-app | 0.5 GB | ≤16 GB | cpu | MIT | maintained |
| [EasyOCR](#easyocr) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [keras-ocr](#keras-ocr) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [MMOCR](#mmocr) | library | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [PP-OCRv5 mobile and server](#pp-ocrv5-mobile-and-server) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, phone, npu | Apache-2.0 | superseded |

## Entries

### docTR

**library** · by Mindee · n/a (detectors a few M, recognisers a few to tens of M) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021 · active

- **What it does:** Two-stage OCR library with DBNet, LinkNet and FAST detectors and CRNN, SAR, MASTER, ViTSTR, PARSeq recognisers; version 1.2 (2026-11) also adds layout detection, table detection and formula recognition, and is PyTorch-only.
- **Good at:** Clean Python API, many swappable architectures, handles rotated pages, an ONNX wrapper (OnnxTR) exists for CPU deployment.
- **Weak at:** Quality depends on chosen models; docs list few languages.
- **What people say:** Contributors have added PARSeq recognisers, page rotation, XML (hOCR) export and multiclass detection to this OCR library. The multiclass change altered the Page API, so it was a breaking change.
- **Links:** [Repo](https://github.com/mindee/doctr)
- **Discussion:** [1](https://github.com/mindee/doctr/pull/488) · [2](https://github.com/mindee/doctr/pull/1205) · [3](https://github.com/mindee/doctr/pull/544) · [4](https://github.com/mindee/doctr/pull/1097)
- **Popularity:** 6,447 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “End-to-End OCR is achieved in docTR using a two-stage approach: text detection (localizing words), then text recognition (identify all characters in the word).” [source](https://github.com/mindee/doctr)

### Falcon-OCR

**neural-model** · by Technology Innovation Institute (TII) · 270M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-02 · maintained

- **What it does:** Early-fusion vision-language model where one Transformer handles image patches and text tokens together, producing plain text, LaTeX formulas or HTML tables by prompt.
- **Good at:** Smallest learned page-level OCR with prompt-selected outputs; runs on CPU or small GPUs.
- **Weak at:** Not the accuracy leader; little independent testing.
- **What people say:** Users ask whether the Arabic variant can be run on premises under its license, and ask for fine-tuning scripts, which the maintainers say are coming. One thread from a PaddleOCR researcher asks the project to credit the PP-DocLayoutV3 layout model it builds on.
- **Links:** [Hugging Face](https://huggingface.co/tiiuae/Falcon-OCR)
- **Discussion:** [1](https://huggingface.co/tiiuae/Falcon-OCR/discussions/17) · [2](https://huggingface.co/tiiuae/Falcon-OCR/discussions/10) · [3](https://huggingface.co/tiiuae/Falcon-OCR/discussions/11)
- **Popularity:** 180 Hugging Face likes · 5,250 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Falcon OCR is a 270M parameter early-fusion vision-language model for document OCR.” “Falcon OCR takes a different approach: a single Transformer processes image patches and text tokens in a shared parameter space from the first layer, using a hybrid attention mask where image tokens attend bidirectionally and text tokens decode causally conditioned on the image.” [source](https://huggingface.co/tiiuae/Falcon-OCR)

### Indra OCR

**neural-model** · by Datalab · 1.25M recogniser (about 7M across default models) params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Code Apache-2.0; model under Datalab OpenRAIL-M style terms (free for research, personal use and qualifying small startups) · released 2026-10 · active

- **What it does:** CPU-only OCR for PDFs and images using ONNX Runtime with script-specific readers, layout, tables and optional inline LaTeX; makes use of a PDF's text layer where present.
- **Good at:** Very high throughput on plain CPUs with no PyTorch or GPU, 80+ languages, math reading that can be switched off.
- **Weak at:** Handwriting, complex tables and degraded scans remain hard; sources disagree on how much handwriting it reads; will not match a big VLM on layout reasoning.
- **What people say:** The only feedback specific to this tool comes from GitHub issues. Users report that Arabic text read from a Chrome-printed PDF's text layer comes out letter-reversed while still being reported as confidence 1.0, so nothing in the output flags the problem. Others say Chinese OCR performs poorly, especially at the layout detection stage, and ask for word-level bounding boxes instead of line-level ones.
- **Links:** [Hugging Face](https://huggingface.co/datalab-to/indra-ocr) · [Repo](https://github.com/datalab-to/indra)
- **Discussion:** [1](https://github.com/datalab-to/indra/issues/11) · [2](https://github.com/datalab-to/indra/issues/6) · [3](https://github.com/datalab-to/indra/issues/7)
- **Popularity:** 2,053 GitHub stars · 525 Hugging Face likes · 5,420 recent downloads · licence on record: other

### Kervyn-OCR-130M-Preview

**neural-model** · by Kervyn-AI · 0.13B (132.5M) params · needs about 0.6 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2026-12 · active

- **What it does:** Small from-scratch page-to-Markdown model for printed Spanish and English documents: detects 11 region classes and reads each by type (text, table, LaTeX formula), with optional JSON of boxes and confidence.
- **Good at:** Fully CPU-runnable at 530 MB with no GPU; own tokenizer and weights.
- **Weak at:** About 20-30 s per page on 6 threads, no handwriting, no Cyrillic/CJK/Arabic, drops paragraphs on newspapers and colour textbooks, sometimes reads logos as text. Preview, weights may change.
- **Research note (no link, unverified):** Brand new (published 2026-12-02).
- **Links:** [Hugging Face](https://huggingface.co/Kervyn-AI/Kervyn-OCR-130M-Preview)
- **Popularity:** 27 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Idiomas: español e inglés, en documento impreso o digital (no manuscrito).” [source](https://huggingface.co/Kervyn-AI/Kervyn-OCR-130M-Preview)

### manga-ocr

**neural-model** · by community (kha-white) · unknown (ViT encoder with BERT decoder) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2022-03 · maintained

- **What it does:** Japanese text recogniser tuned for manga, handling vertical text, furigana and stylised fonts; ONNX and q8 community ports exist.
- **Good at:** Japanese comics and game text where general OCR fails.
- **Weak at:** Japanese only; reads one cropped bubble at a time.
- **What people say:** Users pick manga-ocr as a ready-made Japanese OCR step, for example paired with a romaji converter, and one user runs it to read text in a PC game. The GitHub issues show practical friction: reinstalls that made load and inference take about 10 seconds, offline use failing because it fetches the tokenizer, and requests for ONNX conversion and for running it in an Android app. It can also miss words in a different colour inside a larger block of text, and a contributor had to patch the training scripts to work with current Transformers.
- **Links:** [Hugging Face](https://huggingface.co/kha-white/manga-ocr-base) · [Repo](https://github.com/kha-white/manga-ocr)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45182532) · [2](https://github.com/kha-white/manga-ocr/issues/46) · [3](https://github.com/kha-white/manga-ocr/issues/9) · [4](https://github.com/kha-white/manga-ocr/issues/45) · [5](https://github.com/kha-white/manga-ocr/issues/83) · [6](https://github.com/kha-white/manga-ocr/issues/69)
- **Popularity:** 2,842 GitHub stars · 187 Hugging Face likes · 240,868 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Optical character recognition for Japanese text, with the main focus being Japanese manga.” [source](https://huggingface.co/kha-white/manga-ocr-base)
- **Discussions that name it:** [1](https://github.com/kha-white/manga-ocr/pull/84)

### OCRia-nano-1 with LiteParse

**neural-model** · by LlamaIndex · 8.1M (OCR stack about 3.9M plus LayoutNet 4.3M) params · needs about 0.3 GB of memory (estimate) · runs on cpu, browser · licence: OCRia-nano-1 licence (free for research, personal use and orgs under a revenue and funding threshold; not for competing parsers); LiteParse runner is Apache-2.0 · released 2026-11 · active

- **What it does:** ONNX detector, script router, four per-script recognisers and LayoutNet for tables and layout, distilled from the 4B OCRia-1; runs inside the LiteParse local document parser as CLI, Python, Node or WebAssembly.
- **Good at:** CPU speed and size, browser use, merges OCR text with the PDF text layer, outputs Markdown or JSON with boxes.
- **Weak at:** Cannot be used outside LiteParse; chart reading is very weak; form handling no better than Indra; first download is about 60 to 75 MB.
- **What people say:** The one first-hand remark is enthusiasm for getting WASM working, so OCR can run entirely in the browser with LiteParse and OCRia-nano-1. The GitHub items are mostly about LiteParse itself (a Nix flake, an OCR-only mode for PDFs with corrupted text layers, an optional alternative OCR backend) rather than reports on how the model performs.
- **Links:** [Hugging Face](https://huggingface.co/llamaindex/OCRia-nano-1) · [Repo](https://github.com/run-llama/liteparse)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50616047) · [2](https://github.com/run-llama/liteparse/pull/244) · [3](https://github.com/run-llama/liteparse/pull/352) · [4](https://github.com/run-llama/liteparse/pull/562)
- **Popularity:** 13,594 GitHub stars · 474 Hugging Face likes · 22,633 recent downloads · licence on record: other

### OCRmyPDF

**tool-app** · by community (James Barlow) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MPL-2.0 · released 2014 · active

- **What it does:** Command-line tool and Python library that adds a searchable text layer to scanned PDFs using Tesseract, with deskew, clean-up and PDF/A output.
- **Good at:** Archive workflows; used under the hood by Paperless-ngx.
- **Weak at:** Only as good as Tesseract; no layout or table output.
- **What people say:** HN users note both OCRmyPDF and Paperless-ngx run fully locally and that Paperless wraps the OCR step for you.
- **Links:** [Repo](https://github.com/ocrmypdf/OCRmyPDF)
- **Discussion:** [1](https://news.ycombinator.com/item?id=30868355)
- **Popularity:** 35,460 GitHub stars · licence on record: MPL-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OCRmyPDF adds an OCR text layer to scanned PDF files, allowing them to be searched or copy-pasted.” “OCRmyPDF uses Tesseract for OCR, and relies on its language packs.” [source](https://github.com/ocrmypdf/OCRmyPDF)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Scales properly to handle files with thousands of pages.” [source](https://github.com/ocrmypdf/OCRmyPDF)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49298573) · [2](https://news.ycombinator.com/item?id=47577356) · [3](https://news.ycombinator.com/item?id=9615313)

### ocrs

**library** · by community (Robert Knight) · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 or MIT · released 2023 · maintained

- **What it does:** Rust OCR library and CLI that runs ONNX models through the RTen engine, buildable to WebAssembly.
- **Good at:** Single static binary, portable, easy to embed in Rust or the browser.
- **Weak at:** Labelled early preview, Latin alphabet only, more errors than commercial engines.
- **What people say:** A user running ocrs on images that contain only letters got many digit-like errors, such as 0 read as O, l as 1 and s as 5. They asked for a way to whitelist characters to suppress these.
- **Links:** [Repo](https://github.com/robertknight/ocrs)
- **Discussion:** [1](https://github.com/robertknight/ocrs/issues/114)
- **Popularity:** 1,927 GitHub stars · licence on record: Apache-2.0

### OnnxTR

**library** · by community (Felix Dittrich) · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023 · active

- **What it does:** ONNX Runtime pipeline wrapper around docTR models so the same OCR runs without PyTorch.
- **Good at:** Smaller install and faster CPU use than the PyTorch stack.
- **Weak at:** Small community; tracks docTR releases.
- **What people say:** One report found that the ONNX version gives different results from the original docTR model, with narrower probability masks that sometimes create artifacts on fast_base. Another practitioner who moved an app from ONNX Runtime to Candle said it cut app size at the same speed.
- **Links:** [Repo](https://github.com/felixdittrich92/OnnxTR)
- **Discussion:** [1](https://github.com/felixdittrich92/OnnxTR/issues/10)
- **Popularity:** 203 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/felixdittrich92/OnnxTR/issues/78)

### PaddleOCR (toolkit)

**library** · by Baidu / PaddlePaddle · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, npu · licence: Apache-2.0 · released 2020-05 · active

- **What it does:** Toolkit that hosts PP-OCR detection and recognition, document-structure pipelines and PaddleOCR-VL; third-party MCP and agent-skill integrations have been contributed in 2026.
- **Good at:** Largest community among open OCR toolkits (90K+ stars), wide language coverage, production deployment guides.
- **Weak at:** Needs the Paddle framework (or an ONNX conversion) and its dependency stack; issue tracker is large.
- **What people say:** Frequently suggested on HN as the open alternative to cloud OCR; opinions on accuracy versus Google or ABBYY vary.
- **Links:** [Repo](https://github.com/PaddlePaddle/PaddleOCR)
- **Discussion:** [1](https://news.ycombinator.com/item?id=28473496)
- **Popularity:** 93,646 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50711882) · [2](https://news.ycombinator.com/item?id=49956215) · [3](https://news.ycombinator.com/item?id=50711685)

### PP-OCRv6

**neural-model** · by Baidu / PaddlePaddle · 1.5M to 34.5M (tiny, small, medium) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, npu, browser · licence: Apache-2.0 · released 2026-06 · active

- **What it does:** Text detection and recognition family in three tiers (tiny for edge, small for mobile or desktop, medium for server) covering 50 languages in one model (49 for tiny, which drops Japanese).
- **Good at:** CPU-first speed, tiny size, predictable clean-print reading, ONNX and OpenVINO exports, a Hugging Face Transformers engine, React Native and manga variants appearing in the community.
- **Weak at:** Not a generative parser, so no layout reasoning or table output on its own; accuracy depends on the pipeline around it.
- **What people say:** Guides describe it as the tiny CPU-first option for clean printed text; a news write-up says it beats much larger VLMs on plain text recognition. Older Paddle OCR generations drew mixed HN reactions, with one user saying it did not match Google OCR.
- **Links:** [Hugging Face](https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec) · [Repo](https://github.com/PaddlePaddle/PaddleOCR) · [Paper](https://arxiv.org/pdf/2606.13108) · [Home](https://www.paddleocr.ai/v3.7.0/en/version3.x/algorithm/PP-OCRv6/PP-OCRv6.html)
- **Discussion:** [1](https://news.ycombinator.com/item?id=28473496)
- **Popularity:** 93,646 GitHub stars · 36 Hugging Face likes · 40,869 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49373639) · [2](https://news.ycombinator.com/item?id=49376554)

### RapidOCR

**library** · by RapidAI (community) · n/a (wraps PP-OCR models) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2021 · active

- **What it does:** Packages PaddleOCR models for ONNX Runtime, OpenVINO, MNN, TensorRT or Torch so OCR runs without the Paddle framework, in Python, C++, Java and other languages.
- **Good at:** Light install, multi-runtime and multi-language bindings, frequent releases (v3.10 in 2026-10).
- **Weak at:** Quality is bounded by the underlying Paddle models; one small benchmark on rendered screen text found Tesseract both more accurate and faster, especially on blurred text.
- **What people say:** HN readers list it with EasyOCR as a cheap alternative; a commenter who benchmarked it on synthetic screen text preferred Tesseract.
- **Links:** [Repo](https://github.com/RapidAI/RapidOCR)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49429823) · [2](https://news.ycombinator.com/item?id=49419604)
- **Popularity:** 8,696 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46333378)

### Tesseract

**library** · by Tesseract OCR project (originally HP, then Google) · LSTM models of a few MB per language params · needs about 0.2 GB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 · released 2006 · active

- **What it does:** The long-standing open-source OCR engine; version 5.5.5 (2026-11) uses LSTM line recognition for 100+ languages and writes text, hOCR, ALTO or searchable PDF.
- **Good at:** Clean printed text, very low resource use, word positions in hOCR and ALTO, fails visibly rather than hallucinating, huge ecosystem of wrappers.
- **Weak at:** Handwriting, photos with shadows or odd lighting, complex layouts, tables and formulas; needs good pre-processing such as binarisation.
- **What people say:** HN users say it is best of the classic tools for typed documents but struggles with handwriting and phone photos; one reports it was far faster than TrOCR; others hit slow runs and zero-accuracy cases on photos and had to pre-process. People still pair it with an LLM clean-up step.
- **Links:** [Repo](https://github.com/tesseract-ocr/tesseract)
- **Discussion:** [1](https://news.ycombinator.com/item?id=27876383) · [2](https://news.ycombinator.com/item?id=41203306) · [3](https://news.ycombinator.com/item?id=36116060)
- **Popularity:** 77,771 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9828789) · [2](https://news.ycombinator.com/item?id=9782832) · [3](https://news.ycombinator.com/item?id=9813402)

### tesseract.js

**library** · by Naptha (community) · needs about 0.1 GB of memory (estimate) · runs on browser, cpu · licence: Apache-2.0 · released 2015 · maintained

- **What it does:** WebAssembly build of Tesseract for browsers and Node with 100+ languages.
- **Good at:** No upload, runs in any browser tab.
- **Weak at:** Slower than native Tesseract; inherits its limits; one HN user got odd digit errors.
- **What people say:** HN readers like it for client-side OCR; one reports it reading a plain image of 77 as 11.
- **Links:** [Repo](https://github.com/naptha/tesseract.js)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41203306)
- **Popularity:** 38,884 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Tesseract.js aims to bring the Tesseract OCR engine (a separate project) to the browser and Node.js, and works by wrapping a WebAssembly port of Tesseract.” [source](https://github.com/naptha/tesseract.js)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Most notably, Tesseract.js does not support PDF files and does not modify the Tesseract recognition model to improve accuracy.” [source](https://github.com/naptha/tesseract.js)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50413616) · [2](https://news.ycombinator.com/item?id=49954873) · [3](https://github.com/naptha/tesseract.js/issues/804) · [4](https://github.com/naptha/tesseract.js/issues/346)

### Umi-OCR

**tool-app** · by hiroi-sora (community) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · maintained

- **What it does:** Free offline OCR desktop app with screenshot capture, batch images, PDF recognition and QR code tools, driven by Paddle or Rapid engines.
- **Good at:** Plug-and-play GUI for people who just want text off the screen; very popular (49K stars).
- **Weak at:** Last code push November 2025; Windows-focused.
- **What people say:** The maintainer announced a v2.0 rewrite of this offline OCR app on a more modern framework with a redesigned interface, with a preview build available. The announcement asked users to vote on features.
- **Links:** [Repo](https://github.com/hiroi-sora/Umi-OCR)
- **Discussion:** [1](https://github.com/hiroi-sora/Umi-OCR/issues/146)
- **Popularity:** 49,175 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/hiroi-sora/Umi-OCR/issues/958) · [2](https://github.com/hiroi-sora/Umi-OCR/issues/102)

### EasyOCR

**library** · by Jaided AI · CRAFT detector plus CRNN recogniser, tens of M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020 · stale

- **What it does:** PyTorch OCR package with CRAFT text detection and CRNN recognition for 80+ languages, very easy to call from Python.
- **Good at:** Simplest API in the group, many scripts, large user base (30K stars).
- **Weak at:** Last tagged release was 1.7.2 in September 2024; slower and less accurate than newer ONNX and Paddle options; heavy PyTorch dependency.
- **What people say:** Mentioned on HN only as one of the obvious options to benchmark; Qualcomm and software-mansion ship phone ports of the models.
- **Links:** [Repo](https://github.com/JaidedAI/EasyOCR)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49437784)
- **Popularity:** 30,189 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49419604) · [2](https://github.com/JaidedAI/EasyOCR/issues/1077) · [3](https://github.com/JaidedAI/EasyOCR/issues/746)

### keras-ocr

**library** · by community (Fausto Morales) · CRAFT plus CRNN params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019 · stale

- **What it does:** Packaged CRAFT detector and Keras CRNN recogniser for scene text.
- **Good at:** Simple API for scene text in TensorFlow projects.
- **Weak at:** Last push September 2025; TensorFlow-bound.
- **What people say:** In one OCR comparison on mixed 1960s documents, one commenter ranks keras-ocr near the bottom, well behind the cloud services and especially weak on handwriting. Another, who is the package's developer, suggests it for turning word boxes into paragraphs if a deep-learning approach is acceptable.
- **Links:** [Repo](https://github.com/faustomorales/keras-ocr)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43048326) · [2](https://news.ycombinator.com/item?id=23273076)
- **Popularity:** 1,471 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “It provides a high level API for training a text detection and OCR pipeline.” [source](https://github.com/faustomorales/keras-ocr)
- **Discussions that name it:** [1](https://github.com/faustomorales/keras-ocr/issues/117) · [2](https://github.com/faustomorales/keras-ocr/issues/63)

### MMOCR

**library** · by OpenMMLab · varies by model params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2020 · stale

- **What it does:** OpenMMLab toolbox for text detection, recognition and key-information extraction research.
- **Good at:** Reference implementations of many academic OCR models.
- **Weak at:** No code push since November 2024; superseded by newer toolkits.
- **Links:** [Repo](https://github.com/open-mmlab/mmocr)
- **Popularity:** 4,737 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MMOCR is an open-source toolbox based on PyTorch and mmdetection for text detection, text recognition, and the corresponding downstream tasks including key information extraction.” “The modular design of MMOCR enables users to define their own optimizers, data preprocessors, and model components such as backbones, necks and heads as well as losses.” [source](https://github.com/open-mmlab/mmocr)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The toolbox supports not only text detection and text recognition, but also their downstream tasks such as key information extraction.” [source](https://github.com/open-mmlab/mmocr)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=27612188) · [2](https://news.ycombinator.com/item?id=26737070)

### PP-OCRv5 mobile and server

**neural-model** · by Baidu / PaddlePaddle · a few M to tens of M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, phone, npu · licence: Apache-2.0 · released 2025-06 · superseded

- **What it does:** Previous generation of the Paddle detector and recogniser pair, with many language-specific recognisers and ONNX builds still widely deployed.
- **Good at:** Mature, widely packaged (RapidOCR, Umi-OCR, NPU ports) and still a safe default.
- **Weak at:** Replaced by PP-OCRv6, which is reported faster on CPU at similar accuracy.
- **Research note (no link, unverified):** A 2026 roundup still names it as the open-source handwriting-capable Paddle option, though without accuracy evidence.
- **Links:** [Hugging Face](https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_rec) · [Repo](https://github.com/PaddlePaddle/PaddleOCR)
- **Popularity:** 93,646 GitHub stars · 17 Hugging Face likes · 44,138 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It aims to efficiently and accurately support the recognition of four major languages—Simplified Chinese, Traditional Chinese, English, and Japanese—as well as complex text scenarios such as handwriting, vertical text, pinyin, and rare characters using a single model.” [source](https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_rec)

## Where to watch

- github.com/PaddlePaddle/PaddleOCR releases
- github.com/tesseract-ocr/tesseract
- github.com/RapidAI/RapidOCR
- huggingface.co/datalab-to (Indra, Surya)
- github.com/run-llama/liteparse
- HN threads titled OCR It and similar self-hosted OCR posts
- huggingface.co/models?search=ocr&sort=created (many new small OCR models appear weekly)
