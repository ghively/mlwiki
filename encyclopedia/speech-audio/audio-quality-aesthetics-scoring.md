# Audio quality / aesthetics scoring

*Family: [Speech & audio](README.md) · 13 entries · maturity: mature · researched 2026-12-02*

Predicts how good a clip sounds (naturalness, noise, production quality, enjoyment) without a reference recording, or compares degraded audio to a reference.

**Uses:** rank TTS and voice-conversion outputs; clean up training datasets by filtering bad clips; monitor call and meeting audio quality; score generated music and sound effects; reward signals for training audio models

## State of play

UTMOS (and the later UTMOSv2) is the go-to predictor of speech naturalness, DNSMOS is the go-to for noise and enhancement, and Meta's Audiobox Aesthetics scores production quality, content complexity, enjoyment and usefulness across speech, music and sound. Reference-based classics (PESQ, STOI, ViSQOL) are still used when a clean reference exists. Toolkits such as VERSA and TTSDS bundle many metrics together. Practitioners warn that no single score captures what listeners care about, that recent TTS has pushed past what older predictors were trained on, and that stochastic inference can make scores jump between runs. Music has its own scorers such as SongEval.

## What's still missing

There is no open, well-validated quality predictor for modern expressive neural TTS and for full-band stereo music; most scorers are 16 kHz mono. No good open scorer for singing voice synthesis naturalness exists beyond SongEval.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Audiobox Aesthetics](#audiobox-aesthetics) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-4.0 | maintained |
| [Distill-MOS](#distill-mos) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | custom (see repo) | active |
| [DNSMOS (P.808 and P.835)](#dnsmos-p808-and-p835) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, browser | CC-BY-4.0 (repo) | maintained |
| [PESQ and STOI (python-pesq, pystoi)](#pesq-and-stoi-python-pesq-pystoi) | classical-method | 0.1 GB | ≤16 GB | cpu | MIT wrappers (the P.862 algorithm has its own ITU terms) | maintained |
| [SongEval aesthetics scorer](#songeval-aesthetics-scorer) | neural-model | 3 GB | ≤16 GB | cpu, nvidia | code Apache-2.0; checkpoints CC-BY-NC-SA-4.0; needs MuQ backbone (CC-BY-NC-4.0) | maintained |
| [TorchAudio-SQUIM](#torchaudio-squim) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | BSD-2-Clause code; SquimSubjective weights CC-BY-NC-4.0 | maintained |
| [TTSDS (TTSDS2)](#ttsds-ttsds2) | library | ? | ? | cpu, nvidia | unspecified | active |
| [UTMOS (UTMOS22 strong learner, SpeechMOS)](#utmos-utmos22-strong-learner-speechmos) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT (SpeechMOS and torch-native ports) | maintained |
| [UTMOSv2](#utmosv2) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [VERSA](#versa) | library | ? | ? | cpu, nvidia | Apache-2.0 | active |
| [ViSQOL](#visqol) | classical-method | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [MOSNet / SSL-MOS (mos-finetune-ssl)](#mosnet--ssl-mos-mos-finetune-ssl) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | superseded |
| [NISQA](#nisqa) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### Audiobox Aesthetics

**neural-model** · by Meta FAIR · about 0.1B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-4.0 · released 2025-02 · maintained

- **What it does:** A WavLM-based model that scores speech, music and sound on four axes: production quality, production complexity, content enjoyment and content usefulness. Input is downsampled to 16 kHz mono.
- **Good at:** One model for speech, music and sound with multi-axis scores; permissive licence; pip install; ONNX port exists.
- **Weak at:** 16 kHz mono input throws away high-frequency and spatial information, which users noticed for film and music at 44.1 or 48 kHz.
- **What people say:** A GitHub thread asks whether downsampling to 16 kHz hurts quality scoring of full-band content and the authors confirm training used 16 kHz mono; TTS evaluation papers adopt its production quality axis because it correlates with listener MOS.
- **Links:** [Hugging Face](https://huggingface.co/facebook/audiobox-aesthetics) · [Repo](https://github.com/facebookresearch/audiobox-aesthetics) · [Paper](https://arxiv.org/abs/2502.05139)
- **Discussion:** [1](https://github.com/facebookresearch/audiobox-aesthetics/issues/5) · [2](https://arxiv.org/html/2506.19441v1)
- **Popularity:** 787 GitHub stars · 55 Hugging Face likes · 408,557 recent downloads · licence on record: cc-by-4.0
- **Discussions that name it:** [1](https://github.com/facebookresearch/audiobox-aesthetics/issues/10)

### Distill-MOS

**neural-model** · by Microsoft Research · compact params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: custom (see repo) · released 2025 · active

- **What it does:** A compact speech quality assessment model distilled from a larger wav2vec 2.0 XLS-R based predictor and pruned; pip install distillmos.
- **Good at:** Much smaller and faster than the XLS-R teacher, suited to scoring large datasets.
- **Weak at:** Little independent testing and a custom licence.
- **Research note (no link, unverified):** No public discussion found beyond the repo.
- **Links:** [Repo](https://github.com/microsoft/Distill-MOS)
- **Popularity:** 58 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Distill-MOS is a compact and efficient speech quality assessment model learned from a larger speech quality assessment model based on wav2vec2.0 XLS-R embeddings.” [source](https://github.com/microsoft/Distill-MOS)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model released in this repository takes a short speech recording as input and predicts its perceptual speech quality by providing an estimated mean opinion score (MOS).” [source](https://github.com/microsoft/Distill-MOS)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model may not generalize to unseen tasks or languages.” “Use of the model in unsupported scenarios may result in wrong or misleading speech quality estimates.” [source](https://github.com/microsoft/Distill-MOS)

### DNSMOS (P.808 and P.835)

**neural-model** · by Microsoft · small ONNX models params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: CC-BY-4.0 (repo) · released 2020 · maintained

- **What it does:** ONNX models from the Deep Noise Suppression challenge that predict overall quality, signal quality and background noise quality (P.835) and a P.808-style MOS for noisy or enhanced speech.
- **Good at:** Fast, small and consistent for noise-suppression evaluation; often used as the headline reference-free metric.
- **Weak at:** Built for enhancement, not TTS naturalness, so it is less sensitive to synthetic artefacts; the full challenge repo is very large to clone.
- **What people say:** Issues complain about the huge clone size and missing helper CSVs; evaluation papers use its overall score as a stable metric for TTS because it is consistent across runs and not biased toward clip length.
- **Links:** [Hugging Face](https://huggingface.co/prj-beatrice/dnsmos-torch-native) · [Repo](https://github.com/microsoft/DNS-Challenge)
- **Discussion:** [1](https://github.com/microsoft/DNS-Challenge/issues/43)
- **Popularity:** 1,484 GitHub stars · 1 Hugging Face likes · 68 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=36226550) · [2](https://news.ycombinator.com/item?id=36227732)

### PESQ and STOI (python-pesq, pystoi)

**classical-method** · by community wrappers (ITU algorithms) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT wrappers (the P.862 algorithm has its own ITU terms) · released 2018 · maintained

- **What it does:** Standard reference-based metrics for speech quality (PESQ) and intelligibility (STOI) as Python packages.
- **Good at:** Universally understood, CPU-only metrics for enhancement and codec work.
- **Weak at:** Need a clean aligned reference; poor match to modern neural TTS and codecs.
- **Research note (no link, unverified):** Still reported in nearly every enhancement paper even though they are known to disagree with human ratings on neural codecs.
- **Links:** [Repo](https://github.com/ludlows/PESQ) · [Home](https://github.com/mpariente/pystoi)
- **Popularity:** 635 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ludlows/PESQ/pull/7) · [2](https://github.com/ludlows/PESQ/pull/16) · [3](https://github.com/ludlows/PESQ/issues/12) · [4](https://github.com/ludlows/PESQ/issues/45) · [5](https://github.com/ludlows/PESQ/issues/14)

### SongEval aesthetics scorer

**neural-model** · by ASLP lab (Northwestern Polytechnical University) · MuQ-based, medium params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: code Apache-2.0; checkpoints CC-BY-NC-SA-4.0; needs MuQ backbone (CC-BY-NC-4.0) · released 2025-05 · maintained

- **What it does:** Scores full-length songs (vocals plus accompaniment) on five aesthetic dimensions: overall coherence, memorability, naturalness of vocal breathing and phrasing, clarity of structure and overall musicality.
- **Good at:** One of the few open scorers for song aesthetics; useful as a filter for generated music.
- **Weak at:** Non-commercial checkpoints and dependency chain.
- **What people say:** A licence-clarification issue shows two conflicting statements in the repo; maintainers confirm code is Apache but trained checkpoints are non-commercial, and a user notes the backbone adds another non-commercial layer.
- **Links:** [Repo](https://github.com/ASLP-lab/SongEval) · [Paper](https://arxiv.org/pdf/2505.10793)
- **Discussion:** [1](https://github.com/ASLP-lab/SongEval/issues/8)
- **Popularity:** 350 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The toolkit enables automatic scoring of generated song across five perceptual aesthetic dimensions aligned with professional musician judgments.” [source](https://github.com/ASLP-lab/SongEval)

### TorchAudio-SQUIM

**neural-model** · by Meta / PyTorch · small params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-2-Clause code; SquimSubjective weights CC-BY-NC-4.0 · released 2023 · maintained

- **What it does:** Reference-free estimators shipped in torchaudio: SQUIM objective predicts STOI, PESQ and SI-SDR, and SQUIM subjective predicts MOS given a non-matching reference.
- **Good at:** Estimates reference-based metrics when no clean reference exists.
- **Weak at:** torchaudio is in maintenance mode and some features were removed; the subjective model is non-commercial.
- **What people say:** The torchaudio README states it has moved to a maintenance phase and that some features were deprecated or removed in the migration, so check your version before depending on it.
- **Links:** [Repo](https://github.com/pytorch/audio)
- **Discussion:** [1](https://github.com/pytorch/audio)
- **Popularity:** 2,974 GitHub stars · licence on record: BSD-2-Clause

### TTSDS (TTSDS2)

**library** · by community research (ttsds) · memory need unknown · runs on cpu, nvidia · licence: unspecified · released 2024 · active

- **What it does:** A benchmark and toolkit that scores synthetic speech by factors such as prosody, speaker identity and intelligibility, and compares them with real speech distributions rather than one MOS number.
- **Good at:** Multi-factor view of how close TTS is to human speech.
- **Weak at:** Research tool; licence not stated; slower than a single predictor.
- **What people say:** Its paper argues no single score captures what listeners care about and that combining metrics is reasonable.
- **Links:** [Repo](https://github.com/ttsds/ttsds) · [Paper](https://arxiv.org/html/2506.19441v1)
- **Discussion:** [1](https://arxiv.org/html/2506.19441v1)
- **Popularity:** 105 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “It assesses multiple aspects of speech quality including prosody, speaker identity, and intelligibility by comparing synthetic speech with both real speech and noise datasets.” [source](https://github.com/ttsds/ttsds)
- **Discussions that name it:** [1](https://github.com/ttsds/ttsds/issues/8) · [2](https://github.com/ttsds/ttsds/issues/1) · [3](https://github.com/ttsds/ttsds/issues/13) · [4](https://github.com/ttsds/ttsds/issues/2) · [5](https://github.com/ttsds/ttsds/issues/3)

### UTMOS (UTMOS22 strong learner, SpeechMOS)

**neural-model** · by University of Tokyo SaruLab; SpeechMOS by tarepan · about 0.1B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (SpeechMOS and torch-native ports) · released 2022 · maintained

- **What it does:** Non-intrusive predictor of how natural a speech clip sounds on the 1 to 5 mean-opinion-score scale, built on self-supervised speech features and an ensemble. Easy ports exist as SpeechMOS and prj-beatrice's torch-native version, plus MLX.
- **Good at:** The common default for ranking TTS and voice conversion output; trivial to install.
- **Weak at:** Trained on older TTS output so it saturates on modern systems; English-centric; the SpeechMOS repo has not been updated since 2023.
- **What people say:** The SpeechMOS issue tracker shows users asking for UTMOSv2 integration as the successor; evaluation papers warn that objective MOS predictors may not track human ratings on the newest TTS.
- **Links:** [Hugging Face](https://huggingface.co/prj-beatrice/utmos22-torch-native) · [Repo](https://github.com/tarepan/SpeechMOS)
- **Discussion:** [1](https://github.com/tarepan/SpeechMOS/issues/21)
- **Popularity:** 372 GitHub stars · 1 Hugging Face likes · 3,570 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/tarepan/SpeechMOS/issues/18) · [2](https://github.com/tarepan/SpeechMOS/issues/22)

### UTMOSv2

**neural-model** · by University of Tokyo SaruLab · about 0.2B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024 · active

- **What it does:** Successor to UTMOS that fuses a spectrogram branch (an EfficientNetV2 extractor) with self-supervised features to predict speech naturalness across multiple domains.
- **Good at:** Better multi-domain behaviour than UTMOS22; maintained repo with a hosted demo.
- **Weak at:** Inference is not deterministic: scores vary from run to run because it samples random segments, and a user found this made it hard to use at scale.
- **What people say:** A GitHub issue titled about repeatability reports scores not stable between runs; maintainers answer that the paper averages five random-segment passes over five folds, so you should average several runs.
- **Links:** [Hugging Face](https://huggingface.co/prj-beatrice/utmosv2-torch-native) · [Repo](https://github.com/sarulab-speech/UTMOSv2)
- **Discussion:** [1](https://github.com/sarulab-speech/UTMOSv2/issues/56)
- **Popularity:** 384 GitHub stars · 1 Hugging Face likes · 409 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://github.com/sarulab-speech/UTMOSv2/issues/81) · [2](https://github.com/sarulab-speech/UTMOSv2/issues/79) · [3](https://github.com/sarulab-speech/UTMOSv2/issues/60)

### VERSA

**library** · by WAVLab (CMU) · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2024 · active

- **What it does:** A versatile evaluation toolkit for speech and audio that wraps dozens of metrics (MOS predictors, intelligibility, speaker similarity, enhancement metrics) behind one config.
- **Good at:** Reproducible multi-metric evaluation in one place; actively maintained.
- **Weak at:** Heavy dependency footprint, each wrapped metric brings its own licence.
- **Research note (no link, unverified):** Research community staple for TTS and codec papers; few independent forum threads.
- **Links:** [Repo](https://github.com/wavlab-speech/versa)
- **Popularity:** 441 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “VERSA (Versatile Evaluation of Speech and Audio) is a comprehensive toolkit for evaluating speech and audio quality.” “It provides seamless access to over 90 evaluation/profiling metrics with 10x variants, enabling researchers and developers to assess audio quality through multiple dimensions.” [source](https://github.com/wavlab-speech/versa)
- **Discussions that name it:** [1](https://github.com/wavlab-speech/versa/pull/5)

### ViSQOL

**classical-method** · by Google · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2012 · maintained

- **What it does:** A reference-based perceptual quality estimator using spectro-temporal similarity and a support vector regression, for speech and audio modes.
- **Good at:** Open alternative to PESQ and POLQA with a speech and an audio mode; C++ with no model weights to download.
- **Weak at:** Needs a reference recording; Bazel build problems on Windows are a long-standing complaint.
- **What people say:** Issues ask for a pip-installable Python package and report Windows and Bazel build failures.
- **Links:** [Repo](https://github.com/google/visqol)
- **Discussion:** [1](https://github.com/google/visqol/issues/3) · [2](https://github.com/google/visqol/issues/6)
- **Popularity:** 938 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40340133) · [2](https://news.ycombinator.com/item?id=41618096) · [3](https://news.ycombinator.com/item?id=44534636) · [4](https://news.ycombinator.com/item?id=48754635) · [5](https://github.com/google/visqol/pull/2)

### MOSNet / SSL-MOS (mos-finetune-ssl)

**neural-model** · by NII Yamagishi lab · about 0.1B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2021 · superseded

- **What it does:** The research baseline that fine-tunes wav2vec 2.0 to predict MOS for voice conversion and TTS; the ancestor of UTMOS.
- **Good at:** Clear reference implementation for training your own MOS predictor on listening-test data.
- **Weak at:** Superseded by UTMOS and UTMOSv2; no updates since 2023.
- **Research note (no link, unverified):** Mostly cited as the VoiceMOS challenge baseline.
- **Links:** [Repo](https://github.com/nii-yamagishilab/mos-finetune-ssl)
- **Popularity:** 112 GitHub stars · licence on record: BSD-3-Clause

### NISQA

**neural-model** · by TU Berlin (Gabriel Mittag) · small CNN plus self-attention params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021 · stale

- **What it does:** Non-intrusive speech quality predictor that outputs overall MOS plus noisiness, colouration, discontinuity and loudness dimensions, with a TTS naturalness model.
- **Good at:** Dimension-level diagnosis of why a clip sounds bad; good for telephony and conferencing.
- **Weak at:** Repo quiet since late 2024; ONNX export and newer PyTorch versions cause errors.
- **What people say:** Open issues are about a dtype runtime error with new numpy and failing ONNX export; people still reach for it as the explainable quality dimensions model.
- **Links:** [Repo](https://github.com/gabrielmittag/NISQA)
- **Discussion:** [1](https://github.com/gabrielmittag/NISQA/issues/23) · [2](https://github.com/gabrielmittag/NISQA/issues/26)
- **Popularity:** 989 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “NISQA is a deep learning model/framework for speech quality prediction.” “The NISQA model weights can be used to predict the quality of a speech sample that has been sent through a communication system (e.g telephone or video call).” [source](https://github.com/gabrielmittag/NISQA)

## Where to watch

- VoiceMOS challenge results
- sarulab-speech and wavlab-speech repos
- Meta audiobox-aesthetics releases
- TTSDS benchmark
- arXiv eess.AS (MOS prediction and TTS evaluation)
