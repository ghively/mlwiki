# Medical audio: cough, heart and lung sound classification

*Family: [Speech & audio](README.md) · 8 entries · maturity: research-only · researched 2026-12-02*

Detects coughs and classifies heart sounds and lung sounds from microphones or digital stethoscopes, mostly as screening or research tools.

**Uses:** Cough counting for symptom tracking; Heart murmur or normal-versus-abnormal screening from phonocardiograms; Wheeze and crackle flagging in lung auscultation; Building embeddings for TB or COPD research

## State of play

Open work splits into foundation models (Google's gated HeAR, trained on health sounds, and OPERA, trained on respiratory audio), fine-tuned general audio transformers (AST on the ICBHI lung-sound set) and classical pipelines (the PhysioNet 2016 heart-sound segmentation plus feature classifiers). Public datasets are small and licences vary, so results rarely carry over to new devices or clinics. Many GitHub and Hub uploads are student projects with a few downloads. None of the open models found is a cleared clinical device, and none should be treated as one.

## What's still missing

No open, clinically validated and permissively licensed cough, heart-murmur or lung-sound model. The strongest foundation models are gated (HeAR) or non-commercial (OPERA weights), and public datasets are small and uneven.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Community fine-tunes of AST and wav2vec2 for heart sounds](#community-fine-tunes-of-ast-and-wav2vec2-for-heart-sounds) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Varies by upload; not checked | active |
| [General audio taggers as cough detectors (YAMNet, PANNs)](#general-audio-taggers-as-cough-detectors-yamnet-panns) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, phone, browser | YAMNet in Apache-2.0 TensorFlow Models; PANNs code MIT | maintained |
| [HeAR (Health Acoustic Representations)](#hear-health-acoustic-representations) | neural-model | ? | ? | cpu, nvidia | Gated; Health AI Developer Foundations terms of use (not an OSI licence) | maintained |
| [OPERA (OPEn Respiratory Acoustic foundation models)](#opera-open-respiratory-acoustic-foundation-models) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Code MIT; weights CC-BY-NC-4.0 (non-commercial) per the Hugging Face repo | maintained |
| [Patch-Mix Contrastive Learning with AST (ICBHI lung sounds)](#patch-mix-contrastive-learning-with-ast-icbhi-lung-sounds) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Wavelet or MFCC features with an SVM or gradient boosting](#wavelet-or-mfcc-features-with-an-svm-or-gradient-boosting) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, mcu | Varies by repo (libraries such as librosa and scikit-learn are permissive) | maintained |
| [Community cough and COVID classifiers on COUGHVID-style data](#community-cough-and-covid-classifiers-on-coughvid-style-data) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Varies by repo | stale |
| [PhysioNet 2016 heart sound segmentation and classifier (Springer HSMM)](#physionet-2016-heart-sound-segmentation-and-classifier-springer-hsmm) | classical-method | 1 GB | ≤16 GB | cpu | Sample code GPL; data Open Data Commons Attribution 1.0 | stale |

## Entries

### Community fine-tunes of AST and wav2vec2 for heart sounds

**neural-model** · by community · about 87M (AST) to about 95M (wav2vec2 base) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Varies by upload; not checked · released 2025 · active

- **What it does:** Hugging Face uploads (for example Vladimirlv and ParasaPicha model repos) that fine-tune AST, wav2vec2 or HuBERT for normal-versus-abnormal heart sounds.
- **Good at:** Quick starting points for experiments with the Hub audio-classification pipeline.
- **Weak at:** Cards are sparse, downloads are in the tens, and training data and splits are often unclear.
- **Research note (no link, unverified):** Treat as student-grade experiments.
- **Links:** [Hugging Face](https://huggingface.co/Vladimirlv/ast-finetuned-audioset-10-10-0.4593-heart-sounds)
- **Family** (as declared on Hugging Face): fine-tuned from [Audio Spectrogram Transformer (AudioSet)](../speech-audio/rich-transcription-emotion-events-dialects.md#audio-spectrogram-transformer-audioset)
- **Popularity:** 2 Hugging Face likes · 26 recent downloads · licence on record: bsd-3-clause

### General audio taggers as cough detectors (YAMNet, PANNs)

**neural-model** · by Google (YAMNet); Qiuqiang Kong et al. (PANNs) · 3.7M (YAMNet) to about 80M (PANNs CNN14) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, phone, browser · licence: YAMNet in Apache-2.0 TensorFlow Models; PANNs code MIT · released 2019 · maintained

- **What it does:** AudioSet-trained sound-event taggers whose label set includes cough, breathing and snore, usable as a cheap detector or as a feature extractor for a small classifier.
- **Good at:** Spotting that a cough happened on a phone or edge device with no training.
- **Weak at:** Says a cough occurred, not what kind or whether it signals disease.
- **What people say:** Users of the PANNs tagging code report that the AudioSet download step fails, either because youtube-dl is missing or because YouTube rate-limits requests. Others hit shape errors when loading the 16 kHz Cnn14 checkpoint and asked about NaN outputs under mixed precision.
- **Links:** [Repo](https://github.com/qiuqiangkong/audioset_tagging_cnn)
- **Discussion:** [1](https://github.com/qiuqiangkong/audioset_tagging_cnn/issues/23) · [2](https://github.com/qiuqiangkong/audioset_tagging_cnn/issues/2) · [3](https://github.com/qiuqiangkong/audioset_tagging_cnn/issues/18) · [4](https://github.com/qiuqiangkong/audioset_tagging_cnn/issues/17)
- **Popularity:** 1,802 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/qiuqiangkong/audioset_tagging_cnn/issues/30) · [2](https://github.com/qiuqiangkong/audioset_tagging_cnn/issues/32)

### HeAR (Health Acoustic Representations)

**neural-model** · by Google (Health AI Developer Foundations) · n/a (ViT-based; size not confirmed) params · memory need unknown · runs on cpu, nvidia · licence: Gated; Health AI Developer Foundations terms of use (not an OSI licence) · released 2024-12 · maintained

- **What it does:** Embedding model trained on more than 300 million 2-second clips of coughs, breathing, throat clearing, laughs and speech, meant for classifiers on small labelled sets such as TB, COPD or cough detection.
- **Good at:** Starting point for health-sound classifiers when you have little labelled data; Google lists event detection (coughs, wheezes, snores) and respiratory severity as intended uses.
- **Weak at:** Access must be requested, the terms are not a standard open licence, and the research could not read the card to confirm limits or size.
- **Research note (no link, unverified):** The PyTorch port shows only about a thousand downloads, so practitioner experience is thin.
- **Links:** [Hugging Face](https://huggingface.co/google/hear-pytorch) · [Home](https://developers.google.com/health-ai-developer-foundations/hear)
- **Popularity:** 33 Hugging Face likes · 1,043 recent downloads · licence on record: other

### OPERA (OPEn Respiratory Acoustic foundation models)

**neural-model** · by University of Cambridge (Evelyn Zhang et al.) · three encoders (OPERA-CE, CT, GT); checkpoint files 60 to 413 MB params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Code MIT; weights CC-BY-NC-4.0 (non-commercial) per the Hugging Face repo · released 2024-06 · maintained

- **What it does:** Respiratory-sound foundation models pretrained on about 136K samples (440 hours) with a benchmark of 19 downstream respiratory health tasks.
- **Good at:** Open weights plus a benchmark suite for cough, breath and lung-sound research.
- **Weak at:** Non-commercial weights, research code (conda environment scripts) and no clinical validation; some source datasets have custom licences.
- **What people say:** One user could not get the conda environment from the repo's environment.yml to build on Windows and asked the maintainers to refresh the file, which they felt still contained the author's personal machine details.
- **Links:** [Hugging Face](https://huggingface.co/evelyn0414/OPERA) · [Repo](https://github.com/evelyn0414/OPERA) · [Paper](https://arxiv.org/abs/2406.16148)
- **Discussion:** [1](https://github.com/evelyn0414/OPERA/issues/2)
- **Popularity:** 85 GitHub stars · 2 Hugging Face likes · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We curate large-scale respiratory audio datasets (136K samples, 440 hours), pretrain three pioneering foundation models, and build a benchmark consisting of 19 downstream respiratory health tasks for evaluation.” [source](https://huggingface.co/evelyn0414/OPERA)

### Patch-Mix Contrastive Learning with AST (ICBHI lung sounds)

**neural-model** · by KAIST and collaborators · about 87M (Audio Spectrogram Transformer) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · maintained

- **What it does:** Fine-tunes an AudioSet-pretrained Audio Spectrogram Transformer for respiratory-sound classification, using patch mixing and contrastive learning to cope with the small ICBHI dataset.
- **Good at:** A reproducible research baseline for crackle and wheeze classification; follow-up code (BTS) adds patient metadata via text.
- **Weak at:** Trained on one small public dataset, so behaviour on other stethoscopes is unknown.
- **What people say:** Users say the ICBHI training script does not reproduce the reported score, with one run landing near 60.2 against the paper's higher figure. Others ask how the spectrogram normalisation values were derived and how to swap in their own dataset.
- **Links:** [Repo](https://github.com/raymin0223/patch-mix_contrastive_learning) · [Paper](https://arxiv.org/abs/2305.14032)
- **Discussion:** [1](https://github.com/raymin0223/patch-mix_contrastive_learning/issues/3) · [2](https://github.com/raymin0223/patch-mix_contrastive_learning/issues/8) · [3](https://github.com/raymin0223/patch-mix_contrastive_learning/issues/6)
- **Popularity:** 77 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/raymin0223/patch-mix_contrastive_learning/issues/1) · [2](https://github.com/raymin0223/patch-mix_contrastive_learning/issues/5)

### Wavelet or MFCC features with an SVM or gradient boosting

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, mcu · licence: Varies by repo (libraries such as librosa and scikit-learn are permissive) · released 2020 · maintained

- **What it does:** Classical pipelines that turn lung or cough audio into wavelet or MFCC features and classify with an SVM or boosted trees, for example a stacked-autoencoder plus SVM lung-sound project.
- **Good at:** Tiny models that run on microcontrollers and phones and are easy to inspect.
- **Weak at:** Hand-built features struggle with new recording devices and noise.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/adnanhf/Lung-Sounds-Classification-SAE-SVM)
- **Popularity:** 6 GitHub stars · licence on record: Unlicense

### Community cough and COVID classifiers on COUGHVID-style data

**neural-model** · by community · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Varies by repo · released 2021 · stale

- **What it does:** GitHub projects that classify cough recordings (COVID versus healthy, or cough types) with CRNNs or EfficientNet on log-mel images, trained on the public COUGHVID set and similar data.
- **Good at:** Teaching examples of the spectrogram-plus-CNN recipe.
- **Weak at:** Labels come partly from crowd experts; one repo preparing the data warns the class labels need manual checking because the experts' opinions are sometimes wrong.
- **Research note (no link, unverified):** Repo descriptions repeat that this is screening-style research, not diagnosis.
- **Links:** [Repo](https://github.com/toborobot/CoughDataset)
- **Popularity:** 5 GitHub stars

### PhysioNet 2016 heart sound segmentation and classifier (Springer HSMM)

**classical-method** · by PhysioNet / Computing in Cardiology Challenge · needs about 1 GB of memory (estimate) · runs on cpu · licence: Sample code GPL; data Open Data Commons Attribution 1.0 · released 2016 · stale

- **What it does:** MATLAB (and Octave for the older variant) sample entry that segments heart sounds with Springer's hidden semi-Markov model, extracts 20 timing features and classifies with logistic regression, alongside 3,126 training recordings at 2 kHz.
- **Good at:** A transparent, tiny, non-neural baseline and the standard public heart-sound dataset.
- **Weak at:** Ten years old, MATLAB based, recordings from a handful of sources.
- **Research note (no link, unverified):** Used as the reference baseline in many later papers and student repos.
- **Links:** [Home](https://physionet.org/content/challenge-2016/1.0.0/)

## Where to watch

- Google Health AI Developer Foundations (HeAR)
- evelyn0414/OPERA
- PhysioNet challenges (heart sounds, CirCor murmurs)
- SPRSound database and the IEEE BioCAS respiratory sound challenge
- Virufy and COUGHVID datasets
