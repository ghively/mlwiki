# Historical, archival and non-Latin-script OCR/HTR

*Family: [Documents & text](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-02*

Recognises text in manuscripts, early prints, newspapers and non-Latin or right-to-left scripts, usually with trainable models and layout analysis suited to archives.

**Uses:** Transcribing medieval manuscripts; Digitising old newspapers and Fraktur prints; Handwritten text recognition for archives; Arabic, Hebrew, Syriac, Coptic and Tibetan text

## State of play

The established open toolchain is Kraken with eScriptorium, Calamari, OCR4all, PyLaia, PERO-OCR and Loghi, plus Tesseract with historic-script models. Many community models are published per script or collection (Yiddish, Avestan, Coptic, Syriac, Medieval Latin via CATMuS, Swedish handwriting). Recently, VLM-based tools such as CHURRO and fine-tuned dots.ocr variants entered, trading much larger models for fewer training steps. The weak points are line segmentation on messy layouts (a recurring Kraken complaint), licence terms on VLM weights, and shared ground-truth data. Transkribus is the popular hosted option but is closed and therefore outside this catalogue.

## What's still missing

Open HTR still lags hosted services on polygon and layout quality, shared ground-truth licensing is patchy, and the best new VLM-based models carry research-only or restrictive weights.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Calamari](#calamari) | library | 2 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | maintained |
| [CATMuS models (Kraken)](#catmus-models-kraken) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | open on Zenodo (check individual record) | active |
| [CHURRO](#churro) | neural-model | 6 GB | ≤16 GB | nvidia | code Apache-2.0; weights Qwen research licence; dataset research-only | active |
| [dots.ocr community fine-tunes (old church slavonic and others)](#dotsocr-community-fine-tunes-old-church-slavonic-and-others) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | MIT | active |
| [Kraken](#kraken) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Kraken community models (Yiddish, Avestan, blla base)](#kraken-community-models-yiddish-avestan-blla-base) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | varies; kraken-blla-base is Apache-2.0, others not stated | active |
| [Loghi](#loghi) | library | 4 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [OCR4all](#ocr4all) | tool-app | 4 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [PERO-OCR](#pero-ocr) | library | 2 GB | ≤16 GB | nvidia, cpu | BSD-3-Clause | active |
| [PyLaia](#pylaia) | library | 2 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [Tesseract with historic-script models](#tesseract-with-historic-script-models) | library | 0.5 GB | ≤16 GB | cpu, phone, browser | Apache-2.0 | active |
| [TrOCR handwritten (small, base, large)](#trocr-handwritten-small-base-large) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [trocr-base-handwritten-hist-swe-2](#trocr-base-handwritten-hist-swe-2) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Ocular](#ocular) | classical-method | 4 GB | ≤16 GB | cpu | GPL-3.0 | stale |

## Entries

### Calamari

**library** · by Christoph Wick and Calamari-OCR community · CNN-LSTM line recogniser params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2018 · maintained

- **What it does:** Line-based text recognition engine built on OCRopy and Kraken ideas, with a Python API and command line; pretrained models are in separate repositories.
- **Good at:** High-quality line recognition for early printed books; combining several models (voting); GPU optional.
- **Weak at:** Line input required so you need a segmenter; GPL licence; training problems fill the issue tracker.
- **What people say:** Issue threads cover licence questions, training workflow and Arabic datasets; community HTR models for Coptic, Syriac, Greek and Armenian are published with it.
- **Links:** [Hugging Face](https://huggingface.co/nomikos-project/coptic-htr-calamari) · [Repo](https://github.com/Calamari-OCR/calamari)
- **Discussion:** [1](https://github.com/Calamari-OCR/calamari/issues/230) · [2](https://github.com/Calamari-OCR/calamari/issues/215)
- **Popularity:** 1,205 GitHub stars · 115 recent downloads · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/Calamari-OCR/calamari/issues/3)

### CATMuS models (Kraken)

**neural-model** · by CATMuS consortium (via Zenodo) · Kraken recognisers params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: open on Zenodo (check individual record) · released 2023-11 · active

- **What it does:** Large cross-collection transcription models for medieval and early modern Latin-script manuscripts and prints, released as Kraken models.
- **Good at:** General recogniser for medieval hands that works without per-manuscript training.
- **Weak at:** Quality depends on correct line segmentation, as shown in the Kraken polygon thread.
- **What people say:** Used as a reference model in Kraken user reports.
- **Links:** [Home](https://zenodo.org/records/10066219)
- **Discussion:** [1](https://github.com/mittagessen/kraken/issues/619)

### CHURRO

**neural-model** · by Stanford OVAL · 3B params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: code Apache-2.0; weights Qwen research licence; dataset research-only · released 2025-09 · active

- **What it does:** Toolkit and 3B vision-language model for transcribing historical handwritten and printed documents, trained on a dataset of about 100,000 pages from 155 collections spanning 22 centuries and 46 language clusters.
- **Good at:** Wide coverage of eras, scripts and languages in one model.
- **Weak at:** Weights are research-licence rather than open source; no hardware guidance on the page.
- **What people say:** One user ran the CHURRO demo on a 16 GB GPU and hit a CUDA out-of-memory error. Another wanted to run it inside Apptainer on an HPC cluster, without the Docker-launched vLLM the project uses.
- **Links:** [Repo](https://github.com/stanford-oval/Churro)
- **Discussion:** [1](https://github.com/stanford-oval/Churro/issues/14) · [2](https://github.com/stanford-oval/Churro/issues/13)
- **Popularity:** 89 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Churro is the fastest way to turn hard-to-read historical scans into reliable text.” [source](https://github.com/stanford-oval/Churro)

### dots.ocr community fine-tunes (old church slavonic and others)

**neural-model** · by dots team and community · 3B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2025-07 · active

- **What it does:** dots.ocr is a 3B multilingual document OCR model; community GGUF builds and fine-tunes (for example for Old Church Slavonic) apply it to rare scripts.
- **Good at:** One small model with broad multilingual support and permissive licence; quantizes well.
- **Weak at:** Not designed for handwriting or damaged manuscripts; GitHub threads are dominated by installation and flash-attention version problems.
- **What people say:** The most commented issues on its repo concern Mac support, flash-attention versions, fine-tuning and NPU support.
- **Links:** [Hugging Face](https://huggingface.co/dots-studio/dots.ocr) · [Repo](https://github.com/studio-dots-ai/dots.ocr)
- **Discussion:** [1](https://github.com/studio-dots-ai/dots.ocr/issues/1) · [2](https://github.com/studio-dots-ai/dots.ocr/issues/56)
- **Popularity:** 9,256 GitHub stars · 1,337 Hugging Face likes · 182,411 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/studio-dots-ai/dots.ocr/issues/31) · [2](https://github.com/studio-dots-ai/dots.ocr/issues/175) · [3](https://github.com/studio-dots-ai/dots.ocr/issues/74)

### Kraken

**library** · by Benjamin Kiessling (mittagessen) · CNN/RNN models; sizes vary params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2015 · active

- **What it does:** Trainable OCR engine for historical and non-Latin material with layout analysis, reading order and recognition. Handles right-to-left, bidirectional and top-to-bottom scripts, exports ALTO, PageXML, hOCR, and has a public model zoo on Zenodo and a front end in eScriptorium.
- **Good at:** Training on your own manuscripts or prints; many scripts; standard archival output formats.
- **Weak at:** Line segmentation can produce bad polygons on complex pages; Python-version-sensitive install.
- **What people say:** A well-supported GitHub thread shows users hitting bad polygons with the stock segmentation model on a medieval manuscript and one contributor saying Transkribus's polygons were noticeably more reliable. Training and segmentation configuration questions dominate other long threads.
- **Links:** [Repo](https://github.com/mittagessen/kraken)
- **Discussion:** [1](https://github.com/mittagessen/kraken/issues/619) · [2](https://github.com/mittagessen/kraken/issues/319)
- **Popularity:** 1,121 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/mittagessen/kraken/issues/421) · [2](https://github.com/mittagessen/kraken/pull/555)

### Kraken community models (Yiddish, Avestan, blla base)

**neural-model** · by community (wjbmattingly, Nikyek, small-models-for-glam) · small recognisers params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: varies; kraken-blla-base is Apache-2.0, others not stated · released 2025 · active

- **What it does:** Hub-hosted Kraken recognition and segmentation models for Yiddish, Avestan and a base layout model, showing how per-script models are shared.
- **Good at:** Fill gaps for scripts with no commercial support.
- **Weak at:** Training data size and licence differ per model; quality evidence is thin.
- **Research note (no link, unverified):** Hundreds to thousands of downloads suggest real use, but no write-ups were found.
- **Links:** [Hugging Face](https://huggingface.co/wjbmattingly/kraken-yiddish)
- **Popularity:** 831 recent downloads

### Loghi

**library** · by KNAW Humanities Cluster (knaw-huc) · HTR network plus layout models params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-04 · active

- **What it does:** Open toolkit for handwritten text recognition covering layout analysis, HTR and post-processing, built for Dutch archives and used in large-scale archive transcription projects.
- **Good at:** End-to-end archive pipeline with active development.
- **Weak at:** Most documentation and models target Dutch material.
- **What people say:** One Dutch user reported a CUDA error when running Loghi's inference pipeline on a new RTX 5060 under Ubuntu 24 LTS, with a warning that the GPU's CUDA capability is not supported by the build.
- **Links:** [Repo](https://github.com/knaw-huc/loghi)
- **Discussion:** [1](https://github.com/knaw-huc/loghi/issues/51)
- **Popularity:** 163 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Loghi is a set of tools for Handwritten Text Recognition.” [source](https://github.com/knaw-huc/loghi)
- **Discussions that name it:** [1](https://github.com/knaw-huc/loghi/issues/6) · [2](https://github.com/knaw-huc/loghi/issues/16) · [3](https://github.com/knaw-huc/loghi/issues/39) · [4](https://github.com/knaw-huc/loghi/issues/21)

### OCR4all

**tool-app** · by OCR4all team (University of Wurzburg) · wraps Calamari and others params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019-01 · active

- **What it does:** Web application that bundles layout analysis, OCR (Calamari) and training into a workflow aimed at early printed books.
- **Good at:** Non-programmers can train models on their own prints; Docker packaging.
- **Weak at:** Heavy stack; focused on printed rather than handwritten sources.
- **What people say:** Users object that OCR4all's setup leans on Docker, which one said conflicts with its claim to suit non-technical users. A GitHub report says that on one machine the Recognition step finishes in seconds and produces no output in the Docker build of version 0.5.0.
- **Links:** [Repo](https://github.com/OCR4all/OCR4all)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43046899) · [2](https://news.ycombinator.com/item?id=43046782) · [3](https://github.com/OCR4all/OCR4all/issues/106)
- **Popularity:** 713 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43051400) · [2](https://github.com/OCR4all/OCR4all/issues/1)

### PERO-OCR

**library** · by Brno University of Technology (DCGM) · CNN-based line and layout models params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: BSD-3-Clause · released 2019-12 · active

- **What it does:** OCR and layout toolkit for historical documents and newspapers, with released models for printed Czech and other material.
- **Good at:** Strong on historical printed newspapers and books.
- **Weak at:** Smaller user community and documentation than Kraken.
- **What people say:** A pull request adds PAGE-XML and ALTO-XML export methods to PERO-OCR's layout code.
- **Links:** [Repo](https://github.com/DCGM/pero-ocr)
- **Discussion:** [1](https://github.com/DCGM/pero-ocr/pull/83)
- **Popularity:** 91 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “The package provides a full OCR pipeline including text paragraph detection, text line detection, text transcription, and text refinement using a language model.” [source](https://github.com/DCGM/pero-ocr)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The OCR engine is suitable for most european printed documents.” “It is specialized for low-quality czech newspapers digitized from microfilms, but it provides very good results for almost all types of printed documents in most languages.” [source](https://github.com/DCGM/pero-ocr)
- **Discussions that name it:** [1](https://github.com/DCGM/pero-ocr/issues/48) · [2](https://github.com/DCGM/pero-ocr/issues/49)

### PyLaia

**library** · by Joan Puigcerver and community · CNN-LSTM-CTC params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2017-10 · maintained

- **What it does:** Deep-learning toolkit for handwritten document analysis, used in Transkribus and independent HTR projects.
- **Good at:** Proven HTR line model with open code.
- **Weak at:** Needs separate layout analysis; modest maintenance.
- **What people say:** A pull request reports PyLaia training crashing with a ValueError when some line images are too narrow for the convolution stack, and proposes padding them to a minimum width.
- **Links:** [Repo](https://github.com/jpuigcerver/PyLaia)
- **Discussion:** [1](https://github.com/jpuigcerver/PyLaia/pull/65)
- **Popularity:** 263 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “PyLaia is a device agnostic, PyTorch based, deep learning toolkit for handwritten document analysis.” [source](https://github.com/jpuigcerver/PyLaia)
- **Discussions that name it:** [1](https://github.com/jpuigcerver/PyLaia/issues/26) · [2](https://github.com/jpuigcerver/PyLaia/issues/41) · [3](https://github.com/jpuigcerver/PyLaia/issues/18)

### Tesseract with historic-script models

**library** · by Tesseract OCR community · LSTM models params · needs about 0.5 GB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 · released 2006 · active

- **What it does:** General open OCR engine with trained data for over 100 languages and scripts, including Fraktur and several historic variants; tessdata_best offers higher accuracy and tessdata_fast smaller models.
- **Good at:** Ubiquitous, CPU-only, runs anywhere; fine-tunable.
- **Weak at:** Struggles with handwriting, degraded prints and complex layouts.
- **Research note (no link, unverified):** Still the baseline that digital libraries compare against and retrain.
- **Links:** [Repo](https://github.com/tesseract-ocr/tesseract) · [Home](https://github.com/tesseract-ocr/tessdata_best)
- **Popularity:** 77,771 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/tesseract-ocr/tesseract/issues/707) · [2](https://github.com/tesseract-ocr/tesseract/issues/2876)

### TrOCR handwritten (small, base, large)

**neural-model** · by Microsoft · 62M / 334M / 558M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2022-03 · maintained

- **What it does:** Transformer encoder-decoder for single-line text recognition, with printed and handwritten checkpoints pretrained on IAM-style data; a base for many historical fine-tunes.
- **Good at:** Easy Transformers API and a huge ecosystem of fine-tunes.
- **Weak at:** Single line input only; off-the-shelf checkpoints transfer poorly to historical hands.
- **What people say:** Users ask how to fine-tune TrOCR on their own handwriting or text-line dataset and what dataset format it expects.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/trocr-base-handwritten) · [Repo](https://github.com/microsoft/unilm)
- **Family** (as declared on Hugging Face): others here built on it: [HTRflow and Swedish Lion Libre](../documents-text/handwriting-recognition.md#htrflow-and-swedish-lion-libre)
- **Discussion:** [1](https://github.com/microsoft/unilm/issues/627)
- **Popularity:** 22,254 GitHub stars · 526 Hugging Face likes · 116,449 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “The TrOCR model is an encoder-decoder model, consisting of an image Transformer as encoder, and a text Transformer as decoder.” [source](https://huggingface.co/microsoft/trocr-base-handwritten)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40557285)

### trocr-base-handwritten-hist-swe-2

**neural-model** · by Riksarkivet (Swedish National Archives) · 0.38B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-08 · active

- **What it does:** TrOCR fine-tuned on historical Swedish handwriting from the national archives.
- **Good at:** Open weights from an archive institution for a real historical hand.
- **Weak at:** Specific to Swedish handwriting of the covered periods.
- **Research note (no link, unverified):** Downloaded about 35,000 times a month, more than most archive-specific models.
- **Links:** [Hugging Face](https://huggingface.co/Riksarkivet/trocr-base-handwritten-hist-swe-2)
- **Family** (as declared on Hugging Face): fine-tuned from [TrOCR (small, base, large handwritten)](../documents-text/handwriting-recognition.md#trocr-small-base-large-handwritten)
- **Popularity:** 18 Hugging Face likes · 35,250 recent downloads · licence on record: apache-2.0

### Ocular

**classical-method** · by Taylor Berg-Kirkpatrick et al. · generative language and typesetting model params · needs about 4 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2013 · stale

- **What it does:** Unsupervised historical OCR system that learns the printing process's fonts and noise along with a language model, so it needs no labelled transcriptions.
- **Good at:** Works without ground truth on old printed books.
- **Weak at:** Slow Java code, last pushed 2024; surpassed by neural trainable engines.
- **Research note (no link, unverified):** Mostly a research reference now.
- **Links:** [Repo](https://github.com/tberg12/ocular)
- **Popularity:** 268 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/tberg12/ocular/issues/15) · [2](https://github.com/tberg12/ocular/issues/8) · [3](https://github.com/tberg12/ocular/issues/7)

## Where to watch

- eScriptorium and Kraken releases
- HTR-United / CATMuS on Zenodo
- OCR-D project
- small-models-for-glam on the Hub
- r/digitalhumanities and Digital Humanities Slack communities
