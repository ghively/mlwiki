# Sound-event tagging

*Family: [Speech & audio](README.md) · 14 entries · maturity: mature · researched 2026-12-02*

Labels what is happening in an audio clip (dog bark, glass breaking, alarm, speech, music, hundreds of everyday sound classes), either per clip or over time.

**Uses:** Home Assistant or Frigate alerts for barking, crying, alarms or breaking glass; Auto-tagging sound libraries and field recordings; Content moderation or video indexing by sound; Pre-filtering long recordings before transcription or bioacoustic analysis; Zero-shot audio search with text queries

## State of play

Almost everything is trained on AudioSet's 527-class ontology. YAMNet (a 3.7M-parameter MobileNet) is still the model shipped inside Frigate and MediaPipe because it is tiny and Apache-2.0. Bigger transformers (AST, BEATs) lead accuracy, while efficient CNNs (PANNs MobileNets, EfficientAT, CED, and sherpa-onnx zipformer/CED tagging models) give most of that accuracy on a Raspberry Pi. Self-supervised encoders (Dasheng, BEATs) and contrastive models (LAION CLAP, including the new 2026 CLAP2 family) support zero-shot tagging from text prompts. Whisper-AT shows that a Whisper encoder can tag sounds as well as transcribe. Streaming accuracy on short 1-2 second windows is lower than on full 10 second clips for transformer models. Open problems: AudioSet licence and label noise, the 'speech' label firing constantly in smart-home use, and robust class names for security events.

## What's still missing

No small open tagger tuned for home-security classes (glass break, smoke alarm, forced entry) with a clean permissive licence, and no taxonomy beyond AudioSet that is widely adopted.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BEATs](#beats) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [CED (Consistent Ensemble Distillation: tiny / mini / small / base)](#ced-consistent-ensemble-distillation-tiny--mini--small--base) | neural-model | 50 MB | ≤16 GB | cpu, nvidia, phone | Apache-2.0 (HF weights); GPL-3.0 (code repo) | maintained |
| [CLAP (LAION CLAP and CLAP2)](#clap-laion-clap-and-clap2) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | CC0 (original code); Apache-2.0 (CLAP2 family) | active |
| [Dasheng (base / 0.6B / 1.2B)](#dasheng-base--06b--12b) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [EfficientAT (MobileNetV3 / DyMN)](#efficientat-mobilenetv3--dymn) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, phone | MIT | maintained |
| [Frigate audio detection](#frigate-audio-detection) | tool-app | 0.1 GB | ≤16 GB | cpu, nvidia, npu | MIT | active |
| [PaSST (Patchout spectrogram transformer)](#passt-patchout-spectrogram-transformer) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [sherpa-onnx audio tagging (zipformer / CED)](#sherpa-onnx-audio-tagging-zipformer--ced) | library | 0.1 GB | ≤16 GB | cpu, phone, browser, npu | Apache-2.0 | active |
| [YAMNet](#yamnet) | neural-model | 50 MB | ≤16 GB | cpu, phone, browser, mcu, npu | Apache-2.0 | maintained |
| [AST (Audio Spectrogram Transformer)](#ast-audio-spectrogram-transformer) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, browser | BSD-3-Clause | stale |
| [HTS-AT](#hts-at) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [OpenL3 and VGGish embeddings](#openl3-and-vggish-embeddings) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT (OpenL3); Apache-2.0 (VGGish) | superseded |
| [PANNs (CNN14, CNN10, CNN6, MobileNetV1/V2)](#panns-cnn14-cnn10-cnn6-mobilenetv1v2) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, phone | MIT code; weights published on Zenodo | stale |
| [Whisper-AT](#whisper-at) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | BSD-2-Clause | stale |

## Entries

### BEATs

**neural-model** · by Microsoft · ~90M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-12 · maintained

- **What it does:** Self-supervised audio pretraining with acoustic tokenizers; fine-tuned checkpoints give top-tier AudioSet tagging and the encoder is reused in audio LLMs such as NatureLM-audio.
- **Good at:** High accuracy and a strong frozen feature extractor for transfer.
- **Weak at:** Part of the large unilm repo (clunky to use); accuracy dropped noticeably in a streaming study when given only 2 s of context.
- **What people say:** Streaming-tagging papers use BEATs as the high-accuracy baseline that struggles with low-latency chunks.
- **Links:** [Repo](https://github.com/microsoft/unilm)
- **Discussion:** [1](https://arxiv.org/pdf/2305.17834)
- **Popularity:** 22,254 GitHub stars · licence on record: MIT

### CED (Consistent Ensemble Distillation: tiny / mini / small / base)

**neural-model** · by Xiaomi (mispeech; Heinrich Dinkel) · ~5.5M, 9.6M, 22M, 86M params · needs about 50 MB of memory (estimate) · runs on cpu, nvidia, phone · licence: Apache-2.0 (HF weights); GPL-3.0 (code repo) · released 2023-11 · maintained

- **What it does:** Small ViT-style audio taggers distilled from an ensemble; the tiny model has a few million parameters. sherpa-onnx ships ONNX versions for on-device audio tagging.
- **Good at:** Very small models with good AudioSet accuracy; ready-made ONNX for sherpa-onnx.
- **Weak at:** Code repository is GPL-3.0 while weights are Apache-2.0, which complicates redistribution; smaller community.
- **What people say:** One user reported a traceback when training the CED mini model with torch 1.13 and CUDA 11.6 after preparing the data, and asked how to fix it.
- **Links:** [Hugging Face](https://huggingface.co/mispeech/ced-tiny) · [Repo](https://github.com/RicherMans/CED)
- **Discussion:** [1](https://github.com/RicherMans/CED/issues/1)
- **Popularity:** 86 GitHub stars · 6 Hugging Face likes · 18,862 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/RicherMans/CED/issues/9) · [2](https://github.com/RicherMans/CED/issues/16)

### CLAP (LAION CLAP and CLAP2)

**neural-model** · by LAION · xxs to large (tens of millions to hundreds of millions) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC0 (original code); Apache-2.0 (CLAP2 family) · released 2023 (CLAP); 2026-10 (CLAP2) · active

- **What it does:** Contrastive language-audio models that embed sounds and text together for zero-shot tagging and audio search. CLAP2 comes in five sizes with GGUF builds.
- **Good at:** Tag with arbitrary text labels, no retraining; useful for search over sound libraries.
- **Weak at:** Less precise than supervised taggers on fixed classes; thresholds are fiddly.
- **What people say:** A recent transformers update broke load_state_dict for the CLAP text branch; a community patch removes the position_ids key to restore loading.
- **Links:** [Hugging Face](https://huggingface.co/laion/clap2-small-audioxl-s1B) · [Repo](https://github.com/LAION-AI/CLAP)
- **Discussion:** [1](https://github.com/LAION-AI/CLAP/pull/118)
- **Popularity:** 2,367 GitHub stars · 8 Hugging Face likes · 9,459 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “An audio tower and a text tower map audio clips and English text into a shared embedding space, so the models can be used for zero-shot audio classification, audio-text retrieval, and as general audio embeddings.” [source](https://huggingface.co/laion/clap2-small-audioxl-s1B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Intended use: zero-shot audio tagging and classification, audio-text retrieval, audio embeddings for downstream classifiers, and data curation (for example filtering or ranking audio by text queries).” [source](https://huggingface.co/laion/clap2-small-audioxl-s1B)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Not evaluated for audio longer than 30 s, for noisy-text or non-English queries, or for safety-critical use.” [source](https://huggingface.co/laion/clap2-small-audioxl-s1B)

### Dasheng (base / 0.6B / 1.2B)

**neural-model** · by Xiaomi (mispeech) · 86M / 0.6B / 1.2B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-06 · maintained

- **What it does:** Large self-supervised audio encoders pretrained on a huge audio pool, used for tagging, speaker and emotion tasks via light heads; the same team also released a denoiser and audio tokenizer.
- **Good at:** Strong general-purpose audio features for fine-tuning small classifiers.
- **Weak at:** Needs fine-tuning for a specific label set; big variants are overkill on edge.
- **Research note (no link, unverified):** Mostly used by researchers as a frozen encoder; Hub downloads are in the low thousands.
- **Links:** [Hugging Face](https://huggingface.co/mispeech/dasheng-base)
- **Popularity:** 13 Hugging Face likes · 3,806 recent downloads · licence on record: apache-2.0

### EfficientAT (MobileNetV3 / DyMN)

**neural-model** · by Florian Schmid et al. (JKU Linz) · 4M-68M (mn04 to mn40) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: MIT · released 2022-11 · maintained

- **What it does:** MobileNets distilled from transformers for AudioSet tagging, with a family of sizes for different latency budgets.
- **Good at:** Best accuracy-per-compute among CNN taggers; good Raspberry Pi and phone fit.
- **Weak at:** Research repo with limited packaging; last push November 2024.
- **What people say:** Cited in edge-evaluation papers as the efficient CNN family to pick when latency matters.
- **Links:** [Repo](https://github.com/fschmid56/EfficientAT) · [Paper](https://arxiv.org/abs/2211.04772)
- **Discussion:** [1](https://arxiv.org/abs/2509.14049)
- **Popularity:** 378 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/fschmid56/EfficientAT/issues/3) · [2](https://github.com/fschmid56/EfficientAT/issues/20) · [3](https://github.com/fschmid56/EfficientAT/issues/27) · [4](https://github.com/fschmid56/EfficientAT/issues/25) · [5](https://github.com/fschmid56/EfficientAT/issues/39)

### Frigate audio detection

**tool-app** · by Frigate / Blake Blackshear · YAMNet params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: MIT · released 2023 · active

- **What it does:** NVR feature that runs YAMNet on camera audio and fires events for chosen labels such as bark, fire alarm, scream, speech and yell, wired into Home Assistant and MQTT.
- **Good at:** Turnkey smart-home sound alerts alongside video detection with no extra hardware.
- **Weak at:** Limited to what YAMNet knows; labels must be tuned to avoid false triggers.
- **What people say:** Docs warn that common labels such as speech generate many events; the label list differs between docs versions, so verify against your installed labelmap.
- **Links:** [Repo](https://github.com/blakeblackshear/frigate) · [Home](https://docs.frigate.video/configuration/audio_detectors)
- **Discussion:** [1](https://docs.frigate.video/configuration/audio_detectors) · [2](https://github.com/blakeblackshear/frigate/discussions/19965)
- **Popularity:** 38,170 GitHub stars · licence on record: MIT

### PaSST (Patchout spectrogram transformer)

**neural-model** · by Koutini et al. (JKU) · ~86M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021 · maintained

- **What it does:** Audio transformer trained with Patchout to cut memory; AudioSet checkpoints for tagging and embeddings.
- **Good at:** Cheaper AST-style training and embeddings.
- **Weak at:** Larger than mobile models; repo has 32 open issues.
- **What people say:** A user hit a version clash between pytorch-lightning and sacred; upgrading pytorch-lightning fixed that error, but the sacred problem remained.
- **Links:** [Repo](https://github.com/kkoutini/PaSST)
- **Discussion:** [1](https://github.com/kkoutini/PaSST/issues/16)
- **Popularity:** 395 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/kkoutini/PaSST/issues/33)

### sherpa-onnx audio tagging (zipformer / CED)

**library** · by k2-fsa · zipformer small to CED base params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, npu · licence: Apache-2.0 · released 2024-04 · active

- **What it does:** ONNX audio-tagging models trained with icefall (zipformer) or converted from CED, callable from C, C++, Python, Kotlin, Swift and WASM.
- **Good at:** No PyTorch dependency; easy phone and embedded deployment.
- **Weak at:** Fewer tuning options than full training frameworks; AudioSet taxonomy only.
- **Research note (no link, unverified):** Part of the actively developed sherpa-onnx stack used by many embedded voice projects.
- **Links:** [Hugging Face](https://huggingface.co/k2-fsa/sherpa-onnx-zipformer-audio-tagging-2024-04-09) · [Repo](https://github.com/k2-fsa/sherpa-onnx)
- **Popularity:** 16,401 GitHub stars · 1 Hugging Face likes · licence on record: apache-2.0

### YAMNet

**neural-model** · by Google · ~3.7M (MobileNetV1) params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, mcu, npu · licence: Apache-2.0 · released 2019 · maintained

- **What it does:** Mel-spectrogram MobileNet that predicts 521 AudioSet classes every 0.48 s; the model behind Frigate's built-in audio detection and MediaPipe's audio classifier.
- **Good at:** Tiny, runs everywhere including microcontrollers and TFLite; good coverage of household sounds.
- **Weak at:** Dated accuracy; 'speech' triggers constantly; related classes like glass breaking are scattered across several labels you must map yourself.
- **What people say:** Frigate's docs note that speech and similar frequent labels generate many events so users should enable only a small set, and users on Frigate discussions ask how to trigger on any noise or group related labels.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/MediaPipe-AudioClassifier-YAMNet) · [Repo](https://github.com/tensorflow/models)
- **Discussion:** [1](https://docs.frigate.video/configuration/audio_detectors) · [2](https://github.com/blakeblackshear/frigate/discussions/19965)
- **Popularity:** 77,630 GitHub stars · 4,433 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Audio event classification model (yamnet.tflite, 4.1 MB, float32 PCM I/O with internal 8-bit weight quantization) trained on AudioSet to recognize 521 sound classes (speech, musical instruments, animals, alarms, environmental sounds) in the MediaPipe Audio Classifier (AudioClassifier) task.” [source](https://huggingface.co/litert-community/MediaPipe-AudioClassifier-YAMNet)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Intended applications: Real-time audio event tagging and acoustic scene recognition across the 521 AudioSet categories on mobile, web, desktop, and embedded devices.” [source](https://huggingface.co/litert-community/MediaPipe-AudioClassifier-YAMNet)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Limitations & considerations: Multi-label sound event classifier (not a speech-to-text ASR model or biometric speaker recognizer); expects 16 kHz mono audio normalized to \[-1.0, 1.0\].” [source](https://huggingface.co/litert-community/MediaPipe-AudioClassifier-YAMNet)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48354633) · [2](https://news.ycombinator.com/item?id=49940790)

### AST (Audio Spectrogram Transformer)

**neural-model** · by MIT (Yuan Gong et al.) · ~87M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: BSD-3-Clause · released 2021 · stale

- **What it does:** Vision-transformer-style audio tagger with several AudioSet fine-tunes available through Transformers, plus ONNX for Transformers.js.
- **Good at:** Excellent accuracy on AudioSet with trivial Transformers integration (1.6M monthly downloads).
- **Weak at:** Heavy compared with MobileNet-class models; fixed 10 s input unless adapted; weaker on very short windows.
- **Research note (no link, unverified):** The default 'audio classification' example in Hugging Face tutorials; practitioners needing real-time edge use move to EfficientAT or CED.
- **Links:** [Hugging Face](https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593) · [Repo](https://github.com/YuanGongND/ast)
- **Family** (as declared on Hugging Face): others here built on it: [AI-Music-Detection AST classifiers](../speech-audio/audio-deepfake-and-ai-music-detection.md#ai-music-detection-ast-classifiers), [Community fine-tunes of AST and wav2vec2 for heart sounds](../speech-audio/medical-audio-cough-heart-and-lung-sound-classification.md#community-fine-tunes-of-ast-and-wav2vec2-for-heart-sounds)
- **Popularity:** 1,485 GitHub stars · 384 Hugging Face likes · 1,576,518 recent downloads · licence on record: bsd-3-clause
- **Discussions that name it:** [1](https://github.com/YuanGongND/ast/issues/62) · [2](https://github.com/YuanGongND/ast/issues/84) · [3](https://github.com/YuanGongND/ast/issues/91)

### HTS-AT

**neural-model** · by Chen et al. · ~30M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · stale

- **What it does:** Swin-style hierarchical audio transformer for classification and event detection.
- **Good at:** Efficient classification and DESED localisation.
- **Weak at:** Single-GPU training; 26 open issues.
- **Research note (no link, unverified):** Used as the audio encoder in CLAP.
- **Links:** [Repo](https://github.com/RetroCirce/HTS-Audio-Transformer)
- **Popularity:** 511 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “HTS-AT is an efficient and light-weight audio transformer with a hierarchical structure and has only 30 million parameters.” [source](https://github.com/RetroCirce/HTS-Audio-Transformer)

### OpenL3 and VGGish embeddings

**neural-model** · by NYU MARL; Google · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (OpenL3); Apache-2.0 (VGGish) · released 2017 (VGGish); 2019 (OpenL3) · superseded

- **What it does:** Older general audio embeddings used for classification, search and anomaly detection.
- **Good at:** Still used as simple feature extractors for small classifiers and in legacy pipelines.
- **Weak at:** Superseded by BEATs, CLAP and Perch; torchvggish is archived; OpenL3 idle since 2023.
- **Research note (no link, unverified):** Frequently seen in older tutorials; new projects choose newer encoders.
- **Links:** [Repo](https://github.com/marl/openl3)
- **Popularity:** 606 GitHub stars · licence on record: MIT

### PANNs (CNN14, CNN10, CNN6, MobileNetV1/V2)

**neural-model** · by Qiuqiang Kong et al. (University of Surrey / ByteDance) · 4M (MobileNetV2) to ~80M (CNN14) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: MIT code; weights published on Zenodo · released 2019 · stale

- **What it does:** Large-scale pretrained audio neural networks trained on AudioSet; the classic tagging and transfer-learning backbones with sound-event detection variants.
- **Good at:** Strong, simple baselines; MobileNet variants fit Raspberry Pi; ONNX and LiteRT conversions exist.
- **Weak at:** Repo last pushed 2024; surpassed by AST, BEATs and EfficientAT for accuracy and speed.
- **What people say:** A 2025 study of PANNs, MobileNetV3 and ConvNeXt-tiny on a Raspberry Pi shows they are still the usual edge baselines.
- **Links:** [Repo](https://github.com/qiuqiangkong/audioset_tagging_cnn) · [Paper](https://arxiv.org/abs/2509.14049)
- **Discussion:** [1](https://arxiv.org/abs/2509.14049)
- **Popularity:** 1,802 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “The PANNs have been used for audio tagging and sound event detection.” [source](https://github.com/qiuqiangkong/audioset_tagging_cnn)
- **Discussions that name it:** [1](https://github.com/qiuqiangkong/audioset_tagging_cnn/issues/30) · [2](https://github.com/qiuqiangkong/audioset_tagging_cnn/issues/23) · [3](https://github.com/qiuqiangkong/audioset_tagging_cnn/issues/2) · [4](https://github.com/qiuqiangkong/audioset_tagging_cnn/issues/32) · [5](https://github.com/qiuqiangkong/audioset_tagging_cnn/issues/17)

### Whisper-AT

**neural-model** · by Yuan Gong (MIT) · Whisper-tiny to large plus tagging head params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-2-Clause · released 2023-07 · stale

- **What it does:** Adds an audio-tagging head to frozen Whisper so one model transcribes speech and labels background sounds.
- **Good at:** One forward pass for both transcript and sound tags; noise-aware ASR insight.
- **Weak at:** Repo idle since 2024; not tuned for real-time use.
- **Research note (no link, unverified):** A neat demo that Whisper encodes non-speech sounds; rarely deployed in production.
- **Links:** [Repo](https://github.com/YuanGongND/whisper-at)
- **Popularity:** 429 GitHub stars · licence on record: BSD-2-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Whisper-AT is a joint audio tagging and speech recognition model.” [source](https://github.com/YuanGongND/whisper-at)

## Where to watch

- Frigate and Home Assistant audio threads
- k2-fsa/sherpa-onnx and icefall
- mispeech (Xiaomi) on the Hub
- DCASE challenge task pages
- LAION audio models
- arXiv cs.SD 'audio tagging' and 'sound event detection'
