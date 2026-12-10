# Handwriting recognition

*Family: [Documents & text](README.md) · 20 entries · maturity: moving-fast · researched 2026-12-02*

Transcribes handwritten text (modern notes, forms, and historical manuscripts) from page or line images, or from pen-stroke data, into machine-readable text.

**Uses:** archive and genealogy transcription; digitising personal paper notebooks; form and survey processing; medieval and early-modern manuscript projects; handwritten note apps

## State of play

Open handwriting recognition is split between two worlds. Archives and digital-humanities groups use trainable line-level toolkits (Kraken, Loghi, PyLaia, Calamari, TrOCR fine-tunes) where you supply or fine-tune a model for your collection, and general OCR VLMs (Chandra 2, olmOCR-2, Surya, LightOnOCR, Xiaomi-OCR-0) that now read a lot of modern handwriting out of the box. Closed models such as Gemini have set a very high bar on old hands, so open results look behind on 18th and 19th century documents. Practitioners say TrOCR is still the easiest thing to fine-tune on a consumer GPU even though its notebooks are old, that modern handwriting is much easier than anything over a century old, and that results differ a lot between English and other languages. Small community fine-tunes of Qwen-VL, LFM2-VL and LightOnOCR for single scripts (Arabic, Cyrillic, Persian, historic German, medieval Latin) appear every few weeks. Pen-stroke (online) recognition has very few open models. Flagged gap: no open model matches the closed-model level on hard historical handwriting without per-collection fine-tuning.

## What's still missing

No open model reaches the level people report from closed models (for example Gemini) on difficult historical handwriting; open pen-stroke recognition is almost absent; most useful models are line-level and need segmentation plus per-collection fine-tuning.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Arabic handwritten OCR (Qwen2.5-VL fine-tune)](#arabic-handwritten-ocr-qwen25-vl-fine-tune) | neural-model | 3 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Calamari and OCR4all](#calamari-and-ocr4all) | library | 2 GB | ≤16 GB | cpu, nvidia | GPL-3.0 (Calamari); MIT (OCR4all) | maintained |
| [CATMuS-trained medieval models (Kraken, TrOCR, Qwen2-VL)](#catmus-trained-medieval-models-kraken-trocr-qwen2-vl) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | mixed (CC-BY-4.0 for Kraken and TrOCR variants; VLM variants often unstated) | active |
| [Chandra OCR 2 (handwriting use)](#chandra-ocr-2-handwriting-use) | neural-model | 5 GB | ≤16 GB | nvidia, apple | OpenRAIL-M style (modified); free for research, personal and small organisations | active |
| [eScriptorium](#escriptorium) | tool-app | 4 GB | ≤16 GB | cpu, nvidia | open source (see repository) | active |
| [HTR-VT](#htr-vt) | neural-model | 1 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [HTRflow and Swedish Lion Libre](#htrflow-and-swedish-lion-libre) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 (model); HTRflow pipeline EUPL-1.2 | active |
| [Kansallisarkisto multicentury HTR](#kansallisarkisto-multicentury-htr) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Kraken](#kraken) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [LightOnOCR historic German handwriting fine-tune](#lightonocr-historic-german-handwriting-fine-tune) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu | CC-BY-SA-4.0 | active |
| [Loghi](#loghi) | library | 6 GB | ≤16 GB | nvidia, cpu | see repository (MIT per GitHub listing) | active |
| [olmOCR-2-7B (handwriting use)](#olmocr-2-7b-handwriting-use) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [PyLaia](#pylaia) | library | 1 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [Riksarkivet SATRN HTR](#riksarkivet-satrn-htr) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Surya OCR (handwriting use)](#surya-ocr-handwriting-use) | neural-model | 1.5 GB | ≤16 GB | nvidia, apple, cpu | OpenRAIL-M style (modified); code Apache-2.0 | active |
| [Tesseract (for comparison: not for handwriting)](#tesseract-for-comparison-not-for-handwriting) | library | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Warraq Arabic HTR 7B](#warraq-arabic-htr-7b) | neural-model | 19.9 GB | 32 GB class | nvidia | Apache-2.0 | active |
| [xournalpp_htr and OnlineHTR](#xournalpp_htr-and-onlinehtr) | tool-app | 0.5 GB | ≤16 GB | cpu | GPL-2.0 (xournalpp_htr); MIT (OnlineHTR) | active |
| [SimpleHTR](#simplehtr) | neural-model | 0.2 GB | ≤16 GB | cpu | MIT | stale |
| [TrOCR (small, base, large handwritten)](#trocr-small-base-large-handwritten) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, browser | MIT (base); small and large cards list none | stale |

## Entries

### Arabic handwritten OCR (Qwen2.5-VL fine-tune)

**neural-model** · by community (sherif1313) · about 4B, 4-bit params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-11 · maintained

- **What it does:** 4-bit Qwen2.5-VL-3B fine-tune for Arabic handwriting, print and historical text trained on public datasets such as KHATT and Muharaf; a v3 exists.
- **Good at:** Naskh, Ruq'ah and Maghrebi styles at a modest memory cost.
- **Weak at:** Diwani and Thuluth styles and Persian numerals are weak; all quality figures are self-reported.
- **Research note (no link, unverified):** Widely downloaded for a niche model.
- **Links:** [Hugging Face](https://huggingface.co/sherif1313/Arabic-handwritten-OCR-4bit-Qwen2.5-VL-3B-v2)
- **Family** (as declared on Hugging Face): quantized from [Qwen2.5-VL-3B](../vision/video-question-answering-small-video-llms.md#qwen25-vl-3b); superseded by [sherif1313/Arabic-English-handwritten-OCR-v3](https://huggingface.co/sherif1313/Arabic-English-handwritten-OCR-v3)
- **Popularity:** 15 Hugging Face likes · 39,568 recent downloads · licence on record: apache-2.0

### Calamari and OCR4all

**library** · by Calamari-OCR community / OCR4all · n/a (trainable) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 (Calamari); MIT (OCR4all) · released 2018 · maintained

- **What it does:** Calamari is a line-based recogniser descended from OCRopus; OCR4all wraps it with a layout tool (LAREX) in a self-hosted web workflow for historical print and handwriting.
- **Good at:** Historical printed books where you can train a model on your own ground truth.
- **Weak at:** Built for print first and needs your own ground truth; one 2026 critique calls OCR4all a mismatch for manuscripts.
- **What people say:** An HN thread on OCR4all describes it as combining Tesseract, Kraken, OCRopy and Calamari to automate OCR and HTR of historical material.
- **Links:** [Repo](https://github.com/Calamari-OCR/calamari)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43047690)
- **Popularity:** 1,205 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43044502) · [2](https://github.com/Calamari-OCR/calamari/issues/215) · [3](https://github.com/Calamari-OCR/calamari/issues/230) · [4](https://github.com/Calamari-OCR/calamari/issues/206)

### CATMuS-trained medieval models (Kraken, TrOCR, Qwen2-VL)

**neural-model** · by CATMuS project and community (medieval-data, dh-lab-freiburg) · varies (about 0.4B TrOCR, 2B Qwen2-VL, smaller LFM2-VL 450M) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: mixed (CC-BY-4.0 for Kraken and TrOCR variants; VLM variants often unstated) · released 2024-09 · active

- **What it does:** Models trained on the CATMuS medieval manuscript dataset in several architectures: a Kraken recogniser, TrOCR variants for Latin and multilingual medieval hands, and Qwen2-VL and LFM2-VL fine-tunes.
- **Good at:** Medieval Latin and related hands that general OCR does not read.
- **Weak at:** Narrow domain; several variants have no licence statement or documentation.
- **Research note (no link, unverified):** Mostly used by digital humanities groups.
- **Links:** [Hugging Face](https://huggingface.co/medieval-data/qwen2-vl-2b-catmus)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2-VL-2B-Instruct](https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct)
- **Popularity:** 6 Hugging Face likes · 20 recent downloads

### Chandra OCR 2 (handwriting use)

**neural-model** · by Datalab · 5.3B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple · licence: OpenRAIL-M style (modified); free for research, personal and small organisations · released 2026-03 · active

- **What it does:** Page-level OCR VLM whose card lists excellent handwriting support, form reconstruction with checkboxes and 90+ languages.
- **Good at:** Out-of-the-box reading of modern handwriting, forms and degraded scans without training.
- **Weak at:** Large for a handwriting-only job; licence thresholds; old historical hands still hard.
- **What people say:** An HN user who tested many open and hosted OCR models found Chandra most accurate on complex layouts, tables, handwriting and formulas.
- **Links:** [Hugging Face](https://huggingface.co/datalab-to/chandra-ocr-2) · [Repo](https://github.com/datalab-to/chandra)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49421088)
- **Popularity:** 12,791 GitHub stars · 611 Hugging Face likes · 1,096,875 recent downloads · licence on record: openrail
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47370066) · [2](https://github.com/datalab-to/chandra/issues/62) · [3](https://github.com/datalab-to/chandra/issues/11) · [4](https://github.com/datalab-to/chandra/issues/17)

### eScriptorium

**tool-app** · by Scripta (PSL) and community · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: open source (see repository) · released unknown · active

- **What it does:** Web platform for annotating, segmenting and transcribing manuscripts that drives Kraken for training and recognition.
- **Good at:** Collaborative ground-truth creation and model training for historical collections.
- **Weak at:** Server install and a learning curve; aimed at humanities projects.
- **What people say:** Researchers have applied its handwritten text recognition techniques to premodern Italian and Devanagari manuscripts. Developers hit frontend build failures on the development version, and a later pull request updated dependencies to fix them. One user also asked how to set API restrictions for a non-admin account.
- **Links:** [Repo](https://github.com/UB-Mannheim/escriptorium)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49723217) · [2](https://github.com/UB-Mannheim/escriptorium/issues/4) · [3](https://github.com/UB-Mannheim/escriptorium/pull/25) · [4](https://github.com/UB-Mannheim/escriptorium/issues/5)
- **Popularity:** 50 GitHub stars
- **When to use it, from the project's page** (picked by a model, not rewritten): “Its goal is provide researchers in the humanities with an integrated set of tools to transcribe, annotate, translate and publish historical documents.” [source](https://github.com/UB-Mannheim/escriptorium)
- **Discussions that name it:** [1](https://github.com/UB-Mannheim/escriptorium/pull/34)

### HTR-VT

**neural-model** · by Intellindust AI Lab · tens of M params · needs about 1 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024 · maintained

- **What it does:** Vision-transformer handwritten text recogniser trained with data-efficient techniques for line images.
- **Good at:** Academic reference for small ViT HTR models.
- **Weak at:** Research code without packaged models for general use.
- **What people say:** The HTR-VT GitHub issues show people wanting to use it but running into friction: installation fails under miniconda, and users are unsure how to format IAM data into the expected lines structure. Several ask for pretrained weights because training from scratch is expensive (a high schooler cites limited compute) or fails to match the paper's results. Others adapting it report trouble with small 150x40 images and a Vietnamese fine-tune where error rates stayed at 1.
- **Links:** [Repo](https://github.com/Intellindust-AI-Lab/HTR-VT)
- **Discussion:** [1](https://github.com/Intellindust-AI-Lab/HTR-VT/issues/3) · [2](https://github.com/Intellindust-AI-Lab/HTR-VT/issues/9) · [3](https://github.com/Intellindust-AI-Lab/HTR-VT/issues/1) · [4](https://github.com/Intellindust-AI-Lab/HTR-VT/issues/8) · [5](https://github.com/Intellindust-AI-Lab/HTR-VT/issues/4) · [6](https://github.com/Intellindust-AI-Lab/HTR-VT/issues/7)
- **Popularity:** 140 GitHub stars · licence on record: Apache-2.0

### HTRflow and Swedish Lion Libre

**neural-model** · by Swedish National Archives (Riksarkivet) · about 0.4B (TrOCR-base fine-tune) params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 (model); HTRflow pipeline EUPL-1.2 · released 2024-08 · active

- **What it does:** A TrOCR-base model fine-tuned on Swedish handwriting from about 1600 to 1900 together with HTRflow, a pipeline that segments regions and lines with YOLO, reads lines, orders text and exports ALTO or PAGE XML.
- **Good at:** Historical Swedish in a documented, reusable archive pipeline; a model to copy for other languages.
- **Weak at:** Line level only; poor on other languages and print; accuracy varies by archive and fine-tuning on a few dozen transcribed lines is suggested.
- **What people say:** Users on GitHub are mostly requesting extensions: support for PyLaia and Kraken recognition models, and batch processing of YOLO-segmented lines through PyLaia, which one user says roughly doubles speed. Reported friction includes an example quickstart pipeline.yaml throwing an error with the PyPi package, a PyLaia model bug, and a call to update end-of-life Python, CUDA and Ubuntu components in the Docker image. One user said they were enthusiastic about the project after finding it on HuggingFace.
- **Links:** [Hugging Face](https://huggingface.co/Riksarkivet/trocr-base-handwritten-hist-swe-2) · [Repo](https://github.com/AI-Riksarkivet/htrflow)
- **Family** (as declared on Hugging Face): fine-tuned from [TrOCR (small, base, large handwritten)](../documents-text/handwriting-recognition.md#trocr-small-base-large-handwritten)
- **Discussion:** [1](https://github.com/AI-Riksarkivet/htrflow/issues/25) · [2](https://github.com/AI-Riksarkivet/htrflow/issues/27) · [3](https://github.com/AI-Riksarkivet/htrflow/issues/34) · [4](https://github.com/AI-Riksarkivet/htrflow/issues/24) · [5](https://github.com/AI-Riksarkivet/htrflow/issues/26) · [6](https://github.com/AI-Riksarkivet/htrflow/issues/49)
- **Popularity:** 82 GitHub stars · 18 Hugging Face likes · 35,250 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model won't work well out-of-the-box for other languages than Swedish, and it won't work well for printed text.” [source](https://huggingface.co/Riksarkivet/trocr-base-handwritten-hist-swe-2)

### Kansallisarkisto multicentury HTR

**neural-model** · by National Archives of Finland · TrOCR-large fine-tune (small variants exist) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-10 · maintained

- **What it does:** TrOCR-large-handwritten fine-tune for Finnish, Swedish and English archival handwriting; small and ONNX builds are also published.
- **Good at:** Archive-grade line recognition with an institution behind it.
- **Weak at:** Latin letters plus a, o only; poor outside Finnish, Swedish, English; line level, needs separate segmentation.
- **Research note (no link, unverified):** The card states the limits.
- **Links:** [Hugging Face](https://huggingface.co/Kansallisarkisto/multicentury-htr-model)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/trocr-large-handwritten](https://huggingface.co/microsoft/trocr-large-handwritten)
- **Popularity:** 2 Hugging Face likes · 348 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It has been trained on various dataset from 16th to 20th centuries and can be used for applications such as document digitization, form recognition, or any task involving handwritten text extraction.” [source](https://huggingface.co/Kansallisarkisto/multicentury-htr-model)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It has not been trained on non-Latin alphabets, such as Chinese characters, Cyrillic script, or other writing systems like Arabic or Hebrew.” “The model may not generalize well to any other languages than Finnish, Swedish or English.” [source](https://huggingface.co/Kansallisarkisto/multicentury-htr-model)

### Kraken

**library** · by Benjamin Kiessling / PSL (EPHE) · n/a (trainable) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2015 · active

- **What it does:** Turn-key OCR and HTR engine with trainable baseline layout segmentation, reading order and line recognition for historical, right-to-left and non-Latin scripts; outputs ALTO, PageXML or hOCR; models are published in a Zenodo community repository.
- **Good at:** Historical and non-Latin scripts, full control and training; the engine behind eScriptorium.
- **Weak at:** You usually need a model fitted to your hand; setup is research-software style.
- **What people say:** A DIY Book Scanner forum user calls it one of the best ways to do HTR locally; an HN post on OCR4all notes the stack is built on Tesseract, Kraken and Calamari.
- **Links:** [Repo](https://github.com/mittagessen/kraken) · [Home](https://kraken.re/main/index.html)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43047690) · [2](https://www.diybookscanner.org/forum/viewtopic.php?t=3823)
- **Popularity:** 1,121 GitHub stars · licence on record: Apache-2.0

### LightOnOCR historic German handwriting fine-tune

**neural-model** · by community (b-straub) · 1B params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: CC-BY-SA-4.0 · released 2026-10 · active

- **What it does:** Fine-tune of LightOnOCR for historic German (Kurrent-style) handwriting, one of many small single-script fine-tunes of open OCR VLMs.
- **Good at:** Shows that a small OCR VLM can be adapted to a hard historic hand with a modest dataset.
- **Weak at:** Narrow and lightly documented.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/b-straub/LightOnOCR-3-1B-Historic-German-Handwriting)
- **Family** (as declared on Hugging Face): fine-tuned from [lightonai/LightOnOCR-3-1B](https://huggingface.co/lightonai/LightOnOCR-3-1B)
- **Popularity:** 3 Hugging Face likes · 1,680 recent downloads · licence on record: cc-by-sa-4.0

### Loghi

**library** · by KNAW Humanities Cluster (Huygens) · n/a (trainable) params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu · licence: see repository (MIT per GitHub listing) · released unknown · active

- **What it does:** Toolkit combining Laypa (layout and baseline detection on detectron2), Loghi Tooling (line cutting, PageXML) and Loghi HTR for historical handwriting, shipped as Docker images with a Gradio demo.
- **Good at:** Large-scale archive HTR pipelines; pretrained 17th and 18th century Dutch baseline model to fine-tune.
- **Weak at:** Needs an NVIDIA GPU (CPU is very slow), Linux only in practice, default model is only a starting point.
- **What people say:** A user with a new NVIDIA RTX 5060 found the Loghi inference pipeline failing with a CUDA error, and the Laypa baseline detection step warned that the GPU was not supported. The report points to a newer GPU architecture missing from the build.
- **Links:** [Repo](https://github.com/knaw-huc/loghi)
- **Discussion:** [1](https://github.com/knaw-huc/loghi/issues/51)
- **Popularity:** 163 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Loghi is a set of tools for Handwritten Text Recognition.” [source](https://github.com/knaw-huc/loghi)
- **Discussions that name it:** [1](https://github.com/knaw-huc/loghi/issues/6) · [2](https://github.com/knaw-huc/loghi/issues/16) · [3](https://github.com/knaw-huc/loghi/issues/39) · [4](https://github.com/knaw-huc/loghi/issues/21)

### olmOCR-2-7B (handwriting use)

**neural-model** · by Allen Institute for AI · 8.3B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-10 · maintained

- **What it does:** Qwen2.5-VL-7B-based page reader that early testers found recognised handwriting and even Latin and medieval-style scripts.
- **Good at:** Reads handwriting and old scripts as part of ordinary page parsing.
- **Weak at:** Not a trainable HTR system; hallucination risk on important documents.
- **What people say:** HN testers report it picking up handwriting and checkboxes, parsing Dijkstra's handwritten notes well, and being the first AI vision tool to recognise Latin and medieval scripts for one user; they also warn about hallucinations.
- **Links:** [Hugging Face](https://huggingface.co/allenai/olmOCR-2-7B-1025-FP8) · [Repo](https://github.com/allenai/olmocr)
- **Family** (as declared on Hugging Face): quantized from [Qwen2.5-VL 3B / 7B](../vision/small-vision-language-models-image-chat.md#qwen25-vl-3b--7b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43174298)
- **Popularity:** 19,870 GitHub stars · 261 Hugging Face likes · 128,124 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46887445) · [2](https://news.ycombinator.com/item?id=46887306) · [3](https://news.ycombinator.com/item?id=45672317)

### PyLaia

**library** · by Joan Puigcerver and Teklia · n/a (CRNN family) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released unknown · maintained

- **What it does:** Deep-learning toolkit for line-level handwritten document analysis (CNN plus recurrent layers with CTC) used inside several archive pipelines.
- **Good at:** Small trainable models, good for per-collection fine-tuning.
- **Weak at:** Research code; last push October 2025.
- **What people say:** Training PyLaia can crash when some line images are too narrow for the CNN's minimum valid width. A pull request proposed padding images to a minimum width to avoid this.
- **Links:** [Repo](https://github.com/jpuigcerver/PyLaia)
- **Discussion:** [1](https://github.com/jpuigcerver/PyLaia/pull/65)
- **Popularity:** 263 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “PyLaia is a device agnostic, PyTorch based, deep learning toolkit for handwritten document analysis.” [source](https://github.com/jpuigcerver/PyLaia)
- **Discussions that name it:** [1](https://github.com/jpuigcerver/PyLaia/issues/26) · [2](https://github.com/jpuigcerver/PyLaia/issues/41) · [3](https://github.com/jpuigcerver/PyLaia/issues/18)

### Riksarkivet SATRN HTR

**neural-model** · by Swedish National Archives · unknown params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-10 · maintained

- **What it does:** SATRN text recogniser plus two RTMDet segmenters (regions and lines), trained with MMOCR for Swedish cursive from the mid-1600s to late 1800s.
- **Good at:** Swedish historical cursive in book layouts; MIT licence.
- **Weak at:** Weak outside its period, on tables, newspapers, block letters; authors suggest fine-tuning on 50-100 transcribed pages.
- **What people say:** Users ask how to fine-tune it on their own transcriptions, and whether image and text pairs are both needed. One reports that loading the model through transformers fails with an unrecognised model type, and a reply says it is an MMOCR model best run with the htrflow library.
- **Links:** [Hugging Face](https://huggingface.co/Riksarkivet/satrn_htr)
- **Discussion:** [1](https://huggingface.co/Riksarkivet/satrn_htr/discussions/1) · [2](https://huggingface.co/Riksarkivet/satrn_htr/discussions/2)
- **Popularity:** 8 Hugging Face likes · 23 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “The Swedish National Archives presents an end-to-end Handwritten Text Recognition (HTR) pipeline for running-text documents ranging from the mid 17th century to the late 19th century.” [source](https://huggingface.co/Riksarkivet/satrn_htr)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Handwritten Text Recognition: The pipeline enables the automatic recognition of handwritten text in running-text documents from the 17th to the 19th century.” “Document Digitization: The pipeline aids in the process of digitizing archival documents by automating the extraction and transcription of handwritten text.” [source](https://huggingface.co/Riksarkivet/satrn_htr)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It's important to note that the pipeline is optimized for running-text documents from the specified time period and may not perform optimally for other types of documents or handwriting styles.” “It may not perform optimally for documents outside this time period or for documents with non-typical layouts.” [source](https://huggingface.co/Riksarkivet/satrn_htr)

### Surya OCR (handwriting use)

**neural-model** · by Datalab · 689M params · needs about 1.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: OpenRAIL-M style (modified); code Apache-2.0 · released 2026-10 · active

- **What it does:** Sub-1B OCR VLM that one HN tester rated the best open model for handwriting among those they tried; fine-tunes for Persian handwriting exist.
- **Good at:** Small, fast, covers many scripts and handwriting reasonably.
- **Weak at:** Not as strong as the large Chandra on hard hands.
- **What people say:** An HN commenter rated surya-v2 or Nougat as the best open handwriting OCR in their tests and recommended running several vision models and aggregating.
- **Links:** [Hugging Face](https://huggingface.co/datalab-to/surya-ocr-2.5) · [Repo](https://github.com/datalab-to/surya)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46058154)
- **Popularity:** 21,638 GitHub stars · 60 Hugging Face likes · 185,274 recent downloads · licence on record: openrail
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41059187) · [2](https://news.ycombinator.com/item?id=40846866)

### Tesseract (for comparison: not for handwriting)

**library** · by Tesseract OCR project · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2006 · active

- **What it does:** Classic LSTM OCR engine whose own FAQ says it will not work well on handwriting because it is designed for print.
- **Good at:** Printed text only.
- **Weak at:** Handwriting.
- **What people say:** HN users repeatedly note it struggles with handwriting and ask what the open-source state of the art is; TrOCR and VLMs are the usual answer.
- **Links:** [Repo](https://github.com/tesseract-ocr/tesseract)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46058154) · [2](https://news.ycombinator.com/item?id=36116060)
- **Popularity:** 77,771 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9828789) · [2](https://news.ycombinator.com/item?id=9813402) · [3](https://news.ycombinator.com/item?id=9782832)

### Warraq Arabic HTR 7B

**neural-model** · by community (mabdulaziz499) · 7B base with 40M QLoRA adapter params · needs about 19.9 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** QLoRA adapter on QCRI Fanar-2-Oryx-IVU that reads everyday handwritten Arabic (notebooks, phone photos, forms, cheque amounts), with a line splitter and grammar-constrained cheque decoding.
- **Good at:** Everyday Arabic handwriting at line level.
- **Weak at:** Poor on ornamental or fully vocalised calligraphy; historical manuscripts remain hard; its KHATT test numbers are in-domain.
- **Research note (no link, unverified):** Author numbers only.
- **Links:** [Hugging Face](https://huggingface.co/mabdulaziz499/Warraq-Arabic-HTR-7B)
- **Family** (as declared on Hugging Face): adapter on [QCRI/Fanar-2-Oryx-IVU](https://huggingface.co/QCRI/Fanar-2-Oryx-IVU)
- **Popularity:** 4 Hugging Face likes · 117 recent downloads · licence on record: apache-2.0

### xournalpp_htr and OnlineHTR

**tool-app** · by community (PellelNitram) · small PyTorch model params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 (xournalpp_htr); MIT (OnlineHTR) · released unknown · active

- **What it does:** Handwritten text recognition for pen-stroke data from the Xournal++ note app, built on an online HTR model that reads strokes rather than images.
- **Good at:** One of very few open options for recognising digital ink.
- **Weak at:** Solo project; accuracy and language coverage are not documented.
- **What people say:** The plugin's first model reads images, so it works offline, and the author built a separate online model that reads pen strokes. Users report that it sometimes misreads cursive and that selected text can sit off the handwriting, and one Windows user got no PDF saved after the plugin ran. Recognition also varied with stroke colour on a duplicate page.
- **Links:** [Repo](https://github.com/PellelNitram/xournalpp_htr)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41210005) · [2](https://github.com/PellelNitram/xournalpp_htr/issues/57) · [3](https://github.com/PellelNitram/xournalpp_htr/issues/164) · [4](https://github.com/PellelNitram/xournalpp_htr/issues/7)
- **Popularity:** 159 GitHub stars · licence on record: GPL-2.0

### SimpleHTR

**neural-model** · by community (Harald Scheidl) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · stale

- **What it does:** Small educational CNN, RNN and CTC handwritten word recogniser trained on IAM.
- **Good at:** Easy to read, train and run on CPU; good teaching reference.
- **Weak at:** Word level, not production quality for real documents.
- **Research note (no link, unverified):** Popular tutorial repository.
- **Links:** [Repo](https://github.com/githubharald/SimpleHTR)
- **Popularity:** 2,193 GitHub stars · licence on record: MIT

### TrOCR (small, base, large handwritten)

**neural-model** · by Microsoft · about 60M (small), 334M (base), 558M (large) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, browser · licence: MIT (base); small and large cards list none · released 2021-09 · stale

- **What it does:** Transformer image-to-text model (ViT encoder with text decoder) that reads a single cropped line of handwriting or print; many fine-tunes exist for French, Swedish, Cyrillic, Korean and historical German.
- **Good at:** Easiest handwriting model to fine-tune on a consumer GPU; huge ecosystem of language-specific variants.
- **Weak at:** Line level only (needs a segmenter), slow on CPU, old training notebooks no longer run cleanly.
- **What people say:** HN users fine-tuning TrOCR on historical records say it is workable but far from clean; another found it better than Tesseract on handwriting but around 200 times slower without a GPU; one person fine-tunes it for personal notes.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/trocr-base-handwritten) · [Repo](https://github.com/microsoft/unilm)
- **Family** (as declared on Hugging Face): others here built on it: [HTRflow and Swedish Lion Libre](../documents-text/handwriting-recognition.md#htrflow-and-swedish-lion-libre)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46058154) · [2](https://news.ycombinator.com/item?id=36116060) · [3](https://news.ycombinator.com/item?id=40557285)
- **Popularity:** 22,254 GitHub stars · 526 Hugging Face likes · 116,449 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “The TrOCR model is an encoder-decoder model, consisting of an image Transformer as encoder, and a text Transformer as decoder.” [source](https://huggingface.co/microsoft/trocr-base-handwritten)
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use the raw model for optical character recognition (OCR) on single text-line images.” [source](https://huggingface.co/microsoft/trocr-base-handwritten)

## Where to watch

- github.com/mittagessen/kraken and kraken.re
- github.com/AI-Riksarkivet (HTRflow)
- knaw-huc/loghi
- huggingface.co/medieval-data and CATMuS datasets
- Zenodo HTR model community
- digital humanities mailing lists and DIY Book Scanner forum
- HN threads on handwriting after each Gemini release
