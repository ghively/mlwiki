# Braille OCR

*Family: [Long-tail domains](README.md) · 9 entries · maturity: early · researched 2026-12-02*

Reads a photo or scan of embossed or printed Braille dots and turns it into plain text (or back-translates Braille cells into print).

**Uses:** Teachers and parents checking a student's Braille homework; Reading Braille signs, labels and book pages for sighted helpers; Digitising old Braille books and archives; Accessibility apps that read a Braille page aloud

## State of play

The open field is tiny. The long-running reference is Angelina Reader (a detector over Braille cells, free web service and Android app, with an older standalone model on GitHub). A 2026 wave of small vision-language models appeared: BrailleQwen-2B (Qwen3.5-2B fully fine-tuned on about 277k synthetic English images) and Vision-Braille (an 8B text model that translates Chinese Braille characters, not images). Classic OpenCV dot-finders and a YOLO cell detector (DotNeuralNet) still exist but are mostly student or research code. The text half of the job (dots to words, contractions, many languages) is handled by the mature liblouis translator, so most pipelines are detector plus liblouis. Real-photo robustness, contracted Braille in non-English languages, two-sided pages and mixed print-plus-Braille pages are all open problems. Second pass: the only open, trainable photo-to-Braille detectors found are the brailletools ONNX pair and the 2023 YOLOv8 checkpoints; text-to-Braille translation remains liblouis (now with a Rust port, louis-rs).

## What's still missing

No open model trained on real Braille photographs; no open photo-to-text model for contracted Braille outside English and Chinese; no confidence scores or uncertainty flags in the VLM-based readers; nothing small and maintained that handles two-sided, curved, or mixed print-plus-Braille pages end to end.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Angelina Braille Reader](#angelina-braille-reader) | neural-model | ? | ? | nvidia, cpu, phone | no licence file in the repo; the author runs a free web service and Android app | maintained |
| [BrailleQwen-2B](#brailleqwen-2b) | neural-model | 5.5 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [brailletools (cell detector and cell classifier)](#brailletools-cell-detector-and-cell-classifier) | neural-model | 0.3 GB | ≤16 GB | cpu, browser, nvidia | BSD-3-Clause for weights and scripts; the YOLOv8 detector is tied to Ultralytics (AGPL-3.0) tooling | active |
| [liblouis](#liblouis) | library | 50 MB | ≤16 GB | cpu, browser, phone | LGPL-2.1 | active |
| [louis-rs](#louis-rs) | library | 50 MB | ≤16 GB | cpu, browser | LGPL-2.1-or-later | active |
| [Vision-Braille-Qwen3-8B](#vision-braille-qwen3-8b) | neural-model | 5.5 GB | ≤16 GB | nvidia, apple, cpu, amd | CC-BY-NC-SA-4.0 (non-commercial) | active |
| [DotNeuralNet](#dotneuralnet) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, browser | MIT | stale |
| [OpticalBrailleRecognition (OpenCV)](#opticalbraillerecognition-opencv) | classical-method | 0.1 GB | ≤16 GB | cpu | BSD-3-Clause | stale |
| [yolov8m-braille (snoop2head)](#yolov8m-braille-snoop2head) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | MIT | stale |

## Entries

### Angelina Braille Reader

**neural-model** · by community (Ilya Ovodov) · memory need unknown · runs on nvidia, cpu, phone · licence: no licence file in the repo; the author runs a free web service and Android app · released 2019-07 · maintained

- **What it does:** Optical Braille recognition for photos: finds Braille cells on deformed pages, handles one- or two-sided printouts (recto and verso from one image) and converts to text for many languages. The GitHub copy is a standalone command-line install.
- **Good at:** Photos of real Braille book pages, including curved or skewed ones; multi-language alphabets contributed by users (Greek, Latvian, Uzbek and others).
- **Weak at:** The standalone model on GitHub is not always the newest one (the hosted service uses the latest); no clear licence; math-mode and mixed-mode transitions are hard.
- **What people say:** Issues show contributors adding languages and asking for a text-to-Braille converter. One issue asks for a lighter architecture because the current detector needs GPU servers to be fast, and another notes that leaving math mode is hard to formalise without a language model.
- **Links:** [Repo](https://github.com/IlyaOvodov/AngelinaReader) · [Home](http://angelina-reader.ru)
- **Discussion:** [1](https://github.com/IlyaOvodov/AngelinaReader/issues/31) · [2](https://github.com/IlyaOvodov/AngelinaReader/issues/26) · [3](https://github.com/IlyaOvodov/AngelinaReader/issues/45)
- **Popularity:** 94 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “It is designed to convert Braille text on photos into plain text.” [source](https://github.com/IlyaOvodov/AngelinaReader)
- **Discussions that name it:** [1](https://github.com/IlyaOvodov/AngelinaReader/pull/44) · [2](https://github.com/IlyaOvodov/AngelinaReader/issues/37)

### BrailleQwen-2B

**neural-model** · by AI4Bharat · 2.7B (Qwen3.5-2B base incl. vision tower) params · needs about 5.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Vision-language model that reads a crop of embossed or printed English Braille (Unified English Braille, Grade 1 and Grade 2) and writes the decoded text. Trained only on synthetic Braille renderings, no real photographs.
- **Good at:** Tight crops of signs, labels, page lines and short passages in English UEB; simple to call with one image plus one instruction.
- **Weak at:** Large close-ups, flat-print or ghost-dot styles, dense multi-line pages (it can loop), small low-contrast images, rotated or mirrored images, any non-English Braille. It has no confidence score and may write a plausible word when the dots are unreadable.
- **What people say:** Almost no third-party reports yet. The card itself warns that its development set influenced the training-data design, so the authors call their own numbers probably optimistic and say real-photo behaviour is inferred, not measured.
- **Links:** [Hugging Face](https://huggingface.co/ai4bharat/BrailleQwen-2B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.5-2B (general VLM for document QA)](../documents-text/document-question-answering-legacy.md#qwen35-2b-general-vlm-for-document-qa)
- **Discussion:** [1](https://huggingface.co/ai4bharat/BrailleQwen-2B)
- **Popularity:** 2 Hugging Face likes · 213 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “BrailleQwen-2B reads a photograph of embossed or printed Braille and writes out the English text it encodes.” [source](https://huggingface.co/ai4bharat/BrailleQwen-2B)

### brailletools (cell detector and cell classifier)

**neural-model** · by brailletools (community) · YOLOv8n detector plus MobileNetV2 classifier (a few million) params · needs about 0.3 GB of memory (estimate) · runs on cpu, browser, nvidia · licence: BSD-3-Clause for weights and scripts; the YOLOv8 detector is tied to Ultralytics (AGPL-3.0) tooling · released 2026 · active

- **What it does:** Two small ONNX/PyTorch models: a detector that finds raised dots on the camera-facing side and a classifier that turns six-dot cells into characters, with a brailleocr package and a browser editor that runs the ONNX files.
- **Good at:** Photos of embossed pages with a classic detect-then-classify pipeline; runs on CPU and in a browser; ships its own training sets of phone photos.
- **Weak at:** Six-dot cells only; some test sets were used in training, so the repo itself says those scores are not valid test results; no language-model correction of output.
- **What people say:** No practitioner threads found; the maintainers are candid in the repo that the released models overlap their test data.
- **Links:** [Repo](https://github.com/brailletools/dataset)
- **Discussion:** [1](https://github.com/brailletools/dataset)
- **Popularity:** 1 GitHub stars

### liblouis

**library** · by liblouis project · needs about 50 MB of memory (estimate) · runs on cpu, browser, phone · licence: LGPL-2.1 · released 2012 · active

- **What it does:** Open-source Braille translator and back-translator driven by hand-written tables for hundreds of languages and contraction levels. It is the standard second stage after a dot recogniser: dots in, readable text out (and the reverse).
- **Good at:** Rule-based, exact Braille code handling (Grade 1 and 2, many languages); bindings for Python, Ruby, WebAssembly, Rust ports and screen readers.
- **Weak at:** It does not look at images. Back-translation of ambiguous contracted text can still need context or manual review.
- **What people say:** Users describe liblouis as the tool that translates braille in both directions, and one contributor is building a Vietnamese braille table for it. Recent contributions include Biblical Hebrew with Kantelation marks.
- **Links:** [Repo](https://github.com/liblouis/liblouis) · [Home](http://liblouis.io)
- **Discussion:** [1](https://news.ycombinator.com/item?id=20057567) · [2](https://news.ycombinator.com/item?id=8967834) · [3](https://github.com/liblouis/liblouis/pull/1564)
- **Popularity:** 359 GitHub stars · licence on record: LGPL-2.1
- **Discussions that name it:** [1](https://github.com/liblouis/liblouis/pull/1662) · [2](https://github.com/liblouis/liblouis/pull/842) · [3](https://github.com/liblouis/liblouis/pull/430) · [4](https://github.com/liblouis/liblouis/pull/1658)

### louis-rs

**library** · by liblouis project · needs about 50 MB of memory (estimate) · runs on cpu, browser · licence: LGPL-2.1-or-later · released 2023 · active

- **What it does:** Pure Rust re-implementation of liblouis with Python and C bindings; reads the same translation tables and passes 99.9% of the assertions liblouis passes (beta).
- **Good at:** Memory-safe text-to-Braille and back-translation for embossing and screen-reader pipelines; rule tracing.
- **Weak at:** Beta; still tracking liblouis parity.
- **What people say:** Listed as the translation layer in newer tactile tools such as TACTIL.
- **Links:** [Repo](https://github.com/liblouis/louis-rs)
- **Discussion:** [1](https://github.com/liblouis/louis-rs)
- **Popularity:** 10 GitHub stars · licence on record: LGPL-2.1
- **Discussions that name it:** [1](https://github.com/liblouis/louis-rs/issues/14) · [2](https://github.com/liblouis/louis-rs/issues/4)

### Vision-Braille-Qwen3-8B

**neural-model** · by Vision-Braille authors (Cornell / Peking University) · 8.2B params · needs about 5.5 GB of memory (estimate) · runs on nvidia, apple, cpu, amd · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2026-08 · active

- **What it does:** Full fine-tune of Qwen3-8B that translates Chinese Braille characters (the national general Braille scheme) into written Chinese, trained with a four-stage curriculum and released with sentence and passage corpora. It is text to text, not photo OCR.
- **Good at:** Chinese Braille to Chinese translation where tone marks matter; many GGUF quants published by a third party, so it fits a 16 GB machine.
- **Weak at:** Does not read images; Chinese Braille only; non-commercial licence.
- **Research note (no link, unverified):** Third-party GGUF quants have more downloads than the original repo, which suggests people are running it locally; I found no forum discussion.
- **Links:** [Hugging Face](https://huggingface.co/Violet-yo/Vision-Braille-Qwen3-8B) · [Repo](https://github.com/AlanYWu/VisionBraille) · [Home](https://visionbraille.org)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)
- **Popularity:** 24 recent downloads · licence on record: cc-by-nc-sa-4.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “This is a research prototype, not a deployable assistive tool.” [source](https://huggingface.co/Violet-yo/Vision-Braille-Qwen3-8B)

### DotNeuralNet

**neural-model** · by community (snoop2head) · YOLOv5-m class (about 21M) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: MIT · released 2023-03 · stale

- **What it does:** Lightweight single-stage YOLO detector for Braille symbols, trained on the Angelina book dataset plus pseudo-labelled natural-scene Braille. Has a Hugging Face Space demo.
- **Good at:** Small, fast Braille cell detection that can run on modest hardware; a good starting point to fine-tune.
- **Weak at:** Detection only, so you still need your own cell-to-text step; last updated in 2025 and aimed at a research demo.
- **Research note (no link, unverified):** No community discussion found beyond the demo Space and repo; treat as research-grade.
- **Links:** [Repo](https://github.com/snoop2head/DotNeuralNet) · [Home](https://huggingface.co/spaces/snoop2head/braille-detection)
- **Popularity:** 31 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/snoop2head/DotNeuralNet/issues/1) · [2](https://github.com/snoop2head/DotNeuralNet/issues/4) · [3](https://github.com/snoop2head/DotNeuralNet/pull/2)

### OpticalBrailleRecognition (OpenCV)

**classical-method** · by community (antony-jr) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2023 · stale

- **What it does:** Python and OpenCV optical Braille recognition using classic image processing to find dots, with an optional ML step. One of many small non-neural dot-grid readers on GitHub.
- **Good at:** Clean, flat, well-lit scans where dots form a regular grid; no GPU and no model download.
- **Weak at:** Curved pages, shadows, embossed-on-paper photos and varied dot spacing break grid assumptions.
- **Research note (no link, unverified):** Seen only in repository listings; no forum feedback found.
- **Links:** [Repo](https://github.com/antony-jr/OpticalBrailleRecognition)
- **Popularity:** 6 GitHub stars · licence on record: BSD-3-Clause

### yolov8m-braille (snoop2head)

**neural-model** · by community · YOLOv8m (about 26M) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-03 · stale

- **What it does:** Single YOLOv8 medium checkpoint (52 MB) that detects and classifies Braille letters in images; four public Spaces use it as their backend.
- **Good at:** Quick drop-in detector for a demo or baseline.
- **Weak at:** Old 2023 checkpoint with no card text; Latin-alphabet Braille only as far as the repo shows; no page-level reading order.
- **What people say:** Little discussion found; it mostly appears as the engine of small demo Spaces.
- **Links:** [Hugging Face](https://huggingface.co/snoop2head/yolov8m-braille)
- **Discussion:** [1](https://huggingface.co/snoop2head/yolov8m-braille)
- **Popularity:** 1 Hugging Face likes · licence on record: mit

## Where to watch

- Hugging Face search 'braille' (sort by recent)
- AI4Bharat on Hugging Face
- github.com/IlyaOvodov/AngelinaReader issues
- liblouis mailing list and GitHub
- BrailleBench and Vision-Braille corpora on Hugging Face
