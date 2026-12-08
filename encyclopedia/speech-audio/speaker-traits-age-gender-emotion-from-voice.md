# Speaker traits (age, gender, emotion from voice)

*Family: [Speech & audio](README.md) · 19 entries · maturity: mature · researched 2026-12-02*

Models and feature extractors that estimate who is speaking in broad terms (age, gender, emotion, arousal and valence, voice attributes) from a short audio clip.

**Uses:** call-centre and customer-support analytics; adaptive voice assistants; dataset filtering and labelling; mental-health and wellbeing research; game and accessibility tooling

## State of play

Speech emotion recognition is still dominated by fine-tuned self-supervised encoders (wav2vec 2.0, HuBERT, WavLM, Whisper encoders) on small acted datasets, with a long tail of language-specific community checkpoints. The most-downloaded single model is audEERING's age and gender regressor, but its licence is non-commercial. The practical newer options are emotion2vec plus and SenseVoice (emotion and audio events with speech recognition), Vox-Profile models on MSP-Podcast, and LAION's lightweight voice-attribute heads over a frozen encoder. Classic openSMILE feature sets and pitch/formant analysis remain the non-neural baseline. Common practitioner warnings: models trained on acted corpora do not transfer to real calls, dimensional (arousal, valence, dominance) output is more robust than categorical labels, and many HF pipelines silently drop the custom regression head.

## What's still missing

Open commercially-licensed age and gender models are scarce (the leading one is non-commercial). No small model is validated on spontaneous, multilingual, telephone-quality speech.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Aniemore wav2vec2 XLSR-53 Russian emotion](#aniemore-wav2vec2-xlsr-53-russian-emotion) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [audEERING wav2vec2 age and gender (24-layer and 6-layer)](#audeering-wav2vec2-age-and-gender-24-layer-and-6-layer) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-SA-4.0 (non-commercial) | maintained |
| [audEERING wav2vec2 emotion (arousal, dominance, valence)](#audeering-wav2vec2-emotion-arousal-dominance-valence) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-SA-4.0 (non-commercial) | maintained |
| [ChunkFormer gender-emotion-dialect-age classifier](#chunkformer-gender-emotion-dialect-age-classifier) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | early |
| [emotion2vec plus (large, base, seed)](#emotion2vec-plus-large-base-seed) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | FunASR model licence (custom, check terms) | maintained |
| [LAION VoiceCLAP attribute heads and Empathic Insight Voice](#laion-voiceclap-attribute-heads-and-empathic-insight-voice) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | CC-BY-4.0 / Apache-2.0 (heads); a non-commercial small variant exists | active |
| [Lajavaness wav2vec2 XLSR French emotion](#lajavaness-wav2vec2-xlsr-french-emotion) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [openSMILE](#opensmile) | library | 0.1 GB | ≤16 GB | cpu, phone, mcu | source-available research licence; commercial use needs a licence from audEERING | maintained |
| [Praat / Parselmouth](#praat--parselmouth) | library | 0.1 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [pyAudioAnalysis](#pyaudioanalysis) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [SenseVoiceSmall](#sensevoicesmall) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, browser | code MIT; model under FunASR model licence | active |
| [SpeechBrain emotion diarization (WavLM large)](#speechbrain-emotion-diarization-wavlm-large) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Vox-Profile emotion and trait models](#vox-profile-emotion-and-trait-models) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | OpenRAIL (model cards); repo licence unspecified | active |
| [Wav2Small](#wav2small) | neural-model | 0.1 GB | ≤16 GB | cpu, mcu, phone | CC-BY-NC-SA-4.0 (research only; commercial licence from audEERING) | maintained |
| [Whisper-large-v3 speech emotion classifier (firdhokk)](#whisper-large-v3-speech-emotion-classifier-firdhokk) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [hubert-base-ch-speech-emotion-recognition (Chinese)](#hubert-base-ch-speech-emotion-recognition-chinese) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [HuBERT-large DUSHA Russian emotion](#hubert-large-dusha-russian-emotion) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [SpeechBrain emotion recognition (wav2vec2 on IEMOCAP)](#speechbrain-emotion-recognition-wav2vec2-on-iemocap) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | stale |
| [wav2vec2-large-xlsr English emotion (ehcalabres)](#wav2vec2-large-xlsr-english-emotion-ehcalabres) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |

## Entries

### Aniemore wav2vec2 XLSR-53 Russian emotion

**neural-model** · by Aniemore (community) · 0.32B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-05 · maintained

- **What it does:** Russian speech emotion classifier fine-tuned from jonatasgrosman XLSR-53 Russian on the RESD dataset; needs custom code.
- **Good at:** Russian acted-speech emotion with an MIT licence.
- **Weak at:** Acted data; requires trust_remote_code style custom loading.
- **Research note (no link, unverified):** Used alongside the DUSHA HuBERT model as one of two main Russian emotion options.
- **Links:** [Hugging Face](https://huggingface.co/Aniemore/wav2vec2-xlsr-53-russian-emotion-recognition)
- **Family** (as declared on Hugging Face): fine-tuned from [jonatasgrosman/wav2vec2-large-xlsr-53-russian](https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-russian)
- **Popularity:** 17 Hugging Face likes · 474 recent downloads · licence on record: mit

### audEERING wav2vec2 age and gender (24-layer and 6-layer)

**neural-model** · by audEERING · 0.32B / 0.09B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2023-09 · maintained

- **What it does:** Predicts age (roughly 0 to 100 years) and gender (child, female, male) from raw 16 kHz speech, fine-tuned from wav2vec2 large robust on aGender, Common Voice, TIMIT and VoxCeleb 2; also returns pooled hidden states. An ONNX export is available.
- **Good at:** Reliable broad age and gender estimates; extremely widely used (tens of millions of Hub downloads); ONNX path.
- **Weak at:** Non-commercial licence; trained on short 2 to 6 second segments; age is a rough regression.
- **What people say:** On the model page the authors advise segmenting long audio into short chunks and pooling predictions per speaker, since performance does not drop until about 3 seconds but is not meant for minute-long input.
- **Links:** [Hugging Face](https://huggingface.co/audeering/wav2vec2-large-robust-24-ft-age-gender) · [Repo](https://github.com/audeering/w2v2-age-gender-how-to) · [Paper](https://arxiv.org/abs/2306.16962)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/wav2vec2-large-robust](https://huggingface.co/facebook/wav2vec2-large-robust)
- **Discussion:** [1](https://huggingface.co/audeering/wav2vec2-large-robust-24-ft-age-gender/discussions/6)
- **Popularity:** 58 GitHub stars · 64 Hugging Face likes · 2,418,061 recent downloads · licence on record: cc-by-nc-sa-4.0
- **Discussions that name it:** [1](https://github.com/audeering/w2v2-age-gender-how-to/issues/4) · [2](https://github.com/audeering/w2v2-age-gender-how-to/issues/8)

### audEERING wav2vec2 emotion (arousal, dominance, valence)

**neural-model** · by audEERING · 0.17B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2022-04 · maintained

- **What it does:** A 12-layer wav2vec2 model that outputs dimensional emotion (arousal, dominance, valence from 0 to 1) rather than category labels, trained on MSP-Podcast.
- **Good at:** Dimensional output is more robust and easier to threshold than categorical emotion; popular baseline.
- **Weak at:** Non-commercial; the Hugging Face audio-classification pipeline gives wrong values because it builds a different head.
- **What people say:** A model-page thread shows pipeline users getting near-identical values around 3.2 to 3.4 for all three dimensions; maintainers explain the pooling and projection layers are in a different order, so you must use the model card's own code.
- **Links:** [Hugging Face](https://huggingface.co/audeering/wav2vec2-large-robust-12-ft-emotion-msp-dim)
- **Discussion:** [1](https://huggingface.co/audeering/wav2vec2-large-robust-12-ft-emotion-msp-dim/discussions/11)
- **Popularity:** 177 Hugging Face likes · 198,989 recent downloads · licence on record: cc-by-nc-sa-4.0

### ChunkFormer gender-emotion-dialect-age classifier

**neural-model** · by khanhld (community) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-11 · early

- **What it does:** One ChunkFormer-based model predicting gender, emotion, dialect and age together, aimed at Vietnamese speech and long audio.
- **Good at:** Multi-task head with long-form input via chunking.
- **Weak at:** Very new, little community validation, mostly Vietnamese.
- **Research note (no link, unverified):** Almost no discussion yet; treat as a starting point.
- **Links:** [Hugging Face](https://huggingface.co/khanhld/chunkformer-gender-emotion-dialect-age-classification) · [Paper](https://arxiv.org/abs/2502.14673)
- **Popularity:** 49 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model performs speech classification tasks such as gender recognition, dialect identification, emotion detection, and age classification.” [source](https://huggingface.co/khanhld/chunkformer-gender-emotion-dialect-age-classification)

### emotion2vec plus (large, base, seed)

**neural-model** · by Alibaba DAMO / emotion2vec team · about 0.3B (large) / 0.09B (base) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: FunASR model licence (custom, check terms) · released 2024-05 · maintained

- **What it does:** A self-supervised speech emotion representation model fine-tuned for categorical emotion with pseudo-labelled data; runs through FunASR and exports embeddings or labels at utterance level.
- **Good at:** Good default categorical emotion model, multilingual, small enough for CPU; MLX and unofficial ONNX conversions exist.
- **Weak at:** No official ONNX; custom licence; categorical labels still struggle on spontaneous speech.
- **What people say:** A GitHub issue shows users trying to export it to ONNX with dimension mismatches and the authors saying they provide no ONNX model and welcome contributions. A model-page post suggests SenseVoice as an all-in-one alternative.
- **Links:** [Hugging Face](https://huggingface.co/emotion2vec/emotion2vec_plus_large) · [Repo](https://github.com/ddlBoJack/emotion2vec)
- **Discussion:** [1](https://github.com/ddlBoJack/emotion2vec/issues/55) · [2](https://huggingface.co/emotion2vec/emotion2vec_plus_large/discussions/1)
- **Popularity:** 1,217 GitHub stars · 87 Hugging Face likes · 9,261 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://github.com/ddlBoJack/emotion2vec/issues/9) · [2](https://github.com/ddlBoJack/emotion2vec/issues/30) · [3](https://github.com/ddlBoJack/emotion2vec/issues/31) · [4](https://github.com/ddlBoJack/emotion2vec/issues/29)

### LAION VoiceCLAP attribute heads and Empathic Insight Voice

**neural-model** · by LAION · about 0.11B encoder plus 50K to 100K per head params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-4.0 / Apache-2.0 (heads); a non-commercial small variant exists · released 2026-07 · active

- **What it does:** A frozen 768-dimension voice embedding with 61 tiny regression heads (55 emotion and perceptual dimensions, 4 audio-quality scores, age, gender, duration and talking speed). Earlier Empathic Insight Voice models cover similar emotion taxonomies.
- **Good at:** Broad set of continuous voice attributes at about 17 MB of heads on top of one small encoder; commercial-friendly licence for the commercial encoder.
- **Weak at:** New and lightly documented; trained on synthetic or annotator-derived labels, and the authors' own comparisons against vendor APIs are unverified.
- **Research note (no link, unverified):** No community threads yet; it surfaces mainly through LAION's own cards.
- **Links:** [Hugging Face](https://huggingface.co/laion/voiceclap-commercial-attribute-heads) · [Home](https://huggingface.co/laion/Empathic-Insight-Voice-Large)
- **Family** (as declared on Hugging Face): fine-tuned from [laion/voiceclap-commercial](https://huggingface.co/laion/voiceclap-commercial)
- **Popularity:** 8 Hugging Face likes · 44 recent downloads · licence on record: apache-2.0

### Lajavaness wav2vec2 XLSR French emotion

**neural-model** · by Lajavaness (community) · 0.32B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-04 · maintained

- **What it does:** French speech emotion classifier based on wav2vec2 large XLSR.
- **Good at:** One of few open French emotion models.
- **Weak at:** Small acted training sets.
- **Research note (no link, unverified):** Niche but the main French option on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/Lajavaness/wav2vec2-lg-xlsr-fr-speech-emotion-recognition)
- **Popularity:** 17 Hugging Face likes · 143 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “In addition, one should acknowledge that emotion recognition in real context remains a highly data-centric problem and that our training dataset was quite small (~ 4 hours of content).” [source](https://huggingface.co/Lajavaness/wav2vec2-lg-xlsr-fr-speech-emotion-recognition)

### openSMILE

**library** · by audEERING · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, mcu · licence: source-available research licence; commercial use needs a licence from audEERING · released 2010 · maintained

- **What it does:** A C++ toolkit that extracts classical acoustic feature sets (eGeMAPS, ComParE and others) used as inputs to classic emotion, trait and paralinguistic classifiers, with Python and Android bindings.
- **Good at:** Standard non-neural paralinguistic features, extremely lightweight, decades of benchmarks.
- **Weak at:** Licence is restrictive; Android build docs are thin; features need a separate classifier.
- **What people say:** Issues show people asking for Android integration docs and trying to feed it streaming input via ffmpeg or RTMP.
- **Links:** [Repo](https://github.com/audeering/opensmile)
- **Discussion:** [1](https://github.com/audeering/opensmile/issues/5)
- **Popularity:** 861 GitHub stars
- **Discussions that name it:** [1](https://github.com/audeering/opensmile/issues/43) · [2](https://github.com/audeering/opensmile/issues/35) · [3](https://github.com/audeering/opensmile/issues/36)

### Praat / Parselmouth

**library** · by community (Boersma, Jadoul) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2018 · active

- **What it does:** Praat's classic pitch, formant and voice-quality measurements exposed in Python; used for rule-based speaker gender and age cues and voice-quality research.
- **Good at:** Transparent signal-processing measurements trusted in phonetics.
- **Weak at:** Rule-based thresholds are crude and the GPL licence is viral.
- **Research note (no link, unverified):** Standard in phonetics workflows; no complaints found.
- **Links:** [Repo](https://github.com/YannickJadoul/Parselmouth)
- **Popularity:** 1,301 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/YannickJadoul/Parselmouth/issues/10) · [2](https://github.com/YannickJadoul/Parselmouth/issues/18) · [3](https://github.com/YannickJadoul/Parselmouth/issues/72) · [4](https://github.com/YannickJadoul/Parselmouth/issues/68)

### pyAudioAnalysis

**library** · by community (Giannakopoulos) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2015 · maintained

- **What it does:** A Python library of short-term audio features with classic classifiers (SVM, kNN, random forest) for segment classification, emotion and gender style tasks.
- **Good at:** Fully classical, trainable in minutes on a CPU with your own labelled data.
- **Weak at:** Accuracy trails neural encoders on hard speaker traits.
- **Research note (no link, unverified):** Thousands of stars; mostly taught as the no-GPU baseline.
- **Links:** [Repo](https://github.com/tyiannak/pyAudioAnalysis)
- **Popularity:** 6,273 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/tyiannak/pyAudioAnalysis/issues/128) · [2](https://github.com/tyiannak/pyAudioAnalysis/issues/109) · [3](https://github.com/tyiannak/pyAudioAnalysis/issues/31) · [4](https://github.com/tyiannak/pyAudioAnalysis/issues/152) · [5](https://github.com/tyiannak/pyAudioAnalysis/issues/75)

### SenseVoiceSmall

**neural-model** · by Alibaba FunAudioLLM · about 0.23B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: code MIT; model under FunASR model licence · released 2024-07 · active

- **What it does:** A small multilingual speech model that does speech recognition (Mandarin, Cantonese, English, Japanese, Korean), language identification, emotion recognition and audio-event detection in one pass. GGUF, MLX and CoreML builds exist.
- **Good at:** Emotion and audio event tags for free alongside transcription; very fast on CPU.
- **Weak at:** Emotion labels are coarse; five main languages; commercial terms under the FunASR licence need reading.
- **What people say:** A model-page question asks about commercial use under the FunASR MODEL_LICENSE; people also recommend it as the one-model alternative to chaining ASR and a separate emotion model.
- **Links:** [Hugging Face](https://huggingface.co/FunAudioLLM/SenseVoiceSmall) · [Repo](https://github.com/QwenAudio/SenseVoice)
- **Discussion:** [1](https://huggingface.co/FunAudioLLM/SenseVoiceSmall/discussions/18) · [2](https://huggingface.co/emotion2vec/emotion2vec_plus_large/discussions/1)
- **Popularity:** 9,863 GitHub stars · 519 Hugging Face likes · 25,266 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “The SenseVoice-Small model deploys a non-autoregressive end-to-end architecture, resulting in extremely low inference latency.” [source](https://huggingface.co/FunAudioLLM/SenseVoiceSmall)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “However, due to limitations in training data and methodology, its event classification performance has some gaps compared to specialized AED models.” [source](https://huggingface.co/FunAudioLLM/SenseVoiceSmall)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41828467) · [2](https://news.ycombinator.com/item?id=41826943)

### SpeechBrain emotion diarization (WavLM large)

**neural-model** · by SpeechBrain · 0.3B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-07 · maintained

- **What it does:** Marks which time spans of a recording carry which emotion (neutral, happy, sad, angry) rather than labelling the whole clip, using WavLM large with the SpeechBrain toolkit.
- **Good at:** Frame-level emotion segments within long speech; permissive licence.
- **Weak at:** English only; trained on small acted corpora so real-world calls are harder.
- **Research note (no link, unverified):** Far fewer downloads than the clip-level classifiers, but it is the one open model that answers where in the audio the emotion changes.
- **Links:** [Hugging Face](https://huggingface.co/speechbrain/emotion-diarization-wavlm-large) · [Paper](https://arxiv.org/abs/2306.12991)
- **Popularity:** 57 Hugging Face likes · 91 recent downloads · licence on record: apache-2.0

### Vox-Profile emotion and trait models

**neural-model** · by University research (tiantiaf0627) · 0.3B to 1.5B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: OpenRAIL (model cards); repo licence unspecified · released 2025-05 · active

- **What it does:** A benchmark and set of WavLM-large and Whisper-large-v3 models that predict categorical and dimensional emotion on MSP-Podcast and other speaker traits and speech properties.
- **Good at:** Natural-speech training data and both categorical and dimensional outputs.
- **Weak at:** Research code with RAIL-style terms; larger encoders.
- **What people say:** A researcher reproducing the speaker-age component asked how to map Common Voice's decade age labels to the continuous targets that the CCC loss needs.
- **Links:** [Hugging Face](https://huggingface.co/tiantiaf/wavlm-large-msp-podcast-emotion-dim) · [Repo](https://github.com/tiantiaf0627/vox-profile-release)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/wavlm-large](https://huggingface.co/microsoft/wavlm-large)
- **Discussion:** [1](https://github.com/tiantiaf0627/vox-profile-release/issues/3)
- **Popularity:** 98 GitHub stars · 5 Hugging Face likes · 597 recent downloads · licence on record: openrail
- **Discussions that name it:** [1](https://github.com/tiantiaf0627/vox-profile-release/issues/1)

### Wav2Small

**neural-model** · by audEERING · 17K params · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu, phone · licence: CC-BY-NC-SA-4.0 (research only; commercial licence from audEERING) · released 2024-08 · maintained

- **What it does:** A 17,000-parameter distilled model that predicts arousal, dominance and valence from 16 kHz audio.
- **Good at:** Smallest emotion model found, suited to microcontrollers and always-on devices.
- **Weak at:** Research licence only; dimensional output only; less accurate than the large models.
- **Research note (no link, unverified):** Few downloads and no discussion yet; the page itself points commercial users to a paid audEERING licence.
- **Links:** [Hugging Face](https://huggingface.co/audeering/wav2small) · [Paper](https://arxiv.org/abs/2408.13920)
- **Popularity:** 2 Hugging Face likes · 254 recent downloads · licence on record: cc-by-nc-sa-4.0

### Whisper-large-v3 speech emotion classifier (firdhokk)

**neural-model** · by community · 0.64B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-09 · maintained

- **What it does:** A Whisper encoder fine-tuned for emotion on a merge of RAVDESS, SAVEE, TESS and Urdu emotion data.
- **Good at:** Uses a strong general-purpose encoder with multi-corpus training.
- **Weak at:** Still acted corpora; one community maintainer and no independent evaluation.
- **Research note (no link, unverified):** Moderate downloads and likes; no substantive field reports found.
- **Links:** [Hugging Face](https://huggingface.co/firdhokk/speech-emotion-recognition-with-openai-whisper-large-v3)
- **Family** (as declared on Hugging Face): fine-tuned from [Whisper large-v3](../speech-audio/speech-to-text-offline-transcription.md#whisper-large-v3)
- **Popularity:** 127 Hugging Face likes · 2,239 recent downloads · licence on record: apache-2.0

### hubert-base-ch-speech-emotion-recognition (Chinese)

**neural-model** · by xmj2002 (community) · 0.09B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-05 · stale

- **What it does:** HuBERT base fine-tuned for Mandarin speech emotion classification.
- **Good at:** A Chinese emotion classifier with a permissive licence and small size.
- **Weak at:** Single-corpus training, not updated since 2023.
- **Research note (no link, unverified):** Hub listing shows very heavy download use for a niche model, suggesting it is the default Mandarin pick.
- **Links:** [Hugging Face](https://huggingface.co/xmj2002/hubert-base-ch-speech-emotion-recognition)
- **Popularity:** 54 Hugging Face likes · 2,386 recent downloads · licence on record: apache-2.0

### HuBERT-large DUSHA Russian emotion

**neural-model** · by community (xbgoose) · 0.32B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-05 · stale

- **What it does:** HuBERT-large fine-tuned on the 200K-utterance DUSHA Russian dataset for four-class emotion.
- **Good at:** Large real-world-style Russian training set; heavily downloaded (190K) as the default Russian emotion model.
- **Weak at:** Russian only; four coarse classes.
- **Research note (no link, unverified):** No substantive threads; used as the standard Russian baseline in notebooks.
- **Links:** [Hugging Face](https://huggingface.co/xbgoose/hubert-large-speech-emotion-recognition-russian-dusha-finetuned)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/hubert-large-ls960-ft](https://huggingface.co/facebook/hubert-large-ls960-ft)
- **Popularity:** 18 Hugging Face likes · 189,460 recent downloads · licence on record: apache-2.0

### SpeechBrain emotion recognition (wav2vec2 on IEMOCAP)

**neural-model** · by SpeechBrain · about 0.1B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2022-03 · stale

- **What it does:** A wav2vec2-base model with attentive statistical pooling fine-tuned for four-class emotion on IEMOCAP, with a full SpeechBrain training recipe.
- **Good at:** Permissive licence and reproducible recipe that is easy to adapt to your own labels.
- **Weak at:** Acted four-class data; breaks on newer SpeechBrain versions (import errors for the wav2vec2 wrapper class).
- **What people say:** Most discussion on the model page is import errors after SpeechBrain refactors and requests for Apple silicon support.
- **Links:** [Hugging Face](https://huggingface.co/speechbrain/emotion-recognition-wav2vec2-IEMOCAP) · [Repo](https://github.com/speechbrain/speechbrain)
- **Discussion:** [1](https://huggingface.co/speechbrain/emotion-recognition-wav2vec2-IEMOCAP/discussions/5)
- **Popularity:** 11,964 GitHub stars · 196 Hugging Face likes · 17,285 recent downloads · licence on record: apache-2.0

### wav2vec2-large-xlsr English emotion (ehcalabres)

**neural-model** · by community · 0.32B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022-03 · stale

- **What it does:** A popular community fine-tune of wav2vec2-large-xlsr-53 on the RAVDESS actor recordings for eight emotions (angry, calm, disgust, fearful, happy, neutral, sad, surprised).
- **Good at:** Drop-in Transformers pipeline and a long track record in tutorials.
- **Weak at:** Trained on about 1,400 acted clips, so it generalises poorly to natural speech.
- **What people say:** The model page is mostly newcomers asking how to run it on a local file or why it will not load.
- **Links:** [Hugging Face](https://huggingface.co/ehcalabres/wav2vec2-lg-xlsr-en-speech-emotion-recognition)
- **Discussion:** [1](https://huggingface.co/ehcalabres/wav2vec2-lg-xlsr-en-speech-emotion-recognition/discussions/2) · [2](https://huggingface.co/ehcalabres/wav2vec2-lg-xlsr-en-speech-emotion-recognition/discussions/4)
- **Popularity:** 253 Hugging Face likes · 7,724 recent downloads · licence on record: apache-2.0

## Where to watch

- audEERING (models and openSMILE)
- emotion2vec and FunASR repos
- Vox-Profile and MSP-Podcast ecosystem
- LAION VoiceNet / VoiceCLAP
- speechbrain recipes
