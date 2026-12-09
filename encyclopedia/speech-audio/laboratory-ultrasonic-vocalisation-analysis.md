# Laboratory ultrasonic vocalisation analysis

*Family: [Speech & audio](README.md) · 10 entries · maturity: mature · researched 2026-12-02*

Finds and classifies rodent ultrasonic calls (above 20 kHz) in lab recordings, turning spectrograms into call counts, call types and repertoires.

**Uses:** Measuring pup isolation calls or adult courtship calls in mouse models; Rat 22 kHz and 50 kHz call studies in addiction and affect research; Clustering call syllables into repertoires; Syncing calls with tracked behaviour

## State of play

Lab practice is still dominated by MATLAB tools: DeepSqueak (a YOLO-style detector plus variational-autoencoder clustering, with pretrained mouse and rat networks), VocalMat, MUPET and USVSEG. Python options are catching up, including a USVSEG port, the general-purpose Deep Audio Segmenter, SqueakOut and autoencoder-based latent analysis. The recurring pains are MATLAB version and toolbox compatibility, retraining when your noise differs from the pretrained set, and call-type schemes that differ between labs. Most projects are academic and lightly maintained.

## What's still missing

No maintained, non-MATLAB tool that both detects and classifies mouse and rat calls and is validated across labs. Call-type taxonomies and training sets are not shared, so reported accuracies do not transfer.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [DAS (Deep Audio Segmenter)](#das-deep-audio-segmenter) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [DeepSqueak](#deepsqueak) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause (needs MATLAB, which is paid) | maintained |
| [LMT-USV-Toolbox](#lmt-usv-toolbox) | library | 2 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [SqueakOut](#squeakout) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [USVSEG and USVSEG for Python](#usvseg-and-usvseg-for-python) | classical-method | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [Autoencoded Vocal Analysis (AVA)](#autoencoded-vocal-analysis-ava) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [MUPET (Mouse Ultrasonic Profile ExTractor)](#mupet-mouse-ultrasonic-profile-extractor) | classical-method | 2 GB | ≤16 GB | cpu | Apache-2.0 (needs MATLAB) | stale |
| [TrackUSF](#trackusf) | classical-method | 2 GB | ≤16 GB | cpu | No licence file listed | stale |
| [USV_AutoDetection (XBAT template matching)](#usv_autodetection-xbat-template-matching) | classical-method | 2 GB | ≤16 GB | cpu | GPL-2.0 | stale |
| [VocalMat](#vocalmat) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (needs MATLAB and Git LFS) | stale |

## Entries

### DAS (Deep Audio Segmenter)

**neural-model** · by Jan Clemens lab (Steinfath et al.) · n/a (small temporal convolutional networks) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2019 · active

- **What it does:** Annotates animal vocalizations in raw audio with a deep network, usable through a GUI, the terminal or Python; the docs cover training your own model from manual annotations.
- **Good at:** A modern Python route to train a segmenter for any call type, including ultrasonic ones.
- **Weak at:** General-purpose, so there are no ready-made mouse USV call-type labels; the maintainers moved to a PyTorch backend and left TensorFlow on a final release.
- **What people say:** Installation is the main complaint, with tensorflow version conflicts and a Fedora GUI failure reported. Institutions that block the anaconda channel led to a release built without anaconda, and users ask how to fit different configurations from Python.
- **Links:** [Repo](https://github.com/janclemenslab/das) · [Home](https://janclemenslab.org/das/)
- **Discussion:** [1](https://github.com/janclemenslab/das/issues/72) · [2](https://github.com/janclemenslab/das/issues/78) · [3](https://github.com/janclemenslab/das/issues/63) · [4](https://github.com/janclemenslab/das/issues/42) · [5](https://github.com/janclemenslab/das/issues/77)
- **Popularity:** 35 GitHub stars · licence on record: Apache-2.0

### DeepSqueak

**neural-model** · by Kevin Coffey, Ruby Marx and collaborators · n/a (several small detection networks) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause (needs MATLAB, which is paid) · released 2018 · maintained

- **What it does:** MATLAB GUI that detects calls with a YOLOv2-based network, lets you review and add boxes, retrain on your own recordings, and cluster calls with variational autoencoders. Ships general, mouse, short-rat and long 22 kHz rat networks.
- **Good at:** The most widely adopted open USV tool, with a GUI for non-programmers and a way to train a detector for a new species by hand-boxing calls.
- **Weak at:** Tied to specific MATLAB versions and toolboxes; multi-call overlaps and noisy files can be missed; pretrained networks failed on dolphin whistles in one user's test.
- **What people say:** Issue threads are dominated by 'Error in Network, Skipping Audio Chunk' across MATLAB 2017b to 2020a, and by users asking how to train on other species. The maintainer once told a user it did not work in MATLAB 2019b and to stick to 2019a or 2018b.
- **Links:** [Repo](https://github.com/DrCoffey/DeepSqueak) · [Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC6461910) · [Home](https://www.mathworks.com/matlabcentral/fileexchange/71421-deepsqueak)
- **Discussion:** [1](https://github.com/DrCoffey/DeepSqueak/issues/77) · [2](https://github.com/DrCoffey/DeepSqueak/issues/82)
- **Popularity:** 437 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/DrCoffey/DeepSqueak/issues/12) · [2](https://github.com/DrCoffey/DeepSqueak/issues/100) · [3](https://github.com/DrCoffey/DeepSqueak/issues/7)

### LMT-USV-Toolbox

**library** · by Fabrice de Chaumont (Institut Pasteur) · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2023 · active

- **What it does:** Detects and analyses USVs in recordings synchronised with Live Mouse Tracker behaviour data; files must be at 300 kHz and a web demo and standalone detector are linked from the README.
- **Good at:** Linking calls to who-did-what-with-whom tracking in group-housed mice.
- **Weak at:** Built around the Live Mouse Tracker ecosystem; recordings need resampling to 300 kHz.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/fdechaumont/LMT-USV-Toolbox) · [Home](https://usv.pasteur.cloud)
- **Popularity:** 9 GitHub stars · licence on record: GPL-3.0

### SqueakOut

**neural-model** · by Gustavo Menezes and collaborators · n/a (autoencoder-based segmenter) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024 · maintained

- **What it does:** Autoencoder-style network that segments mouse USVs in spectrogram images, with a pretrained checkpoint, a CLI and an open segmentation dataset on OSF.
- **Good at:** A small Python inference-first option for pixel-level call masks.
- **Weak at:** Takes spectrogram images as input and is segmentation only; very young and small community.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/gumadeiras/squeakout) · [Paper](https://doi.org/10.1101/2024.04.19.590368)
- **Popularity:** 8 GitHub stars · licence on record: MIT

### USVSEG and USVSEG for Python

**classical-method** · by Ryosuke Tachibana (original), Jumpei Matsumoto (Python port) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020 · maintained

- **What it does:** GUI-based spectrogram-processing script for robust segmentation of rodent USVs; the MATLAB original is joined by a pip-installable Python version with the same GUI.
- **Good at:** Segmentation that does not need training data or a GPU, now available without MATLAB.
- **Weak at:** Segments calls but does not classify call types.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/MatsumotoJ/usvseg_python) · [Home](https://github.com/rtachi-lab/usvseg)
- **Popularity:** 4 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “USVSEG is a GUI-based script for robust segmentation of rodents' ultrasonic vocalizations originally written in MATLAB.” [source](https://github.com/MatsumotoJ/usvseg_python)

### Autoencoded Vocal Analysis (AVA)

**neural-model** · by Jack Goffinet and Pearson Lab (Duke) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021 · stale

- **What it does:** Trains variational autoencoders on syllable spectrograms to give low-dimensional latent features of mouse and songbird vocalizations for clustering and comparison.
- **Good at:** Label-free comparison of vocal repertoires.
- **Weak at:** No call detection of its own and no new commits since 2024.
- **Links:** [Repo](https://github.com/pearsonlab/autoencoded-vocal-analysis)
- **Popularity:** 26 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/pearsonlab/autoencoded-vocal-analysis/issues/1) · [2](https://github.com/pearsonlab/autoencoded-vocal-analysis/issues/12) · [3](https://github.com/pearsonlab/autoencoded-vocal-analysis/issues/6) · [4](https://github.com/pearsonlab/autoencoded-vocal-analysis/issues/3)

### MUPET (Mouse Ultrasonic Profile ExTractor)

**classical-method** · by Maarten Van Segbroeck et al. (USC) · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (needs MATLAB) · released 2017 · stale

- **What it does:** Signal-processing tool that extracts syllables, builds unsupervised syllable repertoires, compares repertoires between studies and exports CSV.
- **Good at:** Repertoire-level comparisons across groups without any labelled training data.
- **Weak at:** No new code since 2020 and MATLAB only.
- **Research note (no link, unverified):** Cited as a baseline in later USV papers.
- **Links:** [Repo](https://github.com/mvansegbroeck/mupet)
- **Popularity:** 8 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MUPET is a Matlab-based tool to analyze the ultrasonic calls emitted by mice (or rodents in general).” [source](https://github.com/mvansegbroeck/mupet)

### TrackUSF

**classical-method** · by Shai Netser and colleagues (Haifa) · needs about 2 GB of memory (estimate) · runs on cpu · licence: No licence file listed · released 2020 · stale

- **What it does:** Software for automated analysis of rodent USVs.
- **Good at:** Rodent call extraction in the authors' own paradigms.
- **Weak at:** No licence stated and no updates since 2020.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/shainetser/TrackUSF)
- **Popularity:** 6 GitHub stars

### USV_AutoDetection (XBAT template matching)

**classical-method** · by D. James Barker et al. · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 2017 · stale

- **What it does:** Template-matching detector for 50 kHz rat calls built on the XBAT MATLAB toolbox.
- **Good at:** A transparent non-neural detector for one call class.
- **Weak at:** Single call type, MATLAB and XBAT dependent, and dormant since 2017.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/djamesbarker/USV_AutoDetection)
- **Popularity:** 4 GitHub stars · licence on record: GPL-2.0

### VocalMat

**neural-model** · by Antonio Fonseca et al. (Yale) · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (needs MATLAB and Git LFS) · released 2021 · stale

- **What it does:** MATLAB pipeline that segments mouse USVs from spectrogram images with image processing and classifies each into call types with a CNN; the eLife paper counts 11 types and the README lists 12.
- **Good at:** Mouse call types, with a training script included to retrain on your own labelled images.
- **Weak at:** Constant narrowband noise can be read as one very long call and swallow real calls; last pushed in mid-2023.
- **What people say:** One user compared it with a corrected DeepSqueak run and found a gap where calls were missed; the author traced it to background noise computed across the whole frequency range rather than per band and said they had not found a clean fix.
- **Links:** [Repo](https://github.com/ahof1704/VocalMat) · [Paper](https://elifesciences.org/articles/59161)
- **Discussion:** [1](https://github.com/ahof1704/VocalMat/issues/20) · [2](https://github.com/ahof1704/VocalMat/issues/8)
- **Popularity:** 34 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/ahof1704/VocalMat/issues/15) · [2](https://github.com/ahof1704/VocalMat/issues/9) · [3](https://github.com/ahof1704/VocalMat/issues/23)

## Where to watch

- DrCoffey/DeepSqueak wiki and Gitter community
- mouseTube (shared USV datasets and metadata)
- bioRxiv and eLife for new USV segmentation papers
- janclemenslab/das releases
