# Tiny audio event tagging and denoise

*Family: [Tiny, TinyML & on-device](README.md) · 17 entries · maturity: mature · researched 2026-12-10*

Labels what sounds are present in audio (speech, dog bark, siren, bird species) and removes background noise from speech, using models and filters small enough for a phone, Raspberry Pi or microcontroller.

**Uses:** smart-home sound alerts (glass break, smoke alarm, baby cry); bird and wildlife monitoring in the field; cleaning microphone audio before speech recognition; voice-call noise suppression on a Linux or phone mic; embedded audio front ends

## State of play

Event tagging still revolves around AudioSet-trained classifiers: Google's YAMNet (MobileNetV1, 521 classes) is the long-standing tiny default and is shipped in MediaPipe and Qualcomm packages; EfficientAT offers distilled MobileNet audio taggers from about 1M parameters; transformer taggers (AST) and zero-shot audio-text models (CLAP) are heavier but still fit well under 16 GB. Bioacoustics has its own strong line: BirdNET (about 11.7k species, MIT code but older models non-commercial) and Google's Perch 2.0 (Apache-2.0, int8 LiteRT builds from Arm). For denoising, RNNoise (a hybrid DSP plus small RNN) and the WebRTC/Speex classical filters remain the embedded standards, DeepFilterNet gives full-band quality on a laptop CPU via a PipeWire plugin, and GTCRN (about 48K parameters) is the new ultra-low-compute research model already wired into sherpa-onnx. Voice activity detectors (Silero VAD at about 2 MB) are the cheap gate most pipelines use before recognition. Open issues: licence ambiguity on released checkpoints (DeepFilterNet, Silero ONNX files, BirdNET), robustness to narrowband and non-speech audio, and sensitivity of taggers to tiny input shifts. Second-pass additions: TEN VAD (2025) is the newest open VAD challenger to Silero; DTLN (about 1M parameters) is a long-running tiny denoiser baseline; MossFormer2 and SpeechBrain SepFormer offer heavier, higher-quality enhancement when a GPU is available.

## What's still missing

A tiny open model that separates and labels overlapping sounds with timing for smart-home use (the open taggers return clip-level labels with noisy AudioSet classes), and clear licences on denoiser and VAD checkpoints.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Audio Spectrogram Transformer (AST, AudioSet)](#audio-spectrogram-transformer-ast-audioset) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | BSD-3-Clause | maintained |
| [BirdNET (Analyzer and models)](#birdnet-analyzer-and-models) | neural-model | 0.2 GB | ≤16 GB | cpu, phone, nvidia | Code MIT; BirdNET 3.0 models Apache-2.0 with an acceptable-use policy; v2.4 and older models CC BY-NC-SA 4.0 (non-commercial) | active |
| [ClearerVoice-Studio (MossFormer2_SE_48K)](#clearervoice-studio-mossformer2_se_48k) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [DeepFilterNet (v1-v3)](#deepfilternet-v1-v3) | neural-model | 50 MB | ≤16 GB | cpu, apple, phone | MIT or Apache-2.0 (code and weights); users have asked for confirmation about the released checkpoints | maintained |
| [EfficientAT](#efficientat) | neural-model | 20 MB | ≤16 GB | cpu, nvidia, phone | MIT | maintained |
| [ESP-SR AFE and NSNet (Espressif)](#esp-sr-afe-and-nsnet-espressif) | neural-model | ? | ? | mcu | see repository LICENSE | active |
| [GTCRN](#gtcrn) | neural-model | 1 MB | ≤16 GB | cpu, phone, npu | MIT | active |
| [Inworld Voice Isolator](#inworld-voice-isolator) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [LAION-CLAP (clap-htsat-fused)](#laion-clap-clap-htsat-fused) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [noisereduce](#noisereduce) | classical-method | 50 MB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Perch 2.0](#perch-20) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, nvidia | Apache-2.0 | maintained |
| [RNNoise](#rnnoise) | neural-model | 5 MB | ≤16 GB | cpu, phone, browser, mcu | BSD-3-Clause | maintained |
| [Silero VAD](#silero-vad) | neural-model | 5 MB | ≤16 GB | cpu, phone, browser | MIT (one badge on the README says CC BY-NC 4.0, and users have asked about the ONNX file) | active |
| [SpeechBrain SepFormer (DNS4 16 kHz)](#speechbrain-sepformer-dns4-16-khz) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [TEN VAD](#ten-vad) | neural-model | 5 MB | ≤16 GB | cpu, browser, phone | Apache-2.0 with additional conditions (read the repository LICENSE; GitHub does not classify it) | active |
| [WebRTC audio processing and SpeexDSP](#webrtc-audio-processing-and-speexdsp) | classical-method | 5 MB | ≤16 GB | cpu, phone, browser, mcu | BSD-style | maintained |
| [YAMNet](#yamnet) | neural-model | 20 MB | ≤16 GB | cpu, phone, browser, npu | Apache-2.0 | stale |

## Entries

### Audio Spectrogram Transformer (AST, AudioSet)

**neural-model** · by MIT (Yuan Gong) · about 87M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: BSD-3-Clause · released 2021 · maintained

- **What it does:** A ViT-style audio tagger fine-tuned on AudioSet (527 labels) that treats spectrogram patches as image patches.
- **Good at:** The common accuracy reference for general sound tagging with Transformers support and over a million downloads.
- **Weak at:** Far heavier than YAMNet or EfficientAT; not for MCUs.
- **Research note (no link, unverified):** Heavily used as a fine-tuning base for custom sound classes.
- **Links:** [Hugging Face](https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593) · [Paper](https://arxiv.org/abs/2104.01778)
- **Family** (as declared on Hugging Face): others here built on it: [AI-Music-Detection AST classifiers](../speech-audio/audio-deepfake-and-ai-music-detection.md#ai-music-detection-ast-classifiers), [Community fine-tunes of AST and wav2vec2 for heart sounds](../speech-audio/medical-audio-cough-heart-and-lung-sound-classification.md#community-fine-tunes-of-ast-and-wav2vec2-for-heart-sounds)
- **Popularity:** 384 Hugging Face likes · 1,576,518 recent downloads · licence on record: bsd-3-clause

### BirdNET (Analyzer and models)

**neural-model** · by Cornell Lab of Ornithology, K. Lisa Yang Center for Conservation Bioacoustics · unknown params · needs about 0.2 GB of memory (estimate) · runs on cpu, phone, nvidia · licence: Code MIT; BirdNET 3.0 models Apache-2.0 with an acceptable-use policy; v2.4 and older models CC BY-NC-SA 4.0 (non-commercial) · released 2021 · active

- **What it does:** A bird-sound identifier covering about 11.7k species with a desktop GUI, command-line analyser and ONNX/TFLite ports; GUI also supports training custom classifiers.
- **Good at:** The go-to open tool for passive bird monitoring on a laptop or a Raspberry Pi.
- **Weak at:** Old models are non-commercial (corporate biodiversity use is an open question); a report says scores shift when audio is moved by one sample; macOS GUI training deadlocks; Docker images were unavailable.
- **What people say:** The tracker mixes feature requests (eBird codes, per-species thresholds, review-tab export) with install failures and a licence question about corporate monitoring.
- **Links:** [Hugging Face](https://huggingface.co/justinchuby/BirdNET-onnx) · [Repo](https://github.com/birdnet-team/BirdNET-Analyzer)
- **Discussion:** [1](https://github.com/birdnet-team/BirdNET-Analyzer/issues)
- **Popularity:** 1,767 GitHub stars · 4 Hugging Face likes · 2,107 recent downloads · licence on record: cc
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50438095) · [2](https://news.ycombinator.com/item?id=50254110) · [3](https://news.ycombinator.com/item?id=49990304)

### ClearerVoice-Studio (MossFormer2_SE_48K)

**neural-model** · by Alibaba (SpeechLab) · tens of millions (size not on the page read) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-11 · maintained

- **What it does:** A speech toolkit whose MossFormer2 models denoise and separate speech, including a 48 kHz speech-enhancement checkpoint.
- **Good at:** Full-band enhancement and separation in one toolkit with an Apache licence.
- **Weak at:** Heavier than RNNoise or GTCRN; best on GPU.
- **Research note (no link, unverified):** About 30 Hub likes.
- **Links:** [Hugging Face](https://huggingface.co/alibabasglab/MossFormer2_SE_48K)
- **Popularity:** 30 Hugging Face likes · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It enhances speech audios by removing background noise.” [source](https://huggingface.co/alibabasglab/MossFormer2_SE_48K)

### DeepFilterNet (v1-v3)

**neural-model** · by Hendrik Schroeter (Rikorose) · about 2M (v3) params · needs about 50 MB of memory (estimate) · runs on cpu, apple, phone · licence: MIT or Apache-2.0 (code and weights); users have asked for confirmation about the released checkpoints · released 2021 · maintained

- **What it does:** Full-band 48 kHz speech enhancement with deep filtering; ships a pre-compiled real-time binary, a LADSPA plugin for PipeWire noise cancellation and community ONNX, CoreML and MLX ports.
- **Good at:** Strong, low-latency live microphone denoising on Linux CPUs with easy PipeWire integration.
- **Weak at:** Poor on narrowband telephone speech; NaN output after long digital silence with flush-to-zero; fails with recent NumPy; LADSPA worker thread leak; slow maintainer response.
- **What people say:** Recent open issues cover weights licensing (two separate questions), NaN after silence, NumPy breakage, thread leak, comb-filter concerns in the dereverb training targets and poor narrowband results; most have no maintainer reply.
- **Links:** [Hugging Face](https://huggingface.co/soniqo/DeepFilterNet3-ONNX) · [Repo](https://github.com/Rikorose/DeepFilterNet)
- **Discussion:** [1](https://github.com/Rikorose/DeepFilterNet/issues)
- **Popularity:** 5,158 GitHub stars · 5 Hugging Face likes · 1,338 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50072357) · [2](https://news.ycombinator.com/item?id=49625462) · [3](https://news.ycombinator.com/item?id=48888313) · [4](https://news.ycombinator.com/item?id=47259336) · [5](https://news.ycombinator.com/item?id=46778168) · [6](https://news.ycombinator.com/item?id=43462885)

### EfficientAT

**neural-model** · by Florian Schmid (JKU Linz) · 1.0M (mn04) to 68M (mn40); dymn 2M to 40M params · needs about 20 MB of memory (estimate) · runs on cpu, nvidia, phone · licence: MIT · released 2022 · maintained

- **What it does:** MobileNetV3-style AudioSet taggers distilled from transformer teachers, with a ladder of sizes, an audio-embedding extractor and training code.
- **Good at:** Picks a model size to fit your compute budget while staying a proper multi-label tagger.
- **Weak at:** Research repository: no packaged library yet and a planned fine-tuning pipeline not landed.
- **What people say:** A GitHub user found the AudioSet taggers degrade badly on windows shorter than about 5 seconds, failing almost completely at 1 second, and asked for higher-resolution tagging.
- **Links:** [Repo](https://github.com/fschmid56/EfficientAT)
- **Discussion:** [1](https://github.com/fschmid56/EfficientAT/issues/3)
- **Popularity:** 378 GitHub stars · licence on record: MIT

### ESP-SR AFE and NSNet (Espressif)

**neural-model** · by Espressif · unknown params · memory need unknown · runs on mcu · licence: see repository LICENSE · released unknown · active

- **What it does:** A microcontroller audio front end combining echo cancellation, voice activity detection, beamforming (BSS), noise suppression and a deep-learning NSNet noise suppressor, for ESP32, ESP32-S3, ESP32-P4 and S31.
- **Good at:** A complete tuned mic front end for voice products on Espressif chips.
- **Weak at:** Espressif-only; users report that the output channel falls back to the first microphone after wake word disable.
- **What people say:** Issue tracker shows channel-selection and wake-word handling questions rather than denoise quality complaints.
- **Links:** [Repo](https://github.com/espressif/esp-sr)
- **Discussion:** [1](https://github.com/espressif/esp-sr/issues)
- **Popularity:** 1,599 GitHub stars

### GTCRN

**neural-model** · by Xiaobin Rong · 48.2K params · needs about 1 MB of memory (estimate) · runs on cpu, phone, npu · licence: MIT · released 2024 · active

- **What it does:** A grouped temporal convolutional recurrent network for speech enhancement with about 48 thousand parameters and a streaming version; ONNX export, sherpa-onnx support since March 2025 and a LADSPA plugin.
- **Good at:** The smallest serious neural speech enhancer: usable where RNNoise-class budgets apply but with a modern model; checkpoints for DNS3 and VCTK-DEMAND.
- **Weak at:** Research model trained on public sets; follow-up UL-UNAS from the same author suggests it is not the end point.
- **What people say:** A GitHub user deploying the ONNX model on a dual-core Cortex-A7 device found per-frame inference too slow for real-time streaming on that chip and asked about further pruning or other speedups.
- **Links:** [Repo](https://github.com/Xiaobin-Rong/gtcrn)
- **Discussion:** [1](https://github.com/Xiaobin-Rong/gtcrn/issues/37)
- **Popularity:** 785 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Grouped Temporal Convolutional Recurrent Network (GTCRN) is a speech enhancement model requiring ultralow computational resources, featuring only 48.2 K parameters and 33.0 MMACs per second.” [source](https://github.com/Xiaobin-Rong/gtcrn)

### Inworld Voice Isolator

**neural-model** · by Inworld AI · 64M offline, 58M realtime params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A full-band 48 kHz speech isolation model that removes background noise and other voices. It ships as an offline model for recordings and a causal streaming model with 20 ms of look-ahead for live audio, both installed from a Python package.
- **Good at:** Cleaning recorded speech before publication or dataset curation, and cleaning live streams with the realtime checkpoint. The model card says it keeps the speaker's timbre.
- **Weak at:** It is a speech isolation and denoising model, not a general sound-event tagger, so it does not label non-speech sounds.
- **What people say:** One thread reports that v1 leaves much of the room echo behind on reverberant audio, and the maintainers say dereverberation will be handled by a separate restoration model. Users report very slow runs on Windows, which a maintainer traces to a CPU-only PyTorch install, and one user says reinstalling a CUDA build fixed it.
- **Links:** [Hugging Face](https://huggingface.co/inworld/voice-isolator) · [Home](https://pypi.org/project/inworld-voice-isolation/)
- **Discussion:** [1](https://huggingface.co/inworld/voice-isolator/discussions/3) · [2](https://huggingface.co/inworld/voice-isolator/discussions/1)

### LAION-CLAP (clap-htsat-fused)

**neural-model** · by LAION · about 150M params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** A contrastive audio-text model that does zero-shot sound tagging by comparing audio with any text label and supports audio-text retrieval.
- **Good at:** Naming sounds you did not train for; the most downloaded audio-classification model on the Hub.
- **Weak at:** Heavier than the tiny taggers; sensitive to prompt wording; weak on fine event timing.
- **Research note (no link, unverified):** Millions of downloads suggest broad use in audio search and filtering pipelines.
- **Links:** [Hugging Face](https://huggingface.co/laion/clap-htsat-fused)
- **Popularity:** 108 Hugging Face likes · 8,326,452 recent downloads · licence on record: apache-2.0

### noisereduce

**classical-method** · by Tim Sainburg · needs about 50 MB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019 · maintained

- **What it does:** A Python library for spectral-gating noise reduction (stationary and non-stationary), now with a PyTorch implementation; used for speech, bioacoustics and physiological signals.
- **Good at:** No training, one pip install, works for field recordings and bird calls.
- **Weak at:** Can create artefacts on speech compared with a neural enhancer; stationary mode needs a noise sample.
- **Research note (no link, unverified):** About 1.9k stars; commonly used as a quick pre-processing step.
- **Links:** [Repo](https://github.com/timsainb/noisereduce)
- **Popularity:** 1,886 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Noisereduce is a noise reduction algorithm in python that reduces noise in time-domain signals like speech, bioacoustics, and physiological signals.” “It relies on a method called "spectral gating" which is a form of Noise Gate.” “It works by computing a spectrogram of a signal (and optionally a noise signal) and estimating a noise threshold (or gate) for each frequency band of that signal/noise.” [source](https://github.com/timsainb/noisereduce)

### Perch 2.0

**neural-model** · by Google Research · unknown params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, nvidia · licence: Apache-2.0 · released 2025 · maintained

- **What it does:** A bioacoustics foundation model that classifies over 10k bird and other species and gives embeddings for agile few-shot search; int8 LiteRT and ONNX conversions exist, including one from Arm.
- **Good at:** Embeddings for building your own wildlife-sound detectors from a few examples; permissive licence.
- **Weak at:** The main repo warns parts are out of date and pip install may fail (practical tooling moved to Perch-Hoplite); macOS install difficult.
- **What people say:** Users running Perch over large audio sets report that the classifier's CSV output grew very large, and switching to partitioned Parquet shrank it substantially. Another reports register spills to local memory when computing embeddings on a few hundred GB of audio.
- **Links:** [Hugging Face](https://huggingface.co/Arm/perch-v2-int8-litert) · [Repo](https://github.com/google-research/perch)
- **Family** (as declared on Hugging Face): quantized from [ernensbjorn/perch-v2-int8-tflite](https://huggingface.co/ernensbjorn/perch-v2-int8-tflite)
- **Discussion:** [1](https://github.com/google-research/perch/pull/679) · [2](https://github.com/google-research/perch/issues/666)
- **Popularity:** 412 GitHub stars · 2 Hugging Face likes · 204 recent downloads · licence on record: apache-2.0

### RNNoise

**neural-model** · by Xiph.Org (Jean-Marc Valin) · tiny GRU network (well under 1M) params · needs about 5 MB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: BSD-3-Clause · released 2017 · maintained

- **What it does:** A C noise suppressor that combines classic DSP band features with a small recurrent network trained to predict per-band gains for 48 kHz mono speech.
- **Good at:** Negligible CPU cost, no dependencies, drops into voice chat, OBS and embedded audio chains.
- **Weak at:** Dated quality versus newer models; mono 16-bit 48 kHz input; music and non-stationary noise sometimes damaged.
- **What people say:** A voice-chat developer uses RNNoise and says it keeps non-speech sounds such as birdsong that voice-only filters remove. One commenter says its built-in voice activity detection beats Silero's, and another notes the model was retrained on crowdsourced data. One user reports trouble getting the dump_rnn.py weight-export script to work.
- **Links:** [Repo](https://github.com/xiph/rnnoise)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49727042) · [2](https://news.ycombinator.com/item?id=48003927) · [3](https://news.ycombinator.com/item?id=43800371) · [4](https://github.com/xiph/rnnoise/issues/8)
- **Popularity:** 5,989 GitHub stars · licence on record: BSD-3-Clause

### Silero VAD

**neural-model** · by Silero · about 2 MB file params · needs about 5 MB of memory (estimate) · runs on cpu, phone, browser · licence: MIT (one badge on the README says CC BY-NC 4.0, and users have asked about the ONNX file) · released 2020 · active

- **What it does:** A tiny voice activity detector for 8 and 16 kHz audio with PyTorch and ONNX builds that processes a 30 ms chunk in under a millisecond on one CPU thread.
- **Good at:** The default speech/non-speech gate in front of Whisper and other recognisers; many language ports.
- **Weak at:** Licence wording is inconsistent; first call is slow; behaves poorly on music or unusual sound.
- **What people say:** A discussion thread asks whether the v6.2.3 ONNX file is MIT or non-commercial; others ask about scaling, first-inference latency, subtitle timing and a Cloudflare Workers WASM build. A Hacker News thread on TEN VAD has commenters comparing it with Silero VAD and asking how it differs from WebRTC VAD, which shows Silero is the baseline people measure newcomers against.
- **Links:** [Repo](https://github.com/snakers4/silero-vad)
- **Discussion:** [1](https://github.com/snakers4/silero-vad/discussions) · [2](https://news.ycombinator.com/item?id=44518350)
- **Popularity:** 10,822 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50373463) · [2](https://news.ycombinator.com/item?id=50287289) · [3](https://news.ycombinator.com/item?id=49940790) · [4](https://news.ycombinator.com/item?id=49373052)

### SpeechBrain SepFormer (DNS4 16 kHz)

**neural-model** · by SpeechBrain · tens of millions params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-08 · maintained

- **What it does:** A transformer speech-enhancement model trained on the DNS Challenge 4 data and distributed through SpeechBrain.
- **Good at:** Ready-to-use enhancement with a simple Python API.
- **Weak at:** Too heavy for real-time on small CPUs; 16 kHz only.
- **What people say:** The one related comment points to SpeechBrain's SepFormer checkpoints as a speaker-separation option, which is a different task from this DNS4 enhancement model.
- **Links:** [Hugging Face](https://huggingface.co/speechbrain/sepformer-dns4-16k-enhancement)
- **Discussion:** [1](https://news.ycombinator.com/item?id=32366391)
- **Popularity:** 27 Hugging Face likes · 1,527 recent downloads · licence on record: apache-2.0

### TEN VAD

**neural-model** · by TEN Framework (Agora) · tiny (sub-megabyte class, size not on the page read) params · needs about 5 MB of memory (estimate) · runs on cpu, browser, phone · licence: Apache-2.0 with additional conditions (read the repository LICENSE; GitHub does not classify it) · released 2025-04 · active

- **What it does:** A low-latency, tiny voice activity detector with C, Python, WASM and Android/iOS builds aimed at voice agents and turn-taking.
- **Good at:** Very small and fast; frame-level decisions with quick speech-to-silence transitions; browser build.
- **Weak at:** Custom licence conditions; much less field history than Silero VAD or WebRTC VAD.
- **What people say:** The Show HN thread drew mostly positive first reactions and a question about how it differs from WebRTC VAD; commenters repeated the project's claim that it is smaller and faster than Silero, which was not independently confirmed there.
- **Links:** [Hugging Face](https://huggingface.co/TEN-framework/ten-vad) · [Repo](https://github.com/TEN-framework/ten-vad)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44518350)
- **Popularity:** 2,325 GitHub stars · 158 Hugging Face likes · 962 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “TEN VAD is a real-time voice activity detection system designed for enterprise use, providing accurate frame-level speech activity detection.” [source](https://huggingface.co/TEN-framework/ten-vad)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44518367) · [2](https://news.ycombinator.com/item?id=44518271) · [3](https://news.ycombinator.com/item?id=44441459)

### WebRTC audio processing and SpeexDSP

**classical-method** · by Google / Xiph.Org · needs about 5 MB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: BSD-style · released 2011 · maintained

- **What it does:** Classical DSP modules for acoustic echo cancellation, noise suppression and automatic gain control, used in every browser and in PipeWire and Linux voice-call stacks.
- **Good at:** Near-zero CPU, deterministic, battle-tested for calls.
- **Weak at:** Less effective than neural suppressors on non-stationary noise.
- **Research note (no link, unverified):** Considered the baseline all neural suppressors are compared against; not sourced from a specific thread.
- **Links:** [Home](https://webrtc.org/)

### YAMNet

**neural-model** · by Google · about 3.7M (MobileNetV1) params · needs about 20 MB of memory (estimate) · runs on cpu, phone, browser, npu · licence: Apache-2.0 · released 2019 · stale

- **What it does:** A depthwise-separable CNN that predicts 521 AudioSet sound classes from 16 kHz audio and also returns embeddings; shipped as a TF Hub model, in MediaPipe's audio classifier and in Qualcomm's AI Hub.
- **Good at:** The easiest tiny general sound tagger: tiny, quick, many ports (TFLite, MediaPipe, Qualcomm).
- **Weak at:** Dated accuracy; AudioSet labels are noisy and coarse; fixed 521-class label set.
- **Research note (no link, unverified):** Used as the default 'sound recognition' tutorial model and as a feature extractor for custom classifiers; newer EfficientAT and transformer taggers beat it where compute allows.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/MediaPipe-AudioClassifier-YAMNet) · [Home](https://www.tensorflow.org/hub/tutorials/yamnet)
- **Popularity:** 4,433 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Audio event classification model (yamnet.tflite, 4.1 MB, float32 PCM I/O with internal 8-bit weight quantization) trained on AudioSet to recognize 521 sound classes (speech, musical instruments, animals, alarms, environmental sounds) in the MediaPipe Audio Classifier (AudioClassifier) task.” [source](https://huggingface.co/litert-community/MediaPipe-AudioClassifier-YAMNet)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Intended applications: Real-time audio event tagging and acoustic scene recognition across the 521 AudioSet categories on mobile, web, desktop, and embedded devices.” [source](https://huggingface.co/litert-community/MediaPipe-AudioClassifier-YAMNet)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Limitations & considerations: Multi-label sound event classifier (not a speech-to-text ASR model or biometric speaker recognizer); expects 16 kHz mono audio normalized to \[-1.0, 1.0\].” [source](https://huggingface.co/litert-community/MediaPipe-AudioClassifier-YAMNet)

## Where to watch

- github.com/Rikorose/DeepFilterNet
- k2-fsa/sherpa-onnx speech enhancement and audio-tagging models
- birdnet-team and google-research/perch
- Hugging Face audio-classification and audio-to-audio tasks
- DNS Challenge community results (Microsoft)
- r/audioengineering and r/selfhosted for PipeWire noise-suppression setups
