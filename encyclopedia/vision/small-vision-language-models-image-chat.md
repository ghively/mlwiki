# Small vision-language models (image chat)

*Family: [Vision](README.md) · 70 entries · maturity: moving-fast · researched 2026-12-10*

Take a photo or screenshot plus a question and answer in plain language, often also reading text, drawing boxes or pointing at things.

**Uses:** Describe or ask questions about photos locally; Read screenshots, receipts and charts without a cloud API; Auto-label or caption photo libraries and training datasets; Phone or webcam assistants that never upload the image; Agent eyes for home automation and desktop tools

## State of play

The default small VLM is now a general multimodal LLM rather than a dedicated captioner: Qwen3.5 (0.8B to 9B, early-fusion vision), Qwen3-VL (2B/4B/8B), Gemma 4 (E2B, E4B and the encoder-free 12B) and Liquid's LFM2.5-VL all fit in under 8 GB quantized. Sub-2B models (MiniCPM-V 4.7 1B, LFM2.5-VL 450M, SmolVLM2, Qwen3.5 0.8B/2B) now do real OCR and box output on phones and CPUs, and a 51M-parameter model (Mirage) can do scene description, boxes and masks in about 22 MB. Practitioners report that thinking modes and aggressive quantization hurt vision more than text: thinking-on Qwen hybrids time out on dense images, and Q8 is not reliably better than Q4. The big open-weight vision models (Qwen3.8 27B, Gemma 4 26B-A4B, Qwen3.6 35B-A3B, Thinking Machines Inkling 2) are above or at the edge of the 16 GB line and are left out here. Open problems: counting, small-object and spatial-relation errors, hallucinated text in blurry images, runtime support for new mmproj formats lagging weeks behind releases. Second-pass additions fill the 8-15B band (Ovis2.5, Step3-VL-10B, Apriel-1.5-15B, Pixtral 12B, Aya Vision) and older 2024-2025 families that are still downloaded in the millions (Idefics3, Phi-3.5-vision, DeepSeek-VL2-Tiny, Molmo 7B-D). Mistral Small 3.2 24B is the largest vision model that fits 16 GB, and only at 4-bit with little context.

## What's still missing

No open vision model under about 1B is yet trusted for counting or dense scene text; very few sub-2B models have independent, non-vendor evaluations; Qwen3.8 27B, Gemma 4 26B-A4B and Qwen3.6 35B-A3B sit at or above the 16 GB line even quantized. Licence traps: Aya Vision 8B is CC-BY-NC-4.0 (non-commercial, gated) and Moondream 3.1 uses the Moondream Model License 1.0, which bars offering it as a hosted general-purpose service; the Qwen3.5, Qwen3-VL, SmolVLM2 and Moondream 2 entries are Apache-2.0.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Apriel-1.5-15B-Thinker](#apriel-15-15b-thinker) | neural-model | 9 GB | ≤16 GB | nvidia, apple | MIT | maintained |
| [Aya Vision 8B](#aya-vision-8b) | neural-model | 5.5 GB | ≤16 GB | nvidia, apple | CC-BY-NC-4.0 (non-commercial, gated) | maintained |
| [Eagle 2.5 8B](#eagle-25-8b) | neural-model | 5.5 GB | ≤16 GB | nvidia | NVIDIA licence (HF tag: other; gated) | maintained |
| [FastVLM (0.5B, 1.5B, 7B)](#fastvlm-05b-15b-7b) | neural-model | 1.5 GB | ≤16 GB | apple, browser, phone | Apple ML Research Model License (research purposes only, not commercial) | maintained |
| [Florence-2 (base 0.23B, large 0.77B)](#florence-2-base-023b-large-077b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | maintained |
| [Gemma 3 27B-it (Q4_K_M)](#gemma-3-27b-it-q4_k_m) | neural-model | 18 GB | 32 GB class | nvidia, apple, amd, cpu | Gemma terms | maintained |
| [Gemma 4 12B Unified](#gemma-4-12b-unified) | neural-model | 8 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [Gemma 4 12B-it (bf16)](#gemma-4-12b-it-bf16) | neural-model | 25 GB | 32 GB class | nvidia, apple, amd, cpu | see model card | maintained |
| [Gemma 4 26B-A4B-it (UD-Q4_K_M, MoE)](#gemma-4-26b-a4b-it-ud-q4_k_m-moe) | neural-model | 19 GB | 32 GB class | nvidia, apple, amd, cpu | see model card | active |
| [Gemma 4 31B-it (Q4_K_M)](#gemma-4-31b-it-q4_k_m) | neural-model | 21 GB | 32 GB class | nvidia, apple, amd, cpu | see model card | active |
| [Gemma 4 E2B and E4B](#gemma-4-e2b-and-e4b) | neural-model | 3.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | Apache-2.0 | active |
| [GLM-4.6V-Flash](#glm-46v-flash) | neural-model | 7 GB | ≤16 GB | nvidia, apple, cpu | MIT | maintained |
| [Granite Vision 5.0 4B (and 4.1, 4.0-3B)](#granite-vision-50-4b-and-41-40-3b) | neural-model | 3.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Inkling-2-Mini-Ora-GGUF](#inkling-2-mini-ora-gguf) | neural-model | 7.76 GB | ≤16 GB | cpu, apple, nvidia | apache-2.0 | active |
| [InternVL3.5 (1B to 8B)](#internvl35-1b-to-8b) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | maintained |
| [InternVL3.5-30B-A3B (Q4_K_M, MoE)](#internvl35-30b-a3b-q4_k_m-moe) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | see model card | active |
| [InternVL3.5-38B (Q4_K_M)](#internvl35-38b-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | see model card | active |
| [LFM2.5-VL (450M, 1.6B, 3B)](#lfm25-vl-450m-16b-3b) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser, npu | LFM Open License v1.0 (free for commercial use only below USD 10M annual revenue) | active |
| [LFM3-Omni-2B](#lfm3-omni-2b) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple, phone | LFM Open License v1.0 (commercial use below USD 10M revenue) | active |
| [llama.cpp (libmtmd multimodal)](#llamacpp-libmtmd-multimodal) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | MIT | active |
| [LLaVA-OneVision 0.5B and 1.5 (8B)](#llava-onevision-05b-and-15-8b) | neural-model | 1 GB | ≤16 GB | nvidia, apple, cpu, browser | Apache-2.0 | maintained |
| [MiniCPM-V 4.7 1B (and 4.6)](#minicpm-v-47-1b-and-46) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, npu | Apache-2.0 | active |
| [Ministral 3 (3B, 8B, 14B)](#ministral-3-3b-8b-14b) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Mirage](#mirage) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, npu, browser | Apache-2.0 | active |
| [Mistral Small 3.2 24B (vision)](#mistral-small-32-24b-vision) | neural-model | 14 GB | ≤16 GB | nvidia, apple | Apache-2.0 | maintained |
| [Mistral Small 3.2 24B Instruct (Q6_K / Q8_0)](#mistral-small-32-24b-instruct-q6_k--q8_0) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 (check card) | maintained |
| [mlx-vlm](#mlx-vlm) | library | 0.5 GB | ≤16 GB | apple | MIT | active |
| [Molmo2 (4B, 8B)](#molmo2-4b-8b) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [Molmo3 (4B and 8B)](#molmo3-4b-and-8b) | neural-model | 10.4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Moondream 2](#moondream-2) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | maintained |
| [Moondream 3.1 (9B-A2B)](#moondream-31-9b-a2b) | neural-model | 6 GB | ≤16 GB | nvidia, apple | Moondream Model License 1.0 (free for internal and commercial products, but you may not offer it as a hosted general-purpose service) | active |
| [NVIDIA Nemotron Nano 12B v2 VL](#nvidia-nemotron-nano-12b-v2-vl) | neural-model | 8 GB | ≤16 GB | nvidia | NVIDIA open model licence | maintained |
| [NVILA-Lite 2B](#nvila-lite-2b) | neural-model | 2 GB | ≤16 GB | nvidia | unknown (not stated on the HF card) | maintained |
| [Ollama (vision models)](#ollama-vision-models) | tool-app | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [Ovis2.5 (2B and 9B)](#ovis25-2b-and-9b) | neural-model | 2.5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [Phi-4-reasoning-vision (15B)](#phi-4-reasoning-vision-15b) | neural-model | 10 GB | ≤16 GB | nvidia, apple, cpu | MIT | active |
| [Qwen3-VL 2B / 4B / 8B](#qwen3-vl-2b--4b--8b) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | maintained |
| [Qwen3-VL-30B-A3B-Instruct (Q4_K_M, MoE)](#qwen3-vl-30b-a3b-instruct-q4_k_m-moe) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 (check card) | active |
| [Qwen3-VL-32B-Instruct (Q4_K_M)](#qwen3-vl-32b-instruct-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 (check card) | active |
| [Qwen3-VL-8B-Instruct (bf16)](#qwen3-vl-8b-instruct-bf16) | neural-model | 19 GB | 32 GB class | nvidia, apple, amd | Apache-2.0 (check card) | maintained |
| [Qwen3.5 0.8B and 2B](#qwen35-08b-and-2b) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | Apache-2.0 | active |
| [Qwen3.5 4B and 9B](#qwen35-4b-and-9b) | neural-model | 3.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | active |
| [Qwen3.5-27B (Q4_K_M)](#qwen35-27b-q4_k_m) | neural-model | 19 GB | 32 GB class | nvidia, apple, amd, cpu | see model card | maintained |
| [Qwen3.5-35B-A3B (Q4_K_M, MoE)](#qwen35-35b-a3b-q4_k_m-moe) | neural-model | 24 GB | 32 GB class | nvidia, apple, amd, cpu | see model card | maintained |
| [Qwen3.6-27B (Q4_K_M)](#qwen36-27b-q4_k_m) | neural-model | 19 GB | 32 GB class | nvidia, apple, amd, cpu | see model card | active |
| [Qwen3.6-35B-A3B (Q4_K_M, MoE)](#qwen36-35b-a3b-q4_k_m-moe) | neural-model | 24 GB | 32 GB class | nvidia, apple, amd, cpu | see model card | active |
| [Qwen3.8-27B](#qwen38-27b) | neural-model | 19.9 GB | 32 GB class | nvidia, amd, apple | Apache-2.0 | active |
| [Qwen3.8-27B (UD-Q4_K_M)](#qwen38-27b-ud-q4_k_m) | neural-model | 19.9 GB | 32 GB class | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [SenseNova-Loop-9B](#sensenova-loop-9b) | neural-model | 6.5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [SmolVLM2 (256M, 500M, 2.2B) and SmolVLM](#smolvlm2-256m-500m-22b-and-smolvlm) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | Apache-2.0 | maintained |
| [Step3-VL-10B](#step3-vl-10b) | neural-model | 7 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [Transformers.js and WebGPU demos](#transformersjs-and-webgpu-demos) | library | 1 GB | ≤16 GB | browser | Apache-2.0 | active |
| [VisionPsy2-850M](#visionpsy2-850m) | neural-model | 2.1 GB | ≤16 GB | nvidia, apple, phone | Apache-2.0 | active |
| [DeepSeek-VL2-Tiny](#deepseek-vl2-tiny) | neural-model | 2.5 GB | ≤16 GB | nvidia, cpu | DeepSeek model licence (HF tag: other; allows commercial use with use restrictions) | superseded |
| [Gemma 3 4B and 12B (QAT)](#gemma-3-4b-and-12b-qat) | neural-model | 2.6 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Gemma terms (gated on Hugging Face) | superseded |
| [Gemma 3n E2B / E4B](#gemma-3n-e2b--e4b) | neural-model | 3.5 GB | ≤16 GB | nvidia, apple, phone, cpu | Gemma terms of use (gated) | superseded |
| [GLM-4.1V-9B-Thinking](#glm-41v-9b-thinking) | neural-model | 6.5 GB | ≤16 GB | nvidia, apple | MIT | superseded |
| [Idefics3-8B-Llama3](#idefics3-8b-llama3) | neural-model | 5.5 GB | ≤16 GB | nvidia, apple | Apache-2.0 | superseded |
| [Kimi-VL-A3B](#kimi-vl-a3b) | neural-model | 10 GB | ≤16 GB | nvidia, apple, cpu | MIT | stale |
| [Llama 3.2 Vision 11B](#llama-32-vision-11b) | neural-model | 7 GB | ≤16 GB | nvidia, apple, cpu | Llama 3.2 community licence (gated; vision use restricted for EU-domiciled entities) | superseded |
| [LLaVA 1.5 and LLaVA-NeXT](#llava-15-and-llava-next) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | Llama 2 licence on weights; Apache-2.0 code | superseded |
| [Molmo 7B-D](#molmo-7b-d) | neural-model | 5.5 GB | ≤16 GB | nvidia, apple | Apache-2.0 | superseded |
| [nanoVLM](#nanovlm) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | stale |
| [PaliGemma 2 (3B)](#paligemma-2-3b) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | Gemma terms (gated) | stale |
| [Phi-3.5-vision](#phi-35-vision) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | MIT | superseded |
| [Phi-4-multimodal-instruct](#phi-4-multimodal-instruct) | neural-model | 4.5 GB | ≤16 GB | nvidia, cpu, apple | MIT | stale |
| [Pixtral 12B](#pixtral-12b) | neural-model | 8 GB | ≤16 GB | nvidia, apple | Apache-2.0 | superseded |
| [Qwen2.5-Omni 3B](#qwen25-omni-3b) | neural-model | 4 GB | ≤16 GB | nvidia, apple | Qwen Research Licence (HF tag: other) | superseded |
| [Qwen2.5-VL 3B / 7B](#qwen25-vl-3b--7b) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (7B); 3B under the Qwen research licence | superseded |
| [xGen-MM (BLIP-3) phi3-mini](#xgen-mm-blip-3-phi3-mini) | neural-model | 3.5 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-4.0 (non-commercial) | superseded |

## Entries

### Apriel-1.5-15B-Thinker

**neural-model** · by ServiceNow · 14.9B params · needs about 9 GB of memory (estimate) · runs on nvidia, apple · licence: MIT · released 2025-10 · maintained

- **What it does:** A 15B image-and-text reasoning model built by depth-upscaling and continual pretraining, released with a technical report.
- **Good at:** Step-by-step reasoning over images and text; MIT licence with no extra conditions.
- **Weak at:** Upper end of the 16 GB limit: needs a 4-bit build; thinking traces make answers slow.
- **Research note (no link, unverified):** About 470 likes on the Hub for a niche enterprise release suggests solid interest.
- **Links:** [Hugging Face](https://huggingface.co/ServiceNow-AI/Apriel-1.5-15b-Thinker) · [Paper](https://arxiv.org/abs/2510.01141)
- **Popularity:** 474 Hugging Face likes · 1,657 recent downloads · licence on record: mit

### Aya Vision 8B

**neural-model** · by Cohere Labs · 8.6B params · needs about 5.5 GB of memory (estimate) · runs on nvidia, apple · licence: CC-BY-NC-4.0 (non-commercial, gated) · released 2025-03 · maintained

- **What it does:** Multilingual vision-language model covering 23 languages.
- **Good at:** Image questions in many non-English languages.
- **Weak at:** Non-commercial licence; gated download.
- **Research note (no link, unverified):** About 1.2M downloads; the main reason to pick it is language coverage.
- **Links:** [Hugging Face](https://huggingface.co/CohereLabs/aya-vision-8b) · [Paper](https://arxiv.org/abs/2412.04261)
- **Popularity:** 323 Hugging Face likes · 943 recent downloads · licence on record: cc-by-nc-4.0

### Eagle 2.5 8B

**neural-model** · by NVIDIA · 8.1B params · needs about 5.5 GB of memory (estimate) · runs on nvidia · licence: NVIDIA licence (HF tag: other; gated) · released 2025-04 · maintained

- **What it does:** Long-context vision-language model built from Qwen2.5-7B and SigLIP2.
- **Good at:** Long video and multi-image prompts.
- **Weak at:** Gated, custom licence; custom code.
- **Research note (no link, unverified):** About 630K downloads.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Eagle2.5-8B) · [Paper](https://arxiv.org/abs/2504.15271)
- **Family** (as declared on Hugging Face): merged from [Qwen/Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct); merged from [google/siglip2-so400m-patch16-512](https://huggingface.co/google/siglip2-so400m-patch16-512)
- **Popularity:** 51 Hugging Face likes · 11,897 recent downloads · licence on record: other

### FastVLM (0.5B, 1.5B, 7B)

**neural-model** · by Apple · 0.76B / 1.9B / 7B params · needs about 1.5 GB of memory (estimate) · runs on apple, browser, phone · licence: Apple ML Research Model License (research purposes only, not commercial) · released 2025-08 · maintained

- **What it does:** Uses a hybrid FastViTHD encoder that emits far fewer visual tokens so time to first token is very low; demos run real-time captioning in a browser via WebGPU.
- **Good at:** Time to first token on Apple Silicon and WebGPU; small footprint.
- **Weak at:** Weights are licensed for research only; the public demo describes single frames rather than true video; modest benchmarks against newer Qwen and Gemma.
- **What people say:** An HN user running the WebGPU demo on a MacBook Air M4 found great speed and accuracy but noted it treats each frame independently.
- **Links:** [Hugging Face](https://huggingface.co/apple/FastVLM-0.5B) · [Repo](https://github.com/apple/ml-fastvlm)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45071268)
- **Popularity:** 7,452 GitHub stars · 408 Hugging Face likes · 21,192 recent downloads · licence on record: apple-amlr
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45071567) · [2](https://news.ycombinator.com/item?id=46331414)

### Florence-2 (base 0.23B, large 0.77B)

**neural-model** · by Microsoft · 0.23B / 0.77B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2024-06 · maintained

- **What it does:** Prompt-token vision foundation model that handles captions, detailed captions, OCR with boxes, object detection and phrase grounding through task tokens rather than free chat.
- **Good at:** CPU-friendly, MIT licensed, fine-tunes easily; the base model is the most downloaded VLM-style checkpoint on the Hub (tens of millions).
- **Weak at:** No real conversation or reasoning; originally needed trust_remote_code and broke on Apple Silicon over flash_attn imports; no new releases since 2024.
- **What people say:** A hands-on write-up found OCR with bounding boxes close to state of the art for its size and runnable on CPU, but had to patch a flash_attn import on a Mac and use trust_remote_code. Community forks (florence-community) now carry native transformers support.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Florence-2-large) · [Paper](https://arxiv.org/abs/2311.06242)
- **Family** (as declared on Hugging Face): others here built on it: [X-VLA](../robotics-games-simulation/robot-vision-language-action-policies.md#x-vla)
- **Discussion:** [1](https://objectgraph.com/blog/playing-with-microsoft-florence-2/)
- **Popularity:** 1,863 Hugging Face likes · 258,946 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Florence-2 is an advanced vision foundation model that uses a prompt-based approach to handle a wide range of vision and vision-language tasks.” [source](https://huggingface.co/microsoft/Florence-2-large)

### Gemma 3 27B-it (Q4_K_M)

**neural-model** · by Google · 27B params · needs about 18 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Gemma terms · released 2025-03 · maintained

- **What it does:** Dense multimodal Gemma 3; Q4_K_M 16.5 GB (measured). QAT q4_0 build exists.
- **Good at:** Widely supported across llama.cpp/Ollama/MLX; good multilingual captions.
- **Weak at:** Older than Gemma 4.
- **What people say:** One commenter, looking at hosted prices, argues that this model leads the cheapest end of the market on price against quality, a segment they see as overlooked.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/gemma-3-27b-it-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Gemma 3 27B (vision, instruction-tuned)](../mid-size-single-job-llms/mid-size-vision-language-models.md#gemma-3-27b-vision-instruction-tuned)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47618653)
- **Popularity:** 212 Hugging Face likes · 68,619 recent downloads · licence on record: gemma

### Gemma 4 12B Unified

**neural-model** · by Google DeepMind · 12B params · needs about 8 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** Encoder-free Gemma 4 that projects raw image patches and audio waveforms straight into one decoder, with 256K context and thinking modes.
- **Good at:** Best Gemma 4 option that still fits a 12 to 16 GB card; one model for text, image and audio.
- **Weak at:** Q4 builds showed hallucination and Q8 builds frequent timeouts in one community vision test; new architecture means runtime quirks.
- **What people say:** Mixed so far: the prismix vision test flagged hallucinations at Q4 and timeouts at Q8, and little long-term feedback exists yet.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-4-12B-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-4-12B](https://huggingface.co/google/gemma-4-12B); others here built on it: [Gemma-4-12B-it AEON Abliterated (K4 biprojection)](../mid-size-single-job-llms/abliterated-uncensored-builds.md#gemma-4-12b-it-aeon-abliterated-k4-biprojection), [Gemma-4-12B-StyleTune](../mid-size-single-job-llms/creative-writing-and-roleplay.md#gemma-4-12b-styletune), [Gemma 4 12B-it (bf16)](../vision/small-vision-language-models-image-chat.md#gemma-4-12b-it-bf16)
- **Discussion:** [1](https://prismix.dev/news/ec6b5490ed7e)
- **Popularity:** 1,766 Hugging Face likes · 1,544,483 recent downloads · licence on record: apache-2.0

### Gemma 4 12B-it (bf16)

**neural-model** · by Google · 12B params · needs about 25 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: see model card · released 2026-07 · maintained

- **What it does:** Full-precision 12B (Q8_0 is 12.7 GB, so only bf16 is in band).
- **Good at:** Highest-fidelity 12B for people who dislike quantisation.
- **Weak at:** Q8 gives nearly the same quality at half the memory.
- **What people say:** One commenter uses the QAT build for photo tagging and headline generation with structured outputs, and another runs it without trouble on a MacBook Air M4 with llama.cpp. Another reports that newer chat templates led to looping in the Gemma 4 family and recommends the template shipped with the original release.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/gemma-4-12b-it-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Gemma-4-12B-it](../mid-size-single-job-llms/creative-writing-and-roleplay.md#gemma-4-12b-it)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49267925) · [2](https://news.ycombinator.com/item?id=48998371) · [3](https://news.ycombinator.com/item?id=49308155)
- **Popularity:** 985 Hugging Face likes · 2,157,184 recent downloads · licence on record: apache-2.0

### Gemma 4 26B-A4B-it (UD-Q4_K_M, MoE)

**neural-model** · by Google · 26B total / 4B active params · needs about 19 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: see model card · released 2026-07 · active

- **What it does:** MoE Gemma 4; UD-Q4_K_M 16.9 GB (measured), roughly 19 GB with context.
- **Good at:** Fast multimodal chat on 24 GB cards.
- **Weak at:** Fine-grained OCR weaker than the dense 31B.
- **What people say:** One commenter uses it as a daily driver on a 16 GB RTX 4080, valuing its speed as a mixture-of-experts model. On a RISC-V single-board computer another reports that it runs slowly but efficiently, at low power.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Gemma 4 26B-A4B-it (UD-Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#gemma-4-26b-a4b-it-ud-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50337615) · [2](https://news.ycombinator.com/item?id=49151178)
- **Popularity:** 1,344 Hugging Face likes · 5,271,584 recent downloads · licence on record: apache-2.0

### Gemma 4 31B-it (Q4_K_M)

**neural-model** · by Google · 31B params · needs about 21 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: see model card · released 2026-07 · active

- **What it does:** Dense multimodal Gemma; Q4_K_M 18.3 GB (measured).
- **Good at:** Multilingual image chat, documents.
- **Weak at:** Large for 24 GB once context is long.
- **What people say:** Commenters use Gemma 4 31B for chat and coding. One uses the QAT variant daily with opencode and reports much better speed after llama.cpp added MTP support. Other reports are less positive: one finds it slow on an M1 Max laptop, one suspects a chat-template problem, and one says it missed distant objects at lower image resolution, which raised the cost of a camera task.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/gemma-4-31B-it-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Gemma 4 31B-it (Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#gemma-4-31b-it-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48560960) · [2](https://news.ycombinator.com/item?id=49100850) · [3](https://news.ycombinator.com/item?id=48727874) · [4](https://news.ycombinator.com/item?id=49527182)
- **Popularity:** 694 Hugging Face likes · 561,565 recent downloads · licence on record: apache-2.0

### Gemma 4 E2B and E4B

**neural-model** · by Google DeepMind · 2.3B / 4.5B effective (5.1B / 8B with embeddings) params · needs about 3.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** On-device Gemma 4 models that take text, images and audio (about 150M vision encoder) with a configurable image token budget of 70 to 1120 tokens and an official QAT q4_0 GGUF.
- **Good at:** Fast captioning and labelling on little memory, multilingual OCR and handwriting, audio plus image in one model, officially quantization-aware builds; E2B is among the fastest captioners in a PhotoPrism test.
- **Weak at:** Animal and material identification slips (a cheetah called a leopard) and wrong object counts at Q4 were reported; llama.cpp image handling needs matching batch and ubatch sizes for high token budgets.
- **What people say:** The prismix mirror of the June r/LocalLLaMA vision test ranked E4B poorly (wrong counts at Q4, incomplete runs at Q8) while the Gemma 4 model card pitches it for OCR and document parsing. A DEV post documents the llama.cpp crash fixed by setting image tokens to 1120 and --ubatch-size and --batch-size to 2048.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-4-E4B-it) · [Home](https://ai.google.dev/gemma)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-4-E4B](https://huggingface.co/google/gemma-4-E4B); others here built on it: [OpenVINO model hub on Hugging Face (LLMs, Whisper, Kokoro, rerankers as -ov repos)](../ecosystems-hubs-catalogs/intel-geti-and-openvino-open-model-zoo.md#openvino-model-hub-on-hugging-face-llms-whisper-kokoro-rerankers-as--ov-repos), [Gemma-4-E4B Godot (bekoozkan)](../mid-size-single-job-llms/engine-verified-language-coders.md#gemma-4-e4b-godot-bekoozkan), [HeliosLM HDL E4B](../mid-size-single-job-llms/hardware-description-verilog-rtl-coders.md#helioslm-hdl-e4b)
- **Discussion:** [1](https://prismix.dev/news/ec6b5490ed7e) · [2](https://dev.to/someoddcodeguy/a-quick-note-on-gemma-4-image-settings-in-llamacpp-39ng) · [3](https://docs.photoprism.app/developer-guide/vision/model-comparison/) · [4](https://github.com/ggml-org/llama.cpp/issues/21321)
- **Popularity:** 1,984 Hugging Face likes · 3,782,915 recent downloads · licence on record: apache-2.0

### GLM-4.6V-Flash

**neural-model** · by Z.ai (Zhipu) · 10B params · needs about 7 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2025-12 · maintained

- **What it does:** Lightweight vision-language model of the GLM-4.6V line with native tool calling from images.
- **Good at:** Chinese OCR: the r/LocalLLaMA vision benchmark thread called it the best option for Chinese text; MIT licence.
- **Weak at:** Roughly 10B so it needs 7 GB or more even at 4-bit.
- **What people say:** Cited in the prismix vision test as the best Chinese OCR choice and close behind Qwen3.5 4B in overall reliability.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/GLM-4.6V-Flash)
- **Discussion:** [1](https://prismix.dev/news/ec6b5490ed7e)
- **Popularity:** 635 Hugging Face likes · 74,625 recent downloads · licence on record: mit

### Granite Vision 5.0 4B (and 4.1, 4.0-3B)

**neural-model** · by IBM · 4B params · needs about 3.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Compact VLM aimed at visual document understanding: extracts chart data as CSV or code, converts tables, reads forms and invoices, and describes figures, designed to sit beside the Docling converter.
- **Good at:** Chart-to-table, table-to-structure and form field extraction in a permissive licence; pairs with Granite Docling and Granite Embedding Vision.
- **Weak at:** Specialised for documents, so general photo chat and grounding are not its focus; little community feedback yet.
- **Research note (no link, unverified):** Downloads are small compared with Qwen and Gemma.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-vision-5.0-4b)
- **Family** (as declared on Hugging Face): fine-tuned from [google/siglip2-so400m-patch16-384](https://huggingface.co/google/siglip2-so400m-patch16-384)
- **Popularity:** 86 Hugging Face likes · 994 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Granite Vision 5.0 4B is a compact vision-language model (VLM) for visual document understanding.” [source](https://huggingface.co/ibm-granite/granite-vision-5.0-4b)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Forms and key-value pairs: extracts the fields defined by a JSON schema from invoices, receipts, forms and other documents.” [source](https://huggingface.co/ibm-granite/granite-vision-5.0-4b)

### Inkling-2-Mini-Ora-GGUF

**neural-model** · by Ora Computing · 26.07B language-model parameters (mixture-of-experts); vision encoder included params · needs about 7.76 GB of memory (estimate) · runs on cpu, apple, nvidia · licence: apache-2.0 · released 2026-11 · active

- **What it does:** Chat model that takes text and images and produces text, with reasoning and tool-calling support. Two llama.cpp GGUF quantized builds of Inkling-2-Mini at about 2.4 and 2.6 bits per weight.
- **Good at:** Keeps most of the original model's quality at roughly half the size, with strong results on instruction following, maths, coding and tool calling.
- **Weak at:** Quantization costs some accuracy, most visibly on multi-turn tool calling and coding tests. Benchmarks reported only by the publisher.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/oracomputing/Inkling-2-Mini-Ora-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Inkling 2 Mini](../ecosystems-hubs-catalogs/hugging-face-hub.md#inkling-2-mini)
- **Popularity:** 186 Hugging Face likes · 19,010 recent downloads · licence on record: apache-2.0

### InternVL3.5 (1B to 8B)

**neural-model** · by OpenGVLab (Shanghai AI Lab) · 1B-8B (plus a 20B MoE preview) params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** Open VLM series with Cascade RL and a visual resolution router; the 2B, 4B and 8B are the local-friendly sizes.
- **Good at:** Strong OCR and chart reading for size, long-standing small checkpoints (InternVL2 1B has about a million downloads).
- **Weak at:** Setup often needs trust_remote_code; more fragmented tooling than Qwen.
- **What people say:** Users run the small sizes locally and report fine-tuning trouble: a LoRA run where loss stayed near 1 and outputs came back blank, and deployment errors with lmdeploy and vLLM on larger sizes. Others ask for llama.cpp support, and one notes that Swift supports inference and training for it.
- **Links:** [Hugging Face](https://huggingface.co/OpenGVLab/InternVL3_5-8B) · [Repo](https://github.com/OpenGVLab/InternVL)
- **Family** (as declared on Hugging Face): fine-tuned from [OpenGVLab/InternVL3_5-8B-MPO](https://huggingface.co/OpenGVLab/InternVL3_5-8B-MPO)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45033159) · [2](https://github.com/OpenGVLab/InternVL/issues/56) · [3](https://github.com/OpenGVLab/InternVL/issues/522) · [4](https://github.com/OpenGVLab/InternVL/issues/1173) · [5](https://github.com/OpenGVLab/InternVL/issues/336) · [6](https://github.com/OpenGVLab/InternVL/issues/129)
- **Popularity:** 10,176 GitHub stars · 109 Hugging Face likes · 189,294 recent downloads · licence on record: apache-2.0

### InternVL3.5-30B-A3B (Q4_K_M, MoE)

**neural-model** · by OpenGVLab · 30B total / 3B active params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: see model card · released 2025-08 · active

- **What it does:** MoE InternVL; Q4_K_M 18.6 GB (mradermacher, measured).
- **Good at:** Fast MoE multimodal chat.
- **Weak at:** Community GGUF only.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/mradermacher/InternVL3_5-30B-A3B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [OpenGVLab/InternVL3_5-30B-A3B](https://huggingface.co/OpenGVLab/InternVL3_5-30B-A3B)
- **Popularity:** 1 Hugging Face likes · 8,217 recent downloads · licence on record: apache-2.0

### InternVL3.5-38B (Q4_K_M)

**neural-model** · by OpenGVLab · 38B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: see model card · released 2025-08 · active

- **What it does:** Large InternVL; Q4_K_M 19.8 GB (mradermacher, measured).
- **Good at:** Strong multimodal reasoning for size.
- **Weak at:** Few runtimes handle InternVL well; community GGUF only.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/mradermacher/InternVL3_5-38B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [OpenGVLab/InternVL3_5-38B](https://huggingface.co/OpenGVLab/InternVL3_5-38B)
- **Popularity:** 2 Hugging Face likes · 14,620 recent downloads · licence on record: apache-2.0

### LFM2.5-VL (450M, 1.6B, 3B)

**neural-model** · by Liquid AI · 0.45B / 1.6B / 3.1B params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser, npu · licence: LFM Open License v1.0 (free for commercial use only below USD 10M annual revenue) · released 2026-08 · active

- **What it does:** Hybrid-architecture on-device VLMs with a SigLIP2 NaFlex encoder, box prediction, full-page OCR with layout, and a 3B that runs in under 3.3 GB.
- **Good at:** Speed and memory: vendor reports real-time captioning in the browser via WebGPU and about 20 tokens per second on a flagship phone; ships GGUF and ONNX builds, with a community LiteRT conversion.
- **Weak at:** Not for long context or reasoning-heavy visual tasks (the card says so); the licence is not open source; large strange-aspect images produced different outputs from the PyTorch reference in early llama.cpp ports.
- **What people say:** The main public issue is a llama.cpp report of LFM2-VL giving different outputs on wide, large images when run in F16, which a maintainer reproduced and advised BF16 for.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2.5-VL-3B) · [Home](https://www.liquid.ai/blog/lfm2-5-vl-3b)
- **Family** (as declared on Hugging Face): fine-tuned from [LiquidAI/LFM2.5-2.6B-Base](https://huggingface.co/LiquidAI/LFM2.5-2.6B-Base)
- **Discussion:** [1](https://github.com/ggml-org/llama.cpp/issues/17290)
- **Popularity:** 237 Hugging Face likes · 147,405 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “LFM2.5-VL-3B can process both text and images, and uses the LFM2.5-2.6B language model as its backbone, combined with a SigLIP2 NaFlex vision encoder.” [source](https://huggingface.co/LiquidAI/LFM2.5-VL-3B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “We recommend using it for single-turn, high-throughput, low-latency tasks; for example, for near-realtime object detection in automotive applications, batch processing scanned documents with OCR with layout information for turning PDFs into searchable text, or for on-device translation of menus and road signs into your native language.” [source](https://huggingface.co/LiquidAI/LFM2.5-VL-3B)

### LFM3-Omni-2B

**neural-model** · by Liquid AI · 2.2B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: LFM Open License v1.0 (commercial use below USD 10M revenue) · released 2026-10 · active

- **What it does:** One end-to-end model that understands text, images, video and audio and answers in text or speech, replacing separate ASR, VLM, LLM and TTS.
- **Good at:** Voice-to-image questions and video with sound on-device in a single small model.
- **Weak at:** Non-OSI licence; very new.
- **What people say:** Users ask whether the Omni model is weaker than LFM3-VL-2B on vision tasks and whether it is worth choosing over the vision model. One user asks for MLX support for both the audio and Omni models.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM3-Omni-2B)
- **Family** (as declared on Hugging Face): others here built on it: [d1-Omni-2B](../speech-audio/audio-question-decision-models.md#d1-omni-2b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50267304) · [2](https://news.ycombinator.com/item?id=50264968)
- **Popularity:** 524 Hugging Face likes · 25,197 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “LFM3-Omni-2B is Liquid AI's first omni-modal model in the LFM3 family: a single end-to-end model that understands text, images, video and audio, and answers in text and speech.” [source](https://huggingface.co/LiquidAI/LFM3-Omni-2B)

### llama.cpp (libmtmd multimodal)

**library** · by ggml-org · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: MIT · released 2025-05 · active

- **What it does:** The runtime most small VLMs ship in: llama-mtmd-cli and llama-server load a GGUF plus an mmproj file to take images.
- **Good at:** Widest hardware coverage and the first place new VLM architectures land.
- **Weak at:** Image paths lag behind text: Gemma 4 needs matching batch and ubatch, LFM2-VL gave odd results on very wide images in F16, MTP speculative decoding crashed on images for some Qwen builds.
- **What people say:** The Qwen3.5 and Qwen3.6 MTP image-crash issue gathered dozens of reports across Windows CUDA, Vulkan and ROCm builds; a maintainer could not reproduce at first.
- **Links:** [Repo](https://github.com/ggml-org/llama.cpp)
- **Discussion:** [1](https://github.com/ggml-org/llama.cpp/issues/23233) · [2](https://github.com/ggml-org/llama.cpp/issues/17290) · [3](https://dev.to/someoddcodeguy/a-quick-note-on-gemma-4-image-settings-in-llamacpp-39ng)
- **Popularity:** 137,067 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50722060)

### LLaVA-OneVision 0.5B and 1.5 (8B)

**neural-model** · by LLaVA-OneVision team (lmms-lab) · 0.9B / 8.5B params · needs about 1 GB of memory (estimate) · runs on nvidia, apple, cpu, browser · licence: Apache-2.0 · released 2024-08 · maintained

- **What it does:** Open image, multi-image and video model family; the 0.5B build has ONNX and Transformers.js support and the 1.5 8B release uses an open training recipe.
- **Good at:** Tiny 0.5B variant runs in a browser; fully open data for 1.5.
- **Weak at:** Older 0.5B is weak at reasoning; 1.5 needs custom code.
- **Research note (no link, unverified):** The 0.5B build has about 13.7M downloads on the Hub, mostly as a lightweight test and demo model.
- **Links:** [Hugging Face](https://huggingface.co/llava-hf/llava-onevision-qwen2-0.5b-ov-hf) · [Paper](https://arxiv.org/abs/2408.03326)
- **Popularity:** 61 Hugging Face likes · 126,566 recent downloads · licence on record: apache-2.0

### MiniCPM-V 4.7 1B (and 4.6)

**neural-model** · by OpenBMB · 1.3-1.55B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, npu · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Phone-first multimodal model with intra-ViT early token compression (mixed 4x/16x visual token compression) and day-0 support on Rockchip, Intel, AMD and Arm chips plus iOS, Android and HarmonyOS. The earlier 8B MiniCPM-V 4.5 (Apache-2.0, 2025-08, about 2.1M downloads) remains the larger sibling.
- **Good at:** Fastest labeller and a fast captioner in a PhotoPrism test; very low latency on small hardware; single image, multi-image and video.
- **Weak at:** Returns multi-word labels where one word was asked; published phone memory numbers are thin; the vendor comparisons are self-reported.
- **What people say:** Third-party verification of the 4.7 claims was not available at release; practitioners using it for photo tagging praise speed but note it needs prompt tuning to keep labels single-word.
- **Links:** [Hugging Face](https://huggingface.co/openbmb/MiniCPM-V-4.7-1B) · [Repo](https://github.com/OpenBMB/MiniCPM-V)
- **Discussion:** [1](https://docs.photoprism.app/developer-guide/vision/model-comparison/)
- **Popularity:** 27,226 GitHub stars · 237 Hugging Face likes · 506,323 recent downloads · licence on record: apache-2.0

### Ministral 3 (3B, 8B, 14B)

**neural-model** · by Mistral AI · 3B / 8B / 14B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-12 · maintained

- **What it does:** Mistral's small dense models with vision input in instruct and reasoning variants.
- **Good at:** European-language coverage and a permissive licence at 3B to 14B; GGUF from ggml-org and bartowski.
- **Weak at:** Vision not the headline feature; fewer image-specific reports than Qwen or Gemma.
- **What people say:** Used locally by several people. One runs the 3B reasoning variant daily at a fast speed for quick coding lookups, and another uses the 14B to validate concepts and in some production systems. One dismisses Mistral's recent small releases, Ministral 3 included, as unremarkable.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512)
- **Family** (as declared on Hugging Face): quantized from [mistralai/Ministral-3-8B-Base-2512](https://huggingface.co/mistralai/Ministral-3-8B-Base-2512)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48174686) · [2](https://news.ycombinator.com/item?id=48171876) · [3](https://news.ycombinator.com/item?id=48647304) · [4](https://news.ycombinator.com/item?id=48853510) · [5](https://news.ycombinator.com/item?id=49607711)
- **Popularity:** 228 Hugging Face likes · 66,641 recent downloads · licence on record: apache-2.0

### Mirage

**neural-model** · by Cactus Compute · 51M params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, npu, browser · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A 51M-parameter vision model (about 22 MB in 2-bit) that writes scene descriptions, boxes, masks, Latin-script OCR and label decisions for phones and wearables.
- **Good at:** Extreme size: structured scene extraction on a phone NPU or CPU in a browser sandbox; seven-language descriptions.
- **Weak at:** OCR only for Latin scripts; not a conversational VLM; brand new with no independent testing yet.
- **What people say:** One thread asks whether the model can be fine-tuned; a reply says it was reportedly possible but no fine-tuning code has been released.
- **Links:** [Hugging Face](https://huggingface.co/Cactus-Compute/mirage) · [Repo](https://github.com/cactus-compute/cactus) · [Home](https://cactuscompute.com/blog/mirage)
- **Discussion:** [1](https://huggingface.co/Cactus-Compute/mirage/discussions/3)
- **Popularity:** 15,050 GitHub stars · 372 Hugging Face likes · 104,708 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A vision model for image understanding and structured extraction.” [source](https://huggingface.co/Cactus-Compute/mirage)

### Mistral Small 3.2 24B (vision)

**neural-model** · by Mistral AI · 24B params · needs about 14 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-06 · maintained

- **What it does:** A 24B general model with a vision encoder; the largest vision model that still fits 16 GB, and only at 4-bit with a short context.
- **Good at:** Strong general instruction following plus image input.
- **Weak at:** Tight on 16 GB: little room for context or the image encoder; slower than 8-12B VLMs.
- **What people say:** Run locally by several users. One found it faster than gpt-oss:20b on a single GPU, and it has been used for summarizing, sentiment mapping, and as the LLM in a streaming speech pipeline.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506)
- **Family** (as declared on Hugging Face): fine-tuned from [mistralai/Mistral-Small-3.1-24B-Base-2503](https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Base-2503); others here built on it: [Cydonia-24B-v4.3](../mid-size-single-job-llms/creative-writing-and-roleplay.md#cydonia-24b-v43), [Magistral Small 1.2 (2509, vision reasoning)](../mid-size-single-job-llms/mid-size-vision-language-models.md#magistral-small-12-2509-vision-reasoning), [Mistral Small 3.2 24B Instruct (Q8_0)](../documents-text/document-ocr-and-parsing-small-vlms.md#mistral-small-32-24b-instruct-q8_0)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44801839) · [2](https://news.ycombinator.com/item?id=44815446) · [3](https://news.ycombinator.com/item?id=46752256) · [4](https://news.ycombinator.com/item?id=46547302) · [5](https://news.ycombinator.com/item?id=46742667) · [6](https://news.ycombinator.com/item?id=46047519)
- **Popularity:** 631 Hugging Face likes · 112,298 recent downloads · licence on record: apache-2.0

### Mistral Small 3.2 24B Instruct (Q6_K / Q8_0)

**neural-model** · by Mistral AI · 24B params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 (check card) · released 2025-06 · maintained

- **What it does:** Vision-capable 24B; Q6_K 19.3 GB, Q8_0 25.1 GB (measured). Q4_K_M is 14.3 GB so only the higher quants are in band.
- **Good at:** Clean instruction following with image input.
- **Weak at:** Weaker vision than Qwen3-VL.
- **What people say:** One commenter building a streaming voice pipeline says they use this model as the LLM and that it works well for their use case. Another comment says it works well as the LLM after switching from Nemotron 3.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Mistral-Small-3.2-24B-Instruct-2506-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Mistral Small 3.2 24B Instruct (vision)](../mid-size-single-job-llms/mid-size-vision-language-models.md#mistral-small-32-24b-instruct-vision)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46752256) · [2](https://news.ycombinator.com/item?id=46742667)
- **Popularity:** 201 Hugging Face likes · 87,583 recent downloads · licence on record: apache-2.0

### mlx-vlm

**library** · by community (Blaizzy) · needs about 0.5 GB of memory (estimate) · runs on apple · licence: MIT · released 2024-04 · active

- **What it does:** Inference and fine-tuning of VLMs on Apple Silicon using MLX with many quantized builds on the mlx-community hub.
- **Good at:** Fast Mac inference; one-line uv run usage.
- **Weak at:** Apple only; some models lag in support.
- **What people say:** Simon Willison used it to run SmolVLM at about 75 tokens per second on an M2.
- **Links:** [Repo](https://github.com/Blaizzy/mlx-vlm)
- **Discussion:** [1](https://simonwillison.net/2024/Nov/28/smolvlm/)
- **Popularity:** 5,961 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50264968) · [2](https://news.ycombinator.com/item?id=50013940)

### Molmo2 (4B, 8B)

**neural-model** · by Allen Institute for AI · 4B / 8B params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-12 · maintained

- **What it does:** Fully open-data VLM family that can point at things in images and video and track them, a successor to Molmo.
- **Good at:** Pointing and counting-style grounding, open data and recipe, video.
- **Weak at:** Smaller ecosystem than Qwen; fewer GGUF/Ollama builds.
- **What people say:** Praised as a fully open-data vision model that can point at and track things in images and video. One user found it promising for analyzing images that other models misread.
- **Links:** [Hugging Face](https://huggingface.co/allenai/Molmo2-8B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-8B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#qwen3-8b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46463632) · [2](https://news.ycombinator.com/item?id=48715538) · [3](https://news.ycombinator.com/item?id=46291301)
- **Popularity:** 201 Hugging Face likes · 60,748 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Molmo2 is a family of open vision-language models developed by the Allen Institute for AI (Ai2) that support image, video and multi-image understanding and grounding.” [source](https://huggingface.co/allenai/Molmo2-8B)

### Molmo3 (4B and 8B)

**neural-model** · by Allen Institute for AI (Ai2) · 4B and 8B params · needs about 10.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Ai2's third Molmo generation: open vision-language models in 4B and 8B sizes for image and video questions, with pointing and grounded answers. The 8B build lists Qwen3-8B and SigLIP 2 as its base models.
- **Good at:** Answers that point to or outline the objects they describe, and open weights with a permissive licence at two sizes.
- **Weak at:** Not tested here. Broad general chat is outside the model's focus.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/allenai/Molmo3-8B)

### Moondream 2

**neural-model** · by Moondream (vikhyat) · 1.9B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2024-03 · maintained

- **What it does:** The original tiny VLM with captions, queries, object detection and pointing as native skills; weights updated through April 2025.
- **Good at:** Auto-labelling datasets for novel detection classes and then distilling to a small CNN; trivially small to deploy.
- **Weak at:** Later checkpoint dates raised recall but cut precision in one user's tests; no class confidence scores for detections.
- **What people say:** An HN user labels novel-class detection datasets with Moondream 2 and distils to a CNN, but saw no gains after the 2025-01-09 tag; recall went up and precision dropped.
- **Links:** [Hugging Face](https://huggingface.co/vikhyatk/moondream2) · [Repo](https://github.com/m87-labs/moondream) · [Home](https://moondream.ai)
- **Family** (as declared on Hugging Face): superseded by [moondream/moondream3-preview](https://huggingface.co/moondream/moondream3-preview)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45391444)
- **Popularity:** 10,181 GitHub stars · 1,442 Hugging Face likes · 2,261,981 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45392782) · [2](https://news.ycombinator.com/item?id=45392508)

### Moondream 3.1 (9B-A2B)

**neural-model** · by Moondream · 9B total / 2B active (MoE) params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: Moondream Model License 1.0 (free for internal and commercial products, but you may not offer it as a hosted general-purpose service) · released 2026-06 · active

- **What it does:** Mixture-of-experts VLM with native caption, query, open-vocabulary detect and point skills returning structured output, run locally through the Photon engine.
- **Good at:** Open-vocabulary detection and pointing from a small active-parameter budget; no API key needed locally.
- **Weak at:** Local runs need Photon on Ampere-or-newer NVIDIA or Apple Silicon (no CPU or AMD path found); licence forbids reselling it as an inference service; the HF repo shows few downloads.
- **What people say:** At the 3-preview launch HN readers were impressed by detection quality but objected that the licence changed from Apache-2.0 to a business-source style and asked what hardware runs it cheaply.
- **Links:** [Hugging Face](https://huggingface.co/moondream/moondream3.1-9B-A2B) · [Home](https://moondream.ai/blog/moondream-3-1-beyond-benchmarks)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45391444)
- **Popularity:** 105 Hugging Face likes · 8,848 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Moondream 3.1 is a vision language model with a mixture-of-experts architecture (9B total parameters, 2B active).” [source](https://huggingface.co/moondream/moondream3.1-9B-A2B)

### NVIDIA Nemotron Nano 12B v2 VL

**neural-model** · by NVIDIA · 12B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: NVIDIA open model licence · released 2025-10 · maintained

- **What it does:** Hybrid Mamba-Transformer VLM with an NVFP4 QAD build for fast video and document understanding.
- **Good at:** Throughput on NVIDIA GPUs and long video or document inputs.
- **Weak at:** NVIDIA-centric; NVFP4 needs recent hardware; licence is custom.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-12B-v2-VL-NVFP4-QAD)
- **Popularity:** 36 Hugging Face likes · 123,876 recent downloads · licence on record: other

### NVILA-Lite 2B

**neural-model** · by NVIDIA / MIT HAN Lab · 2B params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: unknown (not stated on the HF card) · released 2025-02 · maintained

- **What it does:** Efficiency-focused vision-language model that compresses visual tokens before the language model.
- **Good at:** Low latency at small size.
- **Weak at:** Thin documentation on the Hub card; NVIDIA-only tooling.
- **Research note (no link, unverified):** About 210K Hub downloads.
- **Links:** [Hugging Face](https://huggingface.co/Efficient-Large-Model/NVILA-Lite-2B)
- **Family** (as declared on Hugging Face): others here built on it: [RoboRefer (2B and 8B)](../robotics-games-simulation/embodied-reasoning-drone-and-driving-scene-vlms-robobrain-rynnbrain-ua.md#roborefer-2b-and-8b)
- **Popularity:** 8 Hugging Face likes · 424 recent downloads

### Ollama (vision models)

**tool-app** · by Ollama · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-06 · active

- **What it does:** One-command local runner whose library lists vision models (Qwen3-VL, Gemma, Llama 3.2 Vision, MiniCPM-V, Moondream, Granite) with its own multimodal engine.
- **Good at:** Easiest way to get a vision model behind a local API.
- **Weak at:** Vision support for newest models trails llama.cpp and LM Studio; its capability flags are not reliable for detecting vision.
- **What people say:** A PhotoPrism test warns that Ollama's API capability flags are unreliable and recommends testing with a real image; a guide notes Qwen 3.6 vision did not load in Ollama at the time.
- **Links:** [Repo](https://github.com/ollama/ollama) · [Home](https://ollama.com/library)
- **Discussion:** [1](https://docs.photoprism.app/developer-guide/vision/model-comparison/) · [2](https://insiderllm.com/guides/vision-models-locally/)
- **Popularity:** 188,919 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50728617) · [2](https://news.ycombinator.com/item?id=50728838)

### Ovis2.5 (2B and 9B)

**neural-model** · by AIDC-AI · 2.6B / 9.2B params · needs about 2.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** Bilingual (English and Chinese) vision-language model with a native-resolution vision encoder and an optional thinking mode; the 2B size is the practical small one.
- **Good at:** Chart, document and OCR-style questions; reasoning mode for maths-with-images.
- **Weak at:** Needs custom code (trust_remote_code); less tooling in llama.cpp/Ollama than Qwen or Gemma.
- **What people say:** Only a passing mention: Ovis is named alongside Qwen3-VL as a model family that can handle video description, with context length as the main limit and long videos handled in chunks.
- **Links:** [Hugging Face](https://huggingface.co/ATH-MaaS/Ovis2.5-9B) · [Paper](https://arxiv.org/abs/2508.11737)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46611768)
- **Popularity:** 304 Hugging Face likes · 4,658 recent downloads · licence on record: apache-2.0

### Phi-4-reasoning-vision (15B)

**neural-model** · by Microsoft · 15B params · needs about 10 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2026-01 · active

- **What it does:** A reasoning VLM strong on maths and science diagrams that fits a 12 GB card at 4-bit.
- **Good at:** Diagrams, maths and science figures with step-by-step reasoning.
- **Weak at:** Not in Ollama's library, little community experience, heavy for phones.
- **What people say:** A 2026 guide says it is good at diagrams and runs through llama.cpp but is new with little community experience.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Phi-4-reasoning-vision-15B)
- **Family** (as declared on Hugging Face): fine-tuned from [Phi-4-reasoning (14B)](../mid-size-single-job-llms/small-math-reasoners.md#phi-4-reasoning-14b)
- **Discussion:** [1](https://insiderllm.com/guides/vision-models-locally/)
- **Popularity:** 180 Hugging Face likes · 10,659 recent downloads · licence on record: mit

### Qwen3-VL 2B / 4B / 8B

**neural-model** · by Alibaba Qwen · 2B / 4B / 8B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2025-10 · maintained

- **What it does:** Dedicated vision-language line (Instruct and Thinking) with strong OCR, chart reading, grounding with boxes and long video; the 8B is the long-time default local VLM.
- **Good at:** OCR on poor-quality scans, chart and document questions, box and point grounding, video; very wide runtime support (llama.cpp, Ollama, LM Studio, vLLM, MLX).
- **Weak at:** The Thinking variants leak reasoning into captions and are slow; the 4B degrades at Q4 in one test; superseded for general chat by Qwen3.5 but still preferred by some for OCR and grounding.
- **What people say:** An HN commenter replaced a PIL/OpenCV/pytesseract/OpenAI fallback pipeline on low-quality invoice photos with Qwen3-VL and got usable fields and boxes. The prismix thread calls the 8B at Q8 the only Q8 model with fully reliable output; the 4B at Q4 was seen degenerating.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct) · [Repo](https://github.com/QwenLM/Qwen3-VL)
- **Family** (as declared on Hugging Face): others here built on it: [UnifiedReward (2.0, Edit, Think, Flex)](../generation-image-3d-animation/generated-image-preference-and-reward-scorers-pickscore-imagereward-hp.md#unifiedreward-20-edit-think-flex), [Qwen3-VL-Embedding-8B (bf16)](../retrieval-embeddings/text-embeddings.md#qwen3-vl-embedding-8b-bf16), [Qwen3-VL-Reranker-8B (bf16)](../retrieval-embeddings/rerankers.md#qwen3-vl-reranker-8b-bf16), [TimeLens (7B and 8B)](../vision/video-moment-retrieval-and-highlight-detection.md#timelens-7b-and-8b), [Qwen3-VL-8B-Instruct (bf16)](../vision/small-vision-language-models-image-chat.md#qwen3-vl-8b-instruct-bf16)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45352672) · [2](https://prismix.dev/news/ec6b5490ed7e) · [3](https://insiderllm.com/guides/vision-models-locally/)
- **Popularity:** 20,289 GitHub stars · 1,229 Hugging Face likes · 3,831,491 recent downloads · licence on record: apache-2.0

### Qwen3-VL-30B-A3B-Instruct (Q4_K_M, MoE)

**neural-model** · by Alibaba Qwen · 30B total / 3B active params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 (check card) · released 2025-10 · active

- **What it does:** MoE Qwen3-VL; Q4_K_M 18.6 GB (measured).
- **Good at:** Quick image and video chat on 24 GB.
- **Weak at:** Less accurate than the dense 32B on hard reasoning.
- **What people say:** One commenter reports very accurate bounding-box grounding from this model, noting that its coordinates come back normalised to a 0 to 1000 range rather than pixels. Another says that under llama.cpp, on their machine, it runs about 1.5 times faster than a comparable setup.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-VL-30B-A3B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-VL-30B-A3B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46130801) · [2](https://news.ycombinator.com/item?id=46008969)
- **Popularity:** 123 Hugging Face likes · 37,886 recent downloads · licence on record: apache-2.0

### Qwen3-VL-32B-Instruct (Q4_K_M)

**neural-model** · by Alibaba Qwen · 32B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 (check card) · released 2025-10 · active

- **What it does:** Dense vision-language model with strong grounding, video and GUI skills; Q4_K_M 19.8 GB (measured).
- **Good at:** Grounding, OCR, video, agentic screen use in one model.
- **Weak at:** Heavy prefill for high-res images on Apple Silicon.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-VL-32B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-VL-32B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct)
- **Popularity:** 31 Hugging Face likes · 28,606 recent downloads · licence on record: apache-2.0

### Qwen3-VL-8B-Instruct (bf16)

**neural-model** · by Alibaba Qwen · 8B params · needs about 19 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 (check card) · released 2025-10 · maintained

- **What it does:** Full-precision 8B (safetensors total about 17.5 GB, measured).
- **Good at:** Unquantised vision work on 24 GB GPUs.
- **Weak at:** Q8 is the better value.
- **What people say:** One commenter runs a Q4 build with llama.cpp for OCR and translation in a document archive, and another reports it works well on video. A third says it is not the fastest model, at roughly 15 to 30 seconds per image, but the output is quite good if verbose.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-VL-8B-Instruct)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-VL 2B / 4B / 8B](../vision/small-vision-language-models-image-chat.md#qwen3-vl-2b--4b--8b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47619455) · [2](https://news.ycombinator.com/item?id=49858568) · [3](https://news.ycombinator.com/item?id=48117409)
- **Popularity:** 10 Hugging Face likes · 7,087 recent downloads · licence on record: apache-2.0

### Qwen3.5 0.8B and 2B

**neural-model** · by Alibaba Qwen · 0.8B / 2B params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Tiny natively multimodal models (vision encoder trained jointly with the language model) from the Qwen3.5 small series, with optional thinking mode and 201-language coverage.
- **Good at:** Cheap image description, OCR of clean text, simple Q and A and structured extraction on very low memory; huge community of GGUF and MLX quants.
- **Weak at:** Dense images, counting, fine spatial reasoning and anything needing long reasoning; thinking mode can burn the token budget on one image.
- **What people say:** Used as the on-device document reader in Show HN projects and as the baseline other 1B vision models are compared against. Practitioners say to turn thinking off for vision work on the Qwen hybrids.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-2B) · [Home](https://qwen.ai/blog?id=qwen3.5)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-2B-Base](https://huggingface.co/Qwen/Qwen3.5-2B-Base); others here built on it: [RynnBrain 1.1 (2B and 9B)](../robotics-games-simulation/embodied-reasoning-drone-and-driving-scene-vlms-robobrain-rynnbrain-ua.md#rynnbrain-11-2b-and-9b), [GameScaling and GameDojo (THUSI-Lab)](../robotics-games-simulation/game-playing-and-npc-agents.md#gamescaling-and-gamedojo-thusi-lab), [FRIDA-Embeddings-V2-2B](../retrieval-embeddings/language-specific-retrieval-models.md#frida-embeddings-v2-2b), [BrailleQwen-2B](../long-tail-domains/braille-ocr.md#brailleqwen-2b), [MiniCPM-OCR Jev](../documents-text/document-ocr-and-parsing-small-vlms.md#minicpm-ocr-jev)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47219208) · [2](https://prismix.dev/news/ec6b5490ed7e)
- **Popularity:** 500 Hugging Face likes · 4,854,633 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49885809)

### Qwen3.5 4B and 9B

**neural-model** · by Alibaba Qwen · 4B / 9B params · needs about 3.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** The mid-size natively multimodal Qwen3.5 models; the 4B fits in about 3.5 GB at 4-bit and the 9B in about 6.5 GB, both with image and video input and hybrid thinking.
- **Good at:** Best general local image understanding per gigabyte for many users: OCR, charts, screenshots, photo labelling and captioning with tool-use ability in the same model.
- **Weak at:** Thinking-on mode on dense images can time out or return empty output; Q8 builds of the 9B were reported unreliable in one community test; occasional wrong-subject labels.
- **What people say:** A June 2026 r/LocalLLaMA vision test mirrored on prismix put the 4B at Q4 with thinking off as the best 4-8 GB pick and the 9B at Q4 as solid but its Q8 as unusable. A PhotoPrism test found the 4B the strongest self-hosted photo labeller but sometimes naming the wrong subject.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-9B) · [Home](https://qwen.ai/blog?id=qwen3.5)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-9B-Base](https://huggingface.co/Qwen/Qwen3.5-9B-Base); others here built on it: [scadcoder-qwen3.5-9b](../long-tail-domains/text-to-cad.md#scadcoder-qwen35-9b), [Estragon-9B](../mid-size-single-job-llms/engine-verified-language-coders.md#estragon-9b), [CaptchaKraken v1.2](../security-ops/captcha-and-visual-challenge-solving-threat-model-beside-bot-defence.md#captchakraken-v12), [Clairic-flash](../documents-text/receipt-and-invoice-extraction-to-json.md#clairic-flash), [Cloudflare Clef Flash (9B)](../agents-safety/decision-pick-one-of-n-encoders.md#cloudflare-clef-flash-9b), [Lumine 2](../robotics-games-simulation/game-playing-and-npc-agents.md#lumine-2) and 10 more
- **Discussion:** [1](https://prismix.dev/news/ec6b5490ed7e) · [2](https://www.reddit.com/r/LocalLLaMA/comments/1ubx4rw/best_local_model_for_vision_2nd_benchmark_update/) · [3](https://docs.photoprism.app/developer-guide/vision/model-comparison/)
- **Popularity:** 2,390 Hugging Face likes · 5,354,462 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49926910) · [2](https://news.ycombinator.com/item?id=49531294)

### Qwen3.5-27B (Q4_K_M)

**neural-model** · by Alibaba Qwen · 27B params · needs about 19 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: see model card · released 2026-03 · maintained

- **What it does:** Previous-generation dense multimodal Qwen; Q4_K_M file is 16.7 GB (measured on unsloth repo).
- **Good at:** Image chat and OCR-style reading at 24 GB.
- **Weak at:** Superseded by Qwen3.6-27B.
- **What people say:** One commenter has used it as a solid chat model since it came out, though the dense 27B is slow for agentic work on an M1 Max because prompt prefill becomes the bottleneck. Another says they have used the full-precision version in internal products for a long time and found its output quality stable.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3.5-27B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3.5-27B (Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#qwen35-27b-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50789820) · [2](https://news.ycombinator.com/item?id=50755787)
- **Popularity:** 508 Hugging Face likes · 460,084 recent downloads · licence on record: apache-2.0

### Qwen3.5-35B-A3B (Q4_K_M, MoE)

**neural-model** · by Alibaba Qwen · 35B total / 3B active params · needs about 24 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: see model card · released 2026-03 · maintained

- **What it does:** Earlier MoE multimodal Qwen; Q4_K_M file 22.0 GB (measured).
- **Good at:** Fast decoding for its size.
- **Weak at:** Superseded by Qwen3.6-35B-A3B.
- **What people say:** One commenter finds it fast and reliable for routine copy-and-paste style coding tasks and suggests a fine-tune could suit HTMX work. Another notes that it scores above the newer Qwen3.6 model on some tests.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3.5-35B-A3B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3.5-35B-A3B (Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#qwen35-35b-a3b-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49483277) · [2](https://news.ycombinator.com/item?id=49945971)
- **Popularity:** 874 Hugging Face likes · 463,634 recent downloads · licence on record: apache-2.0

### Qwen3.6-27B (Q4_K_M)

**neural-model** · by Alibaba Qwen · 27B params · needs about 19 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: see model card · released 2026-04 · active

- **What it does:** Dense natively multimodal image+text model; 16.7 GB Q4_K_M class file (Qwen3.5-27B GGUF measured) plus context.
- **Good at:** General image chat, documents, charts, screenshots on one 24 GB GPU or 32 GB Mac.
- **Weak at:** Slow prompt processing on Macs; thinking output is long.
- **What people say:** Commenters report that Qwen3.6-27B slows on long contexts but speeds up on code when n-gram speculation is enabled. One says the successor Qwen3.8-27B is a large step up and good enough to be a daily driver, while another doubts that 3.6 can replace a hosted model for them.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3.6-27B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3.6-27B (Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#qwen36-27b-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50134730) · [2](https://news.ycombinator.com/item?id=49902883) · [3](https://news.ycombinator.com/item?id=49898703)
- **Popularity:** 973 Hugging Face likes · 299,980 recent downloads · licence on record: apache-2.0

### Qwen3.6-35B-A3B (Q4_K_M, MoE)

**neural-model** · by Alibaba Qwen · 35B total / 3B active params · needs about 24 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: see model card · released 2026-04 · active

- **What it does:** MoE multimodal model; UD-Q4_K_M file is 22.1 GB (measured), only about 3B active so decoding is fast.
- **Good at:** Fast image chat on a 32 GB Mac or 24 GB GPU with partial offload.
- **Weak at:** Tight on 24 GB once context and vision tower are added; all experts must be resident.
- **What people say:** Commenters report fast generation on modest hardware, including a 16 GB laptop GPU, a 48 GB MacBook used all day for simple tasks, and speculative decoding on a 48 GB laptop. One commenter fine-tuning a grammar-correction adapter says their adapter still trails this model slightly, and another considers it dated now that newer Qwen releases are out.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3.6 (35B-A3B)](../ecosystems-hubs-catalogs/ollama-library.md#qwen36-35b-a3b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50806807) · [2](https://news.ycombinator.com/item?id=50786859) · [3](https://news.ycombinator.com/item?id=50783297) · [4](https://news.ycombinator.com/item?id=50757521) · [5](https://news.ycombinator.com/item?id=50635894)
- **Popularity:** 1,853 Hugging Face likes · 2,029,988 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50589356)

### Qwen3.8-27B

**neural-model** · by Alibaba Qwen team · 27B params · needs about 19.9 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** Dense 27B native vision-language model that takes images and video alongside text, with optional thinking mode. The maker calls it a deployment-friendly size in the Qwen3.8 family, built on the Qwen3.5 architecture.
- **Good at:** Image and video understanding, including diagrams and documents, plus agentic coding and tool use, according to the model card.
- **Weak at:** Full-precision weights are about 56 GB, so the local footprint depends on a 4-bit GGUF build; the figure given assumes the UD-Q4_K_M file with a 20 percent margin. Image input in GGUF runtimes needs the separate vision projector file.
- **What people say:** One commenter reports strong results on Ada and SPARK repair and verification for a model that runs on consumer hardware. Another finds it useful for reference and basic code review, but says it could not solve their tasks as a coding agent.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.8-27B)
- **Family** (as declared on Hugging Face): others here built on it: [Ternary Bonsai 2.5 27B (GGUF)](../ecosystems-hubs-catalogs/hugging-face-hub.md#ternary-bonsai-25-27b-gguf)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50823715) · [2](https://news.ycombinator.com/item?id=50791490) · [3](https://news.ycombinator.com/item?id=50818774)

### Qwen3.8-27B (UD-Q4_K_M)

**neural-model** · by Qwen (Alibaba) · 27B params · needs about 19.9 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** A dense 27B vision-language model from the Qwen3.8 generation that answers questions about images and video. Thinking mode is on by default and can be switched off per request.
- **Good at:** Image and document chat, diagram questions, and multi-step tasks that mix screenshots or photos with text. Runs from a single quantized GGUF file.
- **Weak at:** Large for this list: the Q4 file is about 17 GB before context memory is added. Thinking mode makes replies longer.
- **What people say:** One commenter reports strong results on Ada and SPARK repair and verification for a model that runs on consumer hardware. Another finds it useful for reference and basic code review, but says it could not solve their tasks as a coding agent.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.8-27B) · [Home](https://huggingface.co/unsloth/Qwen3.8-27B-GGUF)
- **Family** (as declared on Hugging Face): others here built on it: [Ternary Bonsai 2.5 27B (GGUF)](../ecosystems-hubs-catalogs/hugging-face-hub.md#ternary-bonsai-25-27b-gguf)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50823715) · [2](https://news.ycombinator.com/item?id=50791490) · [3](https://news.ycombinator.com/item?id=50818774)

### SenseNova-Loop-9B

**neural-model** · by SenseTime (SenseNova) · 9.7B params · needs about 6.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A looped-depth model that reuses layer weights with manifold-constrained hyper-connections to get more compute per parameter; handles text and multimodal tasks, with AWQ and GGUF builds.
- **Good at:** Experiment in depth without more parameters; open code and weights.
- **Weak at:** Looped design means less runtime support; very new.
- **What people say:** Described as a looped-depth model that reuses layer weights. One reader places it in a recent wave of open looped models and finds its reported results striking.
- **Links:** [Hugging Face](https://huggingface.co/sensenova/SenseNova-Loop-9B)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50582836) · [2](https://news.ycombinator.com/item?id=50582031)
- **Popularity:** 654 Hugging Face likes · 6,623 recent downloads · licence on record: apache-2.0

### SmolVLM2 (256M, 500M, 2.2B) and SmolVLM

**neural-model** · by Hugging Face · 0.26B / 0.5B / 2.2B params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: Apache-2.0 · released 2025-02 · maintained

- **What it does:** Hugging Face's open small VLM family with image and video input, a famous real-time webcam llama.cpp demo and ready WebGPU/ONNX builds.
- **Good at:** Running on single-board computers, old phones and in the browser; fully open training recipe and data.
- **Weak at:** Accuracy drops noticeably compared with 4B to 8B models; needs transformers or llama.cpp rather than Ollama.
- **What people say:** Simon Willison called the vibes of its photo descriptions 'generally in the right direction' with a few spatial mistakes and noted 75 tokens per second on an M2 via mlx-vlm. A 2026 guide recommends it only for very limited hardware around 2 GB.
- **Links:** [Hugging Face](https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct) · [Repo](https://github.com/huggingface/smollm)
- **Family** (as declared on Hugging Face): fine-tuned from [HuggingFaceTB/SmolVLM-Instruct](https://huggingface.co/HuggingFaceTB/SmolVLM-Instruct)
- **Discussion:** [1](https://simonwillison.net/2024/Nov/28/smolvlm/) · [2](https://insiderllm.com/guides/vision-models-locally/)
- **Popularity:** 3,970 GitHub stars · 344 Hugging Face likes · 197,119 recent downloads · licence on record: apache-2.0

### Step3-VL-10B

**neural-model** · by StepFun · 10.2B params · needs about 7 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** A 10B vision-language model with a separate base checkpoint, from StepFun's Step3 line.
- **Good at:** General image reasoning and long-form answers at a size that fits a 12 GB card quantized.
- **Weak at:** Custom code; few quantized builds and little runtime support compared with Qwen3-VL.
- **Research note (no link, unverified):** Roughly 1.9M Hub downloads and 400+ likes show real uptake.
- **Links:** [Hugging Face](https://huggingface.co/stepfun-ai/Step3-VL-10B) · [Paper](https://arxiv.org/abs/2601.09668)
- **Family** (as declared on Hugging Face): fine-tuned from [stepfun-ai/Step3-VL-10B-Base](https://huggingface.co/stepfun-ai/Step3-VL-10B-Base)
- **Popularity:** 416 Hugging Face likes · 7,754 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Unified Pre-training on High-Quality Multimodal Corpus: A single-stage, fully unfrozen training strategy on a 1.2T token multimodal corpus, focusing on two foundational capabilities: reasoning (e.g., general knowledge and education-centric tasks) and perception (e.g., grounding, counting, OCR, and GUI interactions).” [source](https://huggingface.co/stepfun-ai/Step3-VL-10B)

### Transformers.js and WebGPU demos

**library** · by Hugging Face · needs about 1 GB of memory (estimate) · runs on browser · licence: Apache-2.0 · released 2023-02 · active

- **What it does:** Runs ONNX versions of Florence-2, SmolVLM, FastVLM, LFM2-VL and Qwen-family models directly in a browser with no install.
- **Good at:** Zero-install private demos and kiosk apps.
- **Weak at:** Download size and GPU memory limits in the tab.
- **What people say:** Real-time webcam captioning demos with FastVLM and LFM2.5-VL-450M run in a browser on laptops.
- **Links:** [Repo](https://github.com/huggingface/transformers.js)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45071268)
- **Popularity:** 16,466 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44681124) · [2](https://news.ycombinator.com/item?id=47574565) · [3](https://news.ycombinator.com/item?id=43694051) · [4](https://news.ycombinator.com/item?id=47071808)

### VisionPsy2-850M

**neural-model** · by Tether AI Research (QVAC) · 850M params · needs about 2.1 GB of memory (estimate) · runs on nvidia, apple, phone · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Edge-sized vision-language model from Tether AI Research built on a Qwen3.5 0.8B language backbone with a Qwen3.5 vision encoder. The maker positions it for on-device use, and its card reports phone latency measured on one device.
- **Good at:** Image chat and multimodal questions in a very small footprint, per the maker's card.
- **Weak at:** The card's comparisons come from the maker's own evaluation, not an independent test. Runtime support beyond transformers is not described in detail.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/qvac/VisionPsy2-850M)

### DeepSeek-VL2-Tiny

**neural-model** · by DeepSeek · 3.4B (MoE, about 1B active) params · needs about 2.5 GB of memory (estimate) · runs on nvidia, cpu · licence: DeepSeek model licence (HF tag: other; allows commercial use with use restrictions) · released 2024-12 · superseded

- **What it does:** The smallest mixture-of-experts DeepSeek vision model.
- **Good at:** Fast on small GPUs; OCR and grounding.
- **Weak at:** Superseded; transformers support needs the DeepSeek package.
- **Research note (no link, unverified):** About 6.4M Hub downloads.
- **Links:** [Hugging Face](https://huggingface.co/deepseek-ai/deepseek-vl2-tiny) · [Paper](https://arxiv.org/abs/2412.10302)
- **Popularity:** 256 Hugging Face likes · 26,977 recent downloads · licence on record: other

### Gemma 3 4B and 12B (QAT)

**neural-model** · by Google DeepMind · 4B / 12B params · needs about 2.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Gemma terms (gated on Hugging Face) · released 2025-03 · superseded

- **What it does:** Previous Gemma multimodal family with SigLIP vision and quantization-aware-trained int4 builds that keep quality at 2.6 GB for the 4B.
- **Good at:** Smallest well-supported general VLM before Gemma 4, good visual reasoning for its size and multilingual.
- **Weak at:** Weaker than Qwen at reading documents; the Gemma licence is not OSI open source.
- **What people say:** Still recommended for very tight VRAM in a 2026 guide, which rates the 4B QAT as the pick for about 2.6 GB.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-3-4b-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-3-4b-pt](https://huggingface.co/google/gemma-3-4b-pt); others here built on it: [NetraEmbed](../retrieval-embeddings/visual-document-retrieval.md#netraembed), [Nemotron Content Safety Reasoning 4B](../agents-safety/safety-and-content-moderation-guards.md#nemotron-content-safety-reasoning-4b), [gemma-3-4b-it-shell-risk (QLoRA adapter)](../agents-safety/shell-command-risk-classification.md#gemma-3-4b-it-shell-risk-qlora-adapter)
- **Discussion:** [1](https://insiderllm.com/guides/vision-models-locally/)
- **Popularity:** 1,730 Hugging Face likes · 1,037,991 recent downloads · licence on record: gemma

### Gemma 3n E2B / E4B

**neural-model** · by Google · ~5B / ~8B raw (2B / 4B effective) params · needs about 3.5 GB of memory (estimate) · runs on nvidia, apple, phone, cpu · licence: Gemma terms of use (gated) · released 2025-06 · superseded

- **What it does:** Phone-first multimodal Gemma taking image, audio and video; memory-saving per-layer embeddings keep the working set near 2 or 4B.
- **Good at:** Runs on phones; image plus audio in one model.
- **Weak at:** Superseded by Gemma 4 E2B/E4B; gated download and Gemma licence terms.
- **Research note (no link, unverified):** Over 1.4M downloads and 940 likes for E4B.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-3n-E4B-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-3n-E4B](https://huggingface.co/google/gemma-3n-E4B); others here built on it: [Gemma 3n E2B / E4B](../speech-audio/small-audio-llms-and-speech-to-speech.md#gemma-3n-e2b--e4b)
- **Popularity:** 940 Hugging Face likes · 10,227 recent downloads · licence on record: gemma

### GLM-4.1V-9B-Thinking

**neural-model** · by Z.ai (Zhipu) · 10.3B params · needs about 6.5 GB of memory (estimate) · runs on nvidia, apple · licence: MIT · released 2025-07 · superseded

- **What it does:** Reasoning vision-language model on a GLM-4 9B base; predecessor of the GLM-4.6V-Flash entry.
- **Good at:** Image and video reasoning, Chinese and English.
- **Weak at:** Superseded by GLM-4.6V-Flash; long thinking output.
- **Research note (no link, unverified):** About 5M Hub downloads and 790 likes; still pulled in quantized form.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/GLM-4.1V-9B-Thinking) · [Paper](https://arxiv.org/abs/2507.01006)
- **Family** (as declared on Hugging Face): fine-tuned from [zai-org/GLM-4-9B-0414](https://huggingface.co/zai-org/GLM-4-9B-0414)
- **Popularity:** 791 Hugging Face likes · 32,960 recent downloads · licence on record: mit

### Idefics3-8B-Llama3

**neural-model** · by Hugging Face · 8.5B params · needs about 5.5 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2024-08 · superseded

- **What it does:** Hugging Face's 8B document-and-image model, ancestor of SmolVLM and the Docmatix dataset.
- **Good at:** Document QA and OCR-style tasks for its era.
- **Weak at:** Superseded by SmolVLM2 and Qwen3-VL.
- **Research note (no link, unverified):** About 3M downloads; mostly kept for reproducibility and fine-tune recipes.
- **Links:** [Hugging Face](https://huggingface.co/HuggingFaceM4/Idefics3-8B-Llama3) · [Paper](https://arxiv.org/abs/2408.12637)
- **Popularity:** 308 Hugging Face likes · 34,940 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Idefics3 is an open multimodal model that accepts arbitrary sequences of image and text inputs and produces text outputs.” [source](https://huggingface.co/HuggingFaceM4/Idefics3-8B-Llama3)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model can answer questions about images, describe visual content, create stories grounded on multiple images, or simply behave as a pure language model without visual inputs.” “That includes image captioning, visual question answering, etc.” [source](https://huggingface.co/HuggingFaceM4/Idefics3-8B-Llama3)

### Kimi-VL-A3B

**neural-model** · by Moonshot AI · 16B total / 3B active params · needs about 10 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2025-04 · stale

- **What it does:** MoE VLM with MoonViT encoder and Thinking variants; its MoonViT also lives inside NVIDIA's LocateAnything.
- **Good at:** Fast generation for its quality because only 3B are active; MIT.
- **Weak at:** Needs the whole 16B in memory; limited quant support; overtaken by Qwen3.5.
- **What people say:** Users ask which prompt reproduces ScreenSpot-Pro grounding, since the model returns a point instead of a box, and one thread reports a KeyError on 'eager' attention that was fixed in the main branch. Another reports benchmark scores (MMMU, MMStar) below the official numbers when run with lmms-eval, with many English-prompt outputs in Chinese.
- **Links:** [Hugging Face](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct)
- **Family** (as declared on Hugging Face): fine-tuned from [moonshotai/Moonlight-16B-A3B](https://huggingface.co/moonshotai/Moonlight-16B-A3B)
- **Discussion:** [1](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct/discussions/1) · [2](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct/discussions/5) · [3](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct/discussions/32)
- **Popularity:** 287 Hugging Face likes · 22,461 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “We present Kimi-VL, an efficient open-source Mixture-of-Experts (MoE) vision-language model (VLM) that offers advanced multimodal reasoning, long-context understanding, and strong agent capabilities—all while activating only 2.8B parameters in its language decoder (Kimi-VL-A3B).” [source](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct)
- **When to use it, from the project's page** (picked by a model, not rewritten): “As an efficient model, Kimi-VL can robustly handle diverse tasks (fine-grained perception, math, college-level problems, OCR, agent, etc) across a broad spectrum of input forms (single-image, multi-image, video, long-document, etc).” [source](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct)

### Llama 3.2 Vision 11B

**neural-model** · by Meta · 11B params · needs about 7 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Llama 3.2 community licence (gated; vision use restricted for EU-domiciled entities) · released 2024-09 · superseded

- **What it does:** Meta's cross-attention VLM that was the default 8 to 16 GB vision model through 2025.
- **Good at:** Broad Ollama and tutorial support.
- **Weak at:** Two generations behind Qwen3.5 and Gemma 4; gated and restricted licence.
- **What people say:** A 2026 guide calls it still usable but two generations behind.
- **Links:** [Hugging Face](https://huggingface.co/meta-llama/Llama-3.2-11B-Vision-Instruct)
- **Discussion:** [1](https://insiderllm.com/guides/vision-models-locally/)
- **Popularity:** 1,700 Hugging Face likes · 49,800 recent downloads · licence on record: llama3.2

### LLaVA 1.5 and LLaVA-NeXT

**neural-model** · by UW-Madison / Microsoft (Haotian Liu et al.) · 7B-13B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Llama 2 licence on weights; Apache-2.0 code · released 2023-10 · superseded

- **What it does:** The original open instruction-tuned image chat model that popularised the CLIP-plus-LLM recipe.
- **Good at:** Historic ecosystem: llama.cpp, Ollama and countless fine-tunes still reference it.
- **Weak at:** Surpassed by every 2025-2026 model in this list.
- **What people say:** Guides call it the legacy pioneer and recommend newer models.
- **Links:** [Hugging Face](https://huggingface.co/llava-hf/llava-1.5-7b-hf) · [Home](https://llava-vl.github.io)
- **Discussion:** [1](https://insiderllm.com/guides/vision-models-locally/)
- **Popularity:** 377 Hugging Face likes · 721,995 recent downloads · licence on record: llama2

### Molmo 7B-D

**neural-model** · by Allen Institute for AI · 8B params · needs about 5.5 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2024-09 · superseded

- **What it does:** The original fully open Molmo vision model that introduced pointing outputs.
- **Good at:** Pointing and counting; open training data.
- **Weak at:** Superseded by the Molmo2 entry above.
- **Research note (no link, unverified):** About 2.8M downloads and 570 likes; still used as a pointing baseline.
- **Links:** [Hugging Face](https://huggingface.co/allenai/Molmo-7B-D-0924) · [Paper](https://arxiv.org/abs/2409.17146)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2-7B](https://huggingface.co/Qwen/Qwen2-7B); others here built on it: [GraspMolmo](../robotics-games-simulation/robot-grasp-detection-graspnet-contact-graspnet.md#graspmolmo)
- **Popularity:** 570 Hugging Face likes · 14,710 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Molmo 7B-D is based on Qwen2-7B and uses OpenAI CLIP as vision backbone.” [source](https://huggingface.co/allenai/Molmo-7B-D-0924)

### nanoVLM

**neural-model** · by Hugging Face · 0.22B-0.46B params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-05 · stale

- **What it does:** A minimal readable PyTorch training repo and tiny pretrained VLMs (SigLIP plus SmolLM) for learning how a VLM is built.
- **Good at:** Teaching and experiments; trains from scratch on one GPU.
- **Weak at:** Not competitive for real use.
- **Research note (no link, unverified):** Used as an educational baseline.
- **Links:** [Hugging Face](https://huggingface.co/lusxvr/nanoVLM-222M)
- **Popularity:** 106 Hugging Face likes · 473 recent downloads · licence on record: apache-2.0

### PaliGemma 2 (3B)

**neural-model** · by Google · 3B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Gemma terms (gated) · released 2024-11 · stale

- **What it does:** SigLIP plus Gemma 2 transfer model designed for fine-tuning to a task, with native caption, VQA, detection and segmentation token output.
- **Good at:** Fine-tuning for a narrow task with a small dataset; emits box and mask tokens.
- **Weak at:** Not a chat model out of the box; gated licence; superseded by Gemma 4 for general use.
- **What people say:** HN at launch noted it was two models joined together rather than natively multimodal and not OSI open source, but praised simple fine-tuning and the surprising ability to output segmentation coordinates.
- **Links:** [Hugging Face](https://huggingface.co/google/paligemma2-3b-pt-448)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42330491) · [2](https://news.ycombinator.com/item?id=40371237)
- **Popularity:** 60 Hugging Face likes · 5,927 recent downloads · licence on record: gemma

### Phi-3.5-vision

**neural-model** · by Microsoft · 4.1B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2024-08 · superseded

- **What it does:** A 4B vision model with multi-image input, long used as a small OCR and chart reader.
- **Good at:** Multi-frame and multi-image prompts at 4B.
- **Weak at:** Superseded by Phi-4-multimodal and Qwen3-VL; custom code.
- **Research note (no link, unverified):** Still about 21M downloads on the Hub, mostly from pipelines that never upgraded.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Phi-3.5-vision-instruct)
- **Family** (as declared on Hugging Face): others here built on it: [Phi-Ground](../agents-safety/gui-action-and-computer-use-agent-models-ui-tars-fara-holo-ui-venus-ma.md#phi-ground)
- **Popularity:** 739 Hugging Face likes · 272,552 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Architecture: Phi-3.5-vision has 4.2B parameters and contains image encoder, connector, projector, and Phi-3 Mini language model.” [source](https://huggingface.co/microsoft/Phi-3.5-vision-instruct)

### Phi-4-multimodal-instruct

**neural-model** · by Microsoft · 5.6B params · needs about 4.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2025-02 · stale

- **What it does:** Text, image and speech in one 5.6B model with ONNX and OpenVINO int4 builds for CPU.
- **Good at:** Speech plus vision in a single small MIT-licensed model; Windows and Intel-friendly builds.
- **Weak at:** Superseded by Gemma 4 E4B and Qwen3.5 for most image tasks.
- **Research note (no link, unverified):** Mostly cited as an ONNX/OpenVINO CPU option rather than for image quality.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Phi-4-multimodal-instruct)
- **Popularity:** 1,618 Hugging Face likes · 74,720 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “With Phi-4-multimodal-instruct, a single new open model has been trained across text, vision, and audio, meaning that all inputs and outputs are processed by the same neural network.” [source](https://huggingface.co/microsoft/Phi-4-multimodal-instruct)

### Pixtral 12B

**neural-model** · by Mistral AI · 12B params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2024-09 · superseded

- **What it does:** Mistral's first open vision model: a 12B decoder with a from-scratch vision encoder that handles images at native size and aspect ratio.
- **Good at:** Multi-image prompts, charts and documents, English and European languages.
- **Weak at:** Older; newer 4-9B models (Qwen3-VL, Gemma 4) match it at lower memory. Ships in Mistral's own format, not plain transformers.
- **What people say:** Two commenters compare it with other models. One says Pixtral handles long context better than Gemma 3 12B but is weaker at natural language. Another notes it understands images rather than generating them, and that it benchmarks below Qwen2-VL.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Pixtral-12B-2409)
- **Family** (as declared on Hugging Face): fine-tuned from [mistralai/Pixtral-12B-Base-2409](https://huggingface.co/mistralai/Pixtral-12B-Base-2409)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45179776) · [2](https://news.ycombinator.com/item?id=41517292)
- **Popularity:** 700 Hugging Face likes · 8,372 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The Pixtral-12B-2409 is a Multimodal Model of 12B parameters plus a 400M parameter vision encoder.” [source](https://huggingface.co/mistralai/Pixtral-12B-2409)

### Qwen2.5-Omni 3B

**neural-model** · by Alibaba Qwen · 5.5B params · needs about 4 GB of memory (estimate) · runs on nvidia, apple · licence: Qwen Research Licence (HF tag: other) · released 2025-03 · superseded

- **What it does:** Any-to-any model taking text, image, audio and video and answering in text or speech.
- **Good at:** One small model for vision plus voice.
- **Weak at:** Large total size for a '3B'; superseded by newer Qwen omni releases.
- **Research note (no link, unverified):** About 10M downloads.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen2.5-Omni-3B) · [Paper](https://arxiv.org/abs/2503.20215)
- **Popularity:** 372 Hugging Face likes · 97,819 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Qwen2.5-Omni is an end-to-end multimodal model designed to perceive diverse modalities, including text, images, audio, and video, while simultaneously generating text and natural speech responses in a streaming manner.” “Omni and Novel Architecture: We propose Thinker-Talker architecture, an end-to-end multimodal model designed to perceive diverse modalities, including text, images, audio, and video, while simultaneously generating text and natural speech responses in a streaming manner.” [source](https://huggingface.co/Qwen/Qwen2.5-Omni-3B)

### Qwen2.5-VL 3B / 7B

**neural-model** · by Alibaba Qwen · 3B / 7B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (7B); 3B under the Qwen research licence · released 2025-01 · superseded

- **What it does:** Previous-generation Qwen vision-language models that became the default document and screenshot readers in 2025 and are still pulled millions of times.
- **Good at:** Document and receipt reading, solid box grounding, huge ecosystem of fine-tunes (OCR, captioning, medical).
- **Weak at:** Trails Qwen3-VL and Qwen3.5 on maths and reasoning; a weak photo labeller in a PhotoPrism test despite good captions.
- **What people say:** Guides now describe it as proven and well tested but recommend Qwen3-VL or Qwen3.5 for new setups.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct)
- **Family** (as declared on Hugging Face): others here built on it: [Holo1.5 (3B, 7B)](../agents-safety/gui-action-and-computer-use-agent-models-ui-tars-fara-holo-ui-venus-ma.md#holo15-3b-7b), [VisualQuality-R1-7B](../long-tail-domains/photo-quality-metrics.md#visualquality-r1-7b), [olmOCR 2 (7B)](../ecosystems-hubs-catalogs/lm-studio-catalog.md#olmocr-2-7b), [olmOCR-2-7B](../documents-text/document-ocr-and-parsing-small-vlms.md#olmocr-2-7b), [ColNomic Embed Multimodal (3B / 7B)](../retrieval-embeddings/visual-document-retrieval.md#colnomic-embed-multimodal-3b--7b), [RDT-1B and RDT2](../robotics-games-simulation/robot-vision-language-action-policies.md#rdt-1b-and-rdt2) and 1 more
- **Discussion:** [1](https://insiderllm.com/guides/vision-models-locally/) · [2](https://docs.photoprism.app/developer-guide/vision/model-comparison/)
- **Popularity:** 1,736 Hugging Face likes · 3,632,602 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Understand things visually: Qwen2.5-VL is not only proficient in recognizing common objects such as flowers, birds, fish, and insects, but it is highly capable of analyzing texts, charts, icons, graphics, and layouts within images.” [source](https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct)

### xGen-MM (BLIP-3) phi3-mini

**neural-model** · by Salesforce · 4.6B params · needs about 3.5 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-4.0 (non-commercial) · released 2024-08 · superseded

- **What it does:** Salesforce's BLIP-3 open multimodal model on a Phi-3 mini base.
- **Good at:** Interleaved image-text prompts.
- **Weak at:** Non-commercial; superseded by newer 2-4B models.
- **Research note (no link, unverified):** About 196K downloads.
- **Links:** [Hugging Face](https://huggingface.co/Salesforce/xgen-mm-phi3-mini-instruct-r-v1) · [Paper](https://arxiv.org/abs/2408.08872)
- **Popularity:** 184 Hugging Face likes · 254 recent downloads · licence on record: cc-by-nc-4.0

## Where to watch

- huggingface.co/models?pipeline_tag=image-text-to-text&sort=trending
- r/LocalLLaMA vision threads (for example the periodic best-vision-model benchmark posts)
- Qwen, Google Gemma, Liquid AI, OpenBMB, HuggingFaceTB and IBM Granite org pages on Hugging Face
- github.com/ggml-org/llama.cpp mtmd pull requests
- mlx-community and unsloth GGUF collections
- Cactus Compute blog for sub-100M vision models
