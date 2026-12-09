# Voice activity detection

*Family: [Speech & audio](README.md) · 12 entries · maturity: mature · researched 2026-12-02*

Decides frame by frame whether speech is present so audio can be trimmed, segmented or used to trigger recognisers.

**Uses:** gate audio before ASR to avoid Whisper hallucinations; voice-agent barge-in; call recording segmentation; meeting pre-processing; battery-saving always-on listening

## State of play

Silero VAD (about 2 MB, MIT, 8 and 16 kHz, under a millisecond per chunk) is the default in practice: whisper.cpp has built-in Silero support and nearly every open voice-agent stack (Pipecat, LiveKit, Parakeet servers, Zoom transcription pipelines) uses it. Challengers claim lower latency and better precision: TEN VAD (a few hundred KB, custom Apache-2.0-with-conditions), FireRedVAD (zh/en with audio-event detection), FSMN-VAD from FunASR, and new streaming heads like NVIDIA's Nemotron-3-Diarization and Alkove Cue. The old WebRTC GMM VAD still shows up as a baseline. Most small ASR and voice-agent projects now pair VAD with a turn-end model rather than relying on silence timers.

## What's still missing

No independent, apples-to-apples VAD comparison across noise, music and far-field; most claims are self-reported; Silero licence badges conflict; few VADs handle speech versus singing or overlapped speech cleanly.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Energy and zero-crossing endpointing](#energy-and-zero-crossing-endpointing) | classical-method | 0 MB | ≤16 GB | cpu, mcu, phone | n/a (algorithm; librosa is ISC) | maintained |
| [ESP-SR VADNet and AFE (Espressif)](#esp-sr-vadnet-and-afe-espressif) | library | 0.1 GB | ≤16 GB | mcu | MIT (Espressif) | active |
| [FireRedVAD](#fireredvad) | neural-model | 50 MB | ≤16 GB | cpu, apple, nvidia | Apache-2.0 | active |
| [FSMN-VAD](#fsmn-vad) | neural-model | 10 MB | ≤16 GB | cpu, phone, mcu | FunASR model licence | maintained |
| [Nemotron-3-Diarization (as streaming VAD)](#nemotron-3-diarization-as-streaming-vad) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu, apple | OpenMDW-1.1 | active |
| [NVIDIA Frame-VAD MarbleNet v2.0](#nvidia-frame-vad-marblenet-v20) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | NVIDIA Open Model License (other) | active |
| [pyannote segmentation-3.0](#pyannote-segmentation-30) | neural-model | 50 MB | ≤16 GB | cpu, nvidia, apple | gated (accept terms); toolkit MIT | maintained |
| [Silero VAD](#silero-vad) | neural-model | 50 MB | ≤16 GB | cpu, phone, browser, mcu | MIT (README badge conflicts) | active |
| [TEN VAD](#ten-vad) | neural-model | 10 MB | ≤16 GB | cpu, phone, browser | Apache-2.0 with additional conditions (read LICENSE) | active |
| [whisper.cpp Silero VAD build](#whispercpp-silero-vad-build) | neural-model | 0.1 GB | ≤16 GB | cpu, apple | MIT | active |
| [Alkove Cue 1 preview](#alkove-cue-1-preview) | neural-model | 5 MB | ≤16 GB | browser, phone, cpu | Apache-2.0 | superseded |
| [WebRTC VAD](#webrtc-vad) | classical-method | 1 MB | ≤16 GB | cpu, phone, mcu, browser | BSD-style (WebRTC); wrapper MIT | stale |

## Entries

### Energy and zero-crossing endpointing

**classical-method** · by community · needs about 0 MB of memory (estimate) · runs on cpu, mcu, phone · licence: n/a (algorithm; librosa is ISC) · released 1970s · maintained

- **What it does:** Thresholds frame energy and zero-crossing rate, with hangover timers, to find speech.
- **Good at:** Microcontrollers and quiet rooms where a neural model is overkill.
- **Weak at:** Falls over with background noise, music and fans.
- **Research note (no link, unverified):** Treated as the floor baseline.
- **Links:** [Repo](https://github.com/librosa/librosa)
- **Popularity:** 9,369 GitHub stars · licence on record: ISC

### ESP-SR VADNet and AFE (Espressif)

**library** · by Espressif · tiny params · needs about 0.1 GB of memory (estimate) · runs on mcu · licence: MIT (Espressif) · released 2022 · active

- **What it does:** Espressif speech framework with audio front-end, VADNet voice detection, WakeNet and MultiNet command recognition that runs on ESP32-class chips.
- **Good at:** Complete microcontroller voice stack with echo cancellation and beamforming; actively updated (WakeNet10 in 2026).
- **Weak at:** ESP chips only; some models are Espressif-specific.
- **Research note (no link, unverified):** Standard choice in ESP32 voice projects; the research read the repo README and release news.
- **Links:** [Repo](https://github.com/espressif/esp-sr)
- **Popularity:** 1,599 GitHub stars
- **Discussions that name it:** [1](https://github.com/espressif/esp-sr/issues/176) · [2](https://github.com/espressif/esp-sr/issues/206)

### FireRedVAD

**neural-model** · by FireRed Team · small (see paper) params · needs about 50 MB of memory (estimate) · runs on cpu, apple, nvidia · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** A streaming and non-streaming VAD for Chinese and English that also does audio-event detection, with ONNX, CoreML and GGUF community ports.
- **Good at:** Open VAD plus event detection for Mandarin-heavy audio.
- **Weak at:** Only Chinese and English; young ecosystem.
- **Research note (no link, unverified):** Listed in audio.cpp's package table and in VAD comparison Spaces.
- **Links:** [Hugging Face](https://huggingface.co/FireRedTeam/FireRedVAD) · [Paper](https://arxiv.org/abs/2603.10420)
- **Popularity:** 81 Hugging Face likes · 1,944 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48899230) · [2](https://news.ycombinator.com/item?id=48895771)

### FSMN-VAD

**neural-model** · by Alibaba ModelScope (FunASR) · about 0.4M params · needs about 10 MB of memory (estimate) · runs on cpu, phone, mcu · licence: FunASR model licence · released 2023 · maintained

- **What it does:** A feed-forward sequential memory network VAD used in the FunASR pipeline in front of SenseVoice and Paraformer; an ExecuTorch port exists.
- **Good at:** Tiny Chinese-first VAD that is part of the standard FunASR flow.
- **Weak at:** Licence is the FunASR model licence, not a standard open one.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/funasr/fsmn-vad) · [Repo](https://github.com/modelscope/FunASR)
- **Popularity:** 21,203 GitHub stars · 29 Hugging Face likes · 6,329 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FSMN-VAD uses a Feedforward Sequential Memory Network to detect speech/non-speech boundaries with high precision and low latency.” [source](https://huggingface.co/funasr/fsmn-vad)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Voice Activity Detection — accurately detect speech segments in audio, essential for long-audio processing pipelines.” [source](https://huggingface.co/funasr/fsmn-vad)

### Nemotron-3-Diarization (as streaming VAD)

**neural-model** · by NVIDIA · 99M params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: OpenMDW-1.1 · released 2026-11 · active

- **What it does:** Frame-level speaker activity with overlap, tagged as voice-activity detection on Hugging Face; streaming Sortformer architecture.
- **Good at:** VAD and speaker labelling together.
- **Weak at:** Overkill when only speech/no-speech is needed.
- **Research note (no link, unverified):** Listed in VAD comparison Spaces; see rich-transcription entry for details.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Nemotron-3-Diarization)
- **Popularity:** 815 Hugging Face likes · 218,851 recent downloads · licence on record: openmdw-1.1
- **How it works, from the project's page** (picked by a model, not rewritten): “Nemotron 3 Diarization is an open-weight speaker diarization model designed to determine "who spoke when" in real-world audio.” [source](https://huggingface.co/nvidia/Nemotron-3-Diarization)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50170608)

### NVIDIA Frame-VAD MarbleNet v2.0

**neural-model** · by NVIDIA · ~0.1M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: NVIDIA Open Model License (other) · released 2025-05 · active

- **What it does:** A frame-level multilingual voice activity detector from NeMo.
- **Good at:** Tiny, multilingual, tied into NeMo pipelines.
- **Weak at:** NeMo install is heavy compared with Silero.
- **Research note (no link, unverified):** Often chosen when already inside the NeMo stack.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0)
- **Popularity:** 49 Hugging Face likes · 4,236 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Frame-VAD Multilingual MarbleNet v2.0 is a convolutional neural network for voice activity detection (VAD) that serves as the first step for Speech Recognition and Speaker Diarization.” “It is a frame-based model that outputs a speech probability for each 20 millisecond frame of the input audio.” [source](https://huggingface.co/nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0)

### pyannote segmentation-3.0

**neural-model** · by pyannote · about 1.5M params · needs about 50 MB of memory (estimate) · runs on cpu, nvidia, apple · licence: gated (accept terms); toolkit MIT · released 2023 · maintained

- **What it does:** A powerset segmentation model that outputs speech activity and overlap per frame; also used inside diarization.
- **Good at:** Overlap-aware speech activity; MLX and CoreML ports exist.
- **Weak at:** Gated on Hugging Face; heavier than Silero for plain VAD.
- **What people say:** 4 million downloads; mentioned only as a diarization component by HN builders.
- **Links:** [Hugging Face](https://huggingface.co/pyannote/segmentation-3.0) · [Repo](https://github.com/pyannote/pyannote-audio)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47233487)
- **Popularity:** 10,862 GitHub stars · 2,966 Hugging Face likes · 4,231,190 recent downloads · licence on record: mit

### Silero VAD

**neural-model** · by Silero (snakers4) · about 2 MB model params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: MIT (README badge conflicts) · released 2020 · active

- **What it does:** A tiny enterprise-grade neural VAD for 8 and 16 kHz audio trained on a corpus covering over 6000 languages, with PyTorch, ONNX, ExecuTorch and in-browser runtimes.
- **Good at:** The default VAD for ASR pre-filtering and voice agents; under 1 ms per 30 ms chunk on one CPU thread.
- **Weak at:** Only 8/16 kHz; one rival claims it lags several hundred milliseconds on speech-to-silence transitions and misses short pauses; ONNX-free implementations are hard to find.
- **What people say:** HN builders use it as the first stage in Zoom, Parakeet and Qwen3-ASR pipelines and as barge-in detector beside Smart Turn v3; one Rust/Tauri developer wants a version without ONNX, and a CPU-only diarization author used it for roughly 7x pyannote speed.
- **Links:** [Hugging Face](https://huggingface.co/handy-computer/silero-vad-v6.2-gguf) · [Repo](https://github.com/snakers4/silero-vad)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50287286) · [2](https://news.ycombinator.com/item?id=49047201) · [3](https://news.ycombinator.com/item?id=47233487) · [4](https://news.ycombinator.com/item?id=48963879)
- **Popularity:** 10,822 GitHub stars · 2 Hugging Face likes · 244,340 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50373463) · [2](https://news.ycombinator.com/item?id=50287289)

### TEN VAD

**neural-model** · by TEN Framework · library of about 300-700 KB params · needs about 10 MB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 with additional conditions (read LICENSE) · released 2025-06 · active

- **What it does:** A low-latency, low-compute VAD for 16 kHz audio with 10 or 16 ms hops and libraries for Linux, Windows, macOS, WASM, Android and iOS.
- **Good at:** Quick speech-to-silence transitions and a smaller footprint than Silero by the maker's own tests.
- **Weak at:** Custom licence terms; accuracy claims come from its own test set; threshold needs tuning.
- **What people say:** An outside evaluator asked for a reset method and was told to push two or three zero frames; users hit install problems (AttributeError, missing libc++) and asked for macOS, WASM and Linux ARM builds.
- **Links:** [Hugging Face](https://huggingface.co/TEN-framework/ten-vad) · [Repo](https://github.com/TEN-framework/ten-vad)
- **Discussion:** [1](https://github.com/TEN-framework/ten-vad/issues/16)
- **Popularity:** 2,325 GitHub stars · 158 Hugging Face likes · 962 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “TEN VAD is a real-time voice activity detection system designed for enterprise use, providing accurate frame-level speech activity detection.” [source](https://huggingface.co/TEN-framework/ten-vad)
- **Discussions that name it:** [1](https://github.com/TEN-framework/ten-vad/issues/10) · [2](https://github.com/TEN-framework/ten-vad/issues/14)

### whisper.cpp Silero VAD build

**neural-model** · by ggml-org · ~2 MB params · needs about 0.1 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2025-05 · active

- **What it does:** Silero VAD in GGML format for whisper.cpp pre-segmentation.
- **Good at:** Cuts hallucination on silence in whisper.cpp pipelines.
- **Weak at:** Same limits as Silero.
- **Research note (no link, unverified):** Standard fix suggested for Whisper phantom text on silence.
- **Links:** [Hugging Face](https://huggingface.co/ggml-org/whisper-vad)
- **Popularity:** 30 Hugging Face likes · licence on record: mit

### Alkove Cue 1 preview

**neural-model** · by Alkove · 1.2 MB int8 params · needs about 5 MB of memory (estimate) · runs on browser, phone, cpu · licence: Apache-2.0 · released 2026-11 · superseded

- **What it does:** A 30 ms-frame VAD with a second head for end of turn and hesitation, packaged for the Alkove on-device voice SDK and WebAssembly.
- **Good at:** Tiny browser-side VAD plus turn-end in one 1.2 MB file.
- **Weak at:** Preview replaced by alkove-cue-1; requires the Alkove engine.
- **Research note (no link, unverified):** The card reports its own VAD and end-of-turn checks.
- **Links:** [Hugging Face](https://huggingface.co/alkove-ai/alkove-cue-1-preview)
- **Popularity:** 3 Hugging Face likes · 10,751 recent downloads · licence on record: apache-2.0

### WebRTC VAD

**classical-method** · by Google WebRTC (py-webrtcvad wrapper) · needs about 1 MB of memory (estimate) · runs on cpu, phone, mcu, browser · licence: BSD-style (WebRTC); wrapper MIT · released 2011 · stale

- **What it does:** A GMM-based energy and spectral VAD with four aggressiveness modes for 8-48 kHz audio.
- **Good at:** Near-zero CPU; included in countless audio stacks; useful baseline.
- **Weak at:** Struggles with noise and music; maker of TEN VAD calls it pitch-based and less precise than neural models.
- **What people say:** The py-webrtcvad wrapper was last pushed in July 2024; builders mostly switched to Silero.
- **Links:** [Repo](https://github.com/wiseman/py-webrtcvad)
- **Discussion:** [1](https://github.com/TEN-framework/ten-vad)
- **Popularity:** 2,502 GitHub stars
- **Discussions that name it:** [1](https://github.com/wiseman/py-webrtcvad/issues/40) · [2](https://github.com/wiseman/py-webrtcvad/issues/85) · [3](https://github.com/wiseman/py-webrtcvad/issues/16) · [4](https://github.com/wiseman/py-webrtcvad/issues/51)

## Where to watch

- github.com/snakers4/silero-vad releases
- huggingface.co/spaces/eustlb/vad-models-on-the-hub
- github.com/TEN-framework/ten-vad
- huggingface.co/FireRedTeam
