# Mid-size vision-language models

*Family: [Mid-size single-job LLMs](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-10*

Vision-language models with roughly 10 to 40 billion parameters that read images, screenshots or documents alongside text and answer questions, describe scenes or extract content.

**Uses:** Answer questions about a photo or a scanned form on a single workstation; Extract tables and fields from a document image into structured text; Describe a screenshot for accessibility or for indexing; Check a product or inspection photo against a written rule; Caption or tag a local photo library in a batch job; Document and screenshot reading; Image question answering; GUI and chart understanding

## State of play

Open vision-language models in the 20 to 40 billion range now cover most everyday image tasks on a 24 to 32 GB machine at 4-bit quantization. The Qwen-VL line, InternVL, Gemma 3 and the Mistral Small vision variants are the common choices, and Mistral's 24B size is popular because it fits comfortably. Mixture-of-experts designs such as Aria and Kimi-VL trade total size for faster generation. Quality on documents and charts has improved most, while fine spatial reasoning and counting remain weak in most models. Several recent releases add a reasoning mode that produces long outputs, which can be slow on local hardware.

## What's still missing

Local runtimes do not all support the vision encoder for every model; some GGUF builds ship without it, so image input silently fails. Memory use grows with image resolution, which a footprint figure at 4-bit does not capture. Licence traps: Gemma uses custom Gemma terms, DeepSeek-VL2 uses its own model licence, and several Qwen and InternVL releases differ from the Apache-2.0 base. Few models are tested for multilingual document text on local hardware.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Aria (multimodal mixture-of-experts)](#aria-multimodal-mixture-of-experts) | neural-model | 15 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [Gemma 3 27B (vision, instruction-tuned)](#gemma-3-27b-vision-instruction-tuned) | neural-model | 17 GB | 32 GB class | nvidia, apple, amd, cpu | Gemma Terms of Use (open weights, custom licence; not OSI open source) | maintained |
| [InternVL3-38B](#internvl3-38b) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | maintained |
| [InternVL3.5-38B (Q4_K_M)](#internvl35-38b-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Kimi-VL-A3B (Instruct / Thinking)](#kimi-vl-a3b-instruct--thinking) | neural-model | 10 GB | ≤16 GB | nvidia, apple, cpu | MIT | maintained |
| [Magistral Small 1.2 (2509, vision reasoning)](#magistral-small-12-2509-vision-reasoning) | neural-model | 14 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [Mistral Small 3.2 24B Instruct (vision)](#mistral-small-32-24b-instruct-vision) | neural-model | 14 GB | ≤16 GB | nvidia, apple | Apache-2.0 | maintained |
| [Qwen3-VL-30B-A3B-Instruct (Q4_K_M)](#qwen3-vl-30b-a3b-instruct-q4_k_m) | neural-model | 20.5 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3-VL-32B-Instruct (Q4_K_M)](#qwen3-vl-32b-instruct-q4_k_m) | neural-model | 21.5 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3.8-27B](#qwen38-27b) | neural-model | 19.9 GB | 32 GB class | cpu, nvidia, amd, apple | apache-2.0 | active |
| [Mistral Small 3.1 24B Instruct (vision)](#mistral-small-31-24b-instruct-vision) | neural-model | 14 GB | ≤16 GB | nvidia, apple, amd, cpu | Apache-2.0 | superseded |
| [Pixtral 12B](#pixtral-12b) | neural-model | 8 GB | ≤16 GB | nvidia, apple | Apache-2.0 | superseded |
| [Qwen2.5-VL-32B-Instruct](#qwen25-vl-32b-instruct) | neural-model | 21 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | superseded |

## Entries

### Aria (multimodal mixture-of-experts)

**neural-model** · by Rhymes AI · 25.3B total, about 3.9B active params · needs about 15 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2024-10 · maintained

- **What it does:** A mixture-of-experts model that reads images, video and text, using a small active set per token for faster generation.
- **Good at:** Lower compute per token than dense models of the same total size.
- **Weak at:** Local runtime support is uneven, and the memory needed for all experts is still large.
- **What people say:** Users ask for llama.cpp support, and one reply notes that llama.cpp has been slow to add multimodal models. One thread reports that the model stopped starting in vLLM after a repository commit left an auto_map entry pointing at files that no longer exist. Another reports a flash-attn build failure on a Colab T4, and a reply suggests FlashAttention 2 is the cause on that card.
- **Links:** [Hugging Face](https://huggingface.co/rhymes-ai/Aria) · [Paper](https://arxiv.org/abs/2410.05993)
- **Discussion:** [1](https://huggingface.co/rhymes-ai/Aria/discussions/1) · [2](https://huggingface.co/rhymes-ai/Aria/discussions/16) · [3](https://huggingface.co/rhymes-ai/Aria/discussions/9) · [4](https://huggingface.co/rhymes-ai/Aria/discussions/2)

### Gemma 3 27B (vision, instruction-tuned)

**neural-model** · by Google · 27B params · needs about 17 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Gemma Terms of Use (open weights, custom licence; not OSI open source) · released 2025-03 · maintained

- **What it does:** A 27-billion-parameter multimodal model that accepts images with text and handles long context.
- **Good at:** Balanced general-purpose model with good instruction following and multilingual text.
- **Weak at:** Custom Gemma terms apply; quantized quality-of-vision depends on the runtime's image support.
- **What people say:** Commenters like Gemma 3 27B: one calls it a favourite local model and values its warmth over Qwen and Mistral for personal questions. Another used its quantisation-aware build as a fast go-to, while finding Qwen better balances accuracy and speed.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-3-27b-it) · [Paper](https://arxiv.org/abs/2503.19786)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-3-27b-pt](https://huggingface.co/google/gemma-3-27b-pt); others here built on it: [Gemma 3 27B-it (Q4_K_M)](../long-tail-domains/subtitle-translation-and-matching.md#gemma-3-27b-it-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48399086) · [2](https://news.ycombinator.com/item?id=48026340)
- **Popularity:** 2,081 Hugging Face likes · 194,874 recent downloads · licence on record: gemma

### InternVL3-38B

**neural-model** · by OpenGVLab · 38B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** A 38-billion-parameter vision-language model in the InternVL3 line for documents, charts and general images.
- **Good at:** Broad visual coverage and document reading at a size that fits a 24 GB GPU at 4-bit.
- **Weak at:** Tight fit on 24 GB cards once the vision encoder and cache are added; quantized builds vary by runtime.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/OpenGVLab/InternVL3-38B)

### InternVL3.5-38B (Q4_K_M)

**neural-model** · by OpenGVLab · 38B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** The 3.5 generation of the 38B InternVL model with improved reasoning mode and document reading.
- **Good at:** Newer generation with the same Apache-2.0 licence and a 4-bit build that fits a 24 GB GPU.
- **Weak at:** Large for a single consumer GPU; quantized builds are third-party.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/bartowski/OpenGVLab_InternVL3_5-38B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [OpenGVLab/InternVL3_5-38B](https://huggingface.co/OpenGVLab/InternVL3_5-38B)
- **Popularity:** 2,094 recent downloads

### Kimi-VL-A3B (Instruct / Thinking)

**neural-model** · by Moonshot AI · 16.4B total MoE, about 3B active params · needs about 10 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2025-04 · maintained

- **What it does:** A mixture-of-experts vision-language model with a small active parameter count for faster local generation.
- **Good at:** MIT licence and fast generation for its total size.
- **Weak at:** Community runtime support for its vision path varies; reasoning variant produces long outputs.
- **What people say:** One thread reports a KeyError for the 'eager' attention option, which the maintainers fixed on the main branch. Users ask how to prompt the model for grounding output, one reports that it returned boxes rather than points, and another reports that evaluation results differ from the official ones, with many outputs in Chinese even for English inputs.
- **Links:** [Hugging Face](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct) · [Paper](https://arxiv.org/abs/2504.07491)
- **Family** (as declared on Hugging Face): fine-tuned from [moonshotai/Moonlight-16B-A3B](https://huggingface.co/moonshotai/Moonlight-16B-A3B)
- **Discussion:** [1](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct/discussions/5) · [2](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct/discussions/1) · [3](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct/discussions/32)
- **Popularity:** 287 Hugging Face likes · 22,461 recent downloads · licence on record: mit

### Magistral Small 1.2 (2509, vision reasoning)

**neural-model** · by Mistral AI · 24B params · needs about 14 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-09 · maintained

- **What it does:** A 24-billion-parameter reasoning model that adds image input to its long reasoning traces.
- **Good at:** Reasoning over images and text with an Apache-2.0 licence.
- **Weak at:** The GGUF card says its recommended build does not use the vision encoder, so image input may fail in some runtimes; reasoning output is long and slow locally.
- **What people say:** One thread asks for the chat template to be included with the model or its docs, complaining that the mistral-common code is hard to read. Another reports that the vLLM example in the README never sets the answer because of an elif check; the maintainer agreed and said the README would be updated.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Magistral-Small-2509)
- **Family** (as declared on Hugging Face): fine-tuned from [Mistral Small 3.2 24B Instruct (vision)](../mid-size-single-job-llms/mid-size-vision-language-models.md#mistral-small-32-24b-instruct-vision)
- **Discussion:** [1](https://huggingface.co/mistralai/Magistral-Small-2509/discussions/2) · [2](https://huggingface.co/mistralai/Magistral-Small-2509/discussions/9)
- **Popularity:** 306 Hugging Face likes · 20,553 recent downloads · licence on record: apache-2.0

### Mistral Small 3.2 24B Instruct (vision)

**neural-model** · by Mistral AI · 24B params · needs about 14 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-06 · maintained

- **What it does:** A 24-billion-parameter instruction model with a vision encoder for images, documents and text.
- **Good at:** Apache-2.0 licence with a compact size that suits a single 24 GB GPU.
- **Weak at:** Long images use a lot of memory; document detail is good but not best in class for this size.
- **What people say:** One commenter reports using Mistral Small 3.2 as the language model in a speech pipeline after switching from Nemotron 3, and says it works well for their use case.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506)
- **Family** (as declared on Hugging Face): fine-tuned from [mistralai/Mistral-Small-3.1-24B-Base-2503](https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Base-2503); others here built on it: [Cydonia-24B-v4.3](../mid-size-single-job-llms/creative-writing-and-roleplay.md#cydonia-24b-v43), [Magistral Small 1.2 (2509, vision reasoning)](../mid-size-single-job-llms/mid-size-vision-language-models.md#magistral-small-12-2509-vision-reasoning), [Mistral Small 3.2 24B Instruct (Q8_0)](../documents-text/document-ocr-and-parsing-small-vlms.md#mistral-small-32-24b-instruct-q8_0)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46752256)
- **Popularity:** 631 Hugging Face likes · 112,298 recent downloads · licence on record: apache-2.0

### Qwen3-VL-30B-A3B-Instruct (Q4_K_M)

**neural-model** · by Qwen (Alibaba) · 30B (3B active) params · needs about 20.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** MoE vision-language model; official Q4_K_M GGUF is 18.6 GB.
- **Good at:** Fast image-and-text chat on a 24 GB GPU.
- **Weak at:** Vision projector adds memory.
- **What people say:** One commenter reports very accurate bounding-box grounding from this model, noting that its coordinates come back normalised to a 0 to 1000 range rather than pixels. Another says that under llama.cpp, on their machine, it runs about 1.5 times faster than a comparable setup.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-VL-30B-A3B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46130801) · [2](https://news.ycombinator.com/item?id=46008969)
- **Popularity:** 28 Hugging Face likes · 65,657 recent downloads · licence on record: apache-2.0

### Qwen3-VL-32B-Instruct (Q4_K_M)

**neural-model** · by Qwen (Alibaba) · 32B params · needs about 21.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** Dense vision-language model; official Q4_K_M GGUF is 19.8 GB (plus a separate vision projector file).
- **Good at:** Document, chart and GUI understanding.
- **Weak at:** Dense and slower; vision projector adds memory.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-VL-32B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct)
- **Popularity:** 23 Hugging Face likes · 65,107 recent downloads · licence on record: apache-2.0

### Qwen3.8-27B

**neural-model** · by Qwen (Alibaba) · 27B params · needs about 19.9 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: apache-2.0 · released 2026-08 · active

- **What it does:** A 27B dense model from Qwen that accepts text and image input and produces text, with reasoning and chat modes. Local use is usually through a quantized GGUF build.
- **Good at:** Image understanding and document reading at a size that fits a 24 GB GPU or a 32 GB unified-memory machine at Q4.
- **Weak at:** Full-precision weights are far above the local tier, so a quantized build is needed. Long contexts add memory on top of the weights.
- **What people say:** One commenter reports strong results on Ada and SPARK repair and verification for a model that runs on consumer hardware. Another finds it useful for reference and basic code review, but says it could not solve their tasks as a coding agent.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.8-27B)
- **Family** (as declared on Hugging Face): others here built on it: [Ternary Bonsai 2.5 27B (GGUF)](../ecosystems-hubs-catalogs/hugging-face-hub.md#ternary-bonsai-25-27b-gguf)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50823715) · [2](https://news.ycombinator.com/item?id=50791490) · [3](https://news.ycombinator.com/item?id=50818774)

### Mistral Small 3.1 24B Instruct (vision)

**neural-model** · by Mistral AI · 24B params · needs about 14 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-03 · superseded

- **What it does:** A 24-billion-parameter instruction model with a vision encoder that handles images and text.
- **Good at:** Apache-2.0 licence and a size that fits a 24 GB GPU at 4-bit.
- **Weak at:** Superseded by the 3.2 update in the same family.
- **What people say:** Several threads report that the model hangs when served with vLLM. One reply says the startup was still downloading model files and that downloading them first with the Hugging Face CLI avoids the hang. Users also ask for FP8 quantized versions, and one thread reports wrong answers to a 9.9 versus 9.11 comparison, which a reply attributes to a tokenizer problem.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503)
- **Family** (as declared on Hugging Face): others here built on it: [Devstral Small (24B) as a 16 GB coding model](../agents-safety/local-coding-agent-harnesses-and-chat-template-compatibility-openhands.md#devstral-small-24b-as-a-16-gb-coding-model)
- **Discussion:** [1](https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503/discussions/72) · [2](https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503/discussions/45) · [3](https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503/discussions/44) · [4](https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503/discussions/38)

### Pixtral 12B

**neural-model** · by Mistral AI · 12B params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2024-09 · superseded

- **What it does:** A 12-billion-parameter vision model that accepts multiple images in one prompt.
- **Good at:** Small enough for a 12 GB GPU and handles several images per request.
- **Weak at:** Superseded by newer Mistral Small vision releases.
- **What people say:** Two commenters compare it with other models. One says Pixtral handles long context better than Gemma 3 12B but is weaker at natural language. Another notes it understands images rather than generating them, and that it benchmarks below Qwen2-VL.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Pixtral-12B-2409)
- **Family** (as declared on Hugging Face): fine-tuned from [mistralai/Pixtral-12B-Base-2409](https://huggingface.co/mistralai/Pixtral-12B-Base-2409)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45179776) · [2](https://news.ycombinator.com/item?id=41517292)
- **Popularity:** 700 Hugging Face likes · 8,372 recent downloads · licence on record: apache-2.0

### Qwen2.5-VL-32B-Instruct

**neural-model** · by Qwen (Alibaba) · 32B params · needs about 21 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025 · superseded

- **What it does:** A 32-billion-parameter vision-language model for images, documents and video frames with grounding output.
- **Good at:** Strong document and chart reading for its size, with an Apache-2.0 licence.
- **Weak at:** Superseded in the family by the Qwen3-VL releases; large context costs memory.
- **What people say:** Commenters ran the MLX version on Apple hardware, one through LM Studio for an OCR side project and another with uv. One noted it was not yet on Ollama at the time.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen2.5-VL-32B-Instruct) · [Paper](https://arxiv.org/abs/2502.13923)
- **Family** (as declared on Hugging Face): others here built on it: [Qwen2.5-VL-32B-Instruct (Q4_K_M)](../documents-text/document-ocr-and-parsing-small-vlms.md#qwen25-vl-32b-instruct-q4_k_m), [OpenCUA-32B](../vision/screen-and-gui-parsing.md#opencua-32b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43552325) · [2](https://news.ycombinator.com/item?id=43466028)

## Where to watch

- <https://huggingface.co/Qwen>
- <https://huggingface.co/OpenGVLab>
- <https://huggingface.co/mistralai>
- <https://huggingface.co/google>
