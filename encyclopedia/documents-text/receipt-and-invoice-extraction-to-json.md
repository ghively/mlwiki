# Receipt and invoice extraction to JSON

*Family: [Documents & text](README.md) · 16 entries · maturity: moving-fast · researched 2026-12-02*

Reads a receipt, invoice or similar form (image, PDF or OCR text) and returns the fields you care about, such as vendor, date, totals and line items, as structured JSON.

**Uses:** bookkeeping and expense capture; accounts-payable automation; self-hosted document managers that auto-fill titles and fields; KYC and form processing; turning scans into spreadsheet rows

## State of play

Two approaches now compete. The newer one is template-driven extraction models that take images or text plus a JSON template and fill it in: NuExtract (text-only 1.5 line, then 2.0 and 3), GLM-OCR and Nanonets-OCR with schema prompts, OvisOCR3 and Cloudflare's Clairic-flash, which added confidence scores and character spans per field when it opened its weights in November 2026. The older one chains OCR (Tesseract or Paddle) with templates, regular expressions or token-classification models such as LayoutLMv3, with Donut as the OCR-free option for fine-tuned invoice readers. Self-hosting hobbyists mostly meet these tools through document managers (Paperless-ngx and its AI companion). Practitioners say VLM extractors cope with unseen layouts but must be pinned to low temperature, validated with schemas and checked on line items and numbers, and that lists of an unknown number of objects are still hard for the newest span-style models. For born-digital invoices, a cheaper path is to read the embedded e-invoice XML before doing any OCR. Licences vary, notably non-commercial LayoutLM and Donut fine-tunes and a Qwen research licence on one NuExtract size; the 27B Clairic model does not fit in 16 GB comfortably and is left out.

## What's still missing

Open models still struggle with variable-length lists of line items, multi-page invoices, and reliable numeric consistency checks; neutral evaluation sets for receipts and invoices in many languages are scarce; Clairic (27B) is the strongest open extractor but does not fit comfortably in 16 GB.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Clairic-flash](#clairic-flash) | neural-model | 6.5 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [docext](#docext) | tool-app | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [GLM-OCR (schema extraction mode)](#glm-ocr-schema-extraction-mode) | neural-model | 1.5 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT | active |
| [invoice2data](#invoice2data) | classical-method | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [Mustang Project and Factur-X libraries (e-invoice XML)](#mustang-project-and-factur-x-libraries-e-invoice-xml) | library | 0.2 GB | ≤16 GB | cpu | Apache-2.0 (Mustang); factur-x Python library licence not asserted on GitHub | active |
| [Nanonets-OCR2 (constrained JSON)](#nanonets-ocr2-constrained-json) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | none stated | maintained |
| [NuExtract 2.0 (2B, 4B, 8B)](#nuextract-20-2b-4b-8b) | neural-model | 2.5 GB | ≤16 GB | nvidia, apple, cpu | MIT (2B, 8B); Qwen Research License on 4B | maintained |
| [NuExtract3](#nuextract3) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [Paperless-AI](#paperless-ai) | tool-app | 1 GB | ≤16 GB | cpu | MIT | active |
| [Paperless-ngx](#paperless-ngx) | tool-app | 1 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [Qwen3-VL-30B-A3B-Instruct (Q4_K_M)](#qwen3-vl-30b-a3b-instruct-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3-VL-32B-Instruct (Q4_K_M)](#qwen3-vl-32b-instruct-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Small VLM receipt-to-JSON fine-tunes (Qwen3-VL, LFM2-VL, Qwen3.5)](#small-vlm-receipt-to-json-fine-tunes-qwen3-vl-lfm2-vl-qwen35) | neural-model | 1 GB | ≤16 GB | nvidia, apple, cpu | mostly Apache-2.0 | active |
| [Donut invoice and receipt fine-tunes](#donut-invoice-and-receipt-fine-tunes) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT (CORD v2 and katanaml); Apache-2.0 (mychen76); to-be invoices fine-tune is non-commercial | superseded |
| [LayoutLMv3 invoice and receipt token classifiers](#layoutlmv3-invoice-and-receipt-token-classifiers) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-SA-4.0 (non-commercial) | superseded |
| [NuExtract 1.5 and tiny (text-only)](#nuextract-15-and-tiny-text-only) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | MIT | superseded |

## Entries

### Clairic-flash

**neural-model** · by Cloudflare · 9B (10B stored) params · needs about 6.5 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Qwen3.5-9B based extraction model that takes a state (text or JSON), up to four images or PDF pages, and a schema of typed fields (text, number, date, list, estimate, forecast) and returns a value with confidence, null probability and character spans for each field.
- **Good at:** Per-field confidence and evidence spans for routing to human review; line items returned as rows; uses constrained decoding via xgrammar.
- **Weak at:** Cloudflare's own evaluations only; reported to struggle with lists of an unknown number of objects; a 9B model needs about 6 GB quantised.
- **What people say:** HN users liked the Apache licence and cost but one found it unsuitable for variable-length lists, another noted it works for predefined templates rather than general invoice OCR, and a third suggested a 32 GB Mac for low-volume local use.
- **Links:** [Hugging Face](https://huggingface.co/Cloudflare/clairic-flash) · [Home](https://blog.cloudflare.com/open-clairic/)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.5 small family (0.8B, 2B, 4B, 9B) and Qwen3-4B-Instruct-2507](../agents-safety/tool-function-calling-small-llms.md#qwen35-small-family-08b-2b-4b-9b-and-qwen3-4b-instruct-2507)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50710269) · [2](https://news.ycombinator.com/item?id=50155907)
- **Popularity:** 93 Hugging Face likes · 2,452 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50710666)

### docext

**tool-app** · by Nanonets · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** On-premises OCR-free toolkit for unstructured data extraction (fields and tables), markdown conversion and benchmarking, driven by local vision-language models.
- **Good at:** Ready UI and API for field and table extraction without a cloud.
- **Weak at:** Last code push March 2026; depends on Nanonets models.
- **What people say:** Introduced on HN as open-source, cross-platform extraction with no OCR; modest discussion.
- **Links:** [Repo](https://github.com/NanoNets/docext)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43651477)
- **Popularity:** 2,087 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/NanoNets/docext/issues/5) · [2](https://github.com/NanoNets/docext/issues/30) · [3](https://github.com/NanoNets/docext/issues/40)

### GLM-OCR (schema extraction mode)

**neural-model** · by Zhipu AI (Z.ai) · 0.9B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT · released 2026-01 · active

- **What it does:** OCR model that can also fill a JSON schema from a prompt, so one small model can read an invoice and return fields.
- **Good at:** Tiny extractor with many serving options.
- **Weak at:** Users asked the maintainers for working extraction prompt demos; field accuracy needs checking.
- **What people say:** A GitHub issue asks for a structured-information prompt demo; HN users see it as the quick-start OCR model.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/GLM-OCR) · [Repo](https://github.com/zai-org/GLM-OCR)
- **Discussion:** [1](https://github.com/zai-org/GLM-OCR/issues/23) · [2](https://news.ycombinator.com/item?id=47370066)
- **Popularity:** 7,622 GitHub stars · 2,225 Hugging Face likes · 2,520,495 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “GLM-OCR is a multimodal OCR model for complex document understanding, built on the GLM-V encoder–decoder architecture.” “The model integrates the CogViT visual encoder pre-trained on large-scale image–text data, a lightweight cross-modal connector with efficient token downsampling, and a GLM-0.5B language decoder.” [source](https://huggingface.co/zai-org/GLM-OCR)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Note that the SDK is currently designed for document parsing tasks only.” [source](https://huggingface.co/zai-org/GLM-OCR)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49577756) · [2](https://news.ycombinator.com/item?id=49421088) · [3](https://news.ycombinator.com/item?id=48937089) · [4](https://github.com/zai-org/GLM-OCR/issues/10)

### invoice2data

**classical-method** · by invoice-x (community) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** Python library that extracts fields from PDF invoices using supplier templates (regex and keywords) on text from pdftotext, Tesseract or similar.
- **Good at:** Deterministic, fast, auditable for suppliers you see repeatedly.
- **Weak at:** Needs a template per supplier and fails on unfamiliar layouts.
- **What people say:** Its maintainer says on HN it works better than generic extractors for someone who processes the same document type repeatedly.
- **Links:** [Repo](https://github.com/invoice-x/invoice2data)
- **Discussion:** [1](https://news.ycombinator.com/item?id=26090435) · [2](https://news.ycombinator.com/item?id=21844994)
- **Popularity:** 2,261 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/invoice-x/invoice2data/issues/340)

### Mustang Project and Factur-X libraries (e-invoice XML)

**library** · by ZUGFeRD community; Akretion · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (Mustang); factur-x Python library licence not asserted on GitHub · released unknown · active

- **What it does:** Read, validate and write the XML embedded in e-invoice PDFs (Factur-X, ZUGFeRD, XRechnung) so born-digital invoices need no OCR at all.
- **Good at:** Perfect-accuracy field extraction when the invoice carries structured XML.
- **Weak at:** Only works on invoices that include the XML; no help for scans.
- **What people say:** HN readers note you can embed structured XML in a PDF invoice and that a template extractor can fill it for later use.
- **Links:** [Repo](https://github.com/ZUGFeRD/mustangproject)
- **Discussion:** [1](https://news.ycombinator.com/item?id=18387090) · [2](https://news.ycombinator.com/item?id=50710269)
- **Popularity:** 504 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/ZUGFeRD/mustangproject/issues/641) · [2](https://github.com/ZUGFeRD/mustangproject/issues/640) · [3](https://github.com/ZUGFeRD/mustangproject/issues/215) · [4](https://github.com/ZUGFeRD/mustangproject/issues/536) · [5](https://github.com/ZUGFeRD/mustangproject/issues/279)

### Nanonets-OCR2 (constrained JSON)

**neural-model** · by Nanonets · 3.8B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: none stated · released 2025-10 · maintained

- **What it does:** Image-to-Markdown model with semantic tags; the vendor suggests a slightly bigger model with constrained decoding can emit JSON directly; also the engine in the docext toolkit.
- **Good at:** Signatures, watermarks, checkboxes and tagged fields.
- **Weak at:** No licence statement.
- **What people say:** A Nanonets engineer on HN argues you can skip markdown-then-LLM by constraint-decoding JSON straight from the model.
- **Links:** [Hugging Face](https://huggingface.co/nanonets/Nanonets-OCR2-3B) · [Repo](https://github.com/NanoNets/docext)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-VL-3B](../vision/video-question-answering-small-video-llms.md#qwen25-vl-3b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46699784)
- **Popularity:** 2,087 GitHub stars · 518 Hugging Face likes · 580,120 recent downloads · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/NanoNets/docext/issues/5) · [2](https://github.com/NanoNets/docext/issues/30) · [3](https://github.com/NanoNets/docext/issues/40)

### NuExtract 2.0 (2B, 4B, 8B)

**neural-model** · by NuMind · 2B / 4B / 8B params · needs about 2.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT (2B, 8B); Qwen Research License on 4B · released 2025-05 · maintained

- **What it does:** Multimodal Qwen-VL based extractors that fill a JSON template from text or images with types like date-time, enum and multi-label.
- **Good at:** Three size options and GGUF builds; a clear template language.
- **Weak at:** Superseded by NuExtract3; the 4B has a non-commercial leaning base licence; Ollama's default temperature is wrong for it.
- **Research note (no link, unverified):** The vendor page warns that default Ollama temperature of 0.7 suits extraction poorly and says to use temperature near 0.
- **Links:** [Hugging Face](https://huggingface.co/numind/NuExtract-2.0-2B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2-VL-2B-Instruct](https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct); superseded by [NuExtract (tiny 0.5B, NuExtract3 4.5B)](../agents-safety/memory-extraction-and-query-expansion.md#nuextract-tiny-05b-nuextract3-45b)
- **Popularity:** 48 Hugging Face likes · 3,243 recent downloads · licence on record: mit

### NuExtract3

**neural-model** · by NuMind · 4B (about 5B on the Hub) params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Qwen3.5-4B based vision-language model that turns text or images plus a JSON template into structured output, also converts documents to Markdown with HTML tables and LaTeX, and can write a template from a description; reasoning and non-reasoning modes.
- **Good at:** Template-based extraction from invoices and forms, missing fields return null, multilingual, FP8, W4A16 and GGUF builds exist.
- **Weak at:** About 9 GB in BF16 so quantised builds are needed on small GPUs; reasoning mode is slower and should not be the default.
- **What people say:** A local-model extraction blog on HN walks through using it for structured extraction from documents; the model page suggests starting in non-reasoning mode for production.
- **Links:** [Hugging Face](https://huggingface.co/numind/NuExtract3) · [Repo](https://github.com/numindai/nuextract)
- **Family** (as declared on Hugging Face): fine-tuned from [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48809187)
- **Popularity:** 276 GitHub stars · 402 Hugging Face likes · 25,837 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “NuExtract3 is a unified 4B vision-language reasoning model for document understanding.” [source](https://huggingface.co/numind/NuExtract3)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It combines strong structured information extraction with high-quality image-to-Markdown conversion, making it suitable for extraction pipelines, OCR, and RAG preprocessing for all types of documents such as scans, receipts, forms, invoices, contracts or tables.” [source](https://huggingface.co/numind/NuExtract3)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49290410)

### Paperless-AI

**tool-app** · by community (clusterzx) · n/a (uses your local LLM) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** AI companion for Paperless-ngx (or its own mini DMS) that uses an OpenAI-compatible local or cloud LLM to title, tag and file documents automatically.
- **Good at:** Adds LLM metadata extraction to the leading self-hosted archive; works with Ollama-style servers.
- **Weak at:** Quality depends on the LLM you point it at.
- **What people say:** Users report that it defaulted to German for titles and tags on English documents, and that it kept making OpenAI requests with no new documents until the container was stopped. Other reports include failed calls to the Paperless-ngx API, and requests for SSO and clearer token-limit labels.
- **Links:** [Repo](https://github.com/clusterzx/paperless-ai)
- **Discussion:** [1](https://github.com/clusterzx/paperless-ai/issues/2) · [2](https://github.com/clusterzx/paperless-ai/issues/31) · [3](https://github.com/clusterzx/paperless-ai/issues/29) · [4](https://github.com/clusterzx/paperless-ai/issues/562) · [5](https://github.com/clusterzx/paperless-ai/issues/680)
- **Popularity:** 6,201 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Paperless-AI analyzes your documents and fills in title, tags, correspondent, document type, date and custom fields – and lets you ask questions about your whole archive in natural language, with answers that cite their sources.” [source](https://github.com/clusterzx/paperless-ai)

### Paperless-ngx

**tool-app** · by Paperless-ngx community · n/a (small trained classifier for tags and correspondents) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2022 · active

- **What it does:** Self-hosted document manager that OCRs scans with OCRmyPDF and Tesseract, indexes them, and learns to suggest tags, correspondents and document types from your existing documents.
- **Good at:** Most popular self-hosted route to searchable, tagged receipts and invoices; huge community (49K stars).
- **Weak at:** Field-level extraction (totals, line items) is not its strength; pairs with add-ons.
- **What people say:** HN users say it adds OCR and good-guess tagging, with a scan-to-Samba-share workflow that OCRs, tags and files automatically.
- **Links:** [Repo](https://github.com/paperless-ngx/paperless-ngx)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37818626) · [2](https://news.ycombinator.com/item?id=37801175)
- **Popularity:** 48,892 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Paperless-ngx is a document management system that transforms your physical documents into a searchable online archive so you can keep, well, _less paper_.” [source](https://github.com/paperless-ngx/paperless-ngx)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50711793) · [2](https://news.ycombinator.com/item?id=50655919) · [3](https://news.ycombinator.com/item?id=50654510)

### Qwen3-VL-30B-A3B-Instruct (Q4_K_M)

**neural-model** · by Alibaba Qwen · 30B (3B active) params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** MoE vision-language model; only 3B parameters active so it reads pages much faster than a dense 32B at similar memory.
- **Good at:** Fast page-to-Markdown and table extraction on 24 GB cards or 32 GB Macs.
- **Weak at:** Less accurate than the dense 32B on hard layouts.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-VL-30B-A3B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-VL-30B-A3B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct)
- **Popularity:** 123 Hugging Face likes · 37,886 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46130801) · [2](https://news.ycombinator.com/item?id=46008969)

### Qwen3-VL-32B-Instruct (Q4_K_M)

**neural-model** · by Alibaba Qwen · 32B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** General vision-language model that reads scanned pages, tables, charts and screenshots and answers in text or Markdown.
- **Good at:** Dense-layout page reading, multi-language OCR, chart questions, following extraction instructions.
- **Weak at:** Slow on CPU; Q4_K_M weights 19.8 GB plus image tokens leave little headroom on 24 GB.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-VL-32B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct)
- **Popularity:** 23 Hugging Face likes · 65,107 recent downloads · licence on record: apache-2.0

### Small VLM receipt-to-JSON fine-tunes (Qwen3-VL, LFM2-VL, Qwen3.5)

**neural-model** · by community · 0.45B to 8B params · needs about 1 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: mostly Apache-2.0 · released 2025-08 · active

- **What it does:** Dozens of narrow fine-tunes such as Japanese-Receipt-VL (LFM2 450M and 3B), Thai receipt LoRAs, Qwen3-VL 2B and 4B receipt extractors with GGUF builds and Xiaomi-OCR-0 CORD LoRAs.
- **Good at:** Cheap per-country receipt readers that run in under 3 GB.
- **Weak at:** Little evaluation, uneven licensing and cards.
- **What people say:** An HN commenter points to a Fireworks cookbook case study on fine-tuning a small model for receipt transcription; the Hub shows many one-off uploads.
- **Links:** [Hugging Face](https://huggingface.co/mradermacher/Japanese-Receipt-VL-3B-JSON-GGUF)
- **Family** (as declared on Hugging Face): quantized from [sabaridsnfuji/Japanese-Receipt-VL-3B-JSON](https://huggingface.co/sabaridsnfuji/Japanese-Receipt-VL-3B-JSON)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50225563)
- **Popularity:** 2 Hugging Face likes · 433 recent downloads · licence on record: apache-2.0

### Donut invoice and receipt fine-tunes

**neural-model** · by NAVER CLOVA plus community (katanaml, mychen76) · about 200M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT (CORD v2 and katanaml); Apache-2.0 (mychen76); to-be invoices fine-tune is non-commercial · released 2022-07 · superseded

- **What it does:** OCR-free encoder-decoder that reads a receipt or invoice image and generates JSON directly; fine-tuned releases for CORD receipts and invoices circulate on the Hub.
- **Good at:** Small, trainable on your own invoices, no OCR step.
- **Weak at:** Resolution limits on dense invoices; community fine-tunes vary in quality and licence.
- **What people say:** HN practitioners say Donut works better than Nougat for invoices and records but that both fail sometimes, so an LLM check is added.
- **Links:** [Hugging Face](https://huggingface.co/naver-clova-ix/donut-base-finetuned-cord-v2) · [Repo](https://github.com/clovaai/donut)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41203306)
- **Popularity:** 6,923 GitHub stars · 122 Hugging Face likes · 2,987 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Donut consists of a vision encoder (Swin Transformer) and a text decoder (BART).” [source](https://huggingface.co/naver-clova-ix/donut-base-finetuned-cord-v2)

### LayoutLMv3 invoice and receipt token classifiers

**neural-model** · by Microsoft plus community fine-tunes · about 133M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2022-04 · superseded

- **What it does:** Token-classification fine-tunes on CORD, FUNSD and invoice sets that label OCR words as vendor, date, total and so on.
- **Good at:** Fast and small on OCR output.
- **Weak at:** Non-commercial licence; needs OCR and annotated data; brittle on new layouts.
- **Research note (no link, unverified):** A Hub search shows many abandoned student fine-tunes.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/layoutlmv3-base)
- **Popularity:** 518 Hugging Face likes · 610,464 recent downloads · licence on record: cc-by-nc-sa-4.0

### NuExtract 1.5 and tiny (text-only)

**neural-model** · by NuMind · 0.5B (tiny) to 3.8B params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-05 · superseded

- **What it does:** Text-to-JSON extraction models; the tiny variant (464M parameters, Qwen1.5-0.5B based) runs on CPU and the 1.5 line adds multilingual and long-text handling.
- **Good at:** Very small structured-extraction model on already-OCR'd text.
- **Weak at:** No image input; superseded by 2.0 and 3.
- **What people say:** An HN commenter was mixed: a good out-of-the-box start for throwaway projects, but worried that fine-tuning later means leaving a model trained on closed data.
- **Links:** [Hugging Face](https://huggingface.co/numind/NuExtract-tiny)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen1.5-0.5B](https://huggingface.co/Qwen/Qwen1.5-0.5B); superseded by [NuExtract (tiny 0.5B, NuExtract3 4.5B)](../agents-safety/memory-extraction-and-query-expansion.md#nuextract-tiny-05b-nuextract3-45b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40833610)
- **Popularity:** 45 Hugging Face likes · 18,415 recent downloads · licence on record: mit

## Where to watch

- huggingface.co/numind
- huggingface.co/Cloudflare (Clairic)
- github.com/NanoNets/docext
- github.com/paperless-ngx and paperless-ai
- HN threads on Clairic and extraction models
- idp-leaderboard.org (read critically)
