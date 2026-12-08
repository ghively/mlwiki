# Visual question answering (classic)

*Family: [Vision](README.md) · 10 entries · maturity: mature · researched 2026-12-02*

Answer a short question about an image with a word or short phrase, using models trained on VQA-style datasets rather than chat.

**Uses:** Quick yes/no or counting questions on camera frames; Chart and plot questions; Research baselines; Teaching and fine-tuning on a small VQA set

## State of play

Classic VQA models (ViLT, BLIP-VQA, GIT-VQAv2, VisualBERT/LXMERT) are from 2019-2023, answer in one or two words from a fixed answer vocabulary and are essentially frozen. The Hub still serves them at modest download counts because they are tiny and fast. For almost any real task people now just ask a small VLM (Qwen3.5 0.8B/2B, SmolVLM2, Moondream, Gemma 4 E2B) a question in natural language, which also gives longer answers and reads text. Specialised successors survive for charts and documents (Pix2Struct, DePlot). The category is in a sweep-only state: nothing new is being trained as a standalone classic VQA model, and the open problem is simply reliability on counting and spatial questions.

## What's still missing

Nothing new is built as a standalone classic VQA model; a trustworthy small model for counting and spatial relations is still missing.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Moondream query skill](#moondream-query-skill) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 (Moondream 2); Moondream Model License 1.0 (3.x) | active |
| [Qwen3.5 0.8B / 2B as VQA replacement](#qwen35-08b--2b-as-vqa-replacement) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | Apache-2.0 | active |
| [BLIP VQA (base, capfilt-large)](#blip-vqa-base-capfilt-large) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | BSD-3-Clause | stale |
| [BLIP-2 (OPT-2.7B, Flan-T5-XL)](#blip-2-opt-27b-flan-t5-xl) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | MIT | superseded |
| [DePlot](#deplot) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [GIT base VQAv2 / TextVQA](#git-base-vqav2--textvqa) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [LXMERT / VisualBERT VQA heads](#lxmert--visualbert-vqa-heads) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 / not clearly stated on the Hub | superseded |
| [Pix2Struct (DocVQA, ChartQA, screen QA)](#pix2struct-docvqa-chartqa-screen-qa) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [UForm-Gen2 (DPO and Qwen-0.5B)](#uform-gen2-dpo-and-qwen-05b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | stale |
| [ViLT B/32 finetuned on VQAv2](#vilt-b32-finetuned-on-vqav2) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | stale |

## Entries

### Moondream query skill

**neural-model** · by Moondream · 1.9B / 9B-A2B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 (Moondream 2); Moondream Model License 1.0 (3.x) · released 2024-03 · active

- **What it does:** The query skill of Moondream answers a free-form question about an image in a single call.
- **Good at:** Tiny footprint and a clean API for simple VQA.
- **Weak at:** Occasional errors common to small VLMs.
- **What people say:** HN readers found it impressive for its size but noted it still gets things wrong like all vision models.
- **Links:** [Hugging Face](https://huggingface.co/vikhyatk/moondream2)
- **Family** (as declared on Hugging Face): superseded by [moondream/moondream3-preview](https://huggingface.co/moondream/moondream3-preview)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45391444)
- **Popularity:** 1,442 Hugging Face likes · 2,261,981 recent downloads · licence on record: apache-2.0

### Qwen3.5 0.8B / 2B as VQA replacement

**neural-model** · by Alibaba Qwen · 0.8B / 2B params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** The practical replacement for classic VQA: ask in natural language and get a free-form answer, also reading text in the image.
- **Good at:** Natural-language questions, OCR and structured answers at the same size as BLIP-2.
- **Weak at:** Counting and fine spatial relations are still unreliable.
- **What people say:** Used in Show HN offline document-AI apps on phones.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-2B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-2B-Base](https://huggingface.co/Qwen/Qwen3.5-2B-Base); others here built on it: [RynnBrain 1.1 (2B / 9B)](../vision/video-question-answering-small-video-llms.md#rynnbrain-11-2b--9b), [GameScaling and GameDojo (THUSI-Lab)](../robotics-games-simulation/game-playing-and-npc-agents.md#gamescaling-and-gamedojo-thusi-lab), [FRIDA-Embeddings-V2-2B](../retrieval-embeddings/language-specific-retrieval-models.md#frida-embeddings-v2-2b), [BrailleQwen-2B](../long-tail-domains/braille-ocr.md#brailleqwen-2b), [MiniCPM-OCR Jev](../documents-text/document-ocr-and-parsing-small-vlms.md#minicpm-ocr-jev)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47219208)
- **Popularity:** 500 Hugging Face likes · 4,854,633 recent downloads · licence on record: apache-2.0

### BLIP VQA (base, capfilt-large)

**neural-model** · by Salesforce · 0.38B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: BSD-3-Clause · released 2022-12 · stale

- **What it does:** BLIP fine-tuned to generate a short answer to a question about an image.
- **Good at:** Fast short answers on simple scenes; the default 'visual-question-answering' pipeline model.
- **Weak at:** Short fixed-style answers; poor on text in images and counting.
- **Research note (no link, unverified):** Still the most downloaded VQA checkpoint on the Hub (nearly 400K) but tutorials increasingly point to small chat VLMs instead.
- **Links:** [Hugging Face](https://huggingface.co/Salesforce/blip-vqa-base) · [Paper](https://arxiv.org/abs/2201.12086)
- **Popularity:** 196 Hugging Face likes · 397,931 recent downloads · licence on record: bsd-3-clause

### BLIP-2 (OPT-2.7B, Flan-T5-XL)

**neural-model** · by Salesforce · 3.7-3.9B params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-02 · superseded

- **What it does:** Frozen image encoder and Q-Former feeding a frozen LLM, supports VQA with prompts like Question: ... Answer:.
- **Good at:** Historic reference; better answers than BLIP-1 with an 8-bit load.
- **Weak at:** Superseded by modern VLMs.
- **Research note (no link, unverified):** Common in older notebooks; replaced by Qwen and Gemma in practice.
- **Links:** [Hugging Face](https://huggingface.co/Salesforce/blip2-flan-t5-xl)
- **Popularity:** 95 Hugging Face likes · 17,587 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48594235)

### DePlot

**neural-model** · by Google · 0.28B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-04 · stale

- **What it does:** Converts a chart image to a data table that an LLM can then reason over (plot-to-table then answer).
- **Good at:** Chart-to-table before text-only reasoning; about 30K downloads a month.
- **Weak at:** Superseded by chart-to-CSV in Granite Vision and Qwen-VL.
- **Research note (no link, unverified):** Still used as the chart front-end in some RAG pipelines.
- **Links:** [Hugging Face](https://huggingface.co/google/deplot)
- **Popularity:** 327 Hugging Face likes · 31,635 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We decompose the challenge of visual language reasoning into two steps: (1) plot-to-text translation, and (2) reasoning over the translated text.” [source](https://huggingface.co/google/deplot)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47215684) · [2](https://news.ycombinator.com/item?id=42654796)

### GIT base VQAv2 / TextVQA

**neural-model** · by Microsoft · 0.18B params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-12 · stale

- **What it does:** Generative image-to-text transformer fine-tuned on VQAv2 and TextVQA.
- **Good at:** Tiny MIT-licensed VQA.
- **Weak at:** Old, low download counts, little support.
- **Research note (no link, unverified):** Rarely discussed now.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/git-base-vqav2)
- **Popularity:** 22 Hugging Face likes · 541 recent downloads · licence on record: mit

### LXMERT / VisualBERT VQA heads

**neural-model** · by UNC / UCLA (research) · 0.1-0.2B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 / not clearly stated on the Hub · released 2019 · superseded

- **What it does:** Region-feature (Faster R-CNN) based VQA transformers from the pre-CLIP era.
- **Good at:** Historic baselines only.
- **Weak at:** Need an external detector for region features; essentially unused.
- **Research note (no link, unverified):** No active discussion.
- **Links:** [Hugging Face](https://huggingface.co/uclanlp/visualbert-vqa)
- **Popularity:** 4 Hugging Face likes · 154 recent downloads

### Pix2Struct (DocVQA, ChartQA, screen QA)

**neural-model** · by Google · 0.28B-1.3B params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-03 · stale

- **What it does:** Screenshot-parsing pretrained image-to-text model with fine-tunes for document, chart and UI question answering.
- **Good at:** Document and chart question answering at under 1B parameters.
- **Weak at:** Overtaken by Granite Vision, Qwen-VL and Florence-style OCR models.
- **Research note (no link, unverified):** Used mainly in older document pipelines.
- **Links:** [Hugging Face](https://huggingface.co/google/pix2struct-docvqa-base)
- **Popularity:** 43 Hugging Face likes · 955 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35341739) · [2](https://news.ycombinator.com/item?id=43591823)

### UForm-Gen2 (DPO and Qwen-0.5B)

**neural-model** · by Unum · 0.5B-1.3B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-03 · stale

- **What it does:** Small multimodal models for captioning and VQA from the UForm library.
- **Good at:** Tiny VQA and captions; paired with fast UForm3 embeddings.
- **Weak at:** Little maintenance since 2024.
- **Research note (no link, unverified):** No community thread found.
- **Links:** [Hugging Face](https://huggingface.co/unum-cloud/uform-gen2-dpo)
- **Popularity:** 46 Hugging Face likes · 5,133 recent downloads · licence on record: apache-2.0

### ViLT B/32 finetuned on VQAv2

**neural-model** · by dandelin (NAVER AI Lab) · 0.11B params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2022-03 · stale

- **What it does:** Convolution-free vision-and-language transformer that classifies an answer from a fixed vocabulary.
- **Good at:** Very light, easy CPU use, no external vision encoder.
- **Weak at:** Closed answer vocabulary; limited text understanding.
- **Research note (no link, unverified):** Appears in tutorials as the lightest VQA pipeline.
- **Links:** [Hugging Face](https://huggingface.co/dandelin/vilt-b32-finetuned-vqa) · [Paper](https://arxiv.org/abs/2102.03334)
- **Popularity:** 425 Hugging Face likes · 39,951 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use the raw model for visual question answering.” [source](https://huggingface.co/dandelin/vilt-b32-finetuned-vqa)

## Where to watch

- huggingface.co/models?pipeline_tag=visual-question-answering&sort=trending
- Small VLM release notes (Qwen, Gemma, HuggingFaceTB, Liquid AI)
- VizWiz and VQAv2 leaderboards (for papers only)
