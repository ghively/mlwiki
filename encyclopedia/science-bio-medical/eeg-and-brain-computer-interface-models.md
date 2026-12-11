# EEG and brain-computer-interface models

*Family: [Science, bio & medical](README.md) · 13 entries · maturity: early · researched 2026-12-02*

Decode brain-wave recordings into states or intents (sleep stages, seizure and abnormality flags, motor imagery, emotion) with classic signal processing or compact neural nets, including newer pretrained EEG foundation models.

**Uses:** motor-imagery BCI control; abnormal EEG and seizure detection; emotion and attention decoding; artifact removal and preprocessing; fine-tuning a pretrained EEG backbone on a small cohort

## State of play

The reliable core is non-neural or small-model: MNE-Python for preprocessing, common spatial patterns with LDA, Riemannian-geometry classifiers (pyRiemann) and compact CNNs such as EEGNet. A wave of EEG foundation models (LaBraM, CBraMod, EEGPT, REVE and others) arrived in 2024 to 2026; they are small (5M to 400M parameters) and Braindecode now hosts many on the Hub. Reproducibility is the main open problem: GitHub issues repeatedly report that fine-tuning does not reach published numbers, and results depend heavily on preprocessing and electrode layouts. MOABB offers benchmark datasets and pipelines. Cross-subject generalisation and consumer headsets remain unsolved.

## What's still missing

No EEG foundation model has yet shown reliable, independently reproduced gains across subjects and hardware; most open checkpoints are pretrained on clinical systems and may not transfer to consumer headsets.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Braindecode](#braindecode) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | BSD-3-Clause | active |
| [BrainFlow](#brainflow) | library | 0.2 GB | ≤16 GB | cpu, mcu, phone | see repo (open source, no SPDX shown) | active |
| [CBraMod](#cbramod) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT code; BSD-3-Clause on the Braindecode port | active |
| [CSP with LDA (and filter-bank CSP)](#csp-with-lda-and-filter-bank-csp) | classical-method | 0.1 GB | ≤16 GB | cpu, mcu, phone | BSD-3-Clause (MNE implementation) | maintained |
| [EEGNet](#eegnet) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, mcu, phone | see repo (research code from a US government lab) | maintained |
| [EEGPT](#eegpt) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | BSD-3-Clause (Braindecode port) | maintained |
| [LaBraM](#labram) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT code; BSD-3-Clause on the Braindecode port | maintained |
| [MNE-ICALabel](#mne-icalabel) | neural-model | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [MNE-Python](#mne-python) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [MOABB](#moabb) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [Other Braindecode-hosted EEG foundation models (BrainBERT, DIVER, DuIN, Brant, BaRISTA, EEG-DINO, NeuroRVQ)](#other-braindecode-hosted-eeg-foundation-models-brainbert-diver-duin-brant-barista-eeg-dino-neurorvq) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | varies (DuIN CC BY 4.0; others BSD-3-Clause or unknown on the card) | active |
| [pyRiemann](#pyriemann) | library | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [REVE](#reve) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | 'other' on the model card (see card; ungated) | active |

## Entries

### Braindecode

**library** · by Braindecode community (Schirrmeister, Gemein, Banville, Chevallier and others) · models from thousands to hundreds of millions of parameters params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: BSD-3-Clause · released 2020-01 · active

- **What it does:** PyTorch library for deep learning on EEG, ECG and MEG: ShallowFBCSPNet, Deep4Net, EEGNet and dozens more, plus a hub of pretrained foundation-model checkpoints.
- **Good at:** Standard architectures and dataset windowing; integrates with MOABB and skorch; now hosts LaBraM, CBraMod, EEGPT and others ready to load.
- **Weak at:** Dataset and window handling has a learning curve; API changes between versions.
- **What people say:** The most commented issues involve windowing performance, cropped-decoding cross-validation and wiring into MOABB, showing that data handling not model choice is the usual hurdle.
- **Links:** [Hugging Face](https://huggingface.co/braindecode/cbramod-pretrained) · [Repo](https://github.com/braindecode/braindecode)
- **Discussion:** [1](https://github.com/braindecode/braindecode/issues/62) · [2](https://github.com/braindecode/braindecode/issues/422)
- **Popularity:** 1,346 GitHub stars · 2 Hugging Face likes · 44,518 recent downloads · licence on record: bsd-3-clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=14238794) · [2](https://github.com/braindecode/braindecode/pull/820) · [3](https://github.com/braindecode/braindecode/pull/1132)

### BrainFlow

**library** · by BrainFlow community · needs about 0.2 GB of memory (estimate) · runs on cpu, mcu, phone · licence: see repo (open source, no SPDX shown) · released 2018-07 · active

- **What it does:** Cross-language library that streams, parses and does basic filtering for dozens of EEG, EMG and ECG headsets (OpenBCI, Muse and others).
- **Good at:** One API across consumer and research headsets; bindings for many languages.
- **Weak at:** Acquisition and basic analysis rather than modelling.
- **What people say:** One reviewer of its Java wrapper reports that it leaks file handles and does not check the result of a file delete call. Other commenters ask whether particular headsets, such as Biosemi and Neurosky, are supported.
- **Links:** [Repo](https://github.com/brainflow-dev/brainflow)
- **Discussion:** [1](https://news.ycombinator.com/item?id=27740157) · [2](https://news.ycombinator.com/item?id=27740652) · [3](https://news.ycombinator.com/item?id=32847236)
- **Popularity:** 1,810 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “BrainFlow is a library intended to obtain, parse and analyze EEG, EMG, ECG, and other kinds of data from biosensors.” [source](https://github.com/brainflow-dev/brainflow)
- **Discussions that name it:** [1](https://github.com/brainflow-dev/brainflow/pull/342) · [2](https://github.com/brainflow-dev/brainflow/pull/716) · [3](https://github.com/brainflow-dev/brainflow/issues/327) · [4](https://github.com/brainflow-dev/brainflow/issues/150)

### CBraMod

**neural-model** · by Wang Jiquan and collaborators (Zhejiang University) · about 4.9M (Braindecode checkpoint) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT code; BSD-3-Clause on the Braindecode port · released 2024-12 · active

- **What it does:** Criss-cross transformer EEG foundation model that splits attention across channels and time and is pretrained on a large clinical EEG corpus; fine-tune for downstream decoding.
- **Good at:** Tiny for a foundation model (single-digit millions); flexible to channel counts; CoreML conversion exists for Apple devices.
- **Weak at:** Reproducing published downstream results is difficult for outsiders; sensitive to preprocessing.
- **What people say:** GitHub users report accuracy on the abnormal-EEG task below what the paper reports despite following the setup, and a thread on fine-tuning for speech decoding reports poor performance. The authors suggest using the latest code and checking preprocessing sample counts.
- **Links:** [Hugging Face](https://huggingface.co/braindecode/cbramod-pretrained) · [Repo](https://github.com/wjq-learning/CBraMod)
- **Discussion:** [1](https://github.com/wjq-learning/CBraMod/issues/12) · [2](https://github.com/wjq-learning/CBraMod/issues/18)
- **Popularity:** 391 GitHub stars · 2 Hugging Face likes · 44,518 recent downloads · licence on record: bsd-3-clause
- **Discussions that name it:** [1](https://github.com/wjq-learning/CBraMod/issues/2) · [2](https://github.com/wjq-learning/CBraMod/issues/13) · [3](https://github.com/wjq-learning/CBraMod/issues/1)

### CSP with LDA (and filter-bank CSP)

**classical-method** · by classical method (implemented in MNE and scikit-learn) · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu, phone · licence: BSD-3-Clause (MNE implementation) · released 2000 · maintained

- **What it does:** Common spatial patterns find channel mixes that separate two mental states, then a linear discriminant classifies; the long-standing motor-imagery baseline.
- **Good at:** Tiny, explainable, runs on a microcontroller-class device.
- **Weak at:** Mostly binary tasks; sensitive to artifacts and subject differences.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://mne.tools/1.4/generated/mne.decoding.CSP.html)

### EEGNet

**neural-model** · by Lawhern et al. (US Army Research Laboratory) · about 1K to a few thousand weights params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, mcu, phone · licence: see repo (research code from a US government lab) · released 2016 · maintained

- **What it does:** Compact CNN for EEG using depthwise and separable convolutions; works across several BCI paradigms with few parameters.
- **Good at:** Tiny; fast; fits in embedded devices; strong baseline; PyTorch port in Braindecode.
- **Weak at:** Task-specific training needed; not a foundation model.
- **What people say:** One user running the ERP example found training stopped after a single epoch even though epochs was set to 300.
- **Links:** [Repo](https://github.com/vlawhern/arl-eegmodels)
- **Discussion:** [1](https://github.com/vlawhern/arl-eegmodels/issues/22)
- **Popularity:** 1,598 GitHub stars
- **Discussions that name it:** [1](https://github.com/vlawhern/arl-eegmodels/issues/13) · [2](https://github.com/vlawhern/arl-eegmodels/issues/31) · [3](https://github.com/vlawhern/arl-eegmodels/issues/7) · [4](https://github.com/vlawhern/arl-eegmodels/issues/23)

### EEGPT

**neural-model** · by Wang et al. (original); Braindecode port · about 25M (Braindecode port) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: BSD-3-Clause (Braindecode port) · released 2026-01 · maintained

- **What it does:** Pretrained transformer for EEG using masked, self-distilled pretraining; available as a Braindecode checkpoint.
- **Good at:** Moderate size; loads through Braindecode with a standard API.
- **Weak at:** Less visible than LaBraM; port dates are new.
- **Research note (no link, unverified):** Thousands of Hub downloads of the Braindecode port.
- **Links:** [Hugging Face](https://huggingface.co/braindecode/eegpt-pretrained)
- **Popularity:** 3 Hugging Face likes · 5,984 recent downloads · licence on record: bsd-3-clause

### LaBraM

**neural-model** · by Jiang et al. (Shanghai Jiao Tong University) · about 5.8M (Braindecode base checkpoint); larger sizes exist params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT code; BSD-3-Clause on the Braindecode port · released 2024-01 · maintained

- **What it does:** Large Brain Model: a transformer that tokenises EEG patches with a learned vector-quantised neural tokeniser and is pretrained by masked token prediction.
- **Good at:** One of the best-known EEG foundation models and a standard baseline; ready on the Hub through Braindecode.
- **Weak at:** Fixed montage assumptions; preprocessing code for new datasets needs work.
- **What people say:** The top GitHub threads are requests for reproduction help and for preprocessing code for new datasets (SEED-V, MoBI), and some in Chinese ask about preprocessing and fine-tuning.
- **Links:** [Hugging Face](https://huggingface.co/braindecode/labram-pretrained) · [Repo](https://github.com/935963004/LaBraM)
- **Discussion:** [1](https://github.com/935963004/LaBraM/issues/1) · [2](https://github.com/935963004/LaBraM/issues/48)
- **Popularity:** 695 GitHub stars · 1 Hugging Face likes · 53,791 recent downloads · licence on record: bsd-3-clause
- **Discussions that name it:** [1](https://github.com/935963004/LaBraM/issues/45) · [2](https://github.com/935963004/LaBraM/issues/22) · [3](https://github.com/935963004/LaBraM/issues/8)

### MNE-ICALabel

**neural-model** · by MNE developers · small CNN-based classifier (port of ICLabel) params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2021-08 · active

- **What it does:** Automatically labels ICA components as brain, eye, muscle, heart, line noise or channel noise, so artifacts can be removed without manual inspection.
- **Good at:** Saves hours of manual ICA inspection; ports the EEGLAB ICLabel approach into MNE.
- **Weak at:** Designed for standard montages; errors need a human check.
- **What people say:** Contributors have added topographic-map and PSD features, a draft GUI for labeling components, and MEG support through a MEGnet integration.
- **Links:** [Repo](https://github.com/mne-tools/mne-icalabel)
- **Discussion:** [1](https://github.com/mne-tools/mne-icalabel/pull/66) · [2](https://github.com/mne-tools/mne-icalabel/pull/71) · [3](https://github.com/mne-tools/mne-icalabel/pull/73) · [4](https://github.com/mne-tools/mne-icalabel/pull/207)
- **Popularity:** 125 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/mne-tools/mne-icalabel/pull/88)

### MNE-Python

**library** · by MNE developers (community) · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2011-01 · active

- **What it does:** The standard Python toolbox for EEG and MEG: I/O, filtering, epoching, ICA artifact removal, source estimation and decoding (CSP, scikit-learn pipelines).
- **Good at:** Reads almost every format; classical decoding included; excellent docs; the base for most EEG ML projects.
- **Weak at:** Not a deep-learning framework; steep learning curve for newcomers.
- **What people say:** One thread asks whether a 3D NumPy array of epochs should be loaded as RawArray or EpochsArray in MNE.
- **Links:** [Repo](https://github.com/mne-tools/mne-python)
- **Discussion:** [1](https://stackoverflow.com/questions/31954245)
- **Popularity:** 3,624 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46111573) · [2](https://news.ycombinator.com/item?id=45801799) · [3](https://github.com/mne-tools/mne-python/pull/3310) · [4](https://github.com/mne-tools/mne-python/pull/2710) · [5](https://github.com/mne-tools/mne-python/pull/2154) · [6](https://github.com/mne-tools/mne-python/pull/3728)

### MOABB

**library** · by NeuroTechX community · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2017-05 · active

- **What it does:** Mother of All BCI Benchmarks: a library that downloads public EEG datasets and runs standard pipelines (CSP, Riemannian, deep) in a comparable way.
- **Good at:** Reproducible comparisons across public BCI datasets; Braindecode integration.
- **Weak at:** Dataset downloads are large; not a model itself.
- **What people say:** A Braindecode issue about integrating with MOABB pipelines is one of the longest threads, showing it is the community meeting point.
- **Links:** [Repo](https://github.com/NeuroTechX/moabb)
- **Discussion:** [1](https://github.com/braindecode/braindecode/issues/46)
- **Popularity:** 1,093 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47736908)

### Other Braindecode-hosted EEG foundation models (BrainBERT, DIVER, DuIN, Brant, BaRISTA, EEG-DINO, NeuroRVQ)

**neural-model** · by various research groups, hosted by Braindecode · 4M to about 50M for those checked (DuIN 4.2M, BrainBERT 43M) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: varies (DuIN CC BY 4.0; others BSD-3-Clause or unknown on the card) · released 2026 · active

- **What it does:** A fast-growing set of EEG and intracranial foundation checkpoints that Braindecode now serves through one interface so they can be compared.
- **Good at:** Easy side-by-side trials; small models.
- **Weak at:** Very new; licences and training data must be checked per card; limited independent testing.
- **Research note (no link, unverified):** DuIN and the DIVER-1 checkpoint have tens of thousands of Hub downloads, showing interest.
- **Links:** [Hugging Face](https://huggingface.co/braindecode/duin-pretrained)
- **Popularity:** 154,964 recent downloads · licence on record: cc-by-4.0

### pyRiemann

**library** · by pyRiemann community (Barachant, Congedo, Chevallier and others) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2015-04 · active

- **What it does:** Machine learning on covariance matrices using Riemannian geometry (tangent-space classifiers, minimum distance to mean) that is a strong, non-neural BCI decoder.
- **Good at:** Fast CPU decoding; robust across subjects with little data; scikit-learn compatible.
- **Weak at:** Needs clean epochs and enough channels; less flexible than deep models for complex tasks.
- **Research note (no link, unverified):** Widely used as a baseline in MOABB comparisons.
- **Links:** [Repo](https://github.com/pyRiemann/pyRiemann)
- **Popularity:** 786 GitHub stars · licence on record: BSD-3-Clause

### REVE

**neural-model** · by BRAIN team (IMT Atlantique) · base 69M; large 390M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: 'other' on the model card (see card; ungated) · released 2025-11 · active

- **What it does:** EEG foundation model designed to handle arbitrary electrode layouts and recording lengths, using 4D positional encoding from electrode coordinates.
- **Good at:** Works across different montages thanks to position encoding; ungated download; base size is small.
- **Weak at:** Non-standard licence label; large variant is 5x bigger.
- **What people say:** A Hub thread asks whether the model card's metric labels mean accuracy or balanced accuracy, a reminder to read evaluation protocols.
- **Links:** [Hugging Face](https://huggingface.co/brain-bzh/reve-base)
- **Discussion:** [1](https://huggingface.co/brain-bzh/reve-base/discussions/2)
- **Popularity:** 62 Hugging Face likes · 70,163 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “REVE (project page here) is a transformer-based foundation model for EEG signal processing.” “REVE (Representation for EEG with Versatile Embeddings), a pretrained encoder explicitly designed to generalize across diverse EEG signals.” “REVE introduces a novel 4D positional encoding scheme that enables it to process signals of arbitrary length and electrode arrangement.” [source](https://huggingface.co/brain-bzh/reve-base)

## Where to watch

- huggingface.co/braindecode
- github.com/braindecode
- github.com/mne-tools
- mne.discourse.group
- r/BrainComputerInterface
- neurotechx.com
