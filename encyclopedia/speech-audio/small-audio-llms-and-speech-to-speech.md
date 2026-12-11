# Small audio LLMs and speech-to-speech

*Family: [Speech & audio](README.md) · 30 entries · maturity: moving-fast · researched 2026-12-02*

Language models that take speech or audio in directly (and often talk back) without a separate transcription and voice-synthesis chain, small enough to run on one consumer GPU, a laptop or a phone.

**Uses:** local voice assistant with no cloud round trip; full-duplex phone-call style agents that can be interrupted; on-device spoken question answering and translation; voice front end for home automation or robots; spoken tool calling

## State of play

Three shapes now coexist. First, native speech-in text-out models (Voxtral Mini, Phi-4-multimodal, Gemma 4 E2B/E4B, Ultravox) that listen well but answer in text. Second, end-to-end speech-in speech-out models (LFM3-Audio and LFM2.5-Audio, Qwen2.5-Omni, MiniCPM-o 4.5, Ming 3.0 Audio Tiny, Step-Audio 2 mini). Third, full-duplex models that listen and speak at the same time (Moshi, PersonaPlex, Haru-4B, Sophon-Realtime-4B). Liquid AI's 1.5B to 2B models are the only ones that practically fit a phone or a CPU-only box; most full-duplex models still want a 12 GB GPU or more and are research bases rather than assistants. Practitioners keep reporting that the pipeline approach (VAD, ASR, small LLM, TTS, glued by Pipecat, LiveKit Agents or Hugging Face speech-to-speech) is still more controllable than any single model, while the end-to-end models win on latency. The llama.cpp ecosystem is catching up through dedicated audio runners and the audio.cpp engine, which now runs LFM, PersonaPlex, Ming and several others from GGUF. Anything at Qwen3-Omni-30B-A3B size or above, and 24 GB-class models such as Fun-Audio-Chat-8B, is out of scope here.

## What's still missing

No small (under 16 GB) full-duplex model is both capable and ready to use as a local assistant: the 4B duplex models are research bases, and PersonaPlex only has three prompt modes. Open speech-to-speech models with real tool calling and a proper streaming runtime under 8 GB are still missing.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [audio.cpp](#audiocpp) | library | ? | ? | cpu, nvidia, amd, apple, browser, npu | see repo (model weights keep their own licences) | active |
| [Fun-Audio-Chat-8B (bf16)](#fun-audio-chat-8b-bf16) | neural-model | 19 GB | 32 GB class | nvidia | Apache-2.0 | active |
| [Gemma 4 E2B / E4B (audio input)](#gemma-4-e2b--e4b-audio-input) | neural-model | 3.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | active |
| [GLM-4-Voice-9B (bf16)](#glm-4-voice-9b-bf16) | neural-model | 20 GB | 32 GB class | nvidia | GLM-4 licence (see repo) | maintained |
| [Haru-4B](#haru-4b) | neural-model | 12 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [Hugging Face speech-to-speech](#hugging-face-speech-to-speech) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 | active |
| [Kimi-Audio-7B-Instruct (bf16)](#kimi-audio-7b-instruct-bf16) | neural-model | 20 GB | 32 GB class | nvidia | MIT | active |
| [LFM2.5-Audio-1.5B](#lfm25-audio-15b) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | LFM Open License v1.0 (custom) | maintained |
| [LFM3-Audio-2B](#lfm3-audio-2b) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | LFM Open License v1.0 (custom, check terms for commercial use) | active |
| [LiveKit Agents](#livekit-agents) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 | active |
| [Ming 3.0 Audio Tiny](#ming-30-audio-tiny) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | MIT | active |
| [MiniCPM-o 4.5](#minicpm-o-45) | neural-model | 7 GB | ≤16 GB | nvidia, apple, cpu, phone | Apache-2.0 | active |
| [Moshi (Moshiko / Moshika)](#moshi-moshiko--moshika) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | CC-BY-4.0 weights, Apache-2.0 code | maintained |
| [PersonaPlex-7B-v1](#personaplex-7b-v1) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | NVIDIA open model licence (gated model card); code MIT | active |
| [Phi-4-multimodal-instruct](#phi-4-multimodal-instruct) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [Pipecat](#pipecat) | library | ? | ? | cpu, nvidia, apple | BSD-2-Clause | active |
| [Qwen2.5-Omni (3B and 7B)](#qwen25-omni-3b-and-7b) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | 7B Apache-2.0; 3B Qwen Research licence (non-commercial) | maintained |
| [Sophon-Realtime-4B-Flash](#sophon-realtime-4b-flash) | neural-model | 16 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [Step-Audio 2 mini](#step-audio-2-mini) | neural-model | 20 GB | 32 GB class | nvidia | Apache-2.0 | maintained |
| [Step-Audio-2-mini (bf16)](#step-audio-2-mini-bf16) | neural-model | 17 GB | 32 GB class | nvidia | Apache-2.0 | active |
| [Step-Audio-R1 (33B, 4-bit estimate)](#step-audio-r1-33b-4-bit-estimate) | neural-model | 21 GB | 32 GB class | nvidia | Apache-2.0 | active |
| [Ultravox v0.5 (Llama-3.2-1B)](#ultravox-v05-llama-32-1b) | neural-model | 3 GB | ≤16 GB | nvidia, cpu, apple | MIT | maintained |
| [Voxtral Mini 3B](#voxtral-mini-3b) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [Gemma 3n E2B / E4B](#gemma-3n-e2b--e4b) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple, phone | Gemma terms | superseded |
| [GLM-4-Voice-9B](#glm-4-voice-9b) | neural-model | 8 GB | ≤16 GB | nvidia | GLM-4 licence (repo Apache-2.0) | stale |
| [Hertz-dev](#hertz-dev) | neural-model | ? | ? | nvidia | Apache-2.0 | stale |
| [Kimi-Audio-7B-Instruct](#kimi-audio-7b-instruct) | neural-model | 23.4 GB | 32 GB class | nvidia | MIT | stale |
| [LLaMA-Omni (Llama-3.1-8B-Omni, bf16)](#llama-omni-llama-31-8b-omni-bf16) | neural-model | 18 GB | 32 GB class | nvidia | other (see repo) | stale |
| [LLaMA-Omni / LLaMA-Omni2](#llama-omni--llama-omni2) | neural-model | 2 GB | ≤16 GB | nvidia | Apache-2.0 for the original code; check each LLaMA-Omni2 card | stale |
| [Mini-Omni2](#mini-omni2) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | stale |

## Entries

### audio.cpp

**library** · by community (0xShug0) · memory need unknown · runs on cpu, nvidia, amd, apple, browser, npu · licence: see repo (model weights keep their own licences) · released 2026-06 · active

- **What it does:** A pure C++ ggml engine and server that runs 160 audio model families from GGUF, including LFM2.5 and LFM3 audio, PersonaPlex, Ming 3.0 Audio Tiny, SAMSONE and d1-Omni, over CUDA, ROCm, Vulkan, Metal, WebGPU and CPU.
- **Good at:** One native runtime instead of dozens of Python environments, quantized packages, a WebUI with arena, OpenAI-style endpoints, very fast release cadence.
- **Weak at:** Several families are community-contributed or marked experimental; quality parity depends on the model; some need an upstream source checkout.
- **What people say:** The feature-tracker thread is full of praise for replacing juggling TTS and music tools through separate Python or ComfyUI setups, plus requests for restoration models and a Whisper check pass. Issues show active bug fixing around Higgs voice cloning and browser audio upload formats.
- **Links:** [Hugging Face](https://huggingface.co/audio-cpp/audio.cpp-gguf) · [Repo](https://github.com/0xShug0/audio.cpp)
- **Family** (as declared on Hugging Face): quantized from [ACE-Step 1.5 (Turbo / SFT / Base + 5Hz LM)](../generation-video-music-sound/song-generation-with-vocals.md#ace-step-15-turbo--sft--base--5hz-lm)
- **Discussion:** [1](https://github.com/0xShug0/audio.cpp/issues/484)
- **Popularity:** 4,562 GitHub stars · 337 Hugging Face likes · 10,246,465 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49820311) · [2](https://news.ycombinator.com/item?id=48983487) · [3](https://github.com/0xShug0/audio.cpp/issues/471)

### Fun-Audio-Chat-8B (bf16)

**neural-model** · by FunAudioLLM (Alibaba Tongyi) · 9.5B params · needs about 19 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** Voice-chat model handling speech understanding and spoken replies end to end.
- **Good at:** Permissive licence for a speech-to-speech chat model.
- **Weak at:** Young release, small community.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/FunAudioLLM/Fun-Audio-Chat-8B)
- **Popularity:** 184 Hugging Face likes · 2,064 recent downloads · licence on record: apache-2.0

### Gemma 4 E2B / E4B (audio input)

**neural-model** · by Google DeepMind · 2.3B / 4.5B effective (5.1B / 8B with embeddings) params · needs about 3.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** General small multimodal LLMs with a roughly 300M-parameter audio encoder, so they accept speech and sound clips (plus images) and answer in text. The 12B Unified variant also takes audio.
- **Good at:** Broad everyday ability plus audio understanding in a model that runs on phones and laptops with good tooling (llama.cpp, MLX, ExecuTorch).
- **Weak at:** Text-out only: no speech output. Small variants are weak at structured JSON with numbers.
- **What people say:** Model-page threads praise it but report hallucinated numbers when parsing JSON and weak structured output at E2B size. Show HN posts show people fine-tuning it with audio on Apple Silicon and using it as an on-device first line with a cloud fallback.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-4-E2B-it) · [Home](https://huggingface.co/google/gemma-4-E4B-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-4-E2B](https://huggingface.co/google/gemma-4-E2B); others here built on it: [Miril-DroneVLM-2B-2](../robotics-games-simulation/embodied-reasoning-drone-and-driving-scene-vlms-robobrain-rynnbrain-ua.md#miril-dronevlm-2b-2), [Gemma-SEA-LION-Guard v2 (E2B / E4B / 31B)](../agents-safety/safety-and-content-moderation-guards.md#gemma-sea-lion-guard-v2-e2b--e4b--31b), [LiteRT-LM](../ecosystems-hubs-catalogs/browser-runtimes-webllm-transformers-js-litert-lm.md#litert-lm), [Gemma4-BLIP3o-Captioner (5B, 8B)](../vision/image-captioning.md#gemma4-blip3o-captioner-5b-8b)
- **Discussion:** [1](https://huggingface.co/google/gemma-4-E2B-it/discussions/47) · [2](https://news.ycombinator.com/item?id=47680309)
- **Popularity:** 1,169 Hugging Face likes · 2,482,251 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49329901) · [2](https://news.ycombinator.com/item?id=49017798) · [3](https://news.ycombinator.com/item?id=48816443)

### GLM-4-Voice-9B (bf16)

**neural-model** · by Zhipu AI (zai-org) · 9.5B params · needs about 20 GB of memory (estimate) · runs on nvidia · licence: GLM-4 licence (see repo) · released 2024-10 · maintained

- **What it does:** End-to-end Chinese/English spoken chatbot: speech tokens in, speech tokens out, with emotion and speed control.
- **Good at:** Low-latency spoken dialogue in Chinese and English.
- **Weak at:** Two extra components (tokenizer, decoder) to host; heavy for 24 GB with long context.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/glm-4-voice-9b)
- **Popularity:** 124 Hugging Face likes · 3,426 recent downloads

### Haru-4B

**neural-model** · by higurashi-ai · 4B params · needs about 12 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A full-duplex spoken dialogue base model that runs at 7.5 frames per second, summing user audio, its own text and its own audio latent into one language-model position and producing a continuous 64-dimension audio frame in a single step. A text card sets the character and a reference clip sets the voice.
- **Good at:** Fast multilingual duplex dialogue (nine languages), no discrete audio tokens, MLX and PyTorch implementations and a vLLM-Omni plugin.
- **Weak at:** Released as a research base model: answers can be off-topic, and it just misses a 12 GB card without optimisation.
- **What people say:** One user on a 4070 Super with 12 GB saw it spill into system RAM and become unusable, while another reported about 300 ms latency on a 3060 12 GB and a third said Triton codec and linear-attention kernels fixed latency. A Chinese-language issue calls it poor in testing, with replies that miss the question.
- **Links:** [Hugging Face](https://huggingface.co/higurashi-ai/Haru-4B) · [Repo](https://github.com/higurashi-ai/Haru) · [Home](https://blog.higurashi.ai/melte/haru4b/)
- **Discussion:** [1](https://huggingface.co/higurashi-ai/Haru-4B/discussions/3) · [2](https://github.com/higurashi-ai/Haru/issues/6) · [3](https://news.ycombinator.com/item?id=50576999)
- **Popularity:** 943 GitHub stars · 1,181 Hugging Face likes · 14,534 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/higurashi-ai/Haru/issues/7)

### Hugging Face speech-to-speech

**library** · by Hugging Face · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-08 · active

- **What it does:** A modular open pipeline (voice activity detection, speech recognition, a language model and speech synthesis) with swappable models and an OpenAI-realtime-style API, for building voice agents with fully local models.
- **Good at:** Easy to swap components and run entirely locally; good reference for the cascaded approach.
- **Weak at:** Early versions produced choppy audio on slower GPUs and had Mac MPS install problems; AMD support was a long-standing request.
- **What people say:** Issues report choppy playback on GPUs that cannot keep ahead of the speech model (the maintainer suggested a smaller TTS or a larger play step), plus Mac MPS install failures after fresh clones.
- **Links:** [Repo](https://github.com/huggingface/speech-to-speech)
- **Discussion:** [1](https://github.com/huggingface/speech-to-speech/issues/24) · [2](https://github.com/huggingface/speech-to-speech/issues/33)
- **Popularity:** 13,933 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A low-latency voice agent built from open models that runs entirely on your computer.” [source](https://github.com/huggingface/speech-to-speech)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This pipeline runs in production as the conversation backend for thousands of Reachy Mini robots.” [source](https://github.com/huggingface/speech-to-speech)
- **Discussions that name it:** [1](https://github.com/huggingface/speech-to-speech/pull/671) · [2](https://github.com/huggingface/speech-to-speech/issues/26)

### Kimi-Audio-7B-Instruct (bf16)

**neural-model** · by Moonshot AI · 9.8B params · needs about 20 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-04 · active

- **What it does:** Open audio foundation model that takes speech/audio in and returns text or speech, covering ASR, audio QA, captioning and spoken conversation.
- **Good at:** One model for recognition, audio understanding and spoken chat.
- **Weak at:** Needs a CUDA-style stack; little quantised or Apple support.
- **What people say:** Users ask for example prompts for audio question answering, captioning, emotion recognition and sound classification. One thread reports that long (about a minute) spoken output ignores the start of the text and the style controls. Others ask which languages are supported and what the Whisper encoder weights in the repo are for.
- **Links:** [Hugging Face](https://huggingface.co/moonshotai/Kimi-Audio-7B-Instruct)
- **Discussion:** [1](https://huggingface.co/moonshotai/Kimi-Audio-7B-Instruct/discussions/3) · [2](https://huggingface.co/moonshotai/Kimi-Audio-7B-Instruct/discussions/2) · [3](https://huggingface.co/moonshotai/Kimi-Audio-7B-Instruct/discussions/12) · [4](https://huggingface.co/moonshotai/Kimi-Audio-7B-Instruct/discussions/11)
- **Popularity:** 422 Hugging Face likes · 7,893 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “Universal Capabilities: Handles diverse tasks like speech recognition (ASR), audio question answering (AQA), audio captioning (AAC), speech emotion recognition (SER), sound event/scene classification (SEC/ASC) and end-to-end speech conversation.” [source](https://huggingface.co/moonshotai/Kimi-Audio-7B-Instruct)

### LFM2.5-Audio-1.5B

**neural-model** · by Liquid AI · 1.5B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: LFM Open License v1.0 (custom) · released 2025-12 · maintained

- **What it does:** End-to-end speech and text model: a FastConformer audio encoder, a 1.2B LFM backbone and a small detokenizer. It does interleaved speech-in speech-out chat and, in sequential mode, ASR and TTS. A Japanese variant exists.
- **Good at:** Tiny footprint with GGUF builds for CPU; real-time conversational loop; one model instead of ASR plus TTS plus LLM.
- **Weak at:** Small backbone limits reasoning and knowledge; limited languages (English and Japanese in the runners); llama.cpp support goes through dedicated audio runners rather than the generic multimodal path.
- **What people say:** The llama.cpp pull request adding its audio CLI and server shows linker errors and a CUDA out-of-memory report during testing, so expect rough edges. Users on the model page mostly ask about language coverage (for example Indonesian) and fine-tuning.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B) · [Repo](https://github.com/Liquid4All/liquid-audio) · [Home](https://docs.liquid.ai/lfm/models/lfm25-audio-1.5b)
- **Family** (as declared on Hugging Face): fine-tuned from [LiquidAI/LFM2-1.2B](https://huggingface.co/LiquidAI/LFM2-1.2B); superseded by [LFM3-Audio-2B](../how-people-use-them-app-level-categories/meeting-transcription-and-notes-apps-diarization-plus-asr-plus-summary.md#lfm3-audio-2b)
- **Discussion:** [1](https://github.com/ggml-org/llama.cpp/pull/18641) · [2](https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B/discussions/10)
- **Popularity:** 607 GitHub stars · 470 Hugging Face likes · 1,321 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “LFM2.5-Audio is an end-to-end multimodal speech and text language model, and as such does not require separate ASR and TTS components.” “Our model consists of a pretrained LFM2.5 model as its multimodal backbone, along with a FastConformer based audio encoder to handle continuous audio inputs, and an RQ-transformer generating discrete tokens coupled with a lightweight audio detokenizer for audio output.” [source](https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Sequential generation is suited for non-conversational tasks such as ASR or TTS, and allows the model to switch generated modality on the fly.” [source](https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B)

### LFM3-Audio-2B

**neural-model** · by Liquid AI · 2B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: LFM Open License v1.0 (custom, check terms for commercial use) · released 2026-09 · active

- **What it does:** A compact audio model that takes text or audio and answers with text, speech or both, with a causal audio encoder and a custom audio tokenizer so replies can stream. It transcribes, synthesises and translates speech and answers questions about recordings.
- **Good at:** Low-latency voice chat on laptops and edge devices, speech recognition, synthesis and translation in one model, turning spoken requests into tool calls, 18 speech languages.
- **Weak at:** Voice chat is English only at launch; very new, so third-party runtimes (including audio.cpp's, marked experimental) are still catching up; long recordings are better handled by transcribing first.
- **What people say:** On the launch thread people asked whether to feed an hour-long recording straight to the audio model or transcribe first and summarise with the text model, and noted the live mode restarts its text window about every 30 seconds. The Liquid engineer in the thread pitched it as a specialised local model rather than a general chatbot.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM3-Audio-2B) · [Repo](https://github.com/Liquid4All/liquid-audio) · [Home](https://www.liquid.ai/blog/lfm3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50262229)
- **Popularity:** 607 GitHub stars · 263 Hugging Face likes · 16,855 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “Voice chat: ask questions aloud and receive streaming replies in text and speech.” “Multilingual speech: transcribe, synthesize, and translate speech across 18 languages.” [source](https://huggingface.co/LiquidAI/LFM3-Audio-2B)

### LiveKit Agents

**library** · by LiveKit · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024 · active

- **What it does:** An open framework for realtime voice and video agents over WebRTC with plugin slots for local speech recognition, LLMs and speech synthesis.
- **Good at:** Production-grade transport, turn detection and telephony pieces; Apache licence.
- **Weak at:** Plugin-heavy and cloud-oriented by default; local-only setups need assembly.
- **What people say:** Hacker News commenters point to LiveKit as the easy way to get the hard realtime parts when wrapping a local speech model in a phone-friendly app.
- **Links:** [Repo](https://github.com/livekit/agents)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47258801)
- **Popularity:** 15,450 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50732019) · [2](https://news.ycombinator.com/item?id=49975844) · [3](https://news.ycombinator.com/item?id=47243605) · [4](https://news.ycombinator.com/item?id=47225169) · [5](https://github.com/livekit/agents/pull/5050) · [6](https://github.com/livekit/agents/pull/6340)

### Ming 3.0 Audio Tiny

**neural-model** · by inclusionAI (Ant Group) · 8.9B total (mixture of experts) params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2026-09 · active

- **What it does:** A Whisper encoder, a hybrid mixture-of-experts thinker that writes text, and a separate continuous-latent talker with an audio VAE that speaks it. It does transcription, audio understanding and speech with named voices and cloning in zh and en.
- **Good at:** Compact MoE with speech out and cloning, Q4_K GGUF through audio.cpp with no Python runtime.
- **Weak at:** Offline sessions only in audio.cpp (no streaming), and only Chinese and English.
- **What people say:** It appears mainly in the audio.cpp release notes and model docs.
- **Links:** [Hugging Face](https://huggingface.co/inclusionAI/Ming-3.0-audio-tiny) · [Repo](https://github.com/inclusionAI/Ming-3.0-audio-flash)
- **Discussion:** [1](https://github.com/0xShug0/audio.cpp/issues/484)
- **Popularity:** 91 GitHub stars · 65 Hugging Face likes · 3,178 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Ming-3.0-audio-tiny combines an audio encoder and projector with a compact Mixture-of-Experts language backbone.” [source](https://huggingface.co/inclusionAI/Ming-3.0-audio-tiny)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Complex speech recognition: Handles Chinese and English speech, dialects, accents, noisy environments, and multi-speaker recordings.” [source](https://huggingface.co/inclusionAI/Ming-3.0-audio-tiny)

### MiniCPM-o 4.5

**neural-model** · by OpenBMB · 9.4B params · needs about 7 GB of memory (estimate) · runs on nvidia, apple, cpu, phone · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** An omni model for on-device streaming: video, audio and text in, text and speech out, with GGUF and AWQ builds and llama.cpp support through the MiniCPM-V repo.
- **Good at:** Full-duplex-style streaming omni on local hardware, a very active repo, quantized builds.
- **Weak at:** Streaming chat path had bugs (needed sampling flags), and users report cut-off TTS; heavier than the 1 to 4B options.
- **What people say:** Early model-page comments say the effect is quite good, while issues report chat(stream=True) breaking unless sampling is enabled and speech cutting off mid-sentence.
- **Links:** [Hugging Face](https://huggingface.co/openbmb/MiniCPM-o-4_5) · [Repo](https://github.com/OpenBMB/MiniCPM-V)
- **Discussion:** [1](https://huggingface.co/openbmb/MiniCPM-o-4_5/discussions/13) · [2](https://huggingface.co/openbmb/MiniCPM-o-4_5/discussions/17)
- **Popularity:** 27,226 GitHub stars · 1,206 Hugging Face likes · 170,453 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/OpenBMB/MiniCPM-V/issues/97) · [2](https://github.com/OpenBMB/MiniCPM-V/issues/16) · [3](https://github.com/OpenBMB/MiniCPM-V/issues/447) · [4](https://github.com/OpenBMB/MiniCPM-V/issues/848)

### Moshi (Moshiko / Moshika)

**neural-model** · by Kyutai · 7.7B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: CC-BY-4.0 weights, Apache-2.0 code · released 2024-09 · maintained

- **What it does:** The original open full-duplex speech-text model: it listens and speaks at once through the Mimi streaming codec, with about 200 ms practical latency. Moshiko and Moshika are the male and female voice variants; int8 and 4-bit builds exist for candle and MLX.
- **Good at:** True full-duplex behaviour, very low latency, runs on a 4-bit Mac or an Nvidia card, small well-documented Rust and PyTorch and MLX codebases.
- **Weak at:** Weak reasoning and factual knowledge for a 7B, a fixed persona, English only, and it can ramble or loop.
- **What people say:** On launch people were impressed by the instant replies but reported filler answers, loops and an unhinged persona, and some doubted the public weights matched the demo. GitHub issues show the Mac web UI path is fiddly: the microphone meters move but no audio comes back until a working install recipe is followed.
- **Links:** [Hugging Face](https://huggingface.co/kyutai/moshiko-pytorch-bf16) · [Repo](https://github.com/kyutai-labs/moshi) · [Paper](https://arxiv.org/pdf/2505.15670v4)
- **Family** (as declared on Hugging Face): others here built on it: [PersonaPlex-7B-v1](../speech-audio/small-audio-llms-and-speech-to-speech.md#personaplex-7b-v1)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41581480) · [2](https://github.com/kyutai-labs/moshi/issues/75)
- **Popularity:** 11,637 GitHub stars · 269 Hugging Face likes · 342,537 recent downloads · licence on record: cc-by-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Starting from a text language model backbone, Moshi generates speech as tokens from the residual quantizer of a neural audio codec, while modeling separately its own speech and that of the user into parallel streams.” [source](https://huggingface.co/kyutai/moshiko-pytorch-bf16)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model can be used as a conversational agent for casual conversations, basic facts and advice (e.g. recipes, trivia), roleplay, etc.” [source](https://huggingface.co/kyutai/moshiko-pytorch-bf16)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “This model is for research only and we do not recommend it for providing advices or to perform any professionnal duty.” [source](https://huggingface.co/kyutai/moshiko-pytorch-bf16)
- **Discussions that name it:** [1](https://github.com/kyutai-labs/moshi/issues/86)

### PersonaPlex-7B-v1

**neural-model** · by NVIDIA · 7B (8.4B with audio parts) params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: NVIDIA open model licence (gated model card); code MIT · released 2025-12 · active

- **What it does:** A Moshi-based full-duplex speech model with a hybrid prompt: a text prompt sets the role and a short audio clip sets the voice. 4-bit MLX and Q4 GGUF community builds exist, and audio.cpp can run the GGUF.
- **Good at:** Persona and voice control on top of a duplex model, natural turn-taking, an active repo with many forks adding tools and Mac support.
- **Weak at:** Only three prompt modes in practice (assistant, customer support, chit-chat); reactive rather than speaking first; the bf16 build needs about 17 GB, and choppy audio is common on GPUs that cannot keep up in real time.
- **What people say:** A GitHub thread shows 12 to 16 GB cards struggling: CPU offload crashes, and choppy audio on a DGX Spark and an RTX 5070. NVIDIA staff said the model cannot be steered into custom modes such as reading a text aloud. A Hacker News user noted the Swift Mac port only handles a wav file, not live conversation.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/personaplex-7b-v1) · [Repo](https://github.com/NVIDIA/personaplex) · [Paper](https://arxiv.org/html/2602.06053v1) · [Home](https://research.nvidia.com/labs/adlr/personaplex)
- **Family** (as declared on Hugging Face): fine-tuned from [Moshi (Moshiko / Moshika)](../speech-audio/small-audio-llms-and-speech-to-speech.md#moshi-moshiko--moshika)
- **Discussion:** [1](https://github.com/NVIDIA/personaplex/issues/10) · [2](https://github.com/NVIDIA/personaplex/issues/3) · [3](https://huggingface.co/nvidia/personaplex-7b-v1/discussions/20) · [4](https://news.ycombinator.com/item?id=47258801)
- **Popularity:** 12,411 GitHub stars · 3,040 Hugging Face likes · 326,298 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “PersonaPlex is a real-time, full-duplex speech-to-speech conversational model that enables persona control through text-based role prompts and audio-based voice conditioning.” [source](https://github.com/NVIDIA/personaplex)
- **Discussions that name it:** [1](https://github.com/NVIDIA/personaplex/issues/4) · [2](https://github.com/NVIDIA/personaplex/issues/55) · [3](https://github.com/NVIDIA/personaplex/issues/26)

### Phi-4-multimodal-instruct

**neural-model** · by Microsoft · 5.6B params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2025-02 · maintained

- **What it does:** A 5.6B text, vision and speech model with a LoRA speech adapter: speech recognition, translation, summarisation and spoken question answering, text out. ONNX and community GGUF builds exist.
- **Good at:** MIT licence, solid speech recognition and translation for its size, an ONNX path for edge runtimes.
- **Weak at:** No speech output; integration is fiddly (transformers version pinning, gibberish output reports, multi-GPU training errors when the speech encoder is unfrozen).
- **What people say:** The model page is full of integration threads: version pins, HF-format conversion and garbage output on some setups, so people treat it as capable but finicky to deploy.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Phi-4-multimodal-instruct)
- **Discussion:** [1](https://huggingface.co/microsoft/Phi-4-multimodal-instruct/discussions/68) · [2](https://huggingface.co/microsoft/Phi-4-multimodal-instruct/discussions/63)
- **Popularity:** 1,618 Hugging Face likes · 74,720 recent downloads · licence on record: mit

### Pipecat

**library** · by Daily and community · memory need unknown · runs on cpu, nvidia, apple · licence: BSD-2-Clause · released 2024 · active

- **What it does:** An open Python framework for real-time voice agents: it connects transports, voice activity detection, turn detection, speech recognition, an LLM and speech synthesis, with local-model backends available.
- **Good at:** The de facto glue layer for cascaded local voice agents, with many integrations and a debugger ecosystem.
- **Weak at:** It is plumbing; latency and quality come from the models you plug in.
- **What people say:** Show HN posts keep building on it, for example an open-source voice dictation tool, a real-time debugger called Whisker and a Go port named Jargo, which shows it is the reference stack others copy.
- **Links:** [Repo](https://github.com/pipecat-ai/pipecat)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46264158) · [2](https://news.ycombinator.com/item?id=45017314) · [3](https://news.ycombinator.com/item?id=49047201)
- **Popularity:** 17,570 GitHub stars · licence on record: BSD-2-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Pipecat is an open-source Python framework for building real-time voice and multimodal conversational agents.” [source](https://github.com/pipecat-ai/pipecat)
- **Discussions that name it:** [1](https://github.com/pipecat-ai/pipecat/pull/3621) · [2](https://github.com/pipecat-ai/pipecat/pull/2356)

### Qwen2.5-Omni (3B and 7B)

**neural-model** · by Alibaba Qwen · 3B / 7B (5.5B / 10.7B with talker) params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: 7B Apache-2.0; 3B Qwen Research licence (non-commercial) · released 2025-03 · maintained

- **What it does:** A thinker-talker model that takes text, audio, images and video and answers in text and streamed speech. The 3B GGUF at 4-bit is the practical small variant; AWQ and unsloth GGUF builds of the 7B also exist.
- **Good at:** One model for audio understanding, voice chat and video-with-sound; widely supported in GGUF; a good Apache base for fine-tuning.
- **Weak at:** Two stock voices; video input eats memory fast; speech replies take seconds on laptops; superseded by the Qwen3-Omni line (too large for this catalog).
- **What people say:** A Mac thread reports an M2 Max with 32 GB runs it only with nothing else open, an M1 Max with 64 GB took about 2.5 seconds to start talking, and a 15-second video can need around 90 GB. Other issues complain about ASR numbers not being reproducible and about serving one batch per 40 GB card in vLLM.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen2.5-Omni-7B) · [Repo](https://github.com/QwenLM/Qwen2.5-Omni)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen2.5-Omni-7B/discussions/30) · [2](https://github.com/QwenLM/Qwen2.5-Omni/issues/211)
- **Popularity:** 4,104 GitHub stars · 1,973 Hugging Face likes · 190,310 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Qwen2.5-Omni is an end-to-end multimodal model designed to perceive diverse modalities, including text, images, audio, and video, while simultaneously generating text and natural speech responses in a streaming manner.” [source](https://huggingface.co/Qwen/Qwen2.5-Omni-7B)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44008675) · [2](https://news.ycombinator.com/item?id=44007313) · [3](https://github.com/QwenLM/Qwen2.5-Omni/issues/79) · [4](https://github.com/QwenLM/Qwen2.5-Omni/issues/171)

### Sophon-Realtime-4B-Flash

**neural-model** · by adventists-ai · 4B params · needs about 16 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A full-duplex voice model with tag-based expressive speech and few-second voice cloning. It uses a compact talker of about 350M parameters that turns the reply straight into voice vectors. Ships with LoRA fine-tuning scripts, GGUF and MLX builds.
- **Good at:** Natural turn-taking with a short time to first audio, voice cloning, expressive tags, easy fine-tuning (about 12 GB for LoRA).
- **Weak at:** Borderline for this catalog: about 21 GB on an Nvidia card, or a Mac with 16 GB or more; best in Chinese and English only. Comparisons against rival models in the card are the author's own.
- **What people say:** Only a fresh Show HN post exists so far, with no discussion yet, so there is no independent field report; the quality claims come from the authors' own comparison write-up.
- **Links:** [Hugging Face](https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash) · [Repo](https://github.com/adventists-ai/sophon-realtime)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50687806)
- **Popularity:** 691 GitHub stars · 66 Hugging Face likes · 1,623 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Speech only: the 4B brain has no vision.” [source](https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash)

### Step-Audio 2 mini

**neural-model** · by StepFun · 8.3B params · needs about 20 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** An end-to-end audio model for speech understanding and spoken conversation with tool calling and a thinking variant. Footprint is unclear: bf16 is about 17 GB and no widely used quantized build was found.
- **Good at:** Open Apache weights with audio understanding, speech conversation and tool use.
- **Weak at:** Borderline for a 16 GB limit without a maintained quant; vLLM serving and real-time chat code were open questions on the model page.
- **What people say:** Model-page threads ask about vLLM support, real-time chat code and the audio codec, indicating interest but a thin local tooling story.
- **Links:** [Hugging Face](https://huggingface.co/stepfun-ai/Step-Audio-2-mini) · [Repo](https://github.com/stepfun-ai/Step-Audio2)
- **Discussion:** [1](https://huggingface.co/stepfun-ai/Step-Audio-2-mini/discussions/7) · [2](https://huggingface.co/stepfun-ai/Step-Audio-2-mini/discussions/11)
- **Popularity:** 1,531 GitHub stars · 274 Hugging Face likes · 2,872 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Step-Audio 2 is an end-to-end multi-modal large language model designed for industry-strength audio understanding and speech conversation, presented in the paper Step-Audio 2 Technical Report.” [source](https://huggingface.co/stepfun-ai/Step-Audio-2-mini)

### Step-Audio-2-mini (bf16)

**neural-model** · by StepFun · 8.3B params · needs about 17 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** Open end-to-end audio model for speech understanding and speech-to-speech conversation, with tool calling.
- **Good at:** Strong open licence; speech and paralinguistic understanding.
- **Weak at:** bf16 sits just above 16 GB; quantised paths are not mainstream.
- **What people say:** Users ask how the audio codec and token rate work, whether common toolkits can fine-tune it or add languages such as Hindi, and whether it runs under vLLM or SGLang, which the authors point to the GitHub readme for. A question about real-time chat code is answered with a future release.
- **Links:** [Hugging Face](https://huggingface.co/stepfun-ai/Step-Audio-2-mini)
- **Discussion:** [1](https://huggingface.co/stepfun-ai/Step-Audio-2-mini/discussions/1) · [2](https://huggingface.co/stepfun-ai/Step-Audio-2-mini/discussions/9) · [3](https://huggingface.co/stepfun-ai/Step-Audio-2-mini/discussions/11) · [4](https://huggingface.co/stepfun-ai/Step-Audio-2-mini/discussions/7)
- **Popularity:** 274 Hugging Face likes · 2,872 recent downloads · licence on record: apache-2.0

### Step-Audio-R1 (33B, 4-bit estimate)

**neural-model** · by StepFun · 33.5B params · needs about 21 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** Audio reasoning model built on a 32B-class LLM that reasons over speech, sound and music before answering.
- **Good at:** Deliberate audio reasoning; open weights.
- **Weak at:** bf16 is ~67 GB.
- **What people say:** One thread reports a modeling file missing from the repo, which the user copied from the Step-Audio-2-mini repo. The same user reports running an NVFP4 quant on a single RTX 5090 with a custom vLLM image.
- **Links:** [Hugging Face](https://huggingface.co/stepfun-ai/Step-Audio-R1)
- **Discussion:** [1](https://huggingface.co/stepfun-ai/Step-Audio-R1/discussions/1)
- **Popularity:** 147 Hugging Face likes · 49 recent downloads · licence on record: apache-2.0

### Ultravox v0.5 (Llama-3.2-1B)

**neural-model** · by Fixie.ai · 1B LLM plus Whisper encoder (0.7B trainable) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2025-02 · maintained

- **What it does:** A projector that lets an existing Llama (1B, 8B and larger variants exist) consume speech directly, giving speech-in text-out chat without a separate ASR step. ONNX and GGUF builds of the 1B exist.
- **Good at:** Cheapest way to add voice input to a small LLM; MIT licence; first-token latency lower than ASR plus LLM.
- **Weak at:** Text out only (needs a separate TTS); the 1B backbone is weak; reports of date reasoning failures in agent use.
- **What people say:** A developer who built an appointment-booking agent reported that relative dates like next Wednesday confused it even with a date table in the prompt. Other issues are about vLLM compatibility after updates.
- **Links:** [Hugging Face](https://huggingface.co/fixie-ai/ultravox-v0_5-llama-3_2-1b) · [Repo](https://github.com/fixie-ai/ultravox)
- **Discussion:** [1](https://github.com/fixie-ai/ultravox/issues/279) · [2](https://github.com/fixie-ai/ultravox/issues/272)
- **Popularity:** 4,588 GitHub stars · 96 Hugging Face likes · 18,594 recent downloads · licence on record: mit

### Voxtral Mini 3B

**neural-model** · by Mistral AI · 3B (4.7B with encoder) params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** A speech-in text-out model that transcribes, translates and answers questions about audio up to tens of minutes long. GGUF, MLX and quantized Transformers builds exist; the later Voxtral Mini 4B Realtime is a streaming transcription model.
- **Good at:** Strong for its size at transcription plus audio Q&A in one prompt, long context, Apache licence.
- **Weak at:** Slips on noisy or mixed-language audio compared with Whisper large; vLLM serving is memory-hungry; the newer Voxtral 3 generation is closed.
- **What people say:** A model-page thread calls it surprisingly good for 3B but less robust than Whisper large-v3 on messy audio; a user got it under 5 GB with Transformers quantization after vLLM used far more. On Hacker News the closed Voxtral 3 release prompted people to point at Qwen ASR, Kokoro and Kyutai alternatives for local use.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Voxtral-Mini-3B-2507) · [Home](https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602)
- **Discussion:** [1](https://huggingface.co/mistralai/Voxtral-Mini-3B-2507/discussions/15) · [2](https://news.ycombinator.com/item?id=50168396)
- **Popularity:** 681 Hugging Face likes · 532,101 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49471856)

### Gemma 3n E2B / E4B

**neural-model** · by Google DeepMind · 5.4B / 7.9B (2B / 4B effective) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Gemma terms · released 2025-06 · superseded

- **What it does:** The first Gemma family with an audio encoder: speech recognition, translation and audio question answering on-device, with text output.
- **Good at:** Mobile-class audio understanding with wide quantization support (MLX 4/6/8-bit, GGUF).
- **Weak at:** Superseded by Gemma 4; text output only; Gemma licence rather than a standard open one.
- **Research note (no link, unverified):** Mostly used through MLX and Ollama quantizations; the active conversation has moved to Gemma 4.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-3n-E2B-it)
- **Family** (as declared on Hugging Face): fine-tuned from [Gemma 3n E2B / E4B](../vision/small-vision-language-models-image-chat.md#gemma-3n-e2b--e4b)
- **Popularity:** 339 Hugging Face likes · 26,351 recent downloads · licence on record: gemma

### GLM-4-Voice-9B

**neural-model** · by Zhipu AI (Z.ai) · 9B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: GLM-4 licence (repo Apache-2.0) · released 2024-10 · stale

- **What it does:** A Chinese-and-English end-to-end spoken chatbot with a 12.5 Hz speech tokenizer and a separate decoder. An int4 community build exists.
- **Good at:** Emotion and speaking-style control in Chinese and English; an early open speech-to-speech model.
- **Weak at:** Older, no active updates since late 2024, GPU only, two-model deployment.
- **What people say:** Mostly cited as an early reference; Kyutai released 'voice of reason' fine-tunes of it in 2026, showing researchers still use it as a base.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/glm-4-voice-9b) · [Repo](https://github.com/zai-org/GLM-4-Voice)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41581480)
- **Popularity:** 3,248 GitHub stars · 124 Hugging Face likes · 3,426 recent downloads · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “GLM-4-Voice can directly understand and generate Chinese and English speech, engage in real-time voice conversations, and change attributes such as emotion, intonation, speech rate, and dialect based on user instructions.” [source](https://huggingface.co/zai-org/glm-4-voice-9b)

### Hertz-dev

**neural-model** · by Standard Intelligence · about 8.5B params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024-11 · stale

- **What it does:** A base audio-to-audio model for full-duplex conversational audio: prompted with audio, it continues with audio. It does not know about text.
- **Good at:** Open Apache base for research on audio-native dialogue.
- **Weak at:** No text channel, so no reasoning or tool use; no updates since late 2024; footprint not verified.
- **What people say:** On Hacker News people confirmed it is an audio-in audio-out language model and that it cannot be used as a TTS because it knows nothing about text.
- **Links:** [Hugging Face](https://huggingface.co/si-pbc/hertz-dev)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42036995)
- **Popularity:** 215 Hugging Face likes · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Hertz-dev is an open-source, first-of-its-kind base model for full-duplex conversational audio.” [source](https://huggingface.co/si-pbc/hertz-dev)

### Kimi-Audio-7B-Instruct

**neural-model** · by Moonshot AI · 9.8B params · needs about 23.4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-04 · stale

- **What it does:** An audio foundation model for speech recognition, audio understanding and speech conversation built on a Qwen2.5-7B core. No widely used quantized build exists, so the practical footprint is unclear.
- **Good at:** MIT licence and broad audio task coverage.
- **Weak at:** Hard to fit in 16 GB without a maintained quant; repeated-output bugs; repo quiet since mid-2025.
- **What people say:** The most-commented GitHub issue asks how much memory is needed after failing on a single Titan X and even a 3090 in some attempts; others report repeated output and encoder loading errors.
- **Links:** [Hugging Face](https://huggingface.co/moonshotai/Kimi-Audio-7B-Instruct) · [Repo](https://github.com/MoonshotAI/Kimi-Audio)
- **Discussion:** [1](https://github.com/MoonshotAI/Kimi-Audio/issues/16)
- **Popularity:** 4,753 GitHub stars · 422 Hugging Face likes · 7,893 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Kimi-Audio is designed as a universal audio foundation model capable of handling a wide variety of audio processing tasks within a single unified framework.” “Novel Architecture: Employs a hybrid audio input (continuous acoustic + discrete semantic tokens) and an LLM core with parallel heads for text and audio token generation.” [source](https://huggingface.co/moonshotai/Kimi-Audio-7B-Instruct)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Universal Capabilities: Handles diverse tasks like speech recognition (ASR), audio question answering (AQA), audio captioning (AAC), speech emotion recognition (SER), sound event/scene classification (SEC/ASC) and end-to-end speech conversation.” [source](https://huggingface.co/moonshotai/Kimi-Audio-7B-Instruct)

### LLaMA-Omni (Llama-3.1-8B-Omni, bf16)

**neural-model** · by ICTNLP · 9.1B params · needs about 18 GB of memory (estimate) · runs on nvidia · licence: other (see repo) · released 2024-09 · stale

- **What it does:** Speech-interaction model on Llama 3.1 8B that streams text and speech responses from speech input.
- **Good at:** Early, simple low-latency speech-to-speech design.
- **Weak at:** Older; licence terms need checking before reuse.
- **What people say:** One commenter from late 2024 says the open speech models, including this one, were far from GPT-4o at the language-model level and lacked llama.cpp or Ollama support.
- **Links:** [Hugging Face](https://huggingface.co/ICTNLP/Llama-3.1-8B-Omni)
- **Family** (as declared on Hugging Face): fine-tuned from [Llama 3.1 8B Instruct](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#llama-31-8b-instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41748593)
- **Popularity:** 420 Hugging Face likes · 101 recent downloads · licence on record: other
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Our model is intended for academic research purposes only and may NOT be used for commercial purposes.” [source](https://huggingface.co/ICTNLP/Llama-3.1-8B-Omni)

### LLaMA-Omni / LLaMA-Omni2

**neural-model** · by ICT/CAS (ictnlp) · 0.5B to 7B (LLaMA-Omni2); 8B (original) params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 for the original code; check each LLaMA-Omni2 card · released 2025-04 · stale

- **What it does:** Low-latency speech-in speech-out models: the original on Llama 3.1 8B, and LLaMA-Omni2 on Qwen2.5 backbones from 0.5B to 7B including bilingual variants.
- **Good at:** Offers genuinely small sizes (0.5B and 1.5B) for research and fine-tuning.
- **Weak at:** Weights have almost no downloads, tooling is research-grade and licence statements on the model cards are blank.
- **What people say:** Mentioned as related work in the Moshi launch thread.
- **Links:** [Hugging Face](https://huggingface.co/ICTNLP/LLaMA-Omni2-0.5B) · [Repo](https://github.com/ictnlp/LLaMA-Omni)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41581480)
- **Popularity:** 3,145 GitHub stars · 8 Hugging Face likes · 37 recent downloads · licence on record: Apache-2.0

### Mini-Omni2

**neural-model** · by community (gpt-omni) · about 0.5B backbone params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2024-10 · stale

- **What it does:** A small speech-to-speech model that hears and talks while thinking, built on a Qwen2 0.5B backbone with Whisper-small input and SNAC output; a community GGUF conversion exists.
- **Good at:** Smallest open end-to-end speech chat model, MIT licence, runs on modest GPUs.
- **Weak at:** Quality and knowledge limited by the 0.5B backbone, no updates since late 2024.
- **What people say:** Named on the Moshi launch thread as one of the early peers alongside LLaMA-Omni.
- **Links:** [Hugging Face](https://huggingface.co/gpt-omni/mini-omni2) · [Repo](https://github.com/gpt-omni/mini-omni)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41581480)
- **Popularity:** 3,586 GitHub stars · 292 Hugging Face likes · 132 recent downloads · licence on record: mit
- **When not to use it, from the project's page** (picked by a model, not rewritten): “No, the model is only trained on English.” [source](https://huggingface.co/gpt-omni/mini-omni2)

## Where to watch

- Liquid AI (LFM3 family, liquid-audio repo)
- Kyutai (Moshi, delayed-streams-modeling)
- NVIDIA ADLR (PersonaPlex)
- audio.cpp releases and its Audio Model Architecture Atlas
- Hugging Face any-to-any and audio-text-to-text pipeline filters
- r/LocalLLaMA and Hacker News Show HN voice threads
- OpenMOSS, StepFun, Qwen, OpenBMB, inclusionAI
