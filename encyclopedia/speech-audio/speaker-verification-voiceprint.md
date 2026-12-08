# Speaker verification (voiceprint)

*Family: [Speech & audio](README.md) · 10 entries · maturity: mature · researched 2026-12-02*

Turns a short clip of speech into a fixed-length voiceprint (embedding) so you can check whether two clips come from the same person or match an enrolled speaker.

**Uses:** Ignore the TV and only answer enrolled household members; Voice-based access control or per-user assistant profiles; Labelling speakers inside diarization pipelines; Finding the same speaker across a podcast archive; Conditioning voice-cloning or target-speaker models

## State of play

The workhorse models are small ResNet, ECAPA-TDNN, TitaNet and CAM++ style embedders in the 1-30M parameter range, and they all run comfortably on a CPU. The standard open toolkits are SpeechBrain, WeSpeaker, NVIDIA NeMo and 3D-Speaker, and almost every diarization pipeline (pyannote, Senko, diarize, sherpa-onnx) quietly reuses one of them. 2026 brought ReDimNet2, which scales from about 1M to 12M parameters and is the most interesting new architecture, plus codec-robust variants aimed at phone-call audio. Weights trained on VoxCeleb inherit that dataset's research-oriented terms, so licences range from Apache-2.0 to CC-BY-4.0 and CC-BY-NC; check each checkpoint. Open problems are very short clips (under a second), telephone and codec mismatch, and spoofing (voice clones fool any embedding model); anti-spoofing is a separate, thinly covered task.

## What's still missing

No widely used open anti-spoofing / replay-attack detector bundled with an embedder; no open embedder explicitly trained for sub-second clips; most checkpoints inherit research-only VoxCeleb data terms, so clean commercial-licence weights are scarce.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [3D-Speaker (CAM++, ERes2Net, ERes2NetV2)](#3d-speaker-cam-eres2net-eres2netv2) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, phone, npu | Apache-2.0 (code); weights on ModelScope, per-model terms | maintained |
| [ECAPA2](#ecapa2) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-4.0 (non-commercial) | maintained |
| [NVIDIA TitaNet (Large / Medium / Small)](#nvidia-titanet-large--medium--small) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, phone | CC-BY-4.0 | maintained |
| [ReDimNet / ReDimNet2 (B0-B6) and ReDimNet2+](#redimnet--redimnet2-b0-b6-and-redimnet2) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple, phone | MIT (code); check each checkpoint, ReDimNet2+ is Apache-2.0 | active |
| [sherpa-onnx speaker embedding and speaker ID](#sherpa-onnx-speaker-embedding-and-speaker-id) | library | 0.2 GB | ≤16 GB | cpu, phone, browser, mcu, npu, nvidia | Apache-2.0 | active |
| [SpeechBrain ECAPA-TDNN (spkrec-ecapa-voxceleb)](#speechbrain-ecapa-tdnn-spkrec-ecapa-voxceleb) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (trained on VoxCeleb, which has research-oriented terms) | maintained |
| [WeSpeaker (ResNet34/293, ECAPA, CAM++, ReDimNet checkpoints)](#wespeaker-resnet34293-ecapa-cam-redimnet-checkpoints) | library | 0.3 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | Apache-2.0 code; many pretrained weights are CC-BY-4.0 or Apache-2.0 depending on training data | active |
| [Kaldi i-vector / x-vector + PLDA recipes](#kaldi-i-vector--x-vector--plda-recipes) | classical-method | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [microsoft/wavlm-base-plus-sv (x-vector head on WavLM)](#microsoftwavlm-base-plus-sv-x-vector-head-on-wavlm) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, browser | unspecified on the model card (WavLM code is MIT) | stale |
| [Resemblyzer (GE2E d-vector)](#resemblyzer-ge2e-d-vector) | library | 0.2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |

## Entries

### 3D-Speaker (CAM++, ERes2Net, ERes2NetV2)

**neural-model** · by Alibaba / ModelScope · ~5M-25M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, phone, npu · licence: Apache-2.0 (code); weights on ModelScope, per-model terms · released 2023 · maintained

- **What it does:** Toolkit and checkpoints for speaker verification and diarization, including CAM++ (context-aware masking, small and fast) and ERes2Net. Also provides a Chinese-heavy training set and diarization recipes that other projects copy.
- **Good at:** Small, fast Mandarin and English embeddings; CAM++ is the usual choice when latency and CPU cost matter; broadly converted to ONNX, MNN and vendor NPUs.
- **Weak at:** Documentation and discussions skew Chinese; weights are hosted on ModelScope, so Hub-first workflows need conversions; last repo push was December 2025.
- **What people say:** The Senko diarizer explicitly says it is a heavily optimised version of the 3D-Speaker pipeline, and several 2026 ports (QNN, MNN, Axera NPU) target CAM++ and ERes2NetV2, so people treat it as the edge-friendly option.
- **Links:** [Repo](https://github.com/modelscope/3D-Speaker) · [Paper](https://arxiv.org/abs/2303.00332)
- **Discussion:** [1](https://github.com/narcotic-sh/senko)
- **Popularity:** 3,230 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45106442) · [2](https://github.com/modelscope/3D-Speaker/issues/52) · [3](https://github.com/modelscope/3D-Speaker/issues/203) · [4](https://github.com/modelscope/3D-Speaker/issues/139)

### ECAPA2

**neural-model** · by IDLab (Ghent University) · ~27M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2023-08 · maintained

- **What it does:** Successor to ECAPA-TDNN with hierarchical feature aggregation, published as a ready-to-load checkpoint on the Hub.
- **Good at:** Higher accuracy than classic ECAPA at similar footprint; simple load-and-embed API.
- **Weak at:** Non-commercial licence blocks product use; small ecosystem; no ONNX/edge conversions in the main repo.
- **Research note (no link, unverified):** Liked on the Hub (25 likes with no listed downloads, because it is loaded by code) but rarely mentioned in practitioner threads; people needing a commercial licence pick WeSpeaker or SpeechBrain instead.
- **Links:** [Hugging Face](https://huggingface.co/Jenthe/ECAPA2)
- **Popularity:** 25 Hugging Face likes · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ECAPA2 is a hybrid neural network architecture and training strategy for generating robust speaker embeddings.” [source](https://huggingface.co/Jenthe/ECAPA2)

### NVIDIA TitaNet (Large / Medium / Small)

**neural-model** · by NVIDIA · 6M-25M (Small to Large) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: CC-BY-4.0 · released 2022-07 · maintained

- **What it does:** A 1D depth-wise separable convolution embedder with global context pooling, shipped as a NeMo checkpoint and used inside NeMo's diarization pipelines. Community ports now exist for ONNX, GGUF and Core ML.
- **Good at:** Strong general-purpose English embeddings at small size; integrates directly with NeMo clustering diarization; many ready-made edge conversions.
- **Weak at:** NeMo dependency is heavy unless you use a converted ONNX/GGUF build; English-centric training; short-clip behaviour is mixed.
- **What people say:** A November 2026 preprint on sub-second speaker embedding for voice agents found TitaNet and ECAPA close to each other and CAM++ generalising best on very short raw clips, so there is no clear winner for short utterances. Community GGUF and Core ML conversions appeared in 2026, which suggests demand for running it outside NeMo.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/speakerverification_en_titanet_large) · [Repo](https://github.com/NVIDIA-NeMo/Speech) · [Paper](https://arxiv.org/abs/2110.04410)
- **Discussion:** [1](https://arxiv.org/pdf/2611.09516)
- **Popularity:** 18,809 GitHub stars · 132 Hugging Face likes · 85,758 recent downloads · licence on record: cc-by-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TitaNet model is a depth-wise separable conv1D model for Speaker Verification and diarization tasks.” [source](https://huggingface.co/nvidia/speakerverification_en_titanet_large)

### ReDimNet / ReDimNet2 (B0-B6) and ReDimNet2+

**neural-model** · by IDRnD / PalabraAI (ReDimNet2+ by lab260) · 1.1M-12.3M (ReDimNet2 B0-B6) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: MIT (code); check each checkpoint, ReDimNet2+ is Apache-2.0 · released 2026-03 · active

- **What it does:** Reshape-dimensions architecture that moves between 1D and 2D processing and, in version 2, pools over time so channels can scale without proportional compute. Seven sizes from B0 to B6 loadable with torch.hub; ReDimNet2+ is a robustness fine-tune for codec and channel mismatch producing 192-d embeddings.
- **Good at:** Excellent accuracy for the parameter count, with a size ladder from microcontroller-class to server-class; community ONNX, Core ML and QNN conversions already exist.
- **Weak at:** Very new, so far less battle-tested; default checkpoint is VoxCeleb2-only; roadmap items in the repo are still being filled in.
- **What people say:** Appeared on the Hub within weeks of the paper and picked up Core ML, ONNX and Chinese-language conversions quickly, which signals practitioner interest as a successor to ResNet34 and ECAPA. The repo roadmap still lists planned items, so check which checkpoints are actually downloadable.
- **Links:** [Hugging Face](https://huggingface.co/lab260/redimnet2-plus) · [Repo](https://github.com/PalabraAI/redimnet2) · [Paper](https://arxiv.org/abs/2603.11841)
- **Discussion:** [1](https://github.com/PalabraAI/redimnet2/wiki)
- **Popularity:** 128 GitHub stars · 6 Hugging Face likes · 287 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ReDimNet2+ is a robustness-oriented adaptation of the compact ReDimNet2-B6 backbone for Automatic Speaker Verification (ASV), trained for robustness to channel and codec mismatch (compression, telephony codecs, noise, reverberation).” [source](https://huggingface.co/lab260/redimnet2-plus)
- **Discussions that name it:** [1](https://github.com/PalabraAI/redimnet2/issues/6) · [2](https://github.com/PalabraAI/redimnet2/issues/3)

### sherpa-onnx speaker embedding and speaker ID

**library** · by k2-fsa (Next-gen Kaldi) · n/a (runs 3D-Speaker, WeSpeaker, NeMo embedders as ONNX) params · needs about 0.2 GB of memory (estimate) · runs on cpu, phone, browser, mcu, npu, nvidia · licence: Apache-2.0 · released 2023 · active

- **What it does:** Cross-platform runtime that wraps pretrained embedders for speaker identification and verification, alongside ASR, VAD, diarization and enhancement. Bindings for C, C++, Python, Go, Swift, Kotlin, WASM and more.
- **Good at:** Runs voiceprints on phones, Raspberry Pi, RISC-V boards and in the browser without PyTorch; one dependency for the whole speech stack.
- **Weak at:** You choose and convert the model yourself; accuracy is whatever the underlying embedder gives; enrolment management is minimal.
- **What people say:** Very active repo (pushed the day of research) that keeps adding new denoisers, diarizers and NPU backends, so many edge projects standardise on it.
- **Links:** [Repo](https://github.com/k2-fsa/sherpa-onnx)
- **Discussion:** [1](https://github.com/k2-fsa/sherpa-onnx/pull/3276)
- **Popularity:** 16,401 GitHub stars · licence on record: Apache-2.0

### SpeechBrain ECAPA-TDNN (spkrec-ecapa-voxceleb)

**neural-model** · by SpeechBrain · ~20M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (trained on VoxCeleb, which has research-oriented terms) · released 2022-03 · maintained

- **What it does:** The most downloaded standalone speaker-verification checkpoint on the Hub: a 192-dimensional ECAPA-TDNN embedder with a simple cosine-score API inside SpeechBrain. Also ships a classifier head over VoxCeleb speakers.
- **Good at:** Drop-in 'is this the same person' scoring with a few lines of Python; well documented; runs on CPU in real time.
- **Weak at:** Needs a few seconds of clean speech; degrades on telephone audio, strong noise and very short clips; no built-in anti-spoofing.
- **What people say:** It is the default speaker encoder in many hobby and self-hosted voice tools (for example the local-first whospeaks diarization package lists SpeechBrain ECAPA embeddings in its CPU profile). Newer WeSpeaker and ReDimNet2 checkpoints are usually chosen when people want the best accuracy per megabyte.
- **Links:** [Hugging Face](https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb) · [Repo](https://github.com/speechbrain/speechbrain)
- **Discussion:** [1](https://pypi.org/project/whospeaks/)
- **Popularity:** 11,964 GitHub stars · 366 Hugging Face likes · 2,556,504 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This repository provides all the necessary tools to perform speaker verification with a pretrained ECAPA-TDNN model using SpeechBrain.” “The prediction is 1 if the two signals in input are from the same speaker and 0 otherwise.” [source](https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb)

### WeSpeaker (ResNet34/293, ECAPA, CAM++, ReDimNet checkpoints)

**library** · by WeNet community (wenet-e2e) · 6.6M (ResNet34) to ~29M (ResNet293) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: Apache-2.0 code; many pretrained weights are CC-BY-4.0 or Apache-2.0 depending on training data · released 2023 · active

- **What it does:** Production-oriented speaker verification and diarization toolkit with a model zoo, ONNX export and C++ runtime. Its ResNet34-LM checkpoint is the embedding model used inside pyannote's diarization pipelines.
- **Good at:** Best accuracy-per-size family for general use; clean export to ONNX; wide ecosystem (pyannote, Senko, diarize, FluidAudio, sherpa-onnx all reuse its models).
- **Weak at:** Per-checkpoint licences vary and must be read; documentation is thinner than SpeechBrain's; larger variants are overkill on CPU.
- **What people say:** A Show HN diarization author built their CPU pipeline around Silero VAD plus WeSpeaker ResNet34 embeddings and found speaker counting, not the embeddings, the hard part. The pyannote-packaged ResNet34-LM copy has millions of downloads, so in practice many people use WeSpeaker without knowing it.
- **Links:** [Hugging Face](https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet34-LM) · [Repo](https://github.com/wenet-e2e/wespeaker)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47233487)
- **Popularity:** 1,479 GitHub stars · 11 Hugging Face likes · 12,146 recent downloads · licence on record: cc-by-4.0
- **Discussions that name it:** [1](https://github.com/wenet-e2e/wespeaker/issues/118) · [2](https://github.com/wenet-e2e/wespeaker/issues/221) · [3](https://github.com/wenet-e2e/wespeaker/issues/114) · [4](https://news.ycombinator.com/item?id=49713493)

### Kaldi i-vector / x-vector + PLDA recipes

**classical-method** · by Kaldi community (JHU) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2011 · stale

- **What it does:** The pre-deep-learning speaker recognition stack: MFCC features, a universal background model, i-vectors or early x-vectors, then PLDA scoring. Still the reference for how evaluations are defined.
- **Good at:** Fully understood, CPU-only, trainable on small in-domain data; good teaching material.
- **Weak at:** Clearly behind modern neural embedders; building Kaldi is painful; no maintained pretrained models you can drop in.
- **Research note (no link, unverified):** Mentioned mostly as the baseline new papers compare against; practitioners starting fresh skip it.
- **Links:** [Repo](https://github.com/kaldi-asr/kaldi)
- **Popularity:** 15,518 GitHub stars

### microsoft/wavlm-base-plus-sv (x-vector head on WavLM)

**neural-model** · by Microsoft · ~95M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: unspecified on the model card (WavLM code is MIT) · released 2022-03 · stale

- **What it does:** WavLM self-supervised encoder with an x-vector head fine-tuned on VoxCeleb, exposed through the Transformers AudioXVector API. A Transformers.js build runs it in the browser.
- **Good at:** Easiest path if you already live in Hugging Face Transformers or the browser; decent robustness from large-scale pretraining.
- **Weak at:** Much bigger than purpose-built embedders for similar quality; licence is not stated on the card; no updates since 2022.
- **Research note (no link, unverified):** Nearly 900k downloads, mostly from tutorials and notebooks, but practitioners building real pipelines tend to move to WeSpeaker or ECAPA for size and speed.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/wavlm-base-plus-sv)
- **Popularity:** 60 Hugging Face likes · 915,291 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “WavLM is built based on the HuBERT framework, with an emphasis on both spoken content modeling and speaker identity preservation.” [source](https://huggingface.co/microsoft/wavlm-base-plus-sv)

### Resemblyzer (GE2E d-vector)

**library** · by Resemble AI · small (17 MB checkpoint) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2019 · stale

- **What it does:** Tiny LSTM voice encoder trained with the GE2E loss. One call gives a 256-d voice embedding; used for quick speaker comparison and as conditioning for older voice-cloning systems.
- **Good at:** Dead-simple, tiny and fast; still fine for rough 'same voice?' checks and clustering clean studio audio.
- **Weak at:** Clearly behind modern embedders on noisy or varied audio; repo last pushed October 2023.
- **Research note (no link, unverified):** Still shows up in hobby diarization and voice-clone tutorials because it is easy to install, but newer projects treat it as legacy.
- **Links:** [Repo](https://github.com/resemble-ai/Resemblyzer)
- **Popularity:** 3,312 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Speaker verification: create a voice profile for a person from a few seconds of speech (5s - 30s) and compare it to that of new audio.” [source](https://github.com/resemble-ai/Resemblyzer)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It currently works best on English language only, but should still be able to perform somewhat decently on other languages.” [source](https://github.com/resemble-ai/Resemblyzer)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43820014) · [2](https://news.ycombinator.com/item?id=43160037) · [3](https://news.ycombinator.com/item?id=22226944)

## Where to watch

- SpeechBrain, WeSpeaker and 3D-Speaker repos
- PalabraAI/redimnet2 and lab260 on the Hub
- NVIDIA NeMo Speech releases
- VoxCeleb / VoxBlink / CN-Celeb dataset licences
- Interspeech and ICASSP speaker-verification tracks (arXiv cs.SD)
- huggingface.co/models?pipeline_tag=audio-classification&search=speaker
