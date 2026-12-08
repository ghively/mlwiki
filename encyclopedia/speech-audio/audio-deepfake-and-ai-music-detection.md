# Audio deepfake and AI-music detection

*Family: [Speech & audio](README.md) · 14 entries · maturity: unsolved · researched 2026-12-02*

Classifies whether a clip of speech or music was synthesised or cloned by AI rather than recorded by a human.

**Uses:** fraud and voice-clone call screening; newsroom verification; content platform moderation; dataset provenance checks; forensics research

## State of play

Dozens of open detectors exist but they generalise badly: models trained on ASVspoof 2019 do poorly on modern voice clones and in-the-wild audio, and several recent benchmarks and papers say so. The standard architecture is a self-supervised front end (wav2vec 2.0 XLS-R, WavLM) with an AASIST or Nes2Net back end, with newer universal models (DF Arena) trained on many datasets and singing and environmental data. A flood of small Hugging Face wav2vec2 and AST fine-tunes report near-perfect accuracy on their own splits and should be treated skeptically. For music, SONICS's SpecTTTra and a small spectral-fakeprint classifier target Suno and Udio, and commercial detectors such as Deezer's are closed. Expect to fine-tune on fresh generators, and expect cat-and-mouse with adversarial attacks and codec resynthesis.

## What's still missing

There is no open detector that reliably catches state-of-the-art voice clones in the wild at the time of writing; nothing open matches the closed commercial detectors for music. The open scene needs fresh training data from every new generator.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AI music detector (spectral fakeprint, lofcz)](#ai-music-detector-spectral-fakeprint-lofcz) | classical-method | 0.1 GB | ≤16 GB | cpu, browser, phone | MIT | active |
| [DeepFense](#deepfense) | library | ? | ? | cpu, nvidia | Apache-2.0 | active |
| [DF Arena detectors (1B, 500M, 100M)](#df-arena-detectors-1b-500m-100m) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | non-commercial licence | active |
| [Gustking wav2vec2-large-xlsr deepfake classifier](#gustking-wav2vec2-large-xlsr-deepfake-classifier) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Nes2Net anti-spoofing family](#nes2net-anti-spoofing-family) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, mcu | MIT / Apache-2.0 / CC-BY-NC-4.0 depending on checkpoint | active |
| [Pella audio deepfake detector (v2, v3)](#pella-audio-deepfake-detector-v2-v3) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | early |
| [SONICS SpecTTTra](#sonics-spectttra) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT (weights) | maintained |
| [Spectra-AASIST and AASIST3](#spectra-aasist-and-aasist3) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 (Spectra); CC-BY-NC-4.0 (AASIST3) | maintained |
| [W2V2-AASIST (SSL anti-spoofing)](#w2v2-aasist-ssl-anti-spoofing) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [AASIST](#aasist) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [AI-Music-Detection AST classifiers](#ai-music-detection-ast-classifiers) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | unspecified | stale |
| [Community wav2vec2 and AST deepfake classifiers (MelodyMachine, mo-thecreator)](#community-wav2vec2-and-ast-deepfake-classifiers-melodymachine-mo-thecreator) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | stale |
| [SafeEar](#safeear) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | other (see repo) | stale |
| [SpecRNet and RawNetLite](#specrnet-and-rawnetlite) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### AI music detector (spectral fakeprint, lofcz)

**classical-method** · by community (lofcz) · 3,585 feature logistic regression params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser, phone · licence: MIT · released 2026-01 · active

- **What it does:** A logistic-regression classifier on spectral fakeprints (regular peaks left by transposed-convolution upsampling) that flags Suno up to version 5 and Udio up to 1.5; exported to ONNX.
- **Good at:** Tiny, interpretable, no GPU, runs anywhere.
- **Weak at:** Specific to named generators and versions, easily defeated by re-encoding or a changed upsampler.
- **Research note (no link, unverified):** No forum discussion found; the card is explicit that it targets specific generator versions.
- **Links:** [Hugging Face](https://huggingface.co/lofcz/ai-music-detector)
- **Popularity:** 1 Hugging Face likes · 441 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46606342) · [2](https://news.ycombinator.com/item?id=46419222)

### DeepFense

**library** · by community research · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** A modular framework for building and benchmarking deepfake audio detectors with wav2vec2, WavLM and HuBERT front ends and AASIST, Nes2Net and other back ends, with many trained seeds on the Hub.
- **Good at:** Swap front ends and back ends and evaluate across datasets.
- **Weak at:** Research code; many near-duplicate checkpoints.
- **What people say:** A 2026 benchmark in the search results notes open models using big SSL encoders still cannot separate modern voice clones without current training data.
- **Links:** [Repo](https://github.com/Yaselley/deepfense-framework)
- **Discussion:** [1](https://arxiv.org/pdf/2509.21597)
- **Popularity:** 36 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “DeepFense lets you build deepfake audio detectors by combining frontends (pretrained feature extractors), backends (classifiers), and loss functions — all defined in a single YAML config.” [source](https://github.com/Yaselley/deepfense-framework)
- **Discussions that name it:** [1](https://github.com/Yaselley/deepfense-framework/issues/2) · [2](https://github.com/Yaselley/deepfense-framework/issues/27)

### DF Arena detectors (1B, 500M, 100M)

**neural-model** · by Speech-Arena community · 1B / 500M / 100M params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: non-commercial licence · released 2025-10 · active

- **What it does:** Universal anti-spoofing models trained on ASVspoof 2019 and 2024, Codecfake, LibriSeVoc, DFADD, CTRSVDD, SpoofCeleb, MLAAD and EnvSDD, so they cover speech, singing and environmental deepfakes; usable through a Transformers pipeline.
- **Good at:** Broadest training coverage and a public leaderboard; popular (56K monthly downloads).
- **Weak at:** Non-commercial; trust_remote_code loading problems; a reviewer asked whether LibriSeVoc training data overlaps the arena's own test splits.
- **What people say:** A model-page thread raises a possible data leakage issue between the training set and the evaluation protocol, and another reports a missing conformer file when loading.
- **Links:** [Hugging Face](https://huggingface.co/Speech-Arena-2025/DF_Arena_1B_V_1)
- **Discussion:** [1](https://huggingface.co/Speech-Arena-2025/DF_Arena_1B_V_1/discussions/8) · [2](https://huggingface.co/Speech-Arena-2025/DF_Arena_1B_V_1/discussions/5)
- **Popularity:** 10 Hugging Face likes · 49,888 recent downloads · licence on record: other

### Gustking wav2vec2-large-xlsr deepfake classifier

**neural-model** · by Gustking (community) · 0.32B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-05 · maintained

- **What it does:** A wav2vec2 XLSR-53 classifier fine-tuned from a gender-recognition model to label speech as real or synthetic.
- **Good at:** Simple transformers pipeline drop-in; very heavily downloaded and wrapped by many demo Spaces.
- **Weak at:** Trained on a narrow set of synthetic voices; generalises poorly to new TTS and codecs.
- **Research note (no link, unverified):** Many hobby API Spaces wrap it, which makes it common but not a proven detector.
- **Links:** [Hugging Face](https://huggingface.co/Gustking/wav2vec2-large-xlsr-deepfake-audio-classification)
- **Family** (as declared on Hugging Face): fine-tuned from [alefiury/wav2vec2-large-xlsr-53-gender-recognition-librispeech](https://huggingface.co/alefiury/wav2vec2-large-xlsr-53-gender-recognition-librispeech)
- **Popularity:** 7 Hugging Face likes · 5,904 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is a fine tuning for the deepfake audio classification task.” [source](https://huggingface.co/Gustking/wav2vec2-large-xlsr-deepfake-audio-classification)

### Nes2Net anti-spoofing family

**neural-model** · by SpeechAntiSpoofingBenchmarks community · SSL front end plus small back end params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, mcu · licence: MIT / Apache-2.0 / CC-BY-NC-4.0 depending on checkpoint · released 2026-06 · active

- **What it does:** A nested Res2Net back end over WavLM or XLS-R features; checkpoints exist for speech, partial-spoof and singing (CtrSVDD) tasks, plus a TFLite export for devices.
- **Good at:** Compact back end that works with several SSL front ends; deployable on the edge.
- **Weak at:** Mixed licences by checkpoint.
- **Research note (no link, unverified):** Few threads; appears in arena leaderboards.
- **Links:** [Hugging Face](https://huggingface.co/SpeechAntiSpoofingBenchmarks/Nes2Net)
- **Popularity:** 102 recent downloads · licence on record: mit

### Pella audio deepfake detector (v2, v3)

**neural-model** · by Sadanie (community) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2026-07 · early

- **What it does:** Recent community anti-spoofing classifiers with a gradio and MCP demo Space.
- **Good at:** MIT licence, actively updated, easy to try.
- **Weak at:** No paper or training-data description on the card that I could confirm.
- **Research note (no link, unverified):** Fresh and rising in downloads, but unvetted.
- **Links:** [Hugging Face](https://huggingface.co/Sadanie/pellav3-audio-deepfake-detector)
- **Popularity:** 8 Hugging Face likes · 6,965 recent downloads · licence on record: mit

### SONICS SpecTTTra

**neural-model** · by academic (awsaf49) · small transformer params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (weights) · released 2025-02 · maintained

- **What it does:** A spectro-temporal tokens transformer for detecting fully AI-generated songs (Suno and Udio) in 5-second and 120-second variants, trained on the SONICS dataset of 97K songs.
- **Good at:** Fast and memory-efficient for long clips; open dataset and code.
- **Weak at:** Trained on a fixed set of generators, so newer ones may evade it; real-song downloading was a recurring user problem.
- **What people say:** Issues ask for real-song downloading help and for the real songs dataset because the originals were hard to obtain.
- **Links:** [Hugging Face](https://huggingface.co/awsaf49/sonics-spectttra-gamma-5s) · [Repo](https://github.com/awsaf49/sonics) · [Paper](https://arxiv.org/abs/2408.14080)
- **Discussion:** [1](https://github.com/awsaf49/sonics/issues/7)
- **Popularity:** 64 GitHub stars · 4,034 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/awsaf49/sonics/issues/4)

### Spectra-AASIST and AASIST3

**neural-model** · by lab260 · 0.3B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 (Spectra); CC-BY-NC-4.0 (AASIST3) · released 2025-08 · maintained

- **What it does:** A KAN-enhanced AASIST variant with a wav2vec2 encoder; the Spectra-AASIST release is the newer Apache-licensed version while the original AASIST3 is marked outdated.
- **Good at:** Strong in-domain results with a permissive licence for the Spectra version.
- **Weak at:** Near-perfect numbers on easy corpora are unlikely to hold on modern clones.
- **Research note (no link, unverified):** Hugging Face listing is quiet; the maintainers flag AASIST3 as outdated.
- **Links:** [Hugging Face](https://huggingface.co/lab260/Spectra-AASIST)
- **Popularity:** 6 Hugging Face likes · 239 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Spectra-AASIST is a model for speech spoofing detection (binary classification: bonafide vs spoof) from raw audio waveforms.” [source](https://huggingface.co/lab260/Spectra-AASIST)

### W2V2-AASIST (SSL anti-spoofing)

**neural-model** · by EURECOM (Tak et al.) and benchmark ports · 0.3B (XLS-R 300M plus AASIST) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · maintained

- **What it does:** A wav2vec 2.0 XLS-R 300M front end with an AASIST back end trained with data augmentation, the usual strong open baseline; ports exist in the SpeechAntiSpoofingBenchmarks hub and the DeepFense framework.
- **Good at:** Much better cross-dataset behaviour than raw-waveform models of the same era.
- **Weak at:** Still trained mostly on ASVspoof data, so modern cloning systems slip past; needs about 4 seconds of audio.
- **What people say:** Repo issues are about training scheme and loading pretrained models; the benchmark card lists large differences between its easy and in-the-wild datasets.
- **Links:** [Hugging Face](https://huggingface.co/SpeechAntiSpoofingBenchmarks/W2V2-AASIST) · [Repo](https://github.com/TakHemlata/SSL_Anti-spoofing)
- **Discussion:** [1](https://github.com/TakHemlata/SSL_Anti-spoofing/issues/4)
- **Popularity:** 187 GitHub stars · 192 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/TakHemlata/SSL_Anti-spoofing/issues/2)

### AASIST

**neural-model** · by NAVER Clova · about 0.3M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021 · stale

- **What it does:** A graph-attention anti-spoofing network over raw waveforms, the standard back end and baseline in ASVspoof work; AASIST-L is a lightweight version.
- **Good at:** Tiny, fast, a standard reference.
- **Weak at:** Poor generalisation to modern TTS and unseen conditions; results vary with random seeds.
- **What people say:** Issues show people unable to reproduce the paper's numbers exactly and the authors say results vary with initialisation, which is why they report averages. The benchmark arena that ships a trained copy shows large drops on in-the-wild data.
- **Links:** [Hugging Face](https://huggingface.co/SpeechAntiSpoofingBenchmarks/AASIST) · [Repo](https://github.com/clovaai/aasist)
- **Discussion:** [1](https://github.com/clovaai/aasist/issues/7) · [2](https://github.com/clovaai/aasist/issues/5)
- **Popularity:** 318 GitHub stars · 1 Hugging Face likes · 185 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/clovaai/aasist/issues/11)

### AI-Music-Detection AST classifiers

**neural-model** · by community (SleepyJesse) · 0.09B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: unspecified · released 2024-12 · stale

- **What it does:** AST models fine-tuned to tell AI-generated from human-composed music on 60-second and 10-second windows.
- **Good at:** Quick baseline with a documented notebook.
- **Weak at:** Small dataset, undeclared licence, and unproven on current generators.
- **Research note (no link, unverified):** Barely discussed.
- **Links:** [Hugging Face](https://huggingface.co/AI-Music-Detection/ai_music_detection_large_60s)
- **Family** (as declared on Hugging Face): fine-tuned from [Audio Spectrogram Transformer (AudioSet)](../speech-audio/rich-transcription-emotion-events-dialects.md#audio-spectrogram-transformer-audioset)
- **Popularity:** 9 Hugging Face likes · 3,891 recent downloads
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is used to classify a given music piece is AI-generated or human-composed.” [source](https://huggingface.co/AI-Music-Detection/ai_music_detection_large_60s)

### Community wav2vec2 and AST deepfake classifiers (MelodyMachine, mo-thecreator)

**neural-model** · by community · 0.09B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2024-05 · stale

- **What it does:** Small fine-tuned audio classifiers that label clips real or fake; the most downloaded detectors on the Hub.
- **Good at:** Trivial to run from the Transformers pipeline.
- **Weak at:** Training data undocumented; they report near-perfect accuracy on their own split and should not be trusted on real-world cloning.
- **What people say:** Model-page threads ask what data was used and report trouble loading the model.
- **Links:** [Hugging Face](https://huggingface.co/MelodyMachine/Deepfake-audio-detection-V2) · [Home](https://huggingface.co/mo-thecreator/Deepfake-audio-detection)
- **Family** (as declared on Hugging Face): fine-tuned from [mo-thecreator/Deepfake-audio-detection](https://huggingface.co/mo-thecreator/Deepfake-audio-detection)
- **Discussion:** [1](https://huggingface.co/MelodyMachine/Deepfake-audio-detection-V2/discussions/2)
- **Popularity:** 19 Hugging Face likes · 7,860 recent downloads · licence on record: apache-2.0

### SafeEar

**neural-model** · by academic (LetterLiGo) · small params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: other (see repo) · released 2024 · stale

- **What it does:** A content-privacy-preserving detector that works on codec tokens that discard spoken content, so you can screen calls without transcribing them.
- **Good at:** Privacy-preserving screening idea.
- **Weak at:** Research prototype with an unclear licence.
- **Research note (no link, unverified):** Mostly cited in privacy and security papers.
- **Links:** [Repo](https://github.com/LetterLiGo/SafeEar)
- **Popularity:** 194 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “In this paper, we propose SafeEar, a novel framework that aims to detect deepfake audios without relying on accessing the speech content within.” [source](https://github.com/LetterLiGo/SafeEar)

### SpecRNet and RawNetLite

**neural-model** · by academic (piotrkawa, adipiz99) · small params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · stale

- **What it does:** Lightweight deepfake detectors built for speed and accessibility (SpecRNet) and for end-to-end raw audio (RawNetLite).
- **Good at:** Small and fast, runs on CPU.
- **Weak at:** Research code and weaker generalisation than SSL models.
- **Research note (no link, unverified):** Seldom discussed beyond papers.
- **Links:** [Repo](https://github.com/piotrkawa/specrnet) · [Home](https://github.com/adipiz99/RawNetLite)
- **Popularity:** 40 GitHub stars · licence on record: MIT

## Where to watch

- SpeechAntiSpoofingBenchmarks and Speech-Arena hubs
- ASVspoof and SAFE challenge results
- media-sec-lab Audio-Deepfake-Detection reading list
- Deezer research on AI-music detection (tool itself is closed)
- Fraunhofer AISEC deepfake demo
