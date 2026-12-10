# Video question answering (small video LLMs)

*Family: [Vision](README.md) · 28 entries · maturity: moving-fast · researched 2026-12-10*

Takes a video (and sometimes its soundtrack) plus a text question and answers in words, by sampling frames into a small vision-language model.

**Uses:** Summarising camera, meeting or lecture recordings; Searching a video library in plain language; Describing what happened in a clip for alerts; Robotics and egocentric video reasoning

## State of play

General small vision-language models now take video natively: Qwen3-VL and Qwen3.5 (0.8B to 9B, Apache-2.0), Gemma 4 E2B/E4B/12B (Apache-2.0, video plus audio), SmolVLM2 (256M, 500M, 2.2B), InternVL3.5, MiniCPM-V 4.5 and Molmo2 (open data, video pointing and tracking). Specialist video models add token compression for long video (VideoChat-Flash, VideoLLaMA3), streaming and proactive replies (VideoChat3, MOSS-VL-Realtime) and audio-visual input (Tencent's WeMM-Video, released the same week as this research). llama.cpp merged video input in June 2026 by shelling out to ffmpeg, which finally gives a simple local route (a known gotcha: MP4 files whose index atom is at the end silently yield zero frames). Everything samples sparse frames, so fast or fine-grained events are missed, and models are trusted for gist, not exact timing or counting. Memory is dominated by the number of frames, not the model weights.

## What's still missing

No small model reliably handles fine-grained timing, counting or hour-long video within 16 GB; streaming/proactive models above 8B lack quantised builds; independent local tests of the brand-new WeMM-Video and LFM3-VL are still missing.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ffmpeg / PySceneDetect frame sampling + local VLM or ASR](#ffmpeg--pyscenedetect-frame-sampling--local-vlm-or-asr) | classical-method | 0.1 GB | ≤16 GB | cpu, phone | BSD-3-Clause (PySceneDetect); ffmpeg is LGPL/GPL | active |
| [Gemma 4 (E2B / E4B / 12B)](#gemma-4-e2b--e4b--12b) | neural-model | 3 GB | ≤16 GB | nvidia, apple, amd, cpu, phone | Apache-2.0 | active |
| [InternVideo2.5 Chat (8B)](#internvideo25-chat-8b) | neural-model | 9 GB | ≤16 GB | nvidia, apple | Apache-2.0 | maintained |
| [InternVL3.5 (1B to 8B)](#internvl35-1b-to-8b) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [InternVL3.5-38B (Q4_K_M)](#internvl35-38b-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | see model card | active |
| [Keye-VL-1.5-8B](#keye-vl-15-8b) | neural-model | 20.9 GB | 32 GB class | nvidia | Apache-2.0 | active |
| [Kimi-VL-A3B (Instruct / Thinking)](#kimi-vl-a3b-instruct--thinking) | neural-model | 10 GB | ≤16 GB | nvidia, apple, cpu | MIT | maintained |
| [LFM3-VL-2B](#lfm3-vl-2b) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple, phone, npu | LFM Open License 1.0 (custom; see card) | active |
| [LLaVA-OneVision-1.5 (4B / 8B)](#llava-onevision-15-4b--8b) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [MiniCPM-V 4.5](#minicpm-v-45) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu, phone | Apache-2.0 | maintained |
| [Molmo2 (4B / 8B)](#molmo2-4b--8b) | neural-model | 8 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [MOSS-VL-Realtime](#moss-vl-realtime) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Perception-LM 3B](#perception-lm-3b) | neural-model | 3 GB | ≤16 GB | nvidia | FAIR Noncommercial Research License (gated) | maintained |
| [Qwen3-VL (2B / 4B / 8B)](#qwen3-vl-2b--4b--8b) | neural-model | 2 GB | ≤16 GB | nvidia, apple, amd, cpu | Apache-2.0 | maintained |
| [Qwen3-VL-32B-Instruct (Q4_K_M)](#qwen3-vl-32b-instruct-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 (check card) | active |
| [Qwen3.5 (0.8B / 2B / 4B / 9B)](#qwen35-08b--2b--4b--9b) | neural-model | 1 GB | ≤16 GB | nvidia, apple, amd, cpu, phone | Apache-2.0 | active |
| [Qwen3.6-35B-A3B (Q4_K_M, MoE)](#qwen36-35b-a3b-q4_k_m-moe) | neural-model | 24 GB | 32 GB class | nvidia, apple, amd, cpu | see model card | active |
| [RynnBrain 1.1 (2B / 9B)](#rynnbrain-11-2b--9b) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [SmolVLM2 (256M / 500M / 2.2B video)](#smolvlm2-256m--500m--22b-video) | neural-model | 1.8 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | Apache-2.0 | maintained |
| [Tarsier2 (7B)](#tarsier2-7b) | neural-model | 9 GB | ≤16 GB | nvidia | Apache-2.0 (gated download) | maintained |
| [VideoChat-Flash (2B / 7B)](#videochat-flash-2b--7b) | neural-model | 4 GB | ≤16 GB | nvidia | Apache-2.0 (weights); MIT (repo) | maintained |
| [VideoChat3 (4B)](#videochat3-4b) | neural-model | 9 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [WeMM-Video (2B / 4B / 9B, GGUF)](#wemm-video-2b--4b--9b-gguf) | neural-model | 5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Gemma 3n (E2B / E4B)](#gemma-3n-e2b--e4b) | neural-model | 3 GB | ≤16 GB | phone, nvidia, apple, cpu | Gemma terms (gated) | superseded |
| [Keye-VL-8B](#keye-vl-8b) | neural-model | 6 GB | ≤16 GB | nvidia | Apache-2.0 | superseded |
| [LLaVA-Video / LLaVA-NeXT-Video (7B)](#llava-video--llava-next-video-7b) | neural-model | 5 GB | ≤16 GB | nvidia, apple | Apache-2.0 | superseded |
| [Qwen2.5-VL-3B](#qwen25-vl-3b) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu, phone | Qwen RESEARCH LICENSE (3B is not Apache-2.0; Hub metadata did not state one) | superseded |
| [VideoLLaMA3 (2B / 7B)](#videollama3-2b--7b) | neural-model | 4 GB | ≤16 GB | nvidia | Apache-2.0 | stale |

## Entries

### ffmpeg / PySceneDetect frame sampling + local VLM or ASR

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: BSD-3-Clause (PySceneDetect); ffmpeg is LGPL/GPL · released 2014-06 · active

- **What it does:** Classical shot-boundary and keyframe detection that reduces a video to a few key frames before captioning, or to a transcript from speech-to-text, so a tiny model can answer from text.
- **Good at:** Makes any small VLM scale to hour-long video; cheap and deterministic.
- **Weak at:** Misses actions between key frames; transcripts miss silent events.
- **What people say:** llama.cpp's own video support shells out to ffmpeg for decoding rather than bundling it, and a Hacker News post describes summarising videos with local models via keyframes.
- **Links:** [Repo](https://github.com/Breakthrough/PySceneDetect)
- **Discussion:** [1](https://www.karanbirsingh.com/understanding-video/index.html) · [2](https://github.com/ggml-org/llama.cpp/pull/24269) · [3](https://github.com/ggml-org/llama.cpp/issues/24394)
- **Popularity:** 5,734 GitHub stars · licence on record: BSD-3-Clause

### Gemma 4 (E2B / E4B / 12B)

**neural-model** · by Google DeepMind · effective 2B / 4B / 12B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, amd, cpu, phone · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Open multimodal family whose card lists video understanding (frame sequences) and native audio on E2B, E4B and 12B; QAT q4_0 GGUF builds are official.
- **Good at:** Video plus audio in one small model; official quantised releases; Apache-2.0.
- **Weak at:** Video is handled as sampled frames with the same limits as other VLMs; audio-visual claims were not independently tested here.
- **What people say:** One commenter says a fine-tuning team trained a post-training model from Gemma 4 base models and found it a strong base for that recipe. Another mentions running self-hosted Gemma 4 in production for tool calling and evals.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-4-E4B-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-4-E4B](https://huggingface.co/google/gemma-4-E4B); others here built on it: [OpenVINO model hub on Hugging Face (LLMs, Whisper, Kokoro, rerankers as -ov repos)](../ecosystems-hubs-catalogs/intel-geti-and-openvino-open-model-zoo.md#openvino-model-hub-on-hugging-face-llms-whisper-kokoro-rerankers-as--ov-repos), [Gemma-4-E4B Godot (bekoozkan)](../mid-size-single-job-llms/engine-verified-language-coders.md#gemma-4-e4b-godot-bekoozkan), [HeliosLM HDL E4B](../mid-size-single-job-llms/hardware-description-verilog-rtl-coders.md#helioslm-hdl-e4b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50690695) · [2](https://news.ycombinator.com/item?id=50718075)
- **Popularity:** 1,984 Hugging Face likes · 3,782,915 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Featuring both Dense and Mixture-of-Experts (MoE) architectures, Gemma 4 is well-suited for tasks like text generation, coding, and reasoning.” “They are well-suited for reasoning, agentic workflows, coding, and multimodal understanding.” “Coding – Code generation, completion, and correction.” [source](https://huggingface.co/google/gemma-4-E4B-it)

### InternVideo2.5 Chat (8B)

**neural-model** · by OpenGVLab · 8.4B params · needs about 9 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-01 · maintained

- **What it does:** Long-video chat model with a video-text-to-text pipeline tag; built on InternVL.
- **Good at:** Long-video question answering and temporal grounding.
- **Weak at:** 8B bf16 does not fit 16 GB comfortably; needs quantising.
- **Research note (no link, unverified):** Several community Spaces (crowd analysis, sign language) build on it.
- **Links:** [Hugging Face](https://huggingface.co/OpenGVLab/InternVideo2_5_Chat_8B) · [Paper](https://arxiv.org/abs/2501.12386)
- **Popularity:** 93 Hugging Face likes · 932 recent downloads · licence on record: apache-2.0

### InternVL3.5 (1B to 8B)

**neural-model** · by OpenGVLab · 1B to 8B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** Open VLM family with image, multi-image and video input; HF-native versions for transformers.
- **Good at:** Full size ladder from 1B to 8B; HF-native format.
- **Weak at:** Less aggressive video token compression than VideoChat-Flash.
- **What people say:** Commenters praise InternVL3.5 as a coherent vision-language model with sizes from 1B up, and a fine-tuning toolkit supports the InternVL-Chat line. Users ask for llama.cpp support and for training code, and report deployment errors with lmdeploy and vLLM. One LoRA finetune had loss stuck near 1 and produced blank output.
- **Links:** [Hugging Face](https://huggingface.co/OpenGVLab/InternVL3_5-2B) · [Repo](https://github.com/OpenGVLab/InternVL)
- **Family** (as declared on Hugging Face): fine-tuned from [OpenGVLab/InternVL3_5-2B-MPO](https://huggingface.co/OpenGVLab/InternVL3_5-2B-MPO)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45033159) · [2](https://github.com/OpenGVLab/InternVL/issues/522) · [3](https://github.com/OpenGVLab/InternVL/issues/1124) · [4](https://github.com/OpenGVLab/InternVL/issues/1173)
- **Popularity:** 10,176 GitHub stars · 22 Hugging Face likes · 6,294 recent downloads · licence on record: apache-2.0

### InternVL3.5-38B (Q4_K_M)

**neural-model** · by OpenGVLab · 38B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: see model card · released 2025-08 · active

- **What it does:** Large video-capable InternVL.
- **Good at:** Video reasoning.
- **Weak at:** Community GGUF only.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/mradermacher/InternVL3_5-38B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [OpenGVLab/InternVL3_5-38B](https://huggingface.co/OpenGVLab/InternVL3_5-38B)
- **Popularity:** 2 Hugging Face likes · 14,620 recent downloads · licence on record: apache-2.0

### Keye-VL-1.5-8B

**neural-model** · by Kwai (Kuaishou) Keye team · 8B params · needs about 20.9 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** Multimodal model from the Kwai Keye team for video and image understanding. The card describes a slow-fast video encoding strategy and a context window of up to 128K tokens.
- **Good at:** Long video understanding and reasoning, according to the model card, which describes a post-training pipeline focused on reasoning.
- **Weak at:** It loads with custom model code from its repository rather than a plain transformers class. The 8.7B bf16 weights are about 17 GB before quantisation.
- **What people say:** Users ask for ONNX weights and for llama.cpp support, since the model is built on Qwen3 and SigLIP parts that llama.cpp already implements. Users also ask how it compares with ARC-Hunyuan-Video-7B, and the replies so far are holding responses saying the team is looking into it.
- **Links:** [Hugging Face](https://huggingface.co/Kling-Keye-Official/Keye-VL-1_5-8B) · [Paper](https://arxiv.org/abs/2509.01563)
- **Discussion:** [1](https://huggingface.co/Kling-Keye-Official/Keye-VL-1_5-8B/discussions/1) · [2](https://huggingface.co/Kling-Keye-Official/Keye-VL-1_5-8B/discussions/4) · [3](https://huggingface.co/Kling-Keye-Official/Keye-VL-1_5-8B/discussions/2)

### Kimi-VL-A3B (Instruct / Thinking)

**neural-model** · by Moonshot AI · 16.4B total MoE, ~3B active params · needs about 10 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2025-04 · maintained

- **What it does:** Mixture-of-experts vision-language model that activates only about 3B parameters per token; tagged for video, long context and screen agents.
- **Good at:** Fast generation for its quality because few parameters are active; long context; MIT licence.
- **Weak at:** All 16B weights must be in memory, so quantised it needs around 10 GB; custom code.
- **What people say:** One thread reports a KeyError for the 'eager' attention option, which the maintainers fixed on the main branch. Users ask how to prompt the model for grounding output, one reports that it returned boxes rather than points, and another reports that evaluation results differ from the official ones, with many outputs in Chinese even for English inputs.
- **Links:** [Hugging Face](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct) · [Paper](https://arxiv.org/abs/2504.07491)
- **Family** (as declared on Hugging Face): fine-tuned from [moonshotai/Moonlight-16B-A3B](https://huggingface.co/moonshotai/Moonlight-16B-A3B)
- **Discussion:** [1](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct/discussions/5) · [2](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct/discussions/1) · [3](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct/discussions/32)
- **Popularity:** 287 Hugging Face likes · 22,461 recent downloads · licence on record: mit

### LFM3-VL-2B

**neural-model** · by Liquid AI · 2B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, npu · licence: LFM Open License 1.0 (custom; see card) · released 2026-11 · active

- **What it does:** On-device vision-language model that is Liquid's first to accept video, sampling at 2 fps with 4 to 768 frames by default; GGUF available; also reads charts and app screens.
- **Good at:** Designed for phones and edge devices; native-resolution input.
- **Weak at:** Custom licence; card says not recommended for coding or complex reasoning; only a few weeks old.
- **What people say:** Users say LFM3-VL-2B is a very strong OCR model for its size and that its output format improves a lot after fine-tuning. One user found it gave better text-only answers than the LFM3-1.7B model, though they suspected a quantisation issue.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM3-VL-2B)
- **Family** (as declared on Hugging Face): fine-tuned from [LiquidAI/LFM3-1.7B-Base](https://huggingface.co/LiquidAI/LFM3-1.7B-Base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50264926) · [2](https://news.ycombinator.com/item?id=50265767)
- **Popularity:** 290 Hugging Face likes · 29,531 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “LFM3-VL-2B is a vision-language model for on-device visual understanding.” “It takes text, images, and video as input, and combines the LFM3 language model with a new in-house vision encoder.” [source](https://huggingface.co/LiquidAI/LFM3-VL-2B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Video understanding: the first LFM vision model that takes video as input.” “Ask questions about a recorded lecture, a walkthrough filmed on your phone, or a clip from a camera feed.” [source](https://huggingface.co/LiquidAI/LFM3-VL-2B)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It is not recommended for coding, multi-turn conversations, or complex reasoning.” [source](https://huggingface.co/LiquidAI/LFM3-VL-2B)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50268047)

### LLaVA-OneVision-1.5 (4B / 8B)

**neural-model** · by lmms-lab · 4.7B / 8.5B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** Fully open image and video VLM family with open training data and recipe.
- **Good at:** Open data and reproducible training; handles images and video clips; 4B fits in about 6 GB quantised.
- **Weak at:** Custom code needed in transformers; fewer GGUF builds than Qwen.
- **Research note (no link, unverified):** Hub downloads (370K for 8B) show it is used.
- **Links:** [Hugging Face](https://huggingface.co/lmms-lab/LLaVA-OneVision-1.5-8B-Instruct) · [Paper](https://arxiv.org/abs/2509.23661)
- **Family** (as declared on Hugging Face): fine-tuned from [DeepGlint-AI/rice-vit-large-patch14-560](https://huggingface.co/DeepGlint-AI/rice-vit-large-patch14-560)
- **Popularity:** 68 Hugging Face likes · 2,737 recent downloads · licence on record: apache-2.0

### MiniCPM-V 4.5

**neural-model** · by OpenBMB · 8.7B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu, phone · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** 8B vision-language model with strong video and high-resolution image handling, packaged with GGUF, Ollama and llama.cpp support for local use.
- **Good at:** Good OCR and video summaries at 8B with broad runtime support; actively updated in November 2026.
- **Weak at:** Larger than the 2B-class models; video token budget grows quickly.
- **What people say:** Users ask whether MiniCPM-V runs under Ollama and llama.cpp. For an earlier release, one user found the F16 GGUF gave worse output than the online demo. Another reports that with audio and video given together the model ignored the audio.
- **Links:** [Hugging Face](https://huggingface.co/openbmb/MiniCPM-V-4_5) · [Repo](https://github.com/OpenBMB/MiniCPM-V)
- **Discussion:** [1](https://github.com/OpenBMB/MiniCPM-V/issues/97) · [2](https://github.com/OpenBMB/MiniCPM-V/issues/447) · [3](https://github.com/OpenBMB/MiniCPM-V/issues/848)
- **Popularity:** 27,226 GitHub stars · 730 Hugging Face likes · 80,062 recent downloads · licence on record: apache-2.0

### Molmo2 (4B / 8B)

**neural-model** · by Allen Institute for AI · 4B / 8B params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Open-weights and open-data VLMs supporting image, multi-image and video understanding plus grounding; training sets include video captions, QA, pointing and tracking.
- **Good at:** Fully open data; video pointing and tracking datasets released.
- **Weak at:** No small GGUF builds seen; bf16 4B needs about 8 GB.
- **What people say:** Users describe Molmo2 as fully open, with training on public data, and as competitive with proprietary models on several benchmarks. One team is experimenting with it to analyse images for agents, finding it promising.
- **Links:** [Hugging Face](https://huggingface.co/allenai/Molmo2-4B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-4B-Instruct-2507](../documents-text/summarization.md#qwen3-4b-instruct-2507)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46591384) · [2](https://news.ycombinator.com/item?id=46463632)
- **Popularity:** 55 Hugging Face likes · 60,636 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Molmo2 is a family of open vision-language models developed by the Allen Institute for AI (Ai2) that support image, video and multi-image understanding and grounding.” [source](https://huggingface.co/allenai/Molmo2-4B)

### MOSS-VL-Realtime

**neural-model** · by OpenMOSS · 11B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** Streaming video-language model that watches frames as they arrive, can answer at any timestamp, stay silent when nothing changes and revise earlier answers; 256K text context.
- **Good at:** True realtime/streaming behaviour with timestamped frames.
- **Weak at:** Bf16 weights (about 23 GB); fits 16 GB only if someone produces a 4-bit build, which was not seen; 8 GB figure is an estimate.
- **Research note (no link, unverified):** Over 100 likes in weeks.
- **Links:** [Hugging Face](https://huggingface.co/OpenMOSS-Team/MOSS-VL-Realtime) · [Paper](https://arxiv.org/pdf/2608.15045)
- **Popularity:** 119 Hugging Face likes · 2,188 recent downloads · licence on record: apache-2.0

### Perception-LM 3B

**neural-model** · by Meta FAIR · 3.5B params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: FAIR Noncommercial Research License (gated) · released 2025-04 · maintained

- **What it does:** Open research VLM trained with large human-annotated video data for fine-grained video question answering.
- **Good at:** Fine-grained video QA data and recipe.
- **Weak at:** Non-commercial, gated; limited community use.
- **Research note (no link, unverified):** Very few downloads; mainly a research reference.
- **Links:** [Hugging Face](https://huggingface.co/facebook/Perception-LM-3B)
- **Popularity:** 24 Hugging Face likes · 123 recent downloads · licence on record: other

### Qwen3-VL (2B / 4B / 8B)

**neural-model** · by Alibaba Qwen · 2.1B / 4.4B / 8.8B params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-10 · maintained

- **What it does:** Dense vision-language family with native video input, timestamp-aware reasoning and long-video context; GGUF/MLX builds and Ollama support make the small sizes the common local choice.
- **Good at:** Strong all-round small VLM including OCR, grounding and video; Apache-2.0; heavily used locally.
- **Weak at:** Frame budget still limits long clips on small cards; one user reports it knows which GUI element to click but returns inaccurate pixel coordinates.
- **What people say:** The Hacker News launch thread is full of praise (one commenter's first tests suggested the multimodal claims hold up), one commenter uses the 30B variant locally daily for OCR and classification, and the two-hour-video article drew requests for a free 'summarise this video' recipe. Local-video search projects built on it already exist.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct) · [Repo](https://github.com/QwenLM/Qwen3-VL)
- **Family** (as declared on Hugging Face): others here built on it: [LightNav-0](../robotics-games-simulation/robot-vision-language-action-policies.md#lightnav-0), [TimeLens2 (4B)](../vision/video-moment-retrieval-and-highlight-detection.md#timelens2-4b), [Ops-ColQwen3-4B](../retrieval-embeddings/visual-document-retrieval.md#ops-colqwen3-4b), [Tomoro ColQwen3 Embed 4B](../retrieval-embeddings/visual-document-retrieval.md#tomoro-colqwen3-embed-4b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45352672) · [2](https://news.ycombinator.com/item?id=46094606)
- **Popularity:** 20,289 GitHub stars · 535 Hugging Face likes · 1,456,342 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49858568) · [2](https://news.ycombinator.com/item?id=49677132)

### Qwen3-VL-32B-Instruct (Q4_K_M)

**neural-model** · by Alibaba Qwen · 32B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 (check card) · released 2025-10 · active

- **What it does:** Video input with timestamps on top of the image model.
- **Good at:** Long-clip question answering.
- **Weak at:** Frames balloon context memory.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-VL-32B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-VL-32B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct)
- **Popularity:** 31 Hugging Face likes · 28,606 recent downloads · licence on record: apache-2.0

### Qwen3.5 (0.8B / 2B / 4B / 9B)

**neural-model** · by Alibaba Qwen · 0.8B to 9B params · needs about 1 GB of memory (estimate) · runs on nvidia, apple, amd, cpu, phone · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Natively multimodal small models whose model card shows video_url input; the 0.8B and 2B sizes are among the smallest models that accept video at all.
- **Good at:** Smallest sizes run on phones and CPUs; huge adoption (millions of downloads); the base for RynnBrain and Fara agents.
- **Weak at:** Video is a feature of a general model, not a specialist, so long-video quality at 0.8B is limited.
- **What people say:** Users find the small Qwen3.5 models usable on everyday laptops and mini-PCs, but quality is limited. One reports the 0.8B model hallucinated a fact confidently, even with a verify prompt, and another says a 9B model on an NPU was slow and its answers could not be trusted. Larger MoE variants are reported running with CPU offload on used server hardware.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-4B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-4B-Base](https://huggingface.co/Qwen/Qwen3.5-4B-Base); others here built on it: [Qwen3.5-4B-SFT-decompiler-O0 (community fine-tune)](../security-ops/neural-decompilation.md#qwen35-4b-sft-decompiler-o0-community-fine-tune), [EnAmouur Qwen3.5-4B BetterNote v1 (French meeting notes)](../documents-text/summarization.md#enamouur-qwen35-4b-betternote-v1-french-meeting-notes), [qwen3.5-4b-memory-v2 (ZeroMem)](../agents-safety/memory-extraction-and-query-expansion.md#qwen35-4b-memory-v2-zeromem), [chart2table-qwen3.5-4b-v1](../documents-text/chart-and-figure-to-data-table.md#chart2table-qwen35-4b-v1), [Transliteration 2.0 (UnimeType)](../documents-text/transliteration-romanisation-and-diacritic-restoration.md#transliteration-20-unimetype), [DR-Tulu2-4B](../agents-safety/memory-extraction-and-query-expansion.md#dr-tulu2-4b) and 15 more
- **Discussion:** [1](https://news.ycombinator.com/item?id=50681419) · [2](https://news.ycombinator.com/item?id=50604696) · [3](https://news.ycombinator.com/item?id=50611398)
- **Popularity:** 1,276 Hugging Face likes · 3,014,678 recent downloads · licence on record: apache-2.0

### Qwen3.6-35B-A3B (Q4_K_M, MoE)

**neural-model** · by Alibaba Qwen · 35B total / 3B active params · needs about 24 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: see model card · released 2026-04 · active

- **What it does:** MoE multimodal model with video input.
- **Good at:** Fast clip Q&A.
- **Weak at:** Memory is tight with video context.
- **What people say:** Commenters report fast generation on modest hardware, including a 16 GB laptop GPU, a 48 GB MacBook used all day for simple tasks, and speculative decoding on a 48 GB laptop. One commenter fine-tuning a grammar-correction adapter says their adapter still trails this model slightly, and another considers it dated now that newer Qwen releases are out.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3.6 (35B-A3B)](../ecosystems-hubs-catalogs/ollama-library.md#qwen36-35b-a3b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50806807) · [2](https://news.ycombinator.com/item?id=50786859) · [3](https://news.ycombinator.com/item?id=50783297) · [4](https://news.ycombinator.com/item?id=50757521) · [5](https://news.ycombinator.com/item?id=50635894)
- **Popularity:** 1,853 Hugging Face likes · 2,029,988 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50589356)

### RynnBrain 1.1 (2B / 9B)

**neural-model** · by Alibaba DAMO Academy · 2.2B / 9B params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** Embodied-AI model on Qwen3.5 for egocentric video understanding, grounding, planning and navigation.
- **Good at:** Robotics-flavoured video reasoning in a 2B body.
- **Weak at:** Specialised for embodied scenes, not general web video; custom code.
- **Research note (no link, unverified):** About 60k recent downloads of the 2B; community discussion not found.
- **Links:** [Hugging Face](https://huggingface.co/Alibaba-DAMO-Academy/RynnBrain1.1-2B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.5-2B (general VLM for document QA)](../documents-text/document-question-answering-legacy.md#qwen35-2b-general-vlm-for-document-qa)
- **Popularity:** 13 Hugging Face likes · 55,394 recent downloads · licence on record: apache-2.0

### SmolVLM2 (256M / 500M / 2.2B video)

**neural-model** · by Hugging Face · 256M / 500M / 2.2B params · needs about 1.8 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: Apache-2.0 · released 2025-02 · maintained

- **What it does:** The smallest video-capable VLMs: video, multi-image and text input with the 500M model needing about 1.8 GB of GPU RAM for video inference. MLX, GGUF and ONNX builds exist.
- **Good at:** Tiny footprint and many runtimes; fine for 'what is happening in this clip' on laptops and phones; ngxson's real-time webcam demo runs it through llama.cpp.
- **Weak at:** Short, shallow answers; weaker than 4B+ models on long videos and reasoning; its own fine-tuning notebooks have open 'broken' issues.
- **What people say:** A Hacker News post on the real-time webcam demo and several local-video guides name it the lightest laptop option, while noting it ranks low on video leaderboards. GitHub issues show users struggling with the video fine-tuning notebooks (#79, #82).
- **Links:** [Hugging Face](https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct) · [Repo](https://github.com/huggingface/smollm)
- **Family** (as declared on Hugging Face): quantized from [HuggingFaceTB/SmolVLM-500M-Instruct](https://huggingface.co/HuggingFaceTB/SmolVLM-500M-Instruct); others here built on it: [SmolVLA](../robotics-games-simulation/robot-vision-language-action-policies.md#smolvla)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43974939) · [2](https://github.com/huggingface/smollm/issues/79) · [3](https://github.com/huggingface/smollm/issues/82) · [4](https://tinyweights.dev/posts/best-local-vision-language-models-2026/)
- **Popularity:** 3,970 GitHub stars · 200 Hugging Face likes · 1,591,464 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46766571) · [2](https://news.ycombinator.com/item?id=46294477) · [3](https://news.ycombinator.com/item?id=43943706)

### Tarsier2 (7B)

**neural-model** · by ByteDance / omni-research · 8.3B params · needs about 9 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (gated download) · released 2025-01 · maintained

- **What it does:** Video captioning and description model focused on detailed, accurate video descriptions.
- **Good at:** Detailed video captions.
- **Weak at:** Gated on Hugging Face; narrow focus on description.
- **Research note (no link, unverified):** Heavily downloaded (about 0.9M).
- **Links:** [Hugging Face](https://huggingface.co/omni-research/Tarsier2-7b-0115) · [Paper](https://arxiv.org/abs/2501.07888)
- **Popularity:** 10 Hugging Face likes · 483 recent downloads · licence on record: apache-2.0

### VideoChat-Flash (2B / 7B)

**neural-model** · by OpenGVLab · 2.1B / 7B params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (weights); MIT (repo) · released 2025-01 · maintained

- **What it does:** Video LLM using hierarchical token compression so long videos fit in small context; the 2B uses Qwen2.5 with a 448-pixel InternVideo2-style encoder.
- **Good at:** Long-video input at modest token cost; ICLR 2026 paper.
- **Weak at:** NVIDIA-oriented custom code; small user base (thousands of downloads).
- **What people say:** GitHub users mostly report problems running VideoChat-Flash: a transformers version mismatch in config_class, a tensor mismatch in multi-GPU training, evaluation that outputs only exclamation marks, and a finetuning error. Others ask how the NIAH results were reproduced.
- **Links:** [Hugging Face](https://huggingface.co/OpenGVLab/VideoChat-Flash-Qwen2_5-2B_res448) · [Repo](https://github.com/OpenGVLab/VideoChat-Flash)
- **Discussion:** [1](https://github.com/OpenGVLab/VideoChat-Flash/issues/8) · [2](https://github.com/OpenGVLab/VideoChat-Flash/issues/68) · [3](https://github.com/OpenGVLab/VideoChat-Flash/issues/20) · [4](https://github.com/OpenGVLab/VideoChat-Flash/issues/35)
- **Popularity:** 531 GitHub stars · 27 Hugging Face likes · 3,943 recent downloads · licence on record: apache-2.0

### VideoChat3 (4B)

**neural-model** · by MCG-NJU (Nanjing University) · 4.5B params · needs about 9 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** Fully open video MLLM for general, long-form and streaming understanding; it can move between staying silent, standing by (giving the next frame a bigger visual budget) and responding.
- **Good at:** Proactive streaming behaviour; fully open recipe.
- **Weak at:** Only bf16 weights seen (about 9 GB); frame and context limits not stated on the card.
- **Research note (no link, unverified):** Small but growing (32 likes).
- **Links:** [Hugging Face](https://huggingface.co/MCG-NJU/VideoChat3-4B) · [Paper](https://arxiv.org/pdf/2607.14935)
- **Popularity:** 32 Hugging Face likes · 2,182 recent downloads · licence on record: apache-2.0

### WeMM-Video (2B / 4B / 9B, GGUF)

**neural-model** · by Tencent · 1B / 4B / 9B language models (about 3.3B / 5.6B / 10.5B total) params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Bilingual Chinese/English omni-modal model that takes text, images, audio and video (with or without the soundtrack) and answers in text; Q4_K_M GGUF bundles of three files run on a native runtime, with CPU validated and CUDA optional.
- **Good at:** Audio and video together in a small local bundle; Apache-2.0.
- **Weak at:** Very new (uploaded 1 December 2026); needs its own runtime rather than stock llama.cpp; three GGUF files must stay on the same revision; no independent reports yet.
- **Research note (no link, unverified):** The 35B-A3B sibling is larger than this catalogue's limit.
- **Links:** [Hugging Face](https://huggingface.co/tencent/WeMM-Video-2B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [tencent/WeMM-Video-2B](https://huggingface.co/tencent/WeMM-Video-2B)
- **Popularity:** 9 Hugging Face likes · 22,105 recent downloads · licence on record: apache-2.0

### Gemma 3n (E2B / E4B)

**neural-model** · by Google · 5.4B raw / 2B effective (E2B) params · needs about 3 GB of memory (estimate) · runs on phone, nvidia, apple, cpu · licence: Gemma terms (gated) · released 2025-06 · superseded

- **What it does:** Mobile-first multimodal model that accepts image, video and audio; many MLX and GGUF community builds.
- **Good at:** Phone-friendly; widely quantised.
- **Weak at:** Superseded by Gemma 4; gated Gemma terms.
- **Research note (no link, unverified):** Dozens of conversions on the Hub show how widely it was run locally.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-3n-E2B-it)
- **Family** (as declared on Hugging Face): fine-tuned from [Gemma 3n E2B / E4B](../vision/small-vision-language-models-image-chat.md#gemma-3n-e2b--e4b)
- **Popularity:** 339 Hugging Face likes · 26,351 recent downloads · licence on record: gemma

### Keye-VL-8B

**neural-model** · by Kuaishou Kling · 8.7B params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-06 · superseded

- **What it does:** Video-centric 8B VLM from a short-video company, tuned for video comprehension.
- **Good at:** Short-video content understanding.
- **Weak at:** Preview release; custom code.
- **What people say:** Users request GGUF and mmproj files, and one reply notes llama.cpp does not support the model yet, with vLLM support being integrated. Other threads ask for release of the base or ViT weights and report unsatisfactory Screenspot results, with the team saying the GUI tasks were not specifically optimised. One thread reports the technical report link in the model card is broken.
- **Links:** [Hugging Face](https://huggingface.co/Kling-Keye-Official/Keye-VL-8B-Preview)
- **Discussion:** [1](https://huggingface.co/Kling-Keye-Official/Keye-VL-8B-Preview/discussions/1) · [2](https://huggingface.co/Kling-Keye-Official/Keye-VL-8B-Preview/discussions/6) · [3](https://huggingface.co/Kling-Keye-Official/Keye-VL-8B-Preview/discussions/4) · [4](https://huggingface.co/Kling-Keye-Official/Keye-VL-8B-Preview/discussions/3)
- **Popularity:** 87 Hugging Face likes · 2,598 recent downloads · licence on record: apache-2.0

### LLaVA-Video / LLaVA-NeXT-Video (7B)

**neural-model** · by LMMs-Lab / ByteDance · 7B-8B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2024-09 · superseded

- **What it does:** Earlier open video VLMs trained on synthetic video instruction data; the LLaVA-NeXT-Video HF-native version is still a common transformers example.
- **Good at:** Well documented and easy in transformers.
- **Weak at:** Outclassed by Qwen3-VL and Gemma 4 at the same size.
- **Research note (no link, unverified):** Superseded in most guides.
- **Links:** [Hugging Face](https://huggingface.co/lmms-lab/LLaVA-Video-7B-Qwen2) · [Repo](https://github.com/EvolvingLMMs-Lab/LLaVA-NeXT)
- **Family** (as declared on Hugging Face): fine-tuned from [lmms-lab/llava-onevision-qwen2-7b-si](https://huggingface.co/lmms-lab/llava-onevision-qwen2-7b-si)
- **Popularity:** 127 Hugging Face likes · 9,575 recent downloads · licence on record: apache-2.0

### Qwen2.5-VL-3B

**neural-model** · by Alibaba Qwen · 3.8B params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu, phone · licence: Qwen RESEARCH LICENSE (3B is not Apache-2.0; Hub metadata did not state one) · released 2025-04 · superseded

- **What it does:** Earlier small Qwen VLM that takes images and video; still the base of many GUI and video fine-tunes.
- **Good at:** Wide tooling support and many fine-tunes (UI-TARS, OpenCUA are built on the 7B sibling).
- **Weak at:** Superseded by Qwen3-VL and Qwen3.5.
- **Research note (no link, unverified):** Used as the base for many specialist fine-tunes; 100M+ downloads.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct)
- **Family** (as declared on Hugging Face): others here built on it: [AdaptLLM remote-sensing Qwen2.5-VL-3B](../geospatial-earth-observation/remote-sensing-vision-language-models-geochat-earthdial-skysensegpt.md#adaptllm-remote-sensing-qwen25-vl-3b), [OCRFlux-3B](../documents-text/document-ocr-and-parsing-small-vlms.md#ocrflux-3b), [Rex-Omni](../vision/visual-grounding-and-pointing-referring-expressions-to-boxes-or-points.md#rex-omni), [OmniSVG 1.1 (4B)](../generation-image-3d-animation/image-to-vector-svg.md#omnisvg-11-4b), [GUI-Actor (2B verifier, 3B and 7B)](../agents-safety/gui-action-and-computer-use-agent-models-ui-tars-fara-holo-ui-venus-ma.md#gui-actor-2b-verifier-3b-and-7b), [Qwen2.5-VL-3B floor plan adapters (SFT and GRPO)](../vision/floor-plan-raster-parsing.md#qwen25-vl-3b-floor-plan-adapters-sft-and-grpo) and 4 more
- **Popularity:** 746 Hugging Face likes · 1,809,926 recent downloads

### VideoLLaMA3 (2B / 7B)

**neural-model** · by Alibaba DAMO Academy · 2.0B / 8B params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-01 · stale

- **What it does:** Image and video VLM with frame-token reduction for long clips.
- **Good at:** Compact 2B model aimed at video.
- **Weak at:** Repo last updated August 2025; small downloads.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/DAMO-NLP-SG/VideoLLaMA3-2B) · [Repo](https://github.com/DAMO-NLP-SG/VideoLLaMA3)
- **Family** (as declared on Hugging Face): fine-tuned from [DAMO-NLP-SG/VideoLLaMA3-2B-Image](https://huggingface.co/DAMO-NLP-SG/VideoLLaMA3-2B-Image)
- **Popularity:** 1,193 GitHub stars · 21 Hugging Face likes · 2,578 recent downloads · licence on record: apache-2.0

## Where to watch

- Hugging Face video-text-to-text listing
- ggml-org/llama.cpp mtmd video issues and PRs
- Qwen, OpenGVLab, DAMO-NLP-SG, Tencent and Liquid AI orgs
- ngxson (llama.cpp multimodal) and huggingface/smollm
- r/LocalLLaMA (not readable from this research tool)
