# Local audio-model runtimes (audio.cpp GGUF bundles, acestep.cpp)

*Family: [Runtimes, tooling & serving](README.md) · 10 entries · maturity: moving-fast · researched 2026-12-10*

Run speech recognition, text-to-speech, voice conversion and music generation locally in lightweight C++ or ONNX runtimes instead of Python stacks.

**Uses:** offline transcription; local TTS and voice cloning; voice activity detection and diarisation; text-to-music on a consumer GPU; audio endpoints behind a local OpenAI-style API

## State of play

whisper.cpp is the long-standing C++ speech-to-text engine and sherpa-onnx covers ASR, TTS, VAD and diarisation across phones, SBCs and NPUs. In 2026 audio.cpp arrived as a ggml-based engine that claims a hundred-plus model families (TTS, ASR, VAD, voice conversion, separation, music) with its own GGUF bundles on Hugging Face, and acestep.cpp ported ACE-Step 1.5 music generation to ggml; KoboldCpp, llama-swap and Lemonade all route to them. Older ggml TTS ports like TTS.cpp have stalled. Open problems are that audio GGUFs are not interchangeable with llama.cpp or whisper.cpp files, CUDA is the only well-optimised backend, and model licences vary per family.

## What's still missing

No single audio runtime has a stable format and a clear licence matrix across families; audio.cpp is the closest but is young and CUDA-first.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [acestep.cpp](#acestepcpp) | library | 8 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT (ACE-Step weights belong to ACE Studio and StepFun) | active |
| [audio.cpp](#audiocpp) | library | 2 GB | ≤16 GB | cpu, nvidia, amd, apple, browser, npu | Apache-2.0 per KoboldCpp's list of bundled components; model weights keep their own licences (see the repo's model_licenses doc) | active |
| [faster-whisper](#faster-whisper) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [kokoro-onnx](#kokoro-onnx) | library | 0.5 GB | ≤16 GB | cpu, apple, nvidia | MIT | maintained |
| [Piper (piper1-gpl)](#piper-piper1-gpl) | library | 0.2 GB | ≤16 GB | cpu, phone | GPL-3.0 | maintained |
| [Qwen3-Omni-30B-A3B-Instruct (Q4_K_M GGUF)](#qwen3-omni-30b-a3b-instruct-q4_k_m-gguf) | neural-model | 21 GB | 32 GB class | nvidia, apple, cpu | Apache-2.0 | active |
| [sherpa-onnx](#sherpa-onnx) | library | 0.2 GB | ≤16 GB | cpu, phone, browser, npu, nvidia | Apache-2.0 | active |
| [vLLM-Omni](#vllm-omni) | library | ? | ? | nvidia | Apache-2.0 | active |
| [whisper.cpp](#whispercpp) | library | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser, npu | MIT | active |
| [TTS.cpp](#ttscpp) | library | 3 GB | ≤16 GB | cpu, apple | MIT (a binary with eSpeak NG enabled becomes GPL-3.0-or-later) | stale |

## Entries

### acestep.cpp

**library** · by community (ServeurpersoCom) · 0.6B to 4B LM plus a DiT params · needs about 8 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT (ACE-Step weights belong to ACE Studio and StepFun) · released 2026-02 · active

- **What it does:** Portable C++17 ggml server with browser UI for the ACE-Step 1.5 music generator: lyrics and a text prompt in, stereo 48 kHz MP3 or WAV out; the default Q8_0 set is about 4.2 GB for the 4B LM, 2.4 GB for the DiT and small text-encoder and VAE files.
- **Good at:** Runs music generation without Python on CUDA, Vulkan (AMD and Intel), Metal or CPU; loads models on first request so the server idles at zero VRAM.
- **Weak at:** The README gives no memory requirements; ROCm has no build script; some users get wrong audio codes in certain setups.
- **What people say:** Early threads include a patch to get it working on an old AMD MI50 through Vulkan and discussions about NVIDIA Jetson, showing people running it on unusual hardware.
- **Links:** [Hugging Face](https://huggingface.co/Serveurperso/ACE-Step-1.5-GGUF) · [Repo](https://github.com/ServeurpersoCom/acestep.cpp)
- **Family** (as declared on Hugging Face): quantized from [ACE-Step 1.5 (Turbo / SFT / Base + 5Hz LM)](../generation-video-music-sound/song-generation-with-vocals.md#ace-step-15-turbo--sft--base--5hz-lm)
- **Discussion:** [1](https://github.com/ServeurpersoCom/acestep.cpp/issues/3)
- **Popularity:** 469 GitHub stars · 113 Hugging Face likes · 1,608,835 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/ServeurpersoCom/acestep.cpp/issues/33) · [2](https://github.com/ServeurpersoCom/acestep.cpp/issues/4)

### audio.cpp

**library** · by community (0xShug0) · many families, up to billions params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser, npu · licence: Apache-2.0 per KoboldCpp's list of bundled components; model weights keep their own licences (see the repo's model_licenses doc) · released 2026 · active

- **What it does:** Pure C++ ggml engine with CLI, server and WebUI for TTS (Qwen3-TTS, Kokoro, VibeVoice and others), ASR (Qwen3-ASR, Parakeet, Moonshine), VAD, voice conversion, source separation and music (ACE-Step, Stable Audio); official GGUF bundles on Hugging Face under audio-cpp.
- **Good at:** One engine and one server for dozens of audio models, with Q8 and Q4 packages and CPU offload for some models; backends include CUDA, Vulkan, Metal, WebGPU and CPU.
- **Weak at:** CUDA is the optimised path while others are mainly for portability; HIP is test-grade; existing llama.cpp or whisper.cpp GGUFs are not compatible; some features (ANE engine, pipelines) are experimental.
- **What people say:** A maintainer feature-tracker thread shows contributors picking up items like thread control, and users report voice-cloning and max-token problems with specific TTS families and ask for non-WAV browser uploads.
- **Links:** [Repo](https://github.com/0xShug0/audio.cpp)
- **Discussion:** [1](https://github.com/0xShug0/audio.cpp/issues/484)
- **Popularity:** 4,562 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49820311) · [2](https://news.ycombinator.com/item?id=48983487)

### faster-whisper

**library** · by SYSTRAN · tiny to large Whisper params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-02 · active

- **What it does:** Whisper transcription on the CTranslate2 engine with int8 and float16 modes for faster, lighter use than the reference Python code.
- **Good at:** Common default for server-side and batch transcription in Python.
- **Weak at:** CUDA-centred; Python dependency stack.
- **Research note (no link, unverified):** Used by many subtitle tools alongside whisper.cpp (a batch subtitle GUI offers both); the research read no thread.
- **Links:** [Repo](https://github.com/SYSTRAN/faster-whisper)
- **Popularity:** 27,195 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49358916) · [2](https://github.com/SYSTRAN/faster-whisper/issues/71) · [3](https://github.com/SYSTRAN/faster-whisper/issues/516)

### kokoro-onnx

**library** · by community (thewh1teagle) · 82M params · needs about 0.5 GB of memory (estimate) · runs on cpu, apple, nvidia · licence: MIT · released 2025-01 · maintained

- **What it does:** ONNX runtime wrapper for Kokoro text-to-speech.
- **Good at:** Small, quick CPU TTS with a pip install.
- **Weak at:** Single model; last push September 2026 per GitHub metadata.
- **Research note (no link, unverified):** Kokoro is also bundled in KoboldCpp, Lemonade, PocketPal and audio.cpp, indicating wide adoption.
- **Links:** [Repo](https://github.com/thewh1teagle/kokoro-onnx)
- **Popularity:** 2,947 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44253430) · [2](https://github.com/thewh1teagle/kokoro-onnx/issues/34) · [3](https://github.com/thewh1teagle/kokoro-onnx/issues/80) · [4](https://github.com/thewh1teagle/kokoro-onnx/issues/11)

### Piper (piper1-gpl)

**library** · by Open Home Foundation · small VITS-style voices params · needs about 0.2 GB of memory (estimate) · runs on cpu, phone · licence: GPL-3.0 · released 2025-03 · maintained

- **What it does:** Fast local neural text-to-speech with espeak-ng phonemisation, pip install, Python and C/C++ APIs.
- **Good at:** Real-time voice on tiny hardware and in Home Assistant setups.
- **Weak at:** The Open Home Foundation is publicly looking for maintainers; GPL licence matters for embedding.
- **Links:** [Repo](https://github.com/OHF-Voice/piper1-gpl)
- **Popularity:** 6,500 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/OHF-Voice/piper1-gpl/issues/7) · [2](https://github.com/OHF-Voice/piper1-gpl/issues/81) · [3](https://github.com/OHF-Voice/piper1-gpl/issues/16)

### Qwen3-Omni-30B-A3B-Instruct (Q4_K_M GGUF)

**neural-model** · by Qwen · 30B MoE (3B active) params · needs about 21 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** Omni model taking text, image, audio and video in; ggml-org GGUF Q4_K_M is 18.6 GB plus audio/vision projectors.
- **Good at:** Speech-in understanding and multimodal chat in one local model.
- **Weak at:** llama.cpp audio support is newer than text; speech output not covered by GGUF.
- **What people say:** A company that deploys it for low-latency speech-to-speech describes it as one of the leading open speech models. Another notes that the open weights are slightly behind the closed Flash variant.
- **Links:** [Hugging Face](https://huggingface.co/ggml-org/Qwen3-Omni-30B-A3B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3-Omni-30B-A3B-Instruct (4-bit estimate)](../speech-audio/small-omni-any-to-any-models-with-text-image-and-audio-in-and-speech-o.md#qwen3-omni-30b-a3b-instruct-4-bit-estimate)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46279196) · [2](https://news.ycombinator.com/item?id=46222530)
- **Popularity:** 24 Hugging Face likes · 114,410 recent downloads
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49749708) · [2](https://news.ycombinator.com/item?id=46222499)

### sherpa-onnx

**library** · by k2-fsa (Next-gen Kaldi) · needs about 0.2 GB of memory (estimate) · runs on cpu, phone, browser, npu, nvidia · licence: Apache-2.0 · released 2022-09 · active

- **What it does:** ONNX Runtime toolkit for streaming and offline ASR, TTS, VAD, speaker diarisation and identification, keyword spotting, speech enhancement and source separation with APIs in twelve languages.
- **Good at:** Widest platform list: Android, iOS, HarmonyOS, Raspberry Pi, Jetson, RISC-V boards and NPUs from Rockchip, Qualcomm, Ascend and others.
- **Weak at:** Platform coverage varies by feature; models are distributed separately; no microcontroller targets.
- **What people say:** Commenters use sherpa-onnx as a fully local runtime for speech tasks. One builds a voice-chat project on it, running Kokoro for speech output and Parakeet for transcription with voice activity detection. Another suggests Parakeet and Whisper as small local speech models that run through it.
- **Links:** [Repo](https://github.com/k2-fsa/sherpa-onnx)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50782251) · [2](https://news.ycombinator.com/item?id=50287289)
- **Popularity:** 16,401 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47331039)

### vLLM-Omni

**library** · by vLLM project · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** A vLLM extension that serves omni-modality models taking and producing text, image, video, audio and speech, plus text-to-speech models. It exposes a vllm-omni serve command and an offline Python interface.
- **Good at:** Serving several modalities through one vLLM-based stack with one command.
- **Weak at:** Footprint depends on the model served, so no single memory figure applies. Its usual target is GPU serving rather than a laptop.
- **What people say:** One commenter says open-source omni-serving stacks, naming vLLM-Omni, are often too slow for production real-time voice and can have playback issues.
- **Links:** [Repo](https://github.com/vllm-project/vllm-omni) · [Paper](https://arxiv.org/pdf/2602.02204) · [Home](https://pypi.org/project/vllm-omni/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49389953)

### whisper.cpp

**library** · by ggml-org · tiny to large Whisper params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser, npu · licence: MIT · released 2022-09 · active

- **What it does:** C/C++ port of OpenAI's Whisper speech recognition with Metal, Core ML (Apple Neural Engine), CUDA, Vulkan, ROCm, OpenVINO and Ryzen AI NPU encoder offload, integer quantisation and WebAssembly, iOS and Android builds.
- **Good at:** Runs from a Raspberry Pi to a browser; the tiny model needs roughly a few hundred MB and large about 4 GB.
- **Weak at:** Inference only; the CLI expects 16-bit WAV so other formats need conversion.
- **Research note (no link, unverified):** Widely embedded (Telegram bots, subtitle tools, KoboldCpp, Lemonade); the research read no specific thread.
- **Links:** [Repo](https://github.com/ggml-org/whisper.cpp)
- **Popularity:** 55,809 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50570433) · [2](https://news.ycombinator.com/item?id=50373071) · [3](https://news.ycombinator.com/item?id=50071395)

### TTS.cpp

**library** · by community (mmwillet) · needs about 3 GB of memory (estimate) · runs on cpu, apple · licence: MIT (a binary with eSpeak NG enabled becomes GPL-3.0-or-later) · released 2024-11 · stale

- **What it does:** GGML text-to-speech for Parler TTS, Kokoro, Dia and Orpheus, with GGUF conversion and quantisation for the Parler models.
- **Good at:** Early proof that TTS can run in ggml with Metal.
- **Weak at:** Proof of concept supported only on macOS and Linux CPU, needs a patched ggml, last push October 2025; audio.cpp covers its models and many more.
- **Links:** [Repo](https://github.com/mmwillet/TTS.cpp)
- **Popularity:** 252 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/mmwillet/TTS.cpp/pull/65) · [2](https://github.com/mmwillet/TTS.cpp/pull/117)

## Where to watch

- 0xShug0/audio.cpp
- ServeurpersoCom/acestep.cpp
- huggingface.co/audio-cpp
- ggml-org/whisper.cpp
- k2-fsa/sherpa-onnx
- r/LocalLLaMA
