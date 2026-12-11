# Document-management AI (paperless pipelines)

*Family: [How people use them (app-level categories)](README.md) · 22 entries · maturity: moving-fast · researched 2026-12-10*

Adds OCR, titles, tags, correspondents, custom fields and search or chat to a scanned-document archive such as paperless-ngx using local vision-language models and small LLMs.

**Uses:** Home and small-office paperwork; Replacing Tesseract with a vision model for hard scans; Auto-titling and tagging inbox documents; Asking questions of an archive with retrieval

## State of play

Paperless-ngx 3.x now has native AI suggestions and a retrieval index (open threads mention a native RAG feature, an openai-like backend and an LLM index queue), and a pluggable OCR direction since maintainers prefer offloading OCR to other tools. Companion apps do the heavy lifting: paperless-gpt (titles, tags, correspondents, LLM or Docling OCR, searchable-PDF layers) and paperless-ai (metadata, RAG chat, local PaddleOCR, can run standalone). The OCR step is where small vision models now compete with Tesseract: GLM-OCR, Nanonets-OCR2 3B, LightOnOCR-2 1B, MiniCPM-OCR, PaddleOCR-VL and Granite-Docling 258M, usually served through Ollama or llama.cpp. Practitioners hit the same snags: small default context (Ollama's 2048) producing looping or fenced output, repetition loops on receipts, tables returned as HTML, and DPI tuning.

## What's still missing

There is no small open model that outputs paperless metadata (title, tags, correspondent, date) with a controlled vocabulary in a single pass without a general LLM; a benchmark of local OCR VLMs on real scans (receipts, German letters) does not exist in the sources available.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Chandra OCR 2](#chandra-ocr-2) | neural-model | 11 GB | ≤16 GB | nvidia, cpu, apple | OpenRAIL (non-commercial limits possible; read the licence) | active |
| [DeepSeek-OCR](#deepseek-ocr) | neural-model | 7 GB | ≤16 GB | nvidia, cpu, apple | MIT | active |
| [DeepSeek-OCR-2](#deepseek-ocr-2) | neural-model | 8.1 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [Docling](#docling) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT (individual models carry their own licences) | active |
| [Docspell](#docspell) | tool-app | 2 GB | ≤16 GB | cpu | AGPL-3.0-or-later | maintained |
| [dots.ocr](#dotsocr) | neural-model | 6.5 GB | ≤16 GB | nvidia, cpu, apple | MIT | active |
| [GLM-OCR](#glm-ocr) | neural-model | 3.8 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [Granite-Docling v2 (500M and 2B)](#granite-docling-v2-500m-and-2b) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | active |
| [LightOnOCR-2 1B](#lightonocr-2-1b) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [MiniCPM-OCR 1.0 and MiniCPM-V](#minicpm-ocr-10-and-minicpm-v) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Nanonets-OCR2 3B](#nanonets-ocr2-3b) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, amd, apple | not declared in the card tags seen; the Qwen2.5-VL-3B base is under a research licence, so check before commercial use | active |
| [NuMarkdown-8B-Thinking](#numarkdown-8b-thinking) | neural-model | 19.9 GB | 32 GB class | nvidia, apple | MIT | active |
| [olmOCR](#olmocr) | tool-app | 12 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [PaddleOCR-VL](#paddleocr-vl) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, npu | Apache-2.0 | active |
| [paperless-ai](#paperless-ai) | tool-app | 4 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [paperless-gpt](#paperless-gpt) | tool-app | 4 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [paperless-ngx (with built-in AI features)](#paperless-ngx-with-built-in-ai-features) | tool-app | 2 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [Papra](#papra) | tool-app | 0.5 GB | ≤16 GB | cpu | AGPL-3.0 | active |
| [Qianfan-OCR](#qianfan-ocr) | neural-model | 11.4 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [Qwen3.5 9B](#qwen35-9b) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Unlimited-OCR / Unlimited-OCR-2](#unlimited-ocr--unlimited-ocr-2) | neural-model | 7 GB | ≤16 GB | nvidia, cpu, apple | MIT | active |
| [Granite-Docling 258M](#granite-docling-258m) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | superseded |

## Entries

### Chandra OCR 2

**neural-model** · by Datalab · 5.3B params · needs about 11 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: OpenRAIL (non-commercial limits possible; read the licence) · released 2026-03 · active

- **What it does:** Converts documents and PDFs to layout-aware Markdown; built on a Qwen3.5 base.
- **Good at:** Layout-aware Markdown, from the maker of Surya and Marker.
- **Weak at:** 5.3B needs ~11 GB in BF16 or about 4 GB at 4-bit; OpenRAIL terms.
- **What people say:** Users run it self-hosted behind an inference server, where long or complex pages can hit client timeouts unless retries or higher limits are set. One user pairs it with GLM-OCR and Apple's LiveText for document processing, and others name it alongside PaddleOCR-VL and olmOCR-2 as open OCR models worth comparing.
- **Links:** [Hugging Face](https://huggingface.co/datalab-to/chandra-ocr-2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47627353) · [2](https://news.ycombinator.com/item?id=47370066) · [3](https://news.ycombinator.com/item?id=46330558)
- **Popularity:** 611 Hugging Face likes · 1,096,875 recent downloads · licence on record: openrail

### DeepSeek-OCR

**neural-model** · by DeepSeek · 3.34B params · needs about 7 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2025-10 · active

- **What it does:** Vision-language OCR model that compresses page images into few vision tokens and outputs text or Markdown; about 3.3B parameters in BF16, quantized builds fit in 4-6 GB.
- **Good at:** Long documents, multilingual, widely adopted (about 1.9M downloads).
- **Weak at:** 3B; DeepSeek-OCR-2 (Apache-2.0, 2026-01) follows it.
- **What people say:** Suggested as a cheaper option for long documents, since its page compression keeps the token count low. Users also list it among open-weight OCR models they switch between.
- **Links:** [Hugging Face](https://huggingface.co/deepseek-ai/DeepSeek-OCR)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50233587) · [2](https://news.ycombinator.com/item?id=49373639)
- **Popularity:** 3,348 Hugging Face likes · 1,901,935 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49376554)

### DeepSeek-OCR-2

**neural-model** · by DeepSeek · 3B params · needs about 8.1 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Vision-language model for document OCR that converts page images into text, with a Markdown or layout-style output. It is the follow-up to DeepSeek-OCR in the same repository line.
- **Good at:** Document page parsing into text from a single open model card with a Transformers entry point.
- **Weak at:** Needs custom code from its repository and a GPU-class setup; it is a page model, not a whole archive pipeline.
- **What people say:** Users ask how to run and fine-tune the model, and one asks about running it with vLLM on Kubernetes. A commenter argues the architecture is not novel because the SAM backbone is the real vision encoder, and another asks for a comparison with LightOnOCR-2-1B, which the authors say OmniDocBench does not suit. One thread reports that a community demo was slow until its backend added concurrency and GPUs.
- **Links:** [Hugging Face](https://huggingface.co/deepseek-ai/DeepSeek-OCR-2)
- **Discussion:** [1](https://huggingface.co/deepseek-ai/DeepSeek-OCR-2/discussions/4) · [2](https://huggingface.co/deepseek-ai/DeepSeek-OCR-2/discussions/9) · [3](https://huggingface.co/deepseek-ai/DeepSeek-OCR-2/discussions/1) · [4](https://huggingface.co/deepseek-ai/DeepSeek-OCR-2/discussions/2)
- **Popularity:** 1,135 Hugging Face likes · 131,304 recent downloads · licence on record: apache-2.0

### Docling

**library** · by IBM Research and the Docling project · n/a (pipelines plus Granite-Docling VLM) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (individual models carry their own licences) · released 2024-07 · active

- **What it does:** Parses PDFs, Office files, HTML and images into Markdown or JSON with layout, tables and OCR, and can run the Granite-Docling vision model; paperless-gpt can use a Docling Server as an OCR provider.
- **Good at:** Structured document conversion with a large community (about 71k stars).
- **Weak at:** Heavier install than Tesseract; a docling v1 API change broke paperless-gpt OCR requests.
- **What people say:** Used by paperless-gpt as a self-hosted OCR provider; a user filed a break after Docling API changes.
- **Links:** [Repo](https://github.com/docling-project/docling)
- **Discussion:** [1](https://github.com/icereed/paperless-gpt/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 71,363 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Docling simplifies document processing by parsing diverse formats — including advanced PDF understanding — and providing seamless integrations with the generative AI ecosystem.” [source](https://github.com/docling-project/docling)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50711685) · [2](https://news.ycombinator.com/item?id=50232417) · [3](https://github.com/docling-project/docling/issues/3910)

### Docspell

**tool-app** · by community (eikek) · n/a (Stanford CoreNLP based classification) params · needs about 2 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0-or-later · released 2019 · maintained

- **What it does:** Personal document manager that learns from existing documents with classical ML and NLP to suggest correspondents, tags and dates, runs OCR via tesseract and ocrmypdf when needed, and ships as Docker, deb, zip, nix and Helm.
- **Good at:** Learned suggestions with no LLM at all; low resource use.
- **Weak at:** Uses the GPL Stanford CoreNLP library; no LLM features in the README.
- **What people say:** Self-hosters run it on a spare x86 box or a Raspberry Pi with Postgres and back it up with pg_dump. One user reported OCR failing through ocrmypdf with a Tesseract language-list error.
- **Links:** [Repo](https://github.com/eikek/docspell)
- **Discussion:** [1](https://news.ycombinator.com/item?id=33634886) · [2](https://news.ycombinator.com/item?id=32324773) · [3](https://github.com/eikek/docspell/issues/2504)
- **Popularity:** 2,355 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Docspell is a personal document organizer.” [source](https://github.com/eikek/docspell)
- **Discussions that name it:** [1](https://github.com/eikek/docspell/issues/1417)

### dots.ocr

**neural-model** · by dots-studio (rednote-hilab) · 3.04B params · needs about 6.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2025-07 · active

- **What it does:** Single VLM that does OCR, layout detection, reading order, tables and formulas in many languages.
- **Good at:** One model for the whole parsing stage.
- **Weak at:** 3B; the research did not read user bug reports.
- **Research note (no link, unverified):** Listing and model card only.
- **Links:** [Hugging Face](https://huggingface.co/dots-studio/dots.ocr)
- **Popularity:** 1,337 Hugging Face likes · 182,411 recent downloads · licence on record: mit

### GLM-OCR

**neural-model** · by Z.ai (Zhipu) · 1.3B params · needs about 3.8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2026-01 · active

- **What it does:** Small OCR vision-language model for Chinese, English, French, Spanish, Russian, German, Japanese and Korean used by paperless-gpt through Ollama or llama.cpp.
- **Good at:** Fast on plain text; runs on a 16 GB Mac Mini and even CPU-only ARM servers.
- **Weak at:** Tables come out as HTML and little other Markdown; broke in paperless-gpt with Ollama's default 2048 context.
- **What people say:** Reported working after setting num_ctx near 10k and capping scan DPI near 150; one user preferred LightOnOCR-2 1B for speed but it also emits HTML tables.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/GLM-OCR)
- **Discussion:** [1](https://github.com/icereed/paperless-gpt/issues/880)
- **Popularity:** 2,225 Hugging Face likes · 2,520,495 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49577756) · [2](https://news.ycombinator.com/item?id=49421088) · [3](https://news.ycombinator.com/item?id=48937089)

### Granite-Docling v2 (500M and 2B)

**neural-model** · by IBM · 0.54B / 2B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** Successor to Granite-Docling 258M: outputs DocLang with element type, box, reading order and full table cells; better multilingual and handwriting, picture captioning and task prompts; 500M is a 2026-07 release and 2B followed 2026-11.
- **Good at:** Structure-preserving conversion at under 1 GB.
- **Weak at:** Printed text still more accurate than handwriting.
- **Research note (no link, unverified):** Listing and model card only.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-docling-v2-500m)
- **Family** (as declared on Hugging Face): fine-tuned from [Granite 4.0 (350M, H-Micro 3B)](../documents-text/summarization.md#granite-40-350m-h-micro-3b)
- **Popularity:** 173 Hugging Face likes · 4,700 recent downloads · licence on record: apache-2.0

### LightOnOCR-2 1B

**neural-model** · by LightOn · 1B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** End-to-end OCR vision model for PDFs, tables and forms in English, French, German, Spanish, Italian, Dutch, Portuguese, Swedish, Danish, Chinese and Japanese.
- **Good at:** Fast on CPU and small; Apache-2.0.
- **Weak at:** Tables as HTML.
- **What people say:** A paperless-gpt user on a CPU-only Ampere server runs it as their OCR model for speed.
- **Links:** [Hugging Face](https://huggingface.co/lightonai/LightOnOCR-2-1B)
- **Family** (as declared on Hugging Face): superseded by [LightOnOCR-3](../documents-text/document-ocr-and-parsing-small-vlms.md#lightonocr-3)
- **Discussion:** [1](https://github.com/icereed/paperless-gpt/issues/880)
- **Popularity:** 848 Hugging Face likes · 375,665 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “LightOnOCR-2 is an efficient end-to-end 1B-parameter vision-language model for converting documents (PDFs, scans, images) into clean, naturally ordered text without relying on brittle pipelines.” [source](https://huggingface.co/lightonai/LightOnOCR-2-1B)

### MiniCPM-OCR 1.0 and MiniCPM-V

**neural-model** · by OpenBMB · 1.3B (MiniCPM-OCR 1.0) params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** OCR and document parsing suite built on MiniCPM-V 4.6 with table and formula recognition, plus a verifier model; the earlier minicpm-v is the README example model in paperless-gpt and a model paperless-ngx users report as working well.
- **Good at:** Small enough for a laptop; document parsing with verification.
- **Weak at:** Newer, little field data in paperless threads.
- **What people say:** A paperless-ngx thread said minicpm-v 4.5 is a small local model that reportedly works well for OCR.
- **Links:** [Hugging Face](https://huggingface.co/openbmb/MiniCPM-OCR-1.0)
- **Family** (as declared on Hugging Face): fine-tuned from [openbmb/MiniCPM-V-4.6](https://huggingface.co/openbmb/MiniCPM-V-4.6)
- **Discussion:** [1](https://github.com/paperless-ngx/paperless-ngx/discussions/12023)
- **Popularity:** 253 Hugging Face likes · 477,081 recent downloads · licence on record: apache-2.0

### Nanonets-OCR2 3B

**neural-model** · by Nanonets · 3.8B (Qwen2.5-VL-3B base) params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: not declared in the card tags seen; the Qwen2.5-VL-3B base is under a research licence, so check before commercial use · released 2025-10 · active

- **What it does:** Vision-language model fine-tuned to turn document pages into Markdown including tables, equations, checkboxes and signatures; a community Ollama build exists.
- **Good at:** Clean Markdown on German and mixed office documents; users found it far better than Qwen2.5-VL 7B.
- **Weak at:** Repetition loops on receipts and some letters; HTML tables; an early build produced rubbish when Ollama flash attention was on.
- **What people say:** Maintainer called it a perfect fit; users reported mixed results, fixed loops with repeat penalty 1.2 and low temperature, and said it beat Mistral OCR and ChatGPT in their tests.
- **Links:** [Hugging Face](https://huggingface.co/nanonets/Nanonets-OCR2-3B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-VL-3B](../vision/video-question-answering-small-video-llms.md#qwen25-vl-3b)
- **Discussion:** [1](https://github.com/icereed/paperless-gpt/issues/464)
- **Popularity:** 518 Hugging Face likes · 580,120 recent downloads

### NuMarkdown-8B-Thinking

**neural-model** · by NuMind · 8B params · needs about 19.9 GB of memory (estimate) · runs on nvidia, apple · licence: MIT · released 2025-07 · active

- **What it does:** Vision-language model fine-tuned from Qwen 2.5-VL 7B to turn documents into clean Markdown, producing reasoning tokens about page layout before the Markdown output. Its card aims it at RAG ingestion.
- **Good at:** Documents with unusual layouts and complex tables, according to the card.
- **Weak at:** Reasoning output makes it slower than non-thinking OCR models; its metadata lists NuExtract3 as a new version of the line.
- **What people say:** Users report that inference is very slow on large page renders, and maintainers suggest lowering the DPI or min_pixels and using vLLM instead of transformers. Users ask how to handle multi-page PDFs, and the answer given is to split each page and send it separately within the 32k context. One thread reports a vLLM import error that was resolved on the user's side.
- **Links:** [Hugging Face](https://huggingface.co/numind/NuMarkdown-8B-Thinking)
- **Discussion:** [1](https://huggingface.co/numind/NuMarkdown-8B-Thinking/discussions/4) · [2](https://huggingface.co/numind/NuMarkdown-8B-Thinking/discussions/7) · [3](https://huggingface.co/numind/NuMarkdown-8B-Thinking/discussions/6)

### olmOCR

**tool-app** · by Allen Institute for AI · 7B VLM pipeline params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025 · active

- **What it does:** Toolkit that converts PDFs and images into clean Markdown with a 7B vision-language model; local inference needs a recent NVIDIA GPU with at least 12 GB.
- **Good at:** Good Markdown for long documents and tables.
- **Weak at:** Needs 12 GB VRAM and 30 GB disk; served with vLLM, not Ollama, so awkward for paperless setups.
- **What people say:** A paperless-gpt thread noted it is served via vLLM and suggested waiting for an Ollama port of related models.
- **Links:** [Repo](https://github.com/allenai/olmocr)
- **Discussion:** [1](https://github.com/icereed/paperless-gpt/issues/464)
- **Popularity:** 19,870 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A toolkit for converting PDFs and other image-based document formats into clean, readable, plain text format.” [source](https://github.com/allenai/olmocr)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49336738) · [2](https://news.ycombinator.com/item?id=48646125) · [3](https://github.com/allenai/olmocr/issues/33) · [4](https://github.com/allenai/olmocr/issues/302)

### PaddleOCR-VL

**neural-model** · by Baidu (PaddlePaddle) · 0.9B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** Document-parsing vision-language model on an ERNIE-4.5 0.3B base covering text, tables, formulas and charts across about 109 languages; paperless-ai uses PaddleOCR locally.
- **Good at:** Compact multilingual parser.
- **Weak at:** Custom code and PaddlePaddle stack; setup harder than an Ollama model.
- **What people say:** Paperless-gpt users asked for PP-OCRv6 with hOCR output as a local OCR provider.
- **Links:** [Hugging Face](https://huggingface.co/PaddlePaddle/PaddleOCR-VL) · [Repo](https://github.com/PaddlePaddle/PaddleOCR)
- **Family** (as declared on Hugging Face): fine-tuned from [baidu/ERNIE-4.5-0.3B-Paddle](https://huggingface.co/baidu/ERNIE-4.5-0.3B-Paddle); superseded by [PaddleOCR-VL-1.6](../documents-text/document-ocr-and-parsing-small-vlms.md#paddleocr-vl-16)
- **Discussion:** [1](https://github.com/icereed/paperless-gpt/discussions)
- **Popularity:** 93,646 GitHub stars · 1,575 Hugging Face likes · 41,190 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49298968) · [2](https://news.ycombinator.com/item?id=49387167) · [3](https://news.ycombinator.com/item?id=48357036)

### paperless-ai

**tool-app** · by community (clusterzx) · n/a (Ollama, vLLM, LM Studio, LiteLLM, or cloud) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024 · active

- **What it does:** Fills metadata automatically on a schedule or via a Paperless-ngx workflow, offers hybrid keyword plus vector RAG chat with sources, runs PaddleOCR locally, and in v4 can run as a standalone archive with an MCP server.
- **Good at:** Ask-your-archive chat; per-document-type prompt rules; standalone mode.
- **Weak at:** The author calls it a hobby project, much of v4 was written with AI coding tools and it carries no warranty; it should stay off the open internet.
- **What people say:** Users report unexpected OpenAI API usage with no new documents, and metadata defaulting to German for English documents. Requests include SSO integration with Authentik and a fix for errors talking to Paperless-ngx.
- **Links:** [Repo](https://github.com/clusterzx/paperless-ai)
- **Discussion:** [1](https://github.com/clusterzx/paperless-ai/issues/31) · [2](https://github.com/clusterzx/paperless-ai/issues/2) · [3](https://github.com/clusterzx/paperless-ai/issues/562) · [4](https://github.com/clusterzx/paperless-ai/issues/29)
- **Popularity:** 6,201 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Paperless-AI analyzes your documents and fills in title, tags, correspondent, document type, date and custom fields – and lets you ask questions about your whole archive in natural language, with answers that cite their sources.” [source](https://github.com/clusterzx/paperless-ai)

### paperless-gpt

**tool-app** · by community (icereed) · n/a (Ollama or any OpenAI-compatible server) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024 · active

- **What it does:** Companion that generates titles, tags, correspondents, document types and dates and extracts custom fields with an LLM, adds LLM-based OCR through a vision model (minicpm-v is the README example), Docling Server or cloud OCR, and can rebuild a searchable PDF text layer.
- **Good at:** Manual-review or automatic modes; customisable prompts; document linking.
- **Weak at:** OCR loops or hangs on some documents; GLM-OCR produced runaway code fences until context was raised; HTML tables; breaking changes from upstream APIs.
- **What people say:** Users solved GLM-OCR garbage by raising Ollama num_ctx to about 10k and capping DPI near 150; Nanonets OCR users needed repeat penalty 1.2 to stop loops; Qwen3-VL and Qwen3.5 reportedly handle layout and handwriting better but loop or run slower.
- **Links:** [Repo](https://github.com/icereed/paperless-gpt)
- **Discussion:** [1](https://github.com/icereed/paperless-gpt/issues/880) · [2](https://github.com/icereed/paperless-gpt/issues/464) · [3](https://github.com/icereed/paperless-gpt/discussions/965) · [4](https://github.com/icereed/paperless-gpt/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 2,867 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44308682) · [2](https://github.com/icereed/paperless-gpt/issues/20)

### paperless-ngx (with built-in AI features)

**tool-app** · by community (paperless-ngx) · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2022 · active

- **What it does:** The main open-source document management system, with a database-backed archive, OCR, workflows and, in 3.x, AI suggestions and an LLM retrieval index configured through PAPERLESS_AI_LLM_BACKEND and endpoint settings; an openai-like backend connects any local OpenAI-compatible server.
- **Good at:** Large community (about 49k stars); a stable archive that AI add-ons plug into.
- **Weak at:** Maintainers do not want core to take on LLM OCR and prefer a plugin approach; AI endpoints have had bugs (HTTP 500 on suggestions in v3.0.5); users ask for lower RAM.
- **What people say:** A user asking for models for an 8 GB Quadro P4000 was told to take Qwen3.5-9B at a Q4_K_XL quant and avoid a 1-bit 27B because structured output needs accuracy; another asked for LLM OCR because Tesseract is only ok on handwriting and complex layouts.
- **Links:** [Repo](https://github.com/paperless-ngx/paperless-ngx) · [Home](https://docs.paperless-ngx.com/)
- **Discussion:** [1](https://github.com/paperless-ngx/paperless-ngx/discussions/13870) · [2](https://github.com/paperless-ngx/paperless-ngx/discussions/12023) · [3](https://github.com/paperless-ngx/paperless-ngx/discussions?discussions_q=AI+LLM)
- **Popularity:** 48,892 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Paperless-ngx is a document management system that transforms your physical documents into a searchable online archive so you can keep, well, _less paper_.” [source](https://github.com/paperless-ngx/paperless-ngx)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50711793) · [2](https://news.ycombinator.com/item?id=50711761)

### Papra

**tool-app** · by community (papra-hq) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2025 · active

- **What it does:** Minimal document archive with OCR, full-text search, tags and rule-based Tagging Rules; the README lists AI tagging as coming maybe one day.
- **Good at:** Light, clean, email ingestion.
- **Weak at:** No AI yet.
- **What people say:** A pull request adds in-browser preview for Word, Excel and PowerPoint files, including OpenDocument formats.
- **Links:** [Repo](https://github.com/papra-hq/papra)
- **Discussion:** [1](https://github.com/papra-hq/papra/pull/787)
- **Popularity:** 5,792 GitHub stars · licence on record: AGPL-3.0

### Qianfan-OCR

**neural-model** · by Baidu · 4.7B params · needs about 11.4 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** End-to-end document intelligence model covering OCR and document parsing, released with a technical report on arXiv. The card describes it as a unified model rather than a detector plus recognizer pipeline.
- **Good at:** Parsing scanned and digital documents to structured text in one pass.
- **Weak at:** Larger than classic OCR engines, so it needs a GPU-class machine and is slower per page.
- **What people say:** Users ask which transformers and vLLM versions to pin, and a maintainer explains that vLLM's default skip_special_tokens setting drops the grounding coordinate tokens from the output. One serve run fails with a tuple-division TypeError that a newer vLLM release resolves. Users also ask how to run it under Ollama or llama.cpp, one thread reports that a GGUF build does not accept images, and another reports weak Hindi and English recognition on handwriting-style images.
- **Links:** [Hugging Face](https://huggingface.co/baidu/Qianfan-OCR) · [Paper](https://arxiv.org/abs/2603.13398)
- **Discussion:** [1](https://huggingface.co/baidu/Qianfan-OCR/discussions/8) · [2](https://huggingface.co/baidu/Qianfan-OCR/discussions/15) · [3](https://huggingface.co/baidu/Qianfan-OCR/discussions/2) · [4](https://huggingface.co/baidu/Qianfan-OCR/discussions/7)
- **Popularity:** 881 Hugging Face likes · 15,737 recent downloads · licence on record: apache-2.0

### Qwen3.5 9B

**neural-model** · by Alibaba (Qwen) · 9B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Multimodal 9B model recommended by a community member as the metadata model for paperless-ngx AI on an 8 GB GPU at Q4_K_XL, and used for OCR and layout work on CPU in paperless-gpt.
- **Good at:** Handles layout, tables and handwriting better than the small OCR-only models according to users.
- **Weak at:** Slower; repetition loops reported in OCR.
- **What people say:** Recommended over a 1-bit 27B; a CPU user ran the 9B successfully.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-9B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-9B-Base](https://huggingface.co/Qwen/Qwen3.5-9B-Base); others here built on it: [scadcoder-qwen3.5-9b](../long-tail-domains/text-to-cad.md#scadcoder-qwen35-9b), [Estragon-9B](../mid-size-single-job-llms/engine-verified-language-coders.md#estragon-9b), [CaptchaKraken v1.2](../security-ops/captcha-and-visual-challenge-solving-threat-model-beside-bot-defence.md#captchakraken-v12), [Clairic-flash](../documents-text/receipt-and-invoice-extraction-to-json.md#clairic-flash), [Cloudflare Clef Flash (9B)](../agents-safety/decision-pick-one-of-n-encoders.md#cloudflare-clef-flash-9b), [Lumine 2](../robotics-games-simulation/game-playing-and-npc-agents.md#lumine-2) and 10 more
- **Discussion:** [1](https://github.com/paperless-ngx/paperless-ngx/discussions/13870) · [2](https://github.com/icereed/paperless-gpt/issues/880)
- **Popularity:** 2,390 Hugging Face likes · 5,354,462 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50604696) · [2](https://news.ycombinator.com/item?id=50514378)

### Unlimited-OCR / Unlimited-OCR-2

**neural-model** · by Baidu · 3.34B params · needs about 7 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2026-06 · active

- **What it does:** Baidu multilingual OCR vision-language model; the first has about 5M downloads and a GGUF build exists; version 2 followed 2026-10.
- **Good at:** Very high adoption; GGUF available.
- **Weak at:** Card has no written description; the research could not read capability claims.
- **Research note (no link, unverified):** Listing and model card only.
- **Links:** [Hugging Face](https://huggingface.co/baidu/Unlimited-OCR)
- **Popularity:** 4,941 Hugging Face likes · 5,007,649 recent downloads · licence on record: mit

### Granite-Docling 258M

**neural-model** · by IBM · 258M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2025-09 · superseded

- **What it does:** Tiny vision-language model that converts a page image into structured Docling markup covering layout, tables, equations, code and charts; MLX and WebGPU demos exist and v2 in 500M and 2B sizes now supersedes it.
- **Good at:** Smallest end-to-end document converter, runs on CPU or in a browser.
- **Weak at:** English-focused; lower quality than 3B+ OCR VLMs on hard scans.
- **Research note (no link, unverified):** Hub downloads are high.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-docling-258M)
- **Family** (as declared on Hugging Face): others here built on it: [chart-to-table-multilingual-small](../documents-text/chart-and-figure-to-data-table.md#chart-to-table-multilingual-small)
- **Popularity:** 1,304 Hugging Face likes · 626,831 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Granite Docling is a multimodal Image-Text-to-Text model engineered for efficient document conversion.” “Granite Docling 258M builds upon the Idefics3 architecture, but introduces two key modifications: it replaces the vision encoder with siglip2-base-patch16-512 and substitutes the language model with a Granite 165M LLM.” [source](https://huggingface.co/ibm-granite/granite-docling-258M)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “However, Granite-Docling is not intended for general image understanding.” [source](https://huggingface.co/ibm-granite/granite-docling-258M)

## Where to watch

- github.com/icereed/paperless-gpt
- github.com/clusterzx/paperless-ai
- github.com/paperless-ngx/paperless-ngx discussions (AI and OCR plugin threads)
- r/selfhosted and r/paperless
- huggingface.co models tagged ocr and document-parse
