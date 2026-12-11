# Small omni (any-to-any) models with text, image and audio in and speech out

*Family: [Speech & audio](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-02*

Single models that take text, images, audio and sometimes video and answer in text and spoken audio, replacing a separate recogniser, vision model, LLM and speech synthesiser.

**Uses:** On-device voice assistant that can see through the camera; Asking spoken questions about a photo or video; Real-time voice chat on a phone, laptop or robot; Talking game characters or kiosks

## State of play

Quantised omni models that actually speak back now fit in about 2 to 8 GB: Liquid AI's LFM3-Omni-2B, MiniCPM-o 4.5 (9B), and Alibaba's Qwen2.5-Omni 3B and 7B. Support is uneven: llama.cpp builds exist, but many only cover the text-generating part, and full speech output usually needs the original Transformers code or a model-specific runtime (llama.cpp-omni, MNN, Llama.app). Google's Gemma 4 E2B, E4B and 12B take audio and images but output text only, so they are neighbours rather than members. Larger omni models (Qwen3-Omni 30B-A3B, Nemotron 3 Nano Omni 30B-A3B) do not fit 16 GB even at 4-bit. Watch licences: the 3B Qwen model is research-only while the 7B is Apache-2.0.

## What's still missing

Omni models that speak and fit 16 GB are still few. Qwen3-Omni 30B-A3B (Q4_K_M GGUF 18.6 GB) and Nemotron 3 Nano Omni 30B-A3B are too big, and Ming-Lite-Omni 1.5 (20B total) and Baichuan-Omni 1.5 (11B) have no quantised build available, so they are left out. Speech output is also the weakest-supported part in common runtimes, and the 3B Qwen licence is research-only.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Gemma 4 E2B and E4B (audio and image in, text out)](#gemma-4-e2b-and-e4b-audio-and-image-in-text-out) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | active |
| [LFM3-Omni-2B](#lfm3-omni-2b) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple, phone | LFM Open License v1.0 (custom; free below a $10M annual revenue threshold, see the LICENSE file) | active |
| [llama.cpp-omni](#llamacpp-omni) | library | 8 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [MiniCPM-o 4.5](#minicpm-o-45) | neural-model | 8 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [MNN and MNN Chat (Qwen2.5-Omni on phones)](#mnn-and-mnn-chat-qwen25-omni-on-phones) | tool-app | 4 GB | ≤16 GB | phone, cpu, npu | Apache-2.0 | active |
| [Qwen2.5-Omni-3B](#qwen25-omni-3b) | neural-model | 4 GB | ≤16 GB | cpu, nvidia, apple, phone | Qwen Research License (non-commercial; the 7B sibling is Apache-2.0) | maintained |
| [Qwen2.5-Omni-7B](#qwen25-omni-7b) | neural-model | 7 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | maintained |
| [Qwen2.5-Omni-7B (bf16)](#qwen25-omni-7b-bf16) | neural-model | 22 GB | 32 GB class | nvidia, apple | other (Qwen licence, see repo) | active |
| [Qwen3-Omni-30B-A3B-Instruct (4-bit estimate)](#qwen3-omni-30b-a3b-instruct-4-bit-estimate) | neural-model | 21 GB | 32 GB class | nvidia, apple | other (see repo) | active |
| [EMOVA (Qwen2.5-3B)](#emova-qwen25-3b) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [Mini-Omni2](#mini-omni2) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [MiniCPM-o 2.6](#minicpm-o-26) | neural-model | 7 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | superseded |

## Entries

### Gemma 4 E2B and E4B (audio and image in, text out)

**neural-model** · by Google DeepMind · about 2B and 4B effective (E4B is 8B with embeddings) params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Small multimodal models that take text, images, video and audio (speech recognition and speech-to-translated-text through a roughly 300M audio encoder) and produce text only; the 4-bit QAT E4B GGUF is about 5.2 GB plus a 1 GB projector.
- **Good at:** The easiest small model to run for see-and-hear understanding, with wide tooling and a permissive licence.
- **Weak at:** No speech output, so you add a separate text-to-speech model to complete the loop.
- **What people say:** Commenters see E2B and E4B as strong small on-device models, saying they beat Gemini Nano and Apple's iOS foundation model, and that Google is basing Gemini Nano 4 on them. For audio, one user notes they accept speech and can do transcription via MLX, but only up to 30 seconds. Tool use on a phone was shaky: E2B got stuck in a loop on a web search skill, and E4B needed very specific phrasing and then hallucinated the weather result.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-4-E4B-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-4-E4B](https://huggingface.co/google/gemma-4-E4B); others here built on it: [OpenVINO model hub on Hugging Face (LLMs, Whisper, Kokoro, rerankers as -ov repos)](../ecosystems-hubs-catalogs/intel-geti-and-openvino-open-model-zoo.md#openvino-model-hub-on-hugging-face-llms-whisper-kokoro-rerankers-as--ov-repos), [Gemma-4-E4B Godot (bekoozkan)](../mid-size-single-job-llms/engine-verified-language-coders.md#gemma-4-e4b-godot-bekoozkan), [HeliosLM HDL E4B](../mid-size-single-job-llms/hardware-description-verilog-rtl-coders.md#helioslm-hdl-e4b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49329901) · [2](https://news.ycombinator.com/item?id=47919278) · [3](https://news.ycombinator.com/item?id=48816443) · [4](https://news.ycombinator.com/item?id=47921309) · [5](https://news.ycombinator.com/item?id=48417823)
- **Popularity:** 1,984 Hugging Face likes · 3,782,915 recent downloads · licence on record: apache-2.0

### LFM3-Omni-2B

**neural-model** · by Liquid AI · 2.2B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: LFM Open License v1.0 (custom; free below a $10M annual revenue threshold, see the LICENSE file) · released 2026-10 · active

- **What it does:** End-to-end model that understands text, images, video and audio and answers in text and speech, built for on-device use. GGUF builds (Q4 about 1.1 GB plus a 0.3 GB vision and audio projector) run in llama.cpp 0.8.0 or newer, LM Studio and Ollama.
- **Good at:** Smallest speaking omni model in this list, with 20-odd languages and a one-model pipeline; reported running voice in real time on a Quest 3S headset after custom llama.cpp tuning, and quickly on a Mac with oMLX.
- **Weak at:** Non-reasoning model. At least one tester called it loopy and unimpressive, and tool support differs by app (LM Studio handled image input only at release).
- **What people say:** One tester wrote that it loops and is dumb, even after their own fine-tune; another praised its speed on an M3 Max; a Quest 3S developer got voice to 1.17x real time only after rewriting the audio path.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM3-Omni-2B) · [Home](https://www.liquid.ai/blog/lfm3)
- **Family** (as declared on Hugging Face): others here built on it: [d1-Omni-2B](../speech-audio/audio-question-decision-models.md#d1-omni-2b)
- **Discussion:** [1](https://huggingface.co/LiquidAI/LFM3-Omni-2B/discussions/11) · [2](https://huggingface.co/LiquidAI/LFM3-Omni-2B/discussions/14) · [3](https://huggingface.co/LiquidAI/LFM3-Omni-2B/discussions/10)
- **Popularity:** 524 Hugging Face likes · 25,197 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “LFM3-Omni-2B is Liquid AI's first omni-modal model in the LFM3 family: a single end-to-end model that understands text, images, video and audio, and answers in text and speech.” [source](https://huggingface.co/LiquidAI/LFM3-Omni-2B)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50267304) · [2](https://news.ycombinator.com/item?id=50264968)

### llama.cpp-omni

**library** · by OpenBMB · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025 · active

- **What it does:** C and C++ inference for MiniCPM-o that handles the speech and full-duplex parts that ordinary llama.cpp builds do not.
- **Good at:** Running MiniCPM-o 4.5 on PCs and Macs without a Python stack.
- **Weak at:** Small project; the one open issue is a Windows build error.
- **What people say:** A llama.cpp fork for MiniCPM-o that adds the speech and full-duplex parts that stock llama.cpp builds lack. One reported issue is that it does not compile on Windows with the CUDA backend, because the iovec type is undefined under MSVC, and a user posted a patch that fixes it.
- **Links:** [Repo](https://github.com/OpenBMB/llama.cpp-omni)
- **Discussion:** [1](https://github.com/OpenBMB/llama.cpp-omni/issues/1)
- **Popularity:** 47 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “MiniCPM-o 4.5 is a 9B-parameter on-device omni-modal large language model jointly developed by ModelBest and Tsinghua University, featuring powerful vision, speech, and full-duplex streaming capabilities.” [source](https://github.com/OpenBMB/llama.cpp-omni)

### MiniCPM-o 4.5

**neural-model** · by OpenBMB · 9B (SigLIP2, Whisper-medium, CosyVoice2 and Qwen3-8B) params · needs about 8 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Vision, speech and full-duplex live-streaming model: it takes continuous video and audio and can talk back at the same time, with configurable voices, voice cloning from a reference clip and English-Chinese conversation. Quantised GGUFs (Q4_K_M about 5 GB) run in llama.cpp-omni, with a realtime web demo for Mac or GPU.
- **Good at:** Strongest open omni option that fits 16 GB, with real-time duplex conversation and strong document and image reading for its size.
- **Weak at:** PyTorch on an NVIDIA GPU is the recommended path for full precision; speech is bilingual (English and Chinese); the full-duplex runtime is a separate C++ project.
- **What people say:** In the MiniCPM-V issue tracker, users ask whether the family runs in Ollama or llama.cpp. One reports the F16 GGUF answered noticeably worse than the hosted demo, and another found that when audio and video arrived together the output ignored the audio.
- **Links:** [Hugging Face](https://huggingface.co/openbmb/MiniCPM-o-4_5) · [Repo](https://github.com/OpenBMB/MiniCPM-V)
- **Discussion:** [1](https://github.com/OpenBMB/MiniCPM-V/issues/97) · [2](https://github.com/OpenBMB/MiniCPM-V/issues/447) · [3](https://github.com/OpenBMB/MiniCPM-V/issues/848)
- **Popularity:** 27,226 GitHub stars · 1,206 Hugging Face likes · 170,453 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “As a new feature, MiniCPM-o 4.5 can process real-time, continuous video and audio input streams simultaneously while generating concurrent text and speech output streams in an end-to-end fashion, without mutual blocking.” [source](https://huggingface.co/openbmb/MiniCPM-o-4_5)

### MNN and MNN Chat (Qwen2.5-Omni on phones)

**tool-app** · by Alibaba · needs about 4 GB of memory (estimate) · runs on phone, cpu, npu · licence: Apache-2.0 · released 2025-05 · active

- **What it does:** Mobile inference engine whose Android MNN Chat app added Qwen2.5-Omni 3B and 7B support in May 2025, using 4-bit MNN exports such as taobao-mnn/Qwen2.5-Omni-3B-MNN.
- **Good at:** The clearest route to run a speaking omni model on a phone.
- **Weak at:** Android-focused, and the 3B export inherits Qwen's 3B licence terms on the model itself.
- **What people say:** The MNN engine is used as the on-device runtime for at least one launched offline Android document assistant, which runs its LLM and embeddings on MNN. A GitHub issue lists the TensorFlow ops that MNN needs to support during conversion.
- **Links:** [Hugging Face](https://huggingface.co/taobao-mnn/Qwen2.5-Omni-3B-MNN) · [Repo](https://github.com/alibaba/MNN)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47016560) · [2](https://github.com/alibaba/MNN/issues/74)
- **Popularity:** 16,694 GitHub stars · 4 Hugging Face likes · 601 recent downloads · licence on record: apache-2.0

### Qwen2.5-Omni-3B

**neural-model** · by Alibaba Qwen · 5.5B (Thinker 3B plus Talker and encoders) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Qwen Research License (non-commercial; the 7B sibling is Apache-2.0) · released 2025-04 · maintained

- **What it does:** Thinker-Talker model that perceives text, images, audio and video and streams text plus speech (two built-in voices). Q4_K_M GGUF is about 2.1 GB with a 1.5 GB projector; a 4-bit MNN build runs in the MNN Chat Android app.
- **Good at:** A well-trodden small omni model with GGUF, MLX and phone builds; the Talker can be switched off to save about 2 GB and return text only.
- **Weak at:** The 3B licence blocks commercial use without asking Alibaba. BF16 needs about 18 GB for a 15-second video in Transformers. Speech replies are slow in Transformers, and llama.cpp GGUFs cover the text-generating part.
- **What people say:** A Hub thread asks why the 3B repo keeps the research licence when the 7B is Apache-2.0. On GitHub, people report 20 seconds or more from voice in to voice out on a local Docker deployment, with voice-in even to text-out also slow, and vLLM batching problems on a 40 GB A100.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen2.5-Omni-3B) · [Repo](https://github.com/QwenLM/Qwen2.5-Omni)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen2.5-Omni-3B/discussions/16) · [2](https://github.com/QwenLM/Qwen2.5-Omni/issues/279) · [3](https://github.com/QwenLM/Qwen2.5-Omni/issues/211)
- **Popularity:** 4,104 GitHub stars · 372 Hugging Face likes · 97,819 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Qwen2.5-Omni is an end-to-end multimodal model designed to perceive diverse modalities, including text, images, audio, and video, while simultaneously generating text and natural speech responses in a streaming manner.” “Omni and Novel Architecture: We propose Thinker-Talker architecture, an end-to-end multimodal model designed to perceive diverse modalities, including text, images, audio, and video, while simultaneously generating text and natural speech responses in a streaming manner.” [source](https://huggingface.co/Qwen/Qwen2.5-Omni-3B)
- **Discussions that name it:** [1](https://github.com/QwenLM/Qwen2.5-Omni/issues/171) · [2](https://github.com/QwenLM/Qwen2.5-Omni/issues/54)

### Qwen2.5-Omni-7B

**neural-model** · by Alibaba Qwen · 10.7B (Thinker 7B plus Talker and encoders) params · needs about 7 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** Larger Thinker-Talker omni model with the same inputs and speech output as the 3B. Q4_K_M GGUF is 4.7 GB plus a 1.6 GB projector; MNN Chat on Android added 3B and 7B support in May 2025.
- **Good at:** Apache-licensed omni model with the widest tooling; stronger language ability than the 3B.
- **Weak at:** Needs about 31 GB in BF16 for a 15-second video; GGUF in llama.cpp is text-out.
- **What people say:** Same GitHub threads as the 3B: slow speech output, device placement errors across two GPUs, and no batch inference in vLLM at the time.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen2.5-Omni-7B) · [Repo](https://github.com/QwenLM/Qwen2.5-Omni)
- **Discussion:** [1](https://github.com/QwenLM/Qwen2.5-Omni/issues/211)
- **Popularity:** 4,104 GitHub stars · 1,973 Hugging Face likes · 190,310 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Qwen2.5-Omni is an end-to-end multimodal model designed to perceive diverse modalities, including text, images, audio, and video, while simultaneously generating text and natural speech responses in a streaming manner.” “Omni and Novel Architecture: We propose Thinker-Talker architecture, an end-to-end multimodal model designed to perceive diverse modalities, including text, images, audio, and video, while simultaneously generating text and natural speech responses in a streaming manner.” “We propose a novel position embedding, named TMRoPE (Time-aligned Multimodal RoPE), to synchronize the timestamps of video inputs with audio.” [source](https://huggingface.co/Qwen/Qwen2.5-Omni-7B)
- **Discussions that name it:** [1](https://github.com/QwenLM/Qwen2.5-Omni/issues/171)

### Qwen2.5-Omni-7B (bf16)

**neural-model** · by Alibaba Qwen · 10.7B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple · licence: other (Qwen licence, see repo) · released 2025-03 · active

- **What it does:** Thinker-talker omni model: text, image, audio and video in; text and streaming speech out.
- **Good at:** Realtime-style multimodal chat with speech output.
- **Weak at:** bf16 is ~21.5 GB plus context; tight on 24 GB with video input.
- **What people say:** Users ask how to run it on macOS and whether Apple Silicon is supported. Others ask how the 7B name relates to a 10.7B file size, which the thread explains as the LLM part alone. One thread asks about running it on an Android phone and gets pointers to CPU-only apps.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen2.5-Omni-7B)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen2.5-Omni-7B/discussions/30) · [2](https://huggingface.co/Qwen/Qwen2.5-Omni-7B/discussions/17) · [3](https://huggingface.co/Qwen/Qwen2.5-Omni-7B/discussions/31)
- **Popularity:** 1,973 Hugging Face likes · 190,310 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Qwen2.5-Omni is an end-to-end multimodal model designed to perceive diverse modalities, including text, images, audio, and video, while simultaneously generating text and natural speech responses in a streaming manner.” “Omni and Novel Architecture: We propose Thinker-Talker architecture, an end-to-end multimodal model designed to perceive diverse modalities, including text, images, audio, and video, while simultaneously generating text and natural speech responses in a streaming manner.” [source](https://huggingface.co/Qwen/Qwen2.5-Omni-7B)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43532885)

### Qwen3-Omni-30B-A3B-Instruct (4-bit estimate)

**neural-model** · by Alibaba Qwen · 35.3B (3B active) params · needs about 21 GB of memory (estimate) · runs on nvidia, apple · licence: other (see repo) · released 2025-09 · active

- **What it does:** MoE omni model: text, image, audio, video in; text and speech out, with only about 3B parameters active per token.
- **Good at:** Fast for its size because few parameters are active; broad modality coverage.
- **Weak at:** bf16 is ~70 GB; 21 GB assumes a 4-bit quant; speech-output path is poorly supported outside the reference stack.
- **What people say:** A company that deploys it for low-latency speech-to-speech describes it as one of the leading open speech models. Another notes that the open weights are slightly behind the closed Flash variant.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct)
- **Family** (as declared on Hugging Face): others here built on it: [Qwen3-Omni-30B-A3B-Instruct (Q4_K_M GGUF)](../runtimes-tooling-serving/local-audio-model-runtimes-audio-cpp-gguf-bundles-acestep-cpp.md#qwen3-omni-30b-a3b-instruct-q4_k_m-gguf)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46279196) · [2](https://news.ycombinator.com/item?id=46222530)
- **Popularity:** 1,060 Hugging Face likes · 295,527 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46222499)

### EMOVA (Qwen2.5-3B)

**neural-model** · by EMOVA team (HKUST and collaborators) · 3.8B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-03 · stale

- **What it does:** Vision-language model with speech understanding and generation through a speech tokenizer, CVPR 2025; 3B, 7B and 72B checkpoints exist and only the small ones fit.
- **Good at:** Emotion-aware speech output alongside image understanding.
- **Weak at:** Little tooling beyond the research repo, no quantised build seen and very low download counts.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Emova-ollm/emova-qwen-2-5-3b-hf) · [Repo](https://github.com/emova-ollm/EMOVA)
- **Family** (as declared on Hugging Face): fine-tuned from [Emova-ollm/Qwen2.5-3B-Instruct_add_speech_token_4096_nostrip](https://huggingface.co/Emova-ollm/Qwen2.5-3B-Instruct_add_speech_token_4096_nostrip)
- **Popularity:** 81 GitHub stars · 5 Hugging Face likes · 91 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Given the omni-modal (i.e., textual, visual and speech) inputs, EMOVA can generate both textual and speech responses with vivid emotional controls by utilizing the speech decoder together with a style encoder.” [source](https://huggingface.co/Emova-ollm/emova-qwen-2-5-3b-hf)

### Mini-Omni2

**neural-model** · by gpt-omni (Tsinghua and collaborators) · about 0.5B language model plus Whisper-small and CLIP encoders params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2024-10 · stale

- **What it does:** Small omni model that takes images, speech and text and answers by voice in real time, with an interruption mechanism described in the repo; weights are about 3.6 GB.
- **Good at:** Tiny and permissively licensed; a fine base for experiments.
- **Weak at:** Dormant since early 2025; setup issues (audio devices, Mac support, crashes on start) dominate its tracker.
- **Research note (no link, unverified):** Open issues ask whether it works on Mac and report intermittent real-time dialogue problems.
- **Links:** [Hugging Face](https://huggingface.co/gpt-omni/mini-omni2) · [Repo](https://github.com/gpt-omni/mini-omni2)
- **Popularity:** 1,940 GitHub stars · 292 Hugging Face likes · 132 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/gpt-omni/mini-omni2/issues/43) · [2](https://github.com/gpt-omni/mini-omni2/issues/4) · [3](https://github.com/gpt-omni/mini-omni2/issues/22)

### MiniCPM-o 2.6

**neural-model** · by OpenBMB · 8.7B params · needs about 7 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-01 · superseded

- **What it does:** Earlier 8B omni model with vision, streaming audio and speech output; Q4_K_M GGUF about 4.7 GB plus a 1 GB projector.
- **Good at:** Still widely mirrored and quantised; solid for image plus voice tasks.
- **Weak at:** Superseded by 4.5 and lacks its full-duplex mode.
- **What people say:** An older issue on the OpenBMB repo is titled as the F16 GGUF quality being worse than the online demo; the same repo's most-commented thread asks for Ollama support.
- **Links:** [Hugging Face](https://huggingface.co/openbmb/MiniCPM-o-2_6)
- **Discussion:** [1](https://github.com/OpenBMB/MiniCPM-V/issues/447)
- **Popularity:** 1,300 Hugging Face likes · 43,279 recent downloads · licence on record: apache-2.0

## Where to watch

- Qwen, OpenBMB, Liquid AI and Google DeepMind model pages
- ggml-org GGUF repos and llama.cpp multimodal releases
- r/LocalLLaMA omni threads
- inclusionAI (Ming) and NVIDIA Nemotron omni releases
