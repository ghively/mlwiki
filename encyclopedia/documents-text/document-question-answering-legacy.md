# Document question answering (legacy)

*Family: [Documents & text](README.md) · 9 entries · maturity: mature · researched 2026-12-02*

Answers a natural-language question about a document image, such as an invoice, form or report page, by reading its text and layout.

**Uses:** asking questions about a scanned invoice or form; extracting one field by question rather than by template; benchmarking document understanding; legacy pipelines built on Hugging Face document-question-answering

## State of play

This is a legacy category: the 2021 to 2024 generation (LayoutLM, Donut, Pix2Struct, UDOP, Florence-2 fine-tunes) is still what the Hugging Face document-question-answering pipeline downloads, with the impira LayoutLM model remaining the most downloaded by a wide margin, but nobody starting new work uses them. Today people ask the same questions of a small general vision-language model (Qwen3.5 or Qwen3-VL at 2B to 4B, SmolVLM2) or of an OCR-specialised model that also does understanding (Qianfan-OCR, NuExtract, OvisOCR3). The old models are small and CPU-capable but extractive, English-leaning and often non-commercial in licence. Practitioners say Donut was a good OCR-free choice for invoices and records and that LayoutLM-style models need a separate OCR pass. Open problems are the same as ever: multi-page questions, numeric reasoning over tables and charts, and hallucinated answers.

## What's still missing

None for modern use (small general VLMs fill it); the legacy models mostly lack licences suitable for products and are English-centric.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Qwen3-VL-2B-Instruct](#qwen3-vl-2b-instruct) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu, phone | Apache-2.0 | maintained |
| [Qwen3.5-2B (general VLM for document QA)](#qwen35-2b-general-vlm-for-document-qa) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu, phone | Apache-2.0 | active |
| [SmolVLM2 (500M and 2.2B)](#smolvlm2-500m-and-22b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, browser, phone | Apache-2.0 | maintained |
| [Donut (DocVQA fine-tune)](#donut-docvqa-fine-tune) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, browser | MIT | superseded |
| [Florence-2 DocVQA fine-tune](#florence-2-docvqa-fine-tune) | neural-model | 1.8 GB | ≤16 GB | nvidia, cpu, apple | not stated on the card (base Florence-2 is MIT) | superseded |
| [impira layoutlm-document-qa](#impira-layoutlm-document-qa) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | MIT | superseded |
| [PaliGemma 3B DocVQA (896)](#paligemma-3b-docvqa-896) | neural-model | 3 GB | ≤16 GB | nvidia, cpu, apple | Gemma terms (gated, manual approval) | superseded |
| [Pix2Struct (DocVQA base and large)](#pix2struct-docvqa-base-and-large) | neural-model | 1.2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | superseded |
| [UDOP](#udop) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | superseded |

## Entries

### Qwen3-VL-2B-Instruct

**neural-model** · by Alibaba Qwen · 2B params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu, phone · licence: Apache-2.0 · released 2025-10 · maintained

- **What it does:** Compact VLM with strong OCR and document QA ability; base of FireRed-OCR and many handwriting and receipt fine-tunes; official GGUF.
- **Good at:** General document QA and grounding in two gigabytes.
- **Weak at:** Older than Qwen3.5 but widely supported.
- **What people say:** An HN commenter found Qwen3 8B VL the best at a hard Korean screenshot reading task among local models.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct)
- **Family** (as declared on Hugging Face): others here built on it: [Zero-To-CAD-Qwen3-VL-2B](../long-tail-domains/text-to-cad.md#zero-to-cad-qwen3-vl-2b), [FireRed-OCR](../documents-text/document-ocr-and-parsing-small-vlms.md#firered-ocr), [InternVLA-A1-3B](../robotics-games-simulation/robot-vision-language-action-policies.md#internvla-a1-3b), [Qwen3-VL-Embedding (2B / 8B)](../retrieval-embeddings/multimodal-embeddings-text-image-audio.md#qwen3-vl-embedding-2b--8b), [Qwen3-VL-Reranker-2B](../retrieval-embeddings/rerankers.md#qwen3-vl-reranker-2b), [Qwen3-VL-2B NABirds LoRA (vision-language fine-tune)](../science-bio-medical/bird-photo-classification.md#qwen3-vl-2b-nabirds-lora-vision-language-fine-tune) and 2 more
- **Discussion:** [1](https://news.ycombinator.com/item?id=46924075)
- **Popularity:** 508 Hugging Face likes · 1,054,943 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47055987) · [2](https://news.ycombinator.com/item?id=45773063)

### Qwen3.5-2B (general VLM for document QA)

**neural-model** · by Alibaba Qwen · 2.3B params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu, phone · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Small general vision-language model that answers questions about document images and is the base for several OCR specialists (OvisOCR3, Xiaomi-OCR-0, NuExtract3 use Qwen3.5 sizes).
- **Good at:** The practical modern replacement for legacy DocQA models; GGUF everywhere.
- **Weak at:** Specialist OCR models still score better on dense page parsing and guides say general VLMs rank lower on full-page conversion.
- **What people say:** A 2026 guide says general models like Qwen3.5 and Gemma 4 can read documents but score lower than specialists on whole-page conversion; HN users find Qwen3 VL strong for Korean screenshots.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-2B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-2B-Base](https://huggingface.co/Qwen/Qwen3.5-2B-Base); others here built on it: [RynnBrain 1.1 (2B and 9B)](../robotics-games-simulation/embodied-reasoning-drone-and-driving-scene-vlms-robobrain-rynnbrain-ua.md#rynnbrain-11-2b-and-9b), [GameScaling and GameDojo (THUSI-Lab)](../robotics-games-simulation/game-playing-and-npc-agents.md#gamescaling-and-gamedojo-thusi-lab), [FRIDA-Embeddings-V2-2B](../retrieval-embeddings/language-specific-retrieval-models.md#frida-embeddings-v2-2b), [BrailleQwen-2B](../long-tail-domains/braille-ocr.md#brailleqwen-2b), [MiniCPM-OCR Jev](../documents-text/document-ocr-and-parsing-small-vlms.md#minicpm-ocr-jev)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46924075)
- **Popularity:** 500 Hugging Face likes · 4,854,633 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50473269) · [2](https://news.ycombinator.com/item?id=50355108) · [3](https://news.ycombinator.com/item?id=50344366)

### SmolVLM2 (500M and 2.2B)

**neural-model** · by Hugging Face · 0.5B / 2.2B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser, phone · licence: Apache-2.0 · released 2025-02 · maintained

- **What it does:** Small open VLMs with strong document and OCR training that run in the browser and on phones; the base for SmolDocling and Granite-Docling lineage.
- **Good at:** Very low memory with permissive licence and GGUF.
- **Weak at:** Short-answer quality is below 4B-class models.
- **What people say:** People mostly mention SmolVLM2 as a tiny, fast vision model they'd use or have used for real-time and on-device work, such as home video surveillance via llama-server, reading player jersey numbers in a sports-tracking pipeline, and semantic photo search ideas. Commenters praise its speed and small size, but the comments are mostly suggestions and plans rather than detailed reports, and none discuss document question answering.
- **Links:** [Hugging Face](https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct)
- **Family** (as declared on Hugging Face): fine-tuned from [HuggingFaceTB/SmolVLM-Instruct](https://huggingface.co/HuggingFaceTB/SmolVLM-Instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43943706) · [2](https://news.ycombinator.com/item?id=46294477) · [3](https://news.ycombinator.com/item?id=47079357) · [4](https://news.ycombinator.com/item?id=44429236) · [5](https://news.ycombinator.com/item?id=46766571)
- **Popularity:** 344 Hugging Face likes · 197,119 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “SmolVLM is not intended for high-stakes scenarios or critical decision-making processes that affect an individual's well-being or livelihood.” [source](https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct)

### Donut (DocVQA fine-tune)

**neural-model** · by NAVER CLOVA · about 200M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, browser · licence: MIT · released 2022-07 · superseded

- **What it does:** OCR-free Swin encoder with BART-style decoder that reads the image directly and generates the answer; the same base has CORD, RVL-CDIP and invoice fine-tunes.
- **Good at:** No OCR step, good for fine-tuning on invoices and receipts; ONNX builds for the browser.
- **Weak at:** Low-resolution input hurts dense pages; repo not updated since July 2024.
- **What people say:** An HN commenter says Donut works better than Nougat for invoices and records, while another notes it needs fine-tuning and an LLM check on top.
- **Links:** [Hugging Face](https://huggingface.co/naver-clova-ix/donut-base-finetuned-docvqa) · [Repo](https://github.com/clovaai/donut)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41203306) · [2](https://news.ycombinator.com/item?id=36116060)
- **Popularity:** 6,923 GitHub stars · 285 Hugging Face likes · 8,086 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Donut consists of a vision encoder (Swin Transformer) and a text decoder (BART).” [source](https://huggingface.co/naver-clova-ix/donut-base-finetuned-docvqa)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is fine-tuned on DocVQA, a document visual question answering dataset.” [source](https://huggingface.co/naver-clova-ix/donut-base-finetuned-docvqa)
- **Discussions that name it:** [1](https://github.com/clovaai/donut/issues/161) · [2](https://github.com/clovaai/donut/issues/45)

### Florence-2 DocVQA fine-tune

**neural-model** · by Hugging Face M4 team · 0.82B params · needs about 1.8 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: not stated on the card (base Florence-2 is MIT) · released 2024-06 · superseded

- **What it does:** Florence-2 vision foundation model fine-tuned on DocVQA; many community variants exist for forms, OCR and invoices.
- **Good at:** Small encoder-decoder VLM that is easy to fine-tune.
- **Weak at:** Short-answer style; many fine-tunes are unmaintained.
- **Research note (no link, unverified):** Mostly used as a starting point for custom invoice and receipt tuning.
- **Links:** [Hugging Face](https://huggingface.co/HuggingFaceM4/Florence-2-DocVQA)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/Florence-2-base-ft](https://huggingface.co/microsoft/Florence-2-base-ft)
- **Popularity:** 65 Hugging Face likes · 3,031 recent downloads

### impira layoutlm-document-qa

**neural-model** · by Impira · 128M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-08 · superseded

- **What it does:** LayoutLM fine-tuned for extractive document QA; takes OCR words and boxes (usually from Tesseract) and returns an answer span, and is the default model behind the transformers document-question-answering pipeline.
- **Good at:** Tiny, CPU-capable and permissive; still very widely downloaded.
- **Weak at:** Needs a separate OCR pass; English documents; extractive only; no reasoning.
- **Research note (no link, unverified):** It survives because it is the pipeline default and a quick baseline.
- **Links:** [Hugging Face](https://huggingface.co/impira/layoutlm-document-qa)
- **Popularity:** 1,211 Hugging Face likes · 360,755 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “This is a fine-tuned version of the multi-modal LayoutLM model for the task of question answering on documents.” [source](https://huggingface.co/impira/layoutlm-document-qa)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This is a fine-tuned version of the multi-modal LayoutLM model for the task of question answering on documents.” [source](https://huggingface.co/impira/layoutlm-document-qa)

### PaliGemma 3B DocVQA (896)

**neural-model** · by Google · 2.9B params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Gemma terms (gated, manual approval) · released 2024-05 · superseded

- **What it does:** PaliGemma fine-tuned for document QA at 896 pixel input.
- **Good at:** Higher-resolution reading than Donut-class models.
- **Weak at:** Gated licence, replaced by Gemma 3 and newer VLMs.
- **Research note (no link, unverified):** Very low download counts.
- **Links:** [Hugging Face](https://huggingface.co/google/paligemma-3b-ft-docvqa-896)
- **Popularity:** 9 Hugging Face likes · 92 recent downloads · licence on record: gemma

### Pix2Struct (DocVQA base and large)

**neural-model** · by Google · 282M (base) / about 1.3B (large) params · needs about 1.2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023-03 · superseded

- **What it does:** Screenshot-parsing pre-trained model fine-tuned for DocVQA, ChartQA, AI2D and screen tasks, using variable-resolution input patches.
- **Good at:** Handles screenshots, charts and UI as well as documents; permissive licence.
- **Weak at:** Old; low downloads; replaced by general VLMs.
- **What people say:** Users ask how to deploy it on SageMaker and how to export it to ONNX, and one reply says the Optimum command line export works. One thread reports an AutoModel load error for the seq2seq class, and another notes the ONNX export of this model was changed recently.
- **Links:** [Hugging Face](https://huggingface.co/google/pix2struct-docvqa-base)
- **Discussion:** [1](https://huggingface.co/google/pix2struct-docvqa-base/discussions/1) · [2](https://huggingface.co/google/pix2struct-docvqa-base/discussions/3) · [3](https://huggingface.co/google/pix2struct-docvqa-base/discussions/5)
- **Popularity:** 43 Hugging Face likes · 955 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35341739) · [2](https://news.ycombinator.com/item?id=33169126) · [3](https://news.ycombinator.com/item?id=43591823)

### UDOP

**neural-model** · by Microsoft · 742M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2024-02 · superseded

- **What it does:** Unified document transformer that uses text, image and layout for classification, extraction and QA through one T5-style model.
- **Good at:** Unified task interface and permissive licence compared with other Microsoft document models.
- **Weak at:** Needs OCR input; replaced by VLMs.
- **What people say:** Users ask how to use it for structured extraction from images and scientific articles, and a reply points to tutorial notebooks. One thread reports it scores below LayoutLMv3 on NER, which a reply attributes to the encoder not being pre-trained for discriminative tasks. Another asks for FlashAttention support, and the reply suggests opening an issue on GitHub.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/udop-large) · [Repo](https://github.com/microsoft/unilm)
- **Discussion:** [1](https://huggingface.co/microsoft/udop-large/discussions/2) · [2](https://huggingface.co/microsoft/udop-large/discussions/7) · [3](https://huggingface.co/microsoft/udop-large/discussions/4) · [4](https://huggingface.co/microsoft/udop-large/discussions/8)
- **Popularity:** 22,254 GitHub stars · 126 Hugging Face likes · 3,049 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “UDOP adopts an encoder-decoder Transformer architecture based on T5 for document AI tasks like document image classification, document parsing and document visual question answering.” [source](https://huggingface.co/microsoft/udop-large)
- **When to use it, from the project's page** (picked by a model, not rewritten): “UDOP adopts an encoder-decoder Transformer architecture based on T5 for document AI tasks like document image classification, document parsing and document visual question answering.” “You can use the model for document image classification, document parsing and document visual question answering (DocVQA).” [source](https://huggingface.co/microsoft/udop-large)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42813905)

## Where to watch

- huggingface.co/models?pipeline_tag=document-question-answering
- huggingface.co/Qwen
- huggingface.co/HuggingFaceTB
- huggingface.co/baidu (Qianfan-OCR)
- huggingface.co/numind (NuExtract)
