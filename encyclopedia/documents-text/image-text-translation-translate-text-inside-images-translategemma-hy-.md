# Image text translation (translate text inside images: TranslateGemma, Hy-MT3)

*Family: [Documents & text](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-02*

Finds text in a picture, screenshot, scan or comic page and returns it translated, either by a vision-language model that does it directly or by chaining OCR and a translation model.

**Uses:** Translate signs, menus and screenshots on a laptop or phone without sending images to the cloud; Scanlation: manga and comic page translation with text removal and re-typesetting; Translate scanned documents and receipts; Game and video subtitle translation from the screen

## State of play

Two routes exist. Direct: TranslateGemma (Gemma 3 based, January 2026) accepts an image plus language codes in a fixed chat template and returns the translation. Cascade: a small OCR model (HunyuanOCR, PaddleOCR-VL, manga-ocr) feeds a text translator such as Hy-MT3, which Tencent says is tuned to tolerate OCR mistakes in this cascade. The comic ecosystem (manga-image-translator, BallonsTranslator) glues text detection, OCR, translation, inpainting and typesetting into full applications. Practical pain points are image resolution limits (TranslateGemma squashes images to 896 by 896), a 2K-token window, quantization slowness with bitsandbytes, and licences: Gemma terms are gated and Hunyuan has its own community licence. Several popular apps (comic-translate, Translumo) translate only through cloud APIs, so they are left out of the entries.

## What's still missing

No open model that reads an image, translates it and re-renders the translated text in place in a single step; every working setup chains detection, OCR, translation and inpainting. Small VLMs such as Qwen3-VL-4B (Apache-2.0, 32-language OCR) read text but their cards do not claim translation. Two popular apps (comic-translate, Translumo) require cloud APIs for translation and are excluded.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BallonsTranslator](#ballonstranslator) | tool-app | ? | ? | nvidia, cpu, apple | GPL-3.0 | active |
| [HunyuanOCR 1.5](#hunyuanocr-15) | neural-model | 3 GB | ≤16 GB | nvidia, cpu, apple | Tencent Hunyuan Community License (custom terms, read before commercial use) | active |
| [Hy-MT3 1.8B](#hy-mt3-18b) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [Hy-MT3 7B](#hy-mt3-7b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [manga-image-translator](#manga-image-translator) | tool-app | ? | ? | nvidia, amd, apple, cpu | GPL-3.0 | maintained |
| [manga-ocr](#manga-ocr) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Manga-Translator-9B (GGUF quants)](#manga-translator-9b-gguf-quants) | neural-model | 7 GB | ≤16 GB | nvidia, apple, cpu | not stated | active |
| [PaddleOCR-VL 1.6](#paddleocr-vl-16) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [Qwen3-VL-32B-Instruct (Q4_K_M)](#qwen3-vl-32b-instruct-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [TranslateGemma 12B](#translategemma-12b) | neural-model | 8 GB | ≤16 GB | nvidia, amd, apple, cpu | Gemma terms of use, gated (manual approval) | active |
| [TranslateGemma 27B-it (Q4_K_M / Q5_K_M)](#translategemma-27b-it-q4_k_m--q5_k_m) | neural-model | 18 GB | 32 GB class | nvidia, apple, amd, cpu | Gemma | active |
| [TranslateGemma 4B](#translategemma-4b) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, amd, apple | Gemma terms of use, gated (manual approval) | active |

## Entries

### BallonsTranslator

**tool-app** · by community (dmMaze) · n/a (pipeline) params · memory need unknown · runs on nvidia, cpu, apple · licence: GPL-3.0 · released 2022-04 · active

- **What it does:** Desktop comic translation editor: automatic detection, OCR, inpainting and translation plus manual editing tools. It can use offline M2M100 or the local Sakura-13B model, and any OpenAI-compatible service, with page summaries, a glossary and history as context.
- **Good at:** Human-in-the-loop editing on top of automatic results; broad choice of detectors and OCR engines; a low-VRAM mode for the local LLM.
- **Weak at:** Local-LLM history can use a lot of memory; many engines are cloud-based; the docs do not spell out local endpoint setup.
- **Research note (no link, unverified):** The repo has about 5k stars and 220 open issues.
- **Links:** [Repo](https://github.com/dmMaze/BallonsTranslator)
- **Popularity:** 5,336 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/dmMaze/BallonsTranslator/issues/554) · [2](https://github.com/dmMaze/BallonsTranslator/issues/861) · [3](https://github.com/dmMaze/BallonsTranslator/issues/8) · [4](https://github.com/dmMaze/BallonsTranslator/issues/187)

### HunyuanOCR 1.5

**neural-model** · by Tencent · about 1B params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Tencent Hunyuan Community License (custom terms, read before commercial use) · released 2025-11 · active

- **What it does:** End-to-end OCR vision-language model that handles document parsing, text spotting, information extraction and text-image translation (for example English to Chinese, or other languages to English or Chinese) in one small model. The card lists llama.cpp, vLLM and SGLang paths and many quantized builds.
- **Good at:** One small model for both reading and translating a page image; fits laptop GPUs.
- **Weak at:** Needs very recent transformers or vLLM with CUDA 13 for the full path; custom licence; translation direction set is limited to the shipped task types.
- **What people say:** Hugging Face threads include vLLM setup failures, a user complaining that output quality is poor, a request for a bigger version, and a request for an FP8 build.
- **Links:** [Hugging Face](https://huggingface.co/tencent/HunyuanOCR)
- **Discussion:** [1](https://huggingface.co/tencent/HunyuanOCR/discussions)
- **Popularity:** 642 Hugging Face likes · 598,069 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “HunyuanOCR-1.5 is a lightweight, end-to-end OCR-specialized vision-language model.” “HunyuanOCR-1.5 adapts a speculative-decoding framework based on DFlash: a lightweight block-diffusion draft model drafts multiple candidate tokens in parallel, which are then verified by the target model in a single pass.” [source](https://huggingface.co/tencent/HunyuanOCR)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It targets a broad range of text-centric visual tasks and unifies document parsing, text spotting, information extraction, text-image translation within a single end-to-end VLM.” [source](https://huggingface.co/tencent/HunyuanOCR)

### Hy-MT3 1.8B

**neural-model** · by Tencent · 1.8B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Text translation model for about 100 languages with 8K context. The card says the Hy-MT3 family is tuned to be robust to OCR errors, so it is meant as the translation stage after a separate OCR model, not as an image model itself. Q4_K_M GGUF is about 1.35 GB.
- **Good at:** Tiny, permissive and runs on CPU with llama.cpp, Ollama, LM Studio or Jan; a sensible back end for OCR cascades.
- **Weak at:** No image input at all; you must supply your own OCR; the card gives two different language counts (99 and 102).
- **What people say:** Only one thread so far (a request for a Spaces demo). GGUF downloads are high within weeks of release.
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hy-MT3-1.8B) · [Repo](https://huggingface.co/tencent/Hy-MT3-1.8B-GGUF)
- **Family** (as declared on Hugging Face): others here built on it: [Hy-MT3-1.8B](../long-tail-domains/subtitle-translation-and-matching.md#hy-mt3-18b)
- **Discussion:** [1](https://huggingface.co/tencent/Hy-MT3-7B/discussions)
- **Popularity:** 61 Hugging Face likes · 2,614 recent downloads · licence on record: apache-2.0

### Hy-MT3 7B

**neural-model** · by Tencent · 7.5B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** The middle size of Hy-MT3 with FP8 and GGUF builds. Same OCR-error tolerance as the 1.8B size and a better translator for hard pairs. The 30B-A3B mixture-of-experts sibling does not fit in 16 GB and is left out.
- **Good at:** Higher-quality back end for OCR cascades while a 4-bit build stays near 5 GB.
- **Weak at:** No direct image input; Hugging Face metadata shows 8B parameters while the card says 7B.
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hy-MT3-7B)
- **Family** (as declared on Hugging Face): others here built on it: [Hy-MT3-7B](../long-tail-domains/subtitle-translation-and-matching.md#hy-mt3-7b)
- **Discussion:** [1](https://huggingface.co/tencent/Hy-MT3-7B/discussions)
- **Popularity:** 32 Hugging Face likes · 1,963 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Hy-MT3 provides a complete model training pipeline, supporting both full-parameter fine-tuning and LoRA fine-tuning, as well as multiple DeepSpeed ZeRO configurations and LLaMA-Factory integration.” [source](https://huggingface.co/tencent/Hy-MT3-7B)

### manga-image-translator

**tool-app** · by community (zyddnys) · n/a (pipeline of detector, OCR, inpainting and translator models) params · memory need unknown · runs on nvidia, amd, apple, cpu · licence: GPL-3.0 · released 2021-02 · maintained

- **What it does:** Full pipeline for translating text in manga and other images: detect text, OCR, translate, erase the original text and typeset the result. Offline translators include NLLB, Sugoi, JParaCrawl, M2M100, mBART50 and Qwen2; many online services are also supported.
- **Good at:** Fully local operation is possible; CUDA, ROCm and Apple MPS paths; the best-known open end-to-end comic translator.
- **Weak at:** Docker image is about 15 GB; the README calls the project early-stage; open issues show OCR dropping valid lines, overlapping rendered text and install friction.
- **What people say:** The open issue list shows requests for pip installation, LM Studio support and AMD GPU support, and complaints about OCR confidence and overlapping text.
- **Links:** [Repo](https://github.com/zyddnys/manga-image-translator)
- **Discussion:** [1](https://github.com/zyddnys/manga-image-translator/issues)
- **Popularity:** 10,714 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/zyddnys/manga-image-translator/issues/799) · [2](https://github.com/zyddnys/manga-image-translator/issues/757) · [3](https://github.com/zyddnys/manga-image-translator/issues/978)

### manga-ocr

**neural-model** · by community (kha-white) · about 0.1B (about 400 MB download) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2022-01 · maintained

- **What it does:** Japanese OCR specialised for manga: vertical and horizontal text, furigana, text on busy backgrounds, whole multi-line bubbles in one pass.
- **Good at:** The default Japanese comic OCR inside BallonsTranslator, manga-image-translator and comic-translate.
- **Weak at:** Japanese only; not for handwriting; it always outputs text, so it can invent plausible sentences when the crop has none; longer text means more errors.
- **What people say:** One user reports using manga_ocr for OCR in a pipeline alongside the Cutlet library for romaji conversion. A contributor got the training scripts running only after several fixes for newer Transformers and albumentations versions.
- **Links:** [Repo](https://github.com/kha-white/manga-ocr)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45182532) · [2](https://github.com/kha-white/manga-ocr/pull/84)
- **Popularity:** 2,842 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/kha-white/manga-ocr/issues/46) · [2](https://github.com/kha-white/manga-ocr/issues/9) · [3](https://github.com/kha-white/manga-ocr/issues/83)

### Manga-Translator-9B (GGUF quants)

**neural-model** · by community (Oxygavz, quants by mradermacher) · 9B (Qwen 3.5 architecture, vision projector separate) params · needs about 7 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: not stated · released 2026-04 · active

- **What it does:** Community vision-language model aimed at translating manga pages, shipped as GGUF; Q4_K_M is about 5.7 GB plus a 0.7 GB image projector.
- **Good at:** One local model that looks at the page instead of a multi-stage pipeline.
- **Weak at:** No licence, language pairs or training details on the card; very few downloads.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/mradermacher/Manga-Translator-9B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Oxygavz/Manga-Translator-9B](https://huggingface.co/Oxygavz/Manga-Translator-9B)
- **Popularity:** 457 recent downloads

### PaddleOCR-VL 1.6

**neural-model** · by Baidu PaddlePaddle · about 0.9-1B params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** Compact document parsing model for OCR, tables, formulas, charts, seals and text spotting. It does not translate; it is the reading half of an OCR-plus-translator pipeline. GGUF builds exist.
- **Good at:** Strong, permissive OCR front end for a cascade with Hy-MT3 or another small translator.
- **Weak at:** Recognition only; full-page parsing needs the PaddleOCR toolchain and a Paddle install; the transformers path supports element-level recognition only.
- **What people say:** Users ask whether a GGUF build exists; replies say GGUF support has been added, and a follow-up reports that blank table cells disappear in GGUF output. One thread reports that the model fails with transformers 5.0 despite the model card, and describes a workaround with 4.57.6 and a monkey-patch. Other threads ask how to fine-tune on a consumer GPU, with one reporting heavy hallucination after fine-tuning with TRL, and ask for support for Amharic and other low-resource languages.
- **Links:** [Hugging Face](https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6)
- **Discussion:** [1](https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6/discussions/1) · [2](https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6/discussions/8) · [3](https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6/discussions/5) · [4](https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6/discussions/2)
- **Popularity:** 592 Hugging Face likes · 111,792 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “PaddleOCR-VL-1.6 introduces a region-aware data optimization framework that identifies weak regions from the previous model, applies targeted enhancement to those regions, and improves the reliability of supervision signals.” [source](https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49066823)

### Qwen3-VL-32B-Instruct (Q4_K_M)

**neural-model** · by Alibaba Qwen · 32B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** General vision-language model that reads scanned pages, tables, charts and screenshots and answers in text or Markdown.
- **Good at:** Dense-layout page reading, multi-language OCR, chart questions, following extraction instructions.
- **Weak at:** Slow on CPU; Q4_K_M weights 19.8 GB plus image tokens leave little headroom on 24 GB.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-VL-32B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct)
- **Popularity:** 23 Hugging Face likes · 65,107 recent downloads · licence on record: apache-2.0

### TranslateGemma 12B

**neural-model** · by Google · 12.2B params · needs about 8 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Gemma terms of use, gated (manual approval) · released 2026-01 · active

- **What it does:** The mid-size TranslateGemma with the same image-plus-text template and language list. A 4-bit build is about 8 GB; the 27B size in the family does not fit in 16 GB and is left out.
- **Good at:** More headroom for difficult language pairs and long screenshots than the 4B while still fitting a 12-16 GB card when quantized.
- **Weak at:** Same 2K context and 896 pixel image limit; slower on CPU.
- **What people say:** Shares the discussion board with the 4B size; the same loading, template and quantization threads apply.
- **Links:** [Hugging Face](https://huggingface.co/google/translategemma-12b-it) · [Paper](https://arxiv.org/abs/2601.09012)
- **Discussion:** [1](https://huggingface.co/google/translategemma-4b-it/discussions)
- **Popularity:** 381 Hugging Face likes · 6,487 recent downloads · licence on record: gemma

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

### TranslateGemma 4B

**neural-model** · by Google · 4.3B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Gemma terms of use, gated (manual approval) · released 2026-01 · active

- **What it does:** Gemma 3 fine-tuned for translation across 55 languages. It takes either text or an image in a strict chat template with source and target language codes, extracts the text from the picture and translates it.
- **Good at:** True single-model image text translation that runs on a laptop; GGUF builds are widely downloaded and the 4B fits in a few GB.
- **Weak at:** Only 2K tokens of input; images are normalized to 896 by 896 so small print is lost; unofficial prompts need hand-fed control tokens; language-code table disagrees with the docs in places.
- **What people say:** Hugging Face threads report 80-130 second generations on an RTX 3080 until the end-of-turn token is set as the stop condition, an 8-bit bitsandbytes build that saved memory but ran several times slower (Google staff suggested AWQ or GGUF instead), and a llama.cpp template-parsing change that broke loading.
- **Links:** [Hugging Face](https://huggingface.co/google/translategemma-4b-it) · [Paper](https://arxiv.org/abs/2601.09012)
- **Discussion:** [1](https://huggingface.co/google/translategemma-4b-it/discussions) · [2](https://huggingface.co/google/translategemma-4b-it/discussions/3) · [3](https://huggingface.co/google/translategemma-4b-it/discussions/13) · [4](https://huggingface.co/google/translategemma-4b-it/discussions/15)
- **Popularity:** 932 Hugging Face likes · 10,293 recent downloads · licence on record: gemma

## Where to watch

- huggingface.co/google (TranslateGemma updates)
- huggingface.co/tencent (Hy-MT and HunyuanOCR)
- github.com/zyddnys/manga-image-translator
- github.com/dmMaze/BallonsTranslator
- r/LocalLLaMA and r/manga translation threads
