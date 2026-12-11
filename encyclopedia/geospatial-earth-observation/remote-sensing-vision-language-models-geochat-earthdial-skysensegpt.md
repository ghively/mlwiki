# Remote-sensing vision-language models (GeoChat, EarthDial, SkySenseGPT)

*Family: [Geospatial & earth observation](README.md) · 12 entries · maturity: early · researched 2026-12-02*

Multimodal chat models that look at satellite or aerial images and answer questions, describe scenes, count objects, or ground text to boxes and regions, usually by fine-tuning a general vision-language model on remote-sensing instruction data.

**Uses:** Asking natural-language questions about overhead imagery (what is here, how many, where); Scene description and region captioning for image archives; Visual grounding of objects and regions in aerial photos; Multi-temporal change questions on image pairs; Research baselines for remote-sensing assistants

## State of play

The field started with LLaVA-style 7B models (GeoChat, SkySenseGPT, VHM, LHRS-Bot, TEOChat) and has moved to 3B to 4B models built on InternVL or Qwen2.5-VL (EarthDial, EarthMind, AdaptLLM's remote-sensing Qwen2.5-VL). A 7B model fits a 16 GB card only when quantized (4-bit via bitsandbytes), while the 3B to 4B models fit in bf16. Support is research-grade: demos break on missing files, training data and code are often delayed, and many weights ship without a clear licence. EarthDial adds multispectral and methane or urban-heat-island variants, TEOChat handles image sequences, and GeoPixel adds pixel-level grounding but a user reported out-of-memory on a 14.6 GB card, so I left it out of the 16 GB catalogue. Community GGUF builds exist for a few models, which makes llama.cpp or Ollama use plausible but untested here.

## What's still missing

No remote-sensing VLM ships with a clean permissive licence, a quantized one-command runtime and a maintained demo; most require hand-fixing, and the best pixel-grounding model (GeoPixel 7B) was reported to run out of memory on a 14.6 GB GPU.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AdaptLLM remote-sensing Qwen2-VL-2B (GGUF)](#adaptllm-remote-sensing-qwen2-vl-2b-gguf) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (per the GGUF card) | maintained |
| [AdaptLLM remote-sensing Qwen2.5-VL-3B](#adaptllm-remote-sensing-qwen25-vl-3b) | neural-model | 9 GB | ≤16 GB | nvidia, apple, cpu | Qwen research licence (non-commercial terms, per the card) | maintained |
| [EarthDial](#earthdial) | neural-model | 9 GB | ≤16 GB | nvidia | MIT (code); weights licence not stated on the card | maintained |
| [EarthMind (4B)](#earthmind-4b) | neural-model | 9 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [GeoGround](#geoground) | neural-model | 8 GB | ≤16 GB | nvidia | not stated on the card | maintained |
| [Qwen3-VL-30B-A3B-Instruct (Q4_K_M GGUF)](#qwen3-vl-30b-a3b-instruct-q4_k_m-gguf) | neural-model | 21 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3-VL-32B-Instruct (Q4_K_M GGUF)](#qwen3-vl-32b-instruct-q4_k_m-gguf) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd | Apache-2.0 | active |
| [SkySenseGPT (SkySense-Chat)](#skysensegpt-skysense-chat) | neural-model | 5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 (repo) | maintained |
| [TEOChat](#teochat) | neural-model | 6 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [GeoChat](#geochat) | neural-model | 5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 (weights on the Hub; repo has no licence file) | stale |
| [LHRS-Bot (Nova)](#lhrs-bot-nova) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 (repo); MIT (Nova weights card) | stale |
| [VHM (Versatile and Honest remote-sensing VLM)](#vhm-versatile-and-honest-remote-sensing-vlm) | neural-model | 5 GB | ≤16 GB | nvidia | not stated on the card | stale |

## Entries

### AdaptLLM remote-sensing Qwen2-VL-2B (GGUF)

**neural-model** · by AdaptLLM; GGUF by mradermacher · ~2B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (per the GGUF card) · released 2025-03 · maintained

- **What it does:** A 2B Qwen2-VL model adapted to remote-sensing visual instructions, with community GGUF quantizations for llama.cpp-style runtimes.
- **Good at:** Running a remote-sensing VLM on CPU or a small GPU.
- **Weak at:** Small model; GGUF vision support depends on the runtime.
- **Research note (no link, unverified):** Hundreds of downloads of the GGUF.
- **Links:** [Hugging Face](https://huggingface.co/mradermacher/remote-sensing-Qwen2-VL-2B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [AdaptLLM/remote-sensing-Qwen2-VL-2B-Instruct](https://huggingface.co/AdaptLLM/remote-sensing-Qwen2-VL-2B-Instruct)
- **Popularity:** 348 recent downloads · licence on record: apache-2.0

### AdaptLLM remote-sensing Qwen2.5-VL-3B

**neural-model** · by AdaptLLM (domain-adaptive post-training, EMNLP 2025) · ~3.8B (Qwen2.5-VL-3B base) params · needs about 9 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Qwen research licence (non-commercial terms, per the card) · released 2025-07 · maintained

- **What it does:** Qwen2.5-VL-3B post-trained on remote-sensing visual instructions, so it behaves like a stock modern VLM with better aerial image knowledge.
- **Good at:** A familiar transformers pipeline and a base model that already supports high-resolution inputs.
- **Weak at:** The Qwen research licence limits commercial use; the card shows no remote-sensing-specific grounding abilities.
- **Research note (no link, unverified):** Modest uptake (hundreds of downloads).
- **Links:** [Hugging Face](https://huggingface.co/AdaptLLM/remote-sensing-Qwen2.5-VL-3B-Instruct)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-VL-3B](../vision/video-question-answering-small-video-llms.md#qwen25-vl-3b)
- **Popularity:** 7 Hugging Face likes · 654 recent downloads

### EarthDial

**neural-model** · by IBM Research and MBZUAI · 4.1B (InternVL-style) params · needs about 9 GB of memory (estimate) · runs on nvidia · licence: MIT (code); weights licence not stated on the card · released 2025-03 · maintained

- **What it does:** A CVPR 2025 conversational model for multi-sensor Earth observation with RGB, multispectral and a methane or urban-heat-island variant, supporting classification, detection, captioning and change questions.
- **Good at:** Questions over multispectral and multi-temporal inputs, not just RGB.
- **Weak at:** Requires several separate checkpoints per sensor type; demo and training code gaps.
- **What people say:** Issues report the demo failing on missing configuration files and ask for the Stage 1 pretraining code and the instruction dataset.
- **Links:** [Hugging Face](https://huggingface.co/akshaydudhane/EarthDial_4B_RGB) · [Repo](https://github.com/hiyamdebary/EarthDial) · [Paper](https://arxiv.org/abs/2412.15190)
- **Discussion:** [1](https://github.com/hiyamdebary/EarthDial/issues/5) · [2](https://github.com/hiyamdebary/EarthDial/issues/2)
- **Popularity:** 150 GitHub stars · 2 Hugging Face likes · 399 recent downloads · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “In this paper, we introduce EarthDial, a conversational assistant specifically designed for Earth Observation (EO) data, transforming complex, multi-sensory Earth observations into interactive, natural language dialogues.” [source](https://github.com/hiyamdebary/EarthDial)
- **When to use it, from the project's page** (picked by a model, not rewritten): “EarthDial supports multi-spectral, multi-temporal, and multi-resolution imagery, enabling a wide range of remote sensing tasks, including classification, detection, captioning, question answering, visual reasoning, and visual grounding.” “Furthermore, EarthDial handles bi-temporal and multi-temporal sequence analysis for applications like change detection.” [source](https://github.com/hiyamdebary/EarthDial)
- **Discussions that name it:** [1](https://github.com/hiyamdebary/EarthDial/issues/3) · [2](https://github.com/hiyamdebary/EarthDial/issues/22) · [3](https://github.com/hiyamdebary/EarthDial/issues/19)

### EarthMind (4B)

**neural-model** · by community research (sy1998) · 3.9B params · needs about 9 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** A 4B multi-granular multi-sensor remote-sensing model, with a multi-sensor variant, intended for understanding and grounding across optical and SAR inputs.
- **Good at:** Multi-sensor and pixel-level reasoning in a model small enough for one consumer GPU.
- **Weak at:** Few independent reports; several third-party retrains of the weights appear on the Hub.
- **Research note (no link, unverified):** Little discussion found beyond the model page.
- **Links:** [Hugging Face](https://huggingface.co/sy1998/EarthMind-4B)
- **Popularity:** 7 Hugging Face likes · 87 recent downloads · licence on record: apache-2.0

### GeoGround

**neural-model** · by VisionXLab · 7B (LLaVA-style) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: not stated on the card · released 2025-04 · maintained

- **What it does:** A unified model for remote-sensing visual grounding that handles horizontal boxes, oriented boxes and segmentation-style outputs.
- **Good at:** Grounding objects with rotated boxes in aerial scenes.
- **Weak at:** Training code and some files were not released at first.
- **What people say:** Issues ask for the training code, report missing related files, and request the dataset.
- **Links:** [Hugging Face](https://huggingface.co/erenzhou/GeoGround) · [Repo](https://github.com/VisionXLab/GeoGround)
- **Family** (as declared on Hugging Face): fine-tuned from [liuhaotian/llava-v1.5-7b](https://huggingface.co/liuhaotian/llava-v1.5-7b)
- **Discussion:** [1](https://github.com/VisionXLab/GeoGround/issues/7) · [2](https://github.com/VisionXLab/GeoGround/issues/6)
- **Popularity:** 96 GitHub stars · 4 Hugging Face likes

### Qwen3-VL-30B-A3B-Instruct (Q4_K_M GGUF)

**neural-model** · by Qwen (Alibaba) · 30B MoE (3B active) params · needs about 21 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** MoE vision-language model usable zero-shot on aerial and satellite imagery, with only 3B parameters active so it is fast on a 32 GB Mac.
- **Good at:** Much faster per token than the dense 32B; Q4_K_M GGUF is 18.6 GB plus a 1.1 GB mmproj.
- **Weak at:** Same lack of remote-sensing training; lower accuracy than the dense 32B on detailed scene reasoning.
- **What people say:** One thread reports that the Q6_K_XL quant missed most text in a label-reading task while Q4 worked. Another asks about running the model through llama-cpp-python, and a follow-up says that route fails. Users report that ollama does not load the separate projector file, and replies advise llama.cpp; a changelog for the updated files is also requested.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-VL-30B-A3B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-VL-30B-A3B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct)
- **Discussion:** [1](https://huggingface.co/unsloth/Qwen3-VL-30B-A3B-Instruct-GGUF/discussions/2) · [2](https://huggingface.co/unsloth/Qwen3-VL-30B-A3B-Instruct-GGUF/discussions/1) · [3](https://huggingface.co/unsloth/Qwen3-VL-30B-A3B-Instruct-GGUF/discussions/4) · [4](https://huggingface.co/unsloth/Qwen3-VL-30B-A3B-Instruct-GGUF/discussions/3)
- **Popularity:** 123 Hugging Face likes · 37,886 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46130801) · [2](https://news.ycombinator.com/item?id=46008969)

### Qwen3-VL-32B-Instruct (Q4_K_M GGUF)

**neural-model** · by Qwen (Alibaba) · 32B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** General vision-language model that can caption, answer questions about and ground objects in aerial and satellite images without remote-sensing-specific training.
- **Good at:** Strong general image understanding and OCR on maps; Q4_K_M GGUF is 19.8 GB plus a 1.2 GB mmproj, so about 22 GB with context.
- **Weak at:** Not trained on multispectral, SAR or oblique-free overhead imagery; small-object counting and fine land-cover classes are unreliable without fine-tuning.
- **What people say:** Users ask whether the F32 or F16 vision projector file helps, and replies say BF16 or F16 is enough. A llama.cpp error with all projector files turned out to come from a wrong model filename, and the projector files worked once the right model was used.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-VL-32B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-VL-32B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct)
- **Discussion:** [1](https://huggingface.co/unsloth/Qwen3-VL-32B-Instruct-GGUF/discussions/1) · [2](https://huggingface.co/unsloth/Qwen3-VL-32B-Instruct-GGUF/discussions/2)
- **Popularity:** 31 Hugging Face likes · 28,606 recent downloads · licence on record: apache-2.0

### SkySenseGPT (SkySense-Chat)

**neural-model** · by Junwei Luo et al. (Luo-Z13 on GitHub) · 7B (LLaVA-style with CLIP vision tower) params · needs about 5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 (repo) · released 2024-06 · maintained

- **What it does:** A scene-graph-enhanced remote-sensing vision-language model with a large instruction dataset aimed at fine-grained object relations; the repo is now named SkySense-Chat.
- **Good at:** Describing relationships between objects in overhead imagery.
- **Weak at:** Dataset images are not bundled; weights have no stated licence.
- **What people say:** Issues ask about the training stage and where to find the dataset's images, which suggests reproduction is difficult.
- **Links:** [Hugging Face](https://huggingface.co/ll-13/SkySenseGPT-7B-CLIP-ViT) · [Repo](https://github.com/Luo-Z13/SkySense-Chat)
- **Discussion:** [1](https://github.com/Luo-Z13/SkySense-Chat/issues/9) · [2](https://github.com/Luo-Z13/SkySense-Chat/issues/6)
- **Popularity:** 155 GitHub stars · 2 Hugging Face likes · 45 recent downloads · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/Luo-Z13/SkySense-Chat/issues/2)

### TEOChat

**neural-model** · by Jeremy Irvin et al. (Stanford, Ermon group) · 7B (LLaVA-1.5 style) params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-10 · maintained

- **What it does:** The first vision-language assistant for temporal Earth observation: it takes sequences of images and answers questions about change, with 4-bit loading supported through bitsandbytes.
- **Good at:** Multi-date questions, change description and temporal classification.
- **Weak at:** Quantized inference has hit bitsandbytes shape errors; the full release is a 27 GB file set.
- **What people say:** Issues report a bitsandbytes assertion error in the projector during inference, trouble running the local demo, and requests for inference and validation code.
- **Links:** [Hugging Face](https://huggingface.co/jirvin16/TEOChat) · [Repo](https://github.com/ermongroup/TEOChat)
- **Discussion:** [1](https://github.com/ermongroup/TEOChat/issues/17) · [2](https://github.com/ermongroup/TEOChat/issues/3)
- **Popularity:** 156 GitHub stars · 8 Hugging Face likes · 519 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/ermongroup/TEOChat/issues/11) · [2](https://github.com/ermongroup/TEOChat/issues/8) · [3](https://github.com/ermongroup/TEOChat/issues/13)

### GeoChat

**neural-model** · by MBZUAI (Mohamed bin Zayed University of AI) · 7B (LLaVA-1.5 with Vicuna, CLIP vision tower) params · needs about 5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 (weights on the Hub; repo has no licence file) · released 2023-11 · stale

- **What it does:** The first grounded vision-language model for remote sensing: it answers questions about aerial images, describes regions, and returns bounding-box grounded answers. A community GGUF build is on the Hub.
- **Good at:** General chat, region description and grounding on aerial and satellite RGB imagery.
- **Weak at:** Footprint estimate is for 4-bit loading; the demo is brittle; the repo was last updated in late 2024.
- **What people say:** The most-commented issues are about launching the demo: a missing image processor and loader errors, with users posting hand-edited fixes to the CLIP encoder file. Another thread asks how to run a LoRA-fine-tuned checkpoint.
- **Links:** [Hugging Face](https://huggingface.co/MBZUAI/geochat-7B) · [Repo](https://github.com/mbzuai-oryx/GeoChat)
- **Discussion:** [1](https://github.com/mbzuai-oryx/GeoChat/issues/13) · [2](https://github.com/mbzuai-oryx/GeoChat/issues/35)
- **Popularity:** 760 GitHub stars · 28 Hugging Face likes · 6,681 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Unlike general-domain models, GeoChat excels in handling high-resolution RS imagery, employing region-level reasoning for comprehensive scene interpretation.” [source](https://huggingface.co/MBZUAI/geochat-7B)
- **Discussions that name it:** [1](https://github.com/mbzuai-oryx/GeoChat/issues/25) · [2](https://github.com/mbzuai-oryx/GeoChat/issues/53) · [3](https://github.com/mbzuai-oryx/GeoChat/issues/28)

### LHRS-Bot (Nova)

**neural-model** · by NJU-LHRS (Nanjing University) · 7B (Llama-2 based) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (repo); MIT (Nova weights card) · released 2024-02 · stale

- **What it does:** A multimodal model for remote sensing trained with volunteered geographic information paired to imagery, with a Nova update for better grounding.
- **Good at:** Classification, captioning and visual grounding questions on RGB imagery.
- **Weak at:** Needs a local copy of the Llama-2 base model and a code path that expects a hub id.
- **What people say:** A reported issue is the inference script trying to download Llama-2 from the Hub even when a local copy is configured; others question the visual-grounding evaluation protocol.
- **Links:** [Hugging Face](https://huggingface.co/LHRS/LHRS-Bot-Nova) · [Repo](https://github.com/NJU-LHRS/LHRS-Bot)
- **Discussion:** [1](https://github.com/NJU-LHRS/LHRS-Bot/issues/3) · [2](https://github.com/NJU-LHRS/LHRS-Bot/issues/18)
- **Popularity:** 194 GitHub stars · 2 Hugging Face likes · licence on record: mit

### VHM (Versatile and Honest remote-sensing VLM)

**neural-model** · by community research (FitzPC on the Hub) · 7B params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: not stated on the card · released 2024-10 · stale

- **What it does:** A 7B remote-sensing vision-language model trained with honesty-oriented data so it can say when an object is not present. A GGUF conversion exists on the Hub.
- **Good at:** Question answering and refusal when the object is absent.
- **Weak at:** Sparse documentation; no licence on the card.
- **Research note (no link, unverified):** A small community GGUF build exists.
- **Links:** [Hugging Face](https://huggingface.co/FitzPC/vhm_7B)
- **Popularity:** 2 Hugging Face likes · 255 recent downloads

## Where to watch

- MBZUAI Oryx (GeoChat, EarthDial, GeoPixel)
- IBM Research geospatial
- Stanford Ermon group (TEOChat)
- Hugging Face tags for remote-sensing and image-text-to-text
- IEEE GRSS and CVPR EarthVision workshops
- Microsoft Aurora (1.3B weather foundation model, MIT, hf.co/microsoft/aurora): small checkpoint but high-resolution rollouts may need a 24 GB+ GPU; memory not verified, so not listed.
