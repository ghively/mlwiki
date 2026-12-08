# Image captioning

*Family: [Vision](README.md) · 19 entries · maturity: moving-fast · researched 2026-12-02*

Turn an image into a sentence, a long descriptive paragraph, alt text or a tag list.

**Uses:** Caption image sets for training diffusion or LoRA models; Alt text and accessibility descriptions; Auto-label a self-hosted photo library; Describe webcam or camera frames; Make images searchable by text

## State of play

Classic dedicated captioners (BLIP, GIT, ViT-GPT2) still lead on download counts because they are tiny and sit in default pipelines, but they write short generic sentences and are no longer what people recommend. In practice captioning is now done by general small VLMs with a prompt: Qwen3.5 4B and Qwen3-VL 4B/8B for accuracy, Gemma 4 E2B and MiniCPM-V 4.7 1B for speed. Two purpose-built lines remain important for dataset making: JoyCaption (uncensored, many caption styles, for diffusion training) and ToriiGate (anime and digital art with character names), plus booru tagger models (WD v3, PixAI Tagger v1.0) that output tag lists instead of prose. Thinking modes leak reasoning into captions and should be disabled; language of captions and labels can differ between models. Open problems: hallucinated detail in long captions, left/right and multi-subject confusion, and a lack of any standard open benchmark for caption quality.

## What's still missing

No small open captioner is both detailed and reliable on left/right, counts and multiple subjects; no open standard for judging caption quality; larger open captioners such as Qwen3-Omni-30B-A3B-Captioner exceed 16 GB; permissively licensed JoyCaption-style uncensored captioner on a modern base (its Llama base carries Llama terms).

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Florence-2 captions (base and large, plus SD3 captioner fine-tune)](#florence-2-captions-base-and-large-plus-sd3-captioner-fine-tune) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT (base); Apache-2.0 (SD3 captioner fine-tune) | maintained |
| [Gemma 4 E2B (as a captioner)](#gemma-4-e2b-as-a-captioner) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | active |
| [Gemma4-BLIP3o-Captioner (5B, 8B)](#gemma4-blip3o-captioner-5b-8b) | neural-model | 3.5 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | active |
| [JoyCaption Beta One](#joycaption-beta-one) | neural-model | 6 GB | ≤16 GB | nvidia, cpu, amd | Open weights built on Llama 3.1 (Llama community licence terms apply); training and inference code Apache-2.0 | maintained |
| [MiniCPM-V 4.7 1B (as a captioner)](#minicpm-v-47-1b-as-a-captioner) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple, phone, npu | Apache-2.0 | active |
| [PixAI Tagger v1.0](#pixai-tagger-v10) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [Qwen3-VL 4B / 8B Instruct (as a captioner)](#qwen3-vl-4b--8b-instruct-as-a-captioner) | neural-model | 3.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Qwen3.5 4B (as a captioner)](#qwen35-4b-as-a-captioner) | neural-model | 3.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | active |
| [SmolVLM2 256M and 500M](#smolvlm2-256m-and-500m) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | Apache-2.0 | maintained |
| [TagGUI](#taggui) | tool-app | 2 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | maintained |
| [ToriiGate 0.5](#toriigate-05) | neural-model | 4.5 GB | ≤16 GB | nvidia, cpu, apple | MIT | active |
| [WD v3 taggers (EVA02-Large, ViT, SwinV2, ConvNext)](#wd-v3-taggers-eva02-large-vit-swinv2-convnext) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, amd, apple, browser | Apache-2.0 | maintained |
| [BLIP (base and large captioning)](#blip-base-and-large-captioning) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, browser | BSD-3-Clause | stale |
| [BLIP-2 (OPT-2.7B, Flan-T5-XL)](#blip-2-opt-27b-flan-t5-xl) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | MIT | superseded |
| [GIT base (COCO, TextCaps)](#git-base-coco-textcaps) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [JoyTag](#joytag) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [Kosmos-2 (captions)](#kosmos-2-captions) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | superseded |
| [tiny-image-captioning](#tiny-image-captioning) | neural-model | 0.2 GB | ≤16 GB | cpu, browser, phone | Apache-2.0 | stale |
| [ViT-GPT2 image captioning](#vit-gpt2-image-captioning) | neural-model | 0.8 GB | ≤16 GB | cpu, browser, nvidia | Apache-2.0 | stale |

## Entries

### Florence-2 captions (base and large, plus SD3 captioner fine-tune)

**neural-model** · by Microsoft; fine-tune by gokaygokay · 0.23B / 0.77B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT (base); Apache-2.0 (SD3 captioner fine-tune) · released 2024-06 · maintained

- **What it does:** Task-token model whose CAPTION, DETAILED_CAPTION and MORE_DETAILED_CAPTION tasks give three caption lengths; a popular fine-tune writes Stable Diffusion 3 style prompts.
- **Good at:** Runs on CPU, fast, permissively licensed; good dense region captions and OCR next to the caption.
- **Weak at:** Captions are plainer and less accurate than a modern VLM; trust_remote_code and Mac flash_attn issues.
- **What people say:** A hands-on write-up found it close to state of the art for its size and happy on CPU but needing a flash_attn patch on Macs.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Florence-2-large) · [Paper](https://arxiv.org/abs/2311.06242)
- **Family** (as declared on Hugging Face): others here built on it: [X-VLA](../robotics-games-simulation/robot-vision-language-action-policies.md#x-vla)
- **Discussion:** [1](https://objectgraph.com/blog/playing-with-microsoft-florence-2/)
- **Popularity:** 1,863 Hugging Face likes · 258,946 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Florence-2 is an advanced vision foundation model that uses a prompt-based approach to handle a wide range of vision and vision-language tasks.” [source](https://huggingface.co/microsoft/Florence-2-large)

### Gemma 4 E2B (as a captioner)

**neural-model** · by Google DeepMind · 2.3B effective params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Small Gemma 4 model used with a low image-token budget for fast captions.
- **Good at:** Among the fastest captioners with low prompt-token cost; official QAT q4_0 builds.
- **Weak at:** Mis-identifies some animals and materials; labels may come back in English even when captions are requested in Arabic or Hebrew.
- **What people say:** PhotoPrism's comparison lists it among the fastest captioners but notes cheetah-as-leopard and penguin-as-seal slips.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-4-E2B-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-4-E2B](https://huggingface.co/google/gemma-4-E2B); others here built on it: [Miril-DroneVLM-2B-2](../robotics-games-simulation/embodied-reasoning-drone-and-driving-scene-vlms-robobrain-rynnbrain-ua.md#miril-dronevlm-2b-2), [Gemma-SEA-LION-Guard v2 (E2B / E4B / 31B)](../agents-safety/safety-and-content-moderation-guards.md#gemma-sea-lion-guard-v2-e2b--e4b--31b), [LiteRT-LM](../ecosystems-hubs-catalogs/browser-runtimes-webllm-transformers-js-litert-lm.md#litert-lm), [Gemma4-BLIP3o-Captioner (5B, 8B)](../vision/image-captioning.md#gemma4-blip3o-captioner-5b-8b)
- **Discussion:** [1](https://docs.photoprism.app/developer-guide/vision/model-comparison/)
- **Popularity:** 1,169 Hugging Face likes · 2,482,251 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50252050)

### Gemma4-BLIP3o-Captioner (5B, 8B)

**neural-model** · by prithivMLmods (community) · 5B / 8B params · needs about 3.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2026-06 · active

- **What it does:** Fine-tunes of Gemma 4 E2B and E4B on about 3K BLIP3o long captions, with a hard-coded captioning system prompt, thinking off and sequential video-frame captioning.
- **Good at:** Dense, verbose captions for local pipelines with low latency.
- **Weak at:** Experimental; degrades outside captioning; trained on only 3K samples.
- **Research note (no link, unverified):** No community discussion found; very low download count.
- **Links:** [Hugging Face](https://huggingface.co/prithivMLmods/Gemma4-BLIP3o-Captioner-5B)
- **Family** (as declared on Hugging Face): quantized from [Gemma 4 E2B / E4B (audio input)](../speech-audio/small-audio-llms-and-speech-to-speech.md#gemma-4-e2b--e4b-audio-input)
- **Popularity:** 3 Hugging Face likes · 1,038 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “As a captioning-specialized variant, the model may produce artifacts or degraded outputs when used for general-purpose conversational or instruction-following tasks outside its captioning scope.” [source](https://huggingface.co/prithivMLmods/Gemma4-BLIP3o-Captioner-5B)

### JoyCaption Beta One

**neural-model** · by fpgaminer (community) · 8.5B (Llama 3.1 + SigLIP) params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu, amd · licence: Open weights built on Llama 3.1 (Llama community licence terms apply); training and inference code Apache-2.0 · released 2025-05 · maintained

- **What it does:** Uncensored captioning VLM built to caption images for diffusion training, with Descriptive, Straightforward, booru-tag, Stable Diffusion prompt and other caption modes.
- **Good at:** Long descriptive captions covering SFW and NSFW concepts equally; ComfyUI nodes, vLLM and GGUF builds; 4-bit fits about 7 GB.
- **Weak at:** Left/right confusion, multi-subject scenes, OCR and non-photo domains; only the Descriptive and Straightforward modes are very stable; can refuse as a chat model; the bf16 model needs about 17 GB.
- **What people say:** The author's release post lists multi-subject, left/right and OCR errors as known limitations. The top GitHub issue is people trying to run it in 4-bit or 8-bit on low-VRAM cards, which needed a transformers fix.
- **Links:** [Hugging Face](https://huggingface.co/fancyfeast/llama-joycaption-beta-one-hf-llava) · [Repo](https://github.com/fpgaminer/joycaption) · [Home](https://civitai.com/articles/14672/joycaption-beta-one-release)
- **Family** (as declared on Hugging Face): fine-tuned from [google/siglip2-so400m-patch14-384](https://huggingface.co/google/siglip2-so400m-patch14-384)
- **Discussion:** [1](https://github.com/fpgaminer/joycaption/issues/3) · [2](https://civitai.com/articles/14672/joycaption-beta-one-release)
- **Popularity:** 1,309 GitHub stars · 431 Hugging Face likes · 38,434 recent downloads · licence on record: Apache-2.0

### MiniCPM-V 4.7 1B (as a captioner)

**neural-model** · by OpenBMB · 1.55B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, npu · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Sub-2B VLM that is the fastest labeller and a fast captioner in PhotoPrism's comparison. The earlier 8B MiniCPM-V 4.5 (Apache-2.0, 2025-08, about 2.1M downloads) remains the larger sibling.
- **Good at:** Speed and size; usable on phone-class and Rockchip hardware.
- **Weak at:** Returns multi-word labels when single words are required; short, less detailed captions.
- **What people say:** PhotoPrism's test calls it the fastest labeller but notes the multi-word label habit breaks single-word normalisation.
- **Links:** [Hugging Face](https://huggingface.co/openbmb/MiniCPM-V-4.7-1B)
- **Discussion:** [1](https://docs.photoprism.app/developer-guide/vision/model-comparison/)
- **Popularity:** 237 Hugging Face likes · 506,323 recent downloads · licence on record: apache-2.0

### PixAI Tagger v1.0

**neural-model** · by PixAI Labs · 0.49B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** Booru tagger with 30,877 tags (characters, clothing, styles) and a knowledge cutoff of May 2026.
- **Good at:** Newer characters and styles than WD v3; ComfyUI node compatible with the WD14 node.
- **Weak at:** Anime illustration only; scores run lower than WD14 so thresholds need adjusting; about 1.9 GB download.
- **What people say:** ComfyUI node documentation frames it as a complement to WD14 (running both and keeping agreed tags) and warns scores run lower.
- **Links:** [Hugging Face](https://huggingface.co/pixai-labs/pixai-tagger-v1.0)
- **Discussion:** [1](https://comfy.icu/node/PixAI-Tagger)
- **Popularity:** 186 Hugging Face likes · 15,448 recent downloads · licence on record: apache-2.0

### Qwen3-VL 4B / 8B Instruct (as a captioner)

**neural-model** · by Alibaba Qwen · 4B / 8B params · needs about 3.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-10 · maintained

- **What it does:** The Instruct (not Thinking) builds are widely used for dataset captioning and image alt text.
- **Good at:** Detailed captions; improves when asked for a specific number of labels, at the cost of roughly doubling latency.
- **Weak at:** The Thinking build is much slower and leaks reasoning into captions unless think is set to false.
- **What people say:** PhotoPrism's test recommends the Instruct builds for captions and says the Thinking build is far slower.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct)
- **Family** (as declared on Hugging Face): others here built on it: [UnifiedReward (2.0, Edit, Think, Flex)](../generation-image-3d-animation/generated-image-preference-and-reward-scorers-pickscore-imagereward-hp.md#unifiedreward-20-edit-think-flex), [Qwen3-VL-Embedding-8B (bf16)](../retrieval-embeddings/text-embeddings.md#qwen3-vl-embedding-8b-bf16), [Qwen3-VL-Reranker-8B (bf16)](../retrieval-embeddings/rerankers.md#qwen3-vl-reranker-8b-bf16), [TimeLens (7B and 8B)](../vision/video-moment-retrieval-and-highlight-detection.md#timelens-7b-and-8b), [Qwen3-VL-8B-Instruct (bf16)](../vision/small-vision-language-models-image-chat.md#qwen3-vl-8b-instruct-bf16)
- **Discussion:** [1](https://docs.photoprism.app/developer-guide/vision/model-comparison/)
- **Popularity:** 1,229 Hugging Face likes · 3,831,491 recent downloads · licence on record: apache-2.0

### Qwen3.5 4B (as a captioner)

**neural-model** · by Alibaba Qwen · 4B params · needs about 3.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** General small VLM used with a caption prompt; the strongest self-hosted labeller and fast captioner in a PhotoPrism comparison.
- **Good at:** Accurate, structured captions and labels on photos with a built-in prompt; multilingual.
- **Weak at:** Occasionally outputs labels in the wrong language or names the wrong subject; thinking mode must be off; sensitive to KV-cache quantization.
- **What people say:** PhotoPrism's vision comparison says the 4B labels well with its default prompt and captions quickly, and that Qwen models are sensitive to KV-cache quantization so you should re-measure locally.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-4B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-4B-Base](https://huggingface.co/Qwen/Qwen3.5-4B-Base); others here built on it: [Qwen3.5-4B-SFT-decompiler-O0 (community fine-tune)](../security-ops/neural-decompilation.md#qwen35-4b-sft-decompiler-o0-community-fine-tune), [EnAmouur Qwen3.5-4B BetterNote v1 (French meeting notes)](../documents-text/summarization.md#enamouur-qwen35-4b-betternote-v1-french-meeting-notes), [qwen3.5-4b-memory-v2 (ZeroMem)](../agents-safety/memory-extraction-and-query-expansion.md#qwen35-4b-memory-v2-zeromem), [chart2table-qwen3.5-4b-v1](../documents-text/chart-and-figure-to-data-table.md#chart2table-qwen35-4b-v1), [Transliteration 2.0 (UnimeType)](../documents-text/transliteration-romanisation-and-diacritic-restoration.md#transliteration-20-unimetype), [DR-Tulu2-4B](../agents-safety/memory-extraction-and-query-expansion.md#dr-tulu2-4b) and 15 more
- **Discussion:** [1](https://docs.photoprism.app/developer-guide/vision/model-comparison/) · [2](https://prismix.dev/news/ec6b5490ed7e)
- **Popularity:** 1,276 Hugging Face likes · 3,014,678 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50501942) · [2](https://news.ycombinator.com/item?id=50389020) · [3](https://news.ycombinator.com/item?id=50307760)

### SmolVLM2 256M and 500M

**neural-model** · by Hugging Face · 0.26B / 0.5B params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: Apache-2.0 · released 2025-02 · maintained

- **What it does:** The smallest general VLMs, used for real-time webcam captioning demos on llama.cpp.
- **Good at:** Captioning on microcontroller-adjacent boards and in browsers; the 500M video model has 1.6M downloads.
- **Weak at:** Short, generic and error-prone captions.
- **What people say:** A Show HN real-time webcam demo with SmolVLM and llama.cpp server popularised the idea; accuracy is rated well below 7B models.
- **Links:** [Hugging Face](https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct)
- **Family** (as declared on Hugging Face): quantized from [HuggingFaceTB/SmolVLM-500M-Instruct](https://huggingface.co/HuggingFaceTB/SmolVLM-500M-Instruct); others here built on it: [SmolVLA](../robotics-games-simulation/robot-vision-language-action-policies.md#smolvla)
- **Discussion:** [1](https://insiderllm.com/guides/vision-models-locally/) · [2](https://simonwillison.net/2024/Nov/28/smolvlm/)
- **Popularity:** 200 Hugging Face likes · 1,591,464 recent downloads · licence on record: apache-2.0

### TagGUI

**tool-app** · by jhc13 (community) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2023-03 · maintained

- **What it does:** Desktop tag manager and batch captioner for image datasets that wraps JoyCaption, WD taggers, Florence-2, CogVLM and other models.
- **Good at:** One GUI for editing and auto-generating captions for training sets.
- **Weak at:** Slow release cadence (last push late 2025); install friction with quantization packages; a Windows installer false-positive report.
- **What people say:** Issues are dominated by installing gptqmodel/4-bit loading and a thread about an installer being flagged as malware.
- **Links:** [Repo](https://github.com/jhc13/taggui)
- **Discussion:** [1](https://github.com/jhc13/taggui/issues/359) · [2](https://github.com/jhc13/taggui/issues/346)
- **Popularity:** 1,369 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41521806) · [2](https://news.ycombinator.com/item?id=41522105)

### ToriiGate 0.5

**neural-model** · by Minthy (community) · 5.2B params · needs about 4.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2026-04 · active

- **What it does:** Captioner for anime, digital art, comics and screenshots with several caption formats (including reasoning), grounding and character-name recognition, uncensored.
- **Good at:** Dataset captions for anime and illustration models with named characters and structured outputs.
- **Weak at:** Specialised: not for general photos or chat; limited independent evaluation.
- **Research note (no link, unverified):** Hugging Face shows about a thousand downloads and over a hundred likes; GGUF quants exist from several community packagers. No long discussion thread found.
- **Links:** [Hugging Face](https://huggingface.co/Minthy/ToriiGate-0.5)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-4B-Base](https://huggingface.co/Qwen/Qwen3.5-4B-Base)
- **Popularity:** 119 Hugging Face likes · 1,045 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model can be used for creating accurate datasets for generative models, preparing prompts for individual images, and descriptions/labeling for further sorting and classification.” [source](https://huggingface.co/Minthy/ToriiGate-0.5)

### WD v3 taggers (EVA02-Large, ViT, SwinV2, ConvNext)

**neural-model** · by SmilingWolf (community) · 0.09B-0.32B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser · licence: Apache-2.0 · released 2024-03 · maintained

- **What it does:** Multi-label anime image taggers that output booru tags (about 10.9K) with rating, character and general tags, the standard way to caption anime datasets for LoRAs.
- **Good at:** Fast ONNX inference, huge ecosystem (ComfyUI, kohya, TagGUI); good tag coverage on Danbooru-style art.
- **Weak at:** Anime only; misses hair and eye colour sometimes; tag lists not prose.
- **What people say:** ComfyUI node pages describe WD14's blind spots with hair and eye colour and recommend running two taggers and keeping tags both agree on.
- **Links:** [Hugging Face](https://huggingface.co/SmilingWolf/wd-eva02-large-tagger-v3)
- **Discussion:** [1](https://comfy.icu/node/PixAI-Tagger)
- **Popularity:** 227 Hugging Face likes · 60,362 recent downloads · licence on record: apache-2.0

### BLIP (base and large captioning)

**neural-model** · by Salesforce · 0.25B / 0.47B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: BSD-3-Clause · released 2022-12 · stale

- **What it does:** The classic one-sentence captioner that sits in the default Hugging Face image-to-text pipeline.
- **Good at:** Tiny, fast, easy, over a million downloads a month; fine-tunes on a small captioned set.
- **Weak at:** Short generic captions, hallucinated details, no prompt control.
- **Research note (no link, unverified):** Still the first thing tutorials load; practitioners generally replace it with a small VLM when quality matters.
- **Links:** [Hugging Face](https://huggingface.co/Salesforce/blip-image-captioning-large) · [Paper](https://arxiv.org/abs/2201.12086)
- **Popularity:** 1,494 Hugging Face likes · 393,073 recent downloads · licence on record: bsd-3-clause

### BLIP-2 (OPT-2.7B, Flan-T5-XL)

**neural-model** · by Salesforce · 3.7B-3.9B params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-02 · superseded

- **What it does:** Frozen vision encoder plus Q-Former plus an LLM; captioning and VQA with prompts.
- **Good at:** Historic reference with 8-bit support; MIT licensed.
- **Weak at:** Superseded by newer VLMs in quality and speed.
- **Research note (no link, unverified):** Used mostly in older tutorials and the original CLIP interrogation workflows.
- **Links:** [Hugging Face](https://huggingface.co/Salesforce/blip2-opt-2.7b)
- **Popularity:** 448 Hugging Face likes · 262,879 recent downloads · licence on record: mit

### GIT base (COCO, TextCaps)

**neural-model** · by Microsoft · 0.18B params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-12 · stale

- **What it does:** Generative image-to-text transformer fine-tuned for COCO captions, TextCaps and video captioning.
- **Good at:** Tiny MIT model for captioning with fine-tunes available.
- **Weak at:** Outdated.
- **Research note (no link, unverified):** Barely discussed any more.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/git-base-coco)
- **Popularity:** 22 Hugging Face likes · 2,227 recent downloads · licence on record: mit

### JoyTag

**neural-model** · by fpgaminer · 0.09B params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-12 · stale

- **What it does:** ViT tagger trained on real photos and art, with equal coverage of NSFW content, outputting booru-style tags.
- **Good at:** Tagging photographic images (not just anime) cheaply.
- **Weak at:** Older and smaller vocabulary than newer taggers.
- **Research note (no link, unverified):** Used in tagging GUIs next to WD taggers.
- **Links:** [Hugging Face](https://huggingface.co/fancyfeast/joytag)
- **Popularity:** 126 Hugging Face likes · 1,598 recent downloads · licence on record: apache-2.0

### Kosmos-2 (captions)

**neural-model** · by Microsoft · 1.66B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-06 · superseded

- **What it does:** Generates captions and links noun phrases to boxes.
- **Good at:** Grounded captions.
- **Weak at:** Older; weaker than modern VLMs.
- **Research note (no link, unverified):** Tagged image-captioning on the Hub with 183 likes.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/kosmos-2-patch14-224)
- **Popularity:** 183 Hugging Face likes · 7,863 recent downloads · licence on record: mit

### tiny-image-captioning

**neural-model** · by cnmoro (community) · 26M params · needs about 0.2 GB of memory (estimate) · runs on cpu, browser, phone · licence: Apache-2.0 · released 2025-01 · stale

- **What it does:** A 26M-parameter captioner for places where nothing bigger fits.
- **Good at:** Smallest dedicated captioner on the Hub with real downloads.
- **Weak at:** Weak sentences.
- **Research note (no link, unverified):** No discussion found.
- **Links:** [Hugging Face](https://huggingface.co/cnmoro/tiny-image-captioning)
- **Family** (as declared on Hugging Face): fine-tuned from [WinKawaks/vit-small-patch16-224](https://huggingface.co/WinKawaks/vit-small-patch16-224)
- **Popularity:** 5 Hugging Face likes · 20,920 recent downloads · licence on record: apache-2.0

### ViT-GPT2 image captioning

**neural-model** · by nlpconnect (community) · 0.24B params · needs about 0.8 GB of memory (estimate) · runs on cpu, browser, nvidia · licence: Apache-2.0 · released 2022-03 · stale

- **What it does:** A vision transformer encoder with a GPT-2 decoder, the classic transformers example captioner (Transformers.js has an ONNX version).
- **Good at:** Extremely small, runs in a browser.
- **Weak at:** Very short generic captions.
- **Research note (no link, unverified):** Used for demos; not recommended for quality.
- **Links:** [Hugging Face](https://huggingface.co/nlpconnect/vit-gpt2-image-captioning)
- **Popularity:** 939 Hugging Face likes · 94,193 recent downloads · licence on record: apache-2.0

## Where to watch

- huggingface.co/models?pipeline_tag=image-to-text&sort=trending
- r/StableDiffusion and r/comfyui for dataset-captioner threads
- github.com/fpgaminer/joycaption
- Qwen, Google, HuggingFaceTB, OpenBMB org pages for new small VLMs
- civitai.com articles from model authors
