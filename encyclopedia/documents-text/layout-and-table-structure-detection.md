# Layout and table structure detection

*Family: [Documents & text](README.md) · 26 entries · maturity: mature · researched 2026-12-02*

Finds the regions of a page (text blocks, titles, figures, tables, formulas, headers) and the rows, columns and merged cells inside tables, either with small detection networks or with rule-based reading of PDF geometry.

**Uses:** first stage of two-stage OCR and parsing pipelines; table extraction from financial and scientific PDFs; RAG chunking by document structure; reading-order recovery for multi-column pages; pre-processing and quality routing in invoice flows

## State of play

Layout detection is now a solved-enough commodity of 15M to 50M parameter detectors (RT-DETR, YOLO and PP-DocLayout styles) that sit in front of OCR models; Docling's Heron and Paddle's PP-DocLayoutV3 are the defaults most pipelines borrow, and GLM-OCR and PaddleOCR-VL both ship PP-DocLayoutV3. Table structure is split between neural models (TableFormer, Table Transformer, SLANet, UniTable, NVIDIA's YOLOX-based model) and plain geometry tools (Camelot, Tabula, pdfplumber, img2table) that still win on born-digital PDFs because they read exact character positions. One-pass VLM parsers have taken over many jobs, but practitioners say a separate layout step remains useful for provenance, rotation and unwarping, and for cutting VLM cost; one commenter reports merging Paddle and Heron layout boxes before sending regions to specialised models. Licence traps are common: DocLayout-YOLO and PyMuPDF are AGPL, LayoutLMv3 is non-commercial, and NVIDIA models use their own open licence. Open problems are tables that span pages, borderless or nested tables, rotated pages and a lack of independent, comparable evaluation.

## What's still missing

Open layout and table models that handle tables spanning pages, borderless or nested tables and rotated scans well; and a neutral, up-to-date comparison between layout detectors on the same data.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Camelot](#camelot) | classical-method | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [DocLayout-YOLO](#doclayout-yolo) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia | AGPL-3.0 | maintained |
| [Docling layout Heron](#docling-layout-heron) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [gmft](#gmft) | library | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Hiro-Layout](#hiro-layout) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (names and logos not licensed) | active |
| [img2table](#img2table) | library | 0.3 GB | ≤16 GB | cpu | MIT | active |
| [Nemotron Page Elements v3](#nemotron-page-elements-v3) | neural-model | 2 GB | ≤16 GB | nvidia | NVIDIA Open Model License | active |
| [Nemotron Table Structure v1](#nemotron-table-structure-v1) | neural-model | 2 GB | ≤16 GB | nvidia | NVIDIA Open Model License (post-processing scripts Apache-2.0) | active |
| [pdf-document-layout-analysis (HURIDOCS)](#pdf-document-layout-analysis-huridocs) | tool-app | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [pdfminer.six](#pdfminersix) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [pdfplumber](#pdfplumber) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [PP-DocLayout (L, M, S)](#pp-doclayout-l-m-s) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, npu | Apache-2.0 | maintained |
| [PP-DocLayoutV3](#pp-doclayoutv3) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [PyMuPDF and PyMuPDF4LLM](#pymupdf-and-pymupdf4llm) | library | 0.1 GB | ≤16 GB | cpu | AGPL-3.0 (commercial licence available) | active |
| [pypdfium2](#pypdfium2) | library | 0.1 GB | ≤16 GB | cpu | permissive (Apache-2.0 or BSD-3-Clause; wraps Chrome's PDFium) | active |
| [RapidLayout and RapidTable](#rapidlayout-and-rapidtable) | library | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [SLANet and SLANet_plus](#slanet-and-slanet_plus) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, npu | Apache-2.0 | maintained |
| [Surya layout2](#surya-layout2) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | OpenRAIL-M (Datalab modified) | active |
| [TableFormer (v1, Docling default)](#tableformer-v1-docling-default) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | CDLA-Permissive-2.0 / Apache-2.0 (Docling models repo) | maintained |
| [TableFormer V2](#tableformer-v2) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Tabula (tabula-java and tabula-py)](#tabula-tabula-java-and-tabula-py) | classical-method | 0.3 GB | ≤16 GB | cpu | MIT | maintained |
| [UniTable](#unitable) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [Unstructured (open source)](#unstructured-open-source) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [YOLO11 / YOLO26 document layout (Armaggheddon)](#yolo11--yolo26-document-layout-armaggheddon) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [LayoutLMv3 and LayoutXLM](#layoutlmv3-and-layoutxlm) | neural-model | 0.6 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-SA-4.0 (non-commercial) | superseded |
| [Table Transformer (TATR)](#table-transformer-tatr) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, browser | MIT | stale |

## Entries

### Camelot

**classical-method** · by community (camelot-dev) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018 · active

- **What it does:** Python library that extracts tables from text-based PDFs using lattice (ruled lines) and stream (whitespace) algorithms and returns pandas data frames with accuracy reports.
- **Good at:** Clean tables in born-digital PDFs with predictable, inspectable output.
- **Weak at:** No scanned PDFs; needs tuning on irregular layouts.
- **What people say:** HN users say they used Tabula and recommend Camelot over it, and that either works well on simple government PDFs with some post-processing.
- **Links:** [Repo](https://github.com/camelot-dev/camelot)
- **Discussion:** [1](https://news.ycombinator.com/item?id=24466279) · [2](https://news.ycombinator.com/item?id=22730243)
- **Popularity:** 3,863 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Camelot is a Python library that can help you extract tables from PDFs.” [source](https://github.com/camelot-dev/camelot)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Note: The built-in parsers need a text-based PDF (as Tabula explains, "If you can click and drag to select text in your table in a PDF viewer, then your PDF is text-based").” [source](https://github.com/camelot-dev/camelot)
- **Discussions that name it:** [1](https://github.com/camelot-dev/camelot/issues/343) · [2](https://github.com/camelot-dev/camelot/pull/353)

### DocLayout-YOLO

**neural-model** · by OpenDataLab · 15.4M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: AGPL-3.0 · released 2024-10 · maintained

- **What it does:** YOLOv10-based layout detector trained with synthetic data and a global-to-local module; the layout stage inside MinerU and Pix2Text.
- **Good at:** Fast single-pass detection, small model, ONNX conversions.
- **Weak at:** AGPL licence is not usable in permissive closed projects; HN readers pointed this out on a pipeline that mixed it with an MIT licence.
- **What people say:** HN commenters flagged the AGPL problem; a speed comparison by a third party puts it among the fastest layout models.
- **Links:** [Hugging Face](https://huggingface.co/juliozhao/DocLayout-YOLO) · [Repo](https://github.com/opendatalab/DocLayout-YOLO)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43595236)
- **Popularity:** 2,324 GitHub stars · 1 Hugging Face likes · 1,824 recent downloads · licence on record: unknown
- **How it works, from the project's page** (picked by a model, not rewritten): “Official checkpoints for DocLayout-YOLO, a document-specialized real-time detector built on YOLOv12 with Page-Axis Layout Attention (PALA) and mesh-guided synthetic pretraining.” [source](https://huggingface.co/juliozhao/DocLayout-YOLO)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43593904) · [2](https://github.com/opendatalab/DocLayout-YOLO/issues/150) · [3](https://github.com/opendatalab/DocLayout-YOLO/issues/164) · [4](https://github.com/opendatalab/DocLayout-YOLO/issues/87) · [5](https://github.com/opendatalab/DocLayout-YOLO/issues/90)

### Docling layout Heron

**neural-model** · by IBM Research / Docling project · 42.9M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** RT-DETRv2 layout detector and the default layout model in Docling, labelling 17 classes including captions, formulas, tables, code, forms, key-value regions and checkboxes; a 101-layer variant and ONNX build exist.
- **Good at:** Strong on the DocLayNet-style business and scientific document types it was trained on; permissive licence.
- **Weak at:** Weaker when documents differ from its training mix; boxes only, no reading order.
- **What people say:** An HN commenter builds invoice pipelines that combine Heron with Paddle layout boxes and merge them to get better coverage.
- **Links:** [Hugging Face](https://huggingface.co/docling-project/docling-layout-heron) · [Repo](https://github.com/docling-project/docling) · [Paper](https://arxiv.org/pdf/2509.11720)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50710269)
- **Popularity:** 71,363 GitHub stars · 65 Hugging Face likes · 1,800,665 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50711685)

### gmft

**library** · by community (conjuncts) · n/a (wraps Table Transformer) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-06 · maintained

- **What it does:** Lightweight deep table extraction wrapper around Table Transformer that works from PDF text positions and avoids heavy OCR.
- **Good at:** Fast table extraction from digital PDFs with neural structure.
- **Weak at:** Tied to TATR's strengths and limits.
- **What people say:** A downstream project wanted to include gmft as an optional dependency, but its optional pymupdf dependency is AGPL-3.0, so it asked for pymupdf to be removed.
- **Links:** [Repo](https://github.com/conjuncts/gmft)
- **Discussion:** [1](https://github.com/conjuncts/gmft/issues/51)
- **Popularity:** 546 GitHub stars · licence on record: MIT
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Current limitations include: false positives (references, indexes, and large columnar text), false negatives, and no OCR support.” [source](https://github.com/conjuncts/gmft)
- **Discussions that name it:** [1](https://github.com/conjuncts/gmft/issues/17) · [2](https://github.com/conjuncts/gmft/issues/55) · [3](https://github.com/conjuncts/gmft/issues/8) · [4](https://github.com/conjuncts/gmft/issues/19)

### Hiro-Layout

**neural-model** · by PatSnap · unknown (RT-DETR ONNX, 25 classes) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (names and logos not licensed) · released 2026-06 · active

- **What it does:** RT-DETR layout detector for patent and technical PDF pages with 25 classes including chemical structures, search reports and bibliographies.
- **Good at:** Patent-specific classes no general layout model has.
- **Weak at:** Struggles on low-resolution scans, rotated pages, handwriting and unseen templates; authors say not to rely on it alone for legal filings.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/PatSnap/Hiro-Layout)
- **Popularity:** 8 Hugging Face likes · 277 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Hiro-Layout is a document layout analysis model for patent and technical PDF pages.” [source](https://huggingface.co/PatSnap/Hiro-Layout)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Hiro-Layout is used by Hiro-Smart-Doc for full document layout analysis and OCR.” [source](https://huggingface.co/PatSnap/Hiro-Layout)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Layout predictions may be inaccurate on low-resolution scans, heavily rotated pages, handwritten documents, unusual patent formats, or unseen page templates.” “The model should not be used as the sole source of truth for legal, compliance, filing, archival, or customer-facing workflows without human review.” [source](https://huggingface.co/PatSnap/Hiro-Layout)

### img2table

**library** · by community (xavctn) · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023-02 · active

- **What it does:** OpenCV-based table identification and extraction for images and PDFs that pairs with Tesseract, PaddleOCR or docTR for cell text.
- **Good at:** No model weights to download, works on scans with ruled tables.
- **Weak at:** Borderless tables are harder; classic CV heuristics.
- **What people say:** One practitioner found img2table and PyMuPDF unreliable for classifying which pages of a document contain tables. Another hit an OpenCV assertion error on Windows when using img2table with PaddleOCR.
- **Links:** [Repo](https://github.com/xavctn/img2table)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45332040) · [2](https://github.com/xavctn/img2table/issues/219)
- **Popularity:** 908 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/xavctn/img2table/issues/183) · [2](https://github.com/xavctn/img2table/issues/87) · [3](https://github.com/xavctn/img2table/issues/196) · [4](https://github.com/xavctn/img2table/issues/34)

### Nemotron Page Elements v3

**neural-model** · by NVIDIA · unknown params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: NVIDIA Open Model License · released 2025-10 · active

- **What it does:** Detector for page elements (tables, charts, titles, text blocks) used to crop tables and charts before specialised models, part of NVIDIA's document ingestion pipeline.
- **Good at:** Feeding the Nemotron table-structure and OCR models; commercial use allowed.
- **Weak at:** NVIDIA GPU stack and custom code; little community use outside NVIDIA pipelines.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/nemotron-page-elements-v3)
- **Popularity:** 52 Hugging Face likes · 10 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “The Nemotron Page Elements v3 model is a specialized object detection model designed to identify and extract elements from document pages.” [source](https://huggingface.co/nvidia/nemotron-page-elements-v3)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The Nemotron Page Elements v3 model is designed for automating extraction of text, charts, tables, infographics etc in enterprise documents.” “It can be used for document analysis, understanding and processing.” [source](https://huggingface.co/nvidia/nemotron-page-elements-v3)

### Nemotron Table Structure v1

**neural-model** · by NVIDIA · 54M params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: NVIDIA Open Model License (post-processing scripts Apache-2.0) · released 2025-10 · active

- **What it does:** YOLOX detector that finds cells, rows and columns, including merged cells, in a cropped table image; table crops come from Page Elements v3.
- **Good at:** Merged-cell structure on full-page tables with commercial use allowed.
- **Weak at:** Misses cells near table bottoms, no table-title class, not robust to rotated tables and needs custom PyTorch code.
- **Research note (no link, unverified):** The model card lists these limitations itself.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/nemotron-table-structure-v1)
- **Popularity:** 40 Hugging Face likes · 2,177 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “The Nemotron Table Structure v1 model is a specialized object detection model designed to identify and extract the structure of tables in images.” [source](https://huggingface.co/nvidia/nemotron-table-structure-v1)

### pdf-document-layout-analysis (HURIDOCS)

**tool-app** · by HURIDOCS · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-05 · active

- **What it does:** Docker service that segments a PDF into labelled regions and reading order via a REST API, with fast and VGT-based modes.
- **Good at:** Ready-made container for human-rights and archive projects.
- **Weak at:** Heavier than a simple library; fewer features than Docling.
- **What people say:** A user reported that the weight file named in the DocLayNet VGT setup was the wrong one, and another hit a TypeError when exporting only tables to HTML. A five-page PDF got stuck in inference in the Docker setup, and users have asked for formula and table recognition.
- **Links:** [Hugging Face](https://huggingface.co/HURIDOCS/pdf-document-layout-analysis) · [Repo](https://github.com/huridocs/pdf-document-layout-analysis)
- **Discussion:** [1](https://github.com/huridocs/pdf-document-layout-analysis/issues/39) · [2](https://github.com/huridocs/pdf-document-layout-analysis/issues/122) · [3](https://github.com/huridocs/pdf-document-layout-analysis/issues/90) · [4](https://github.com/huridocs/pdf-document-layout-analysis/issues/50)
- **Popularity:** 1,367 GitHub stars · 138 Hugging Face likes · 263 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The service enables OCR, segmentation, and classification of different parts of PDF pages, identifying elements such as texts, titles, pictures, tables, formulas, and more.” [source](https://huggingface.co/HURIDOCS/pdf-document-layout-analysis)

### pdfminer.six

**library** · by community (pdfminer.six maintainers) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019 · active

- **What it does:** Pure-Python PDF text and layout extraction that other tools such as pdfplumber and MarkItDown build on.
- **Good at:** Pure Python, permissive licence, exposes layout objects.
- **Weak at:** Some scripts such as Cyrillic extract badly through wrappers; slow.
- **What people say:** An HN user traced MarkItDown's Cyrillic problems to pdfminer.six.
- **Links:** [Repo](https://github.com/pdfminer/pdfminer.six)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44266456)
- **Popularity:** 7,059 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “It focuses on getting and analyzing text data.” [source](https://github.com/pdfminer/pdfminer.six)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Support for CJK languages and vertical writing.” [source](https://github.com/pdfminer/pdfminer.six)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40619491) · [2](https://news.ycombinator.com/item?id=43977036) · [3](https://news.ycombinator.com/item?id=39118796)

### pdfplumber

**library** · by community (Jeremy Singer-Vine) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2015 · active

- **What it does:** Python library built on pdfminer.six that exposes every character, line and rectangle with coordinates and offers configurable table extraction.
- **Good at:** Fine control for tables and forms in digital PDFs, easy debugging with visual overlays.
- **Weak at:** Slow on big files; cannot read scans.
- **What people say:** HN commenters call it great for table extraction and a good first try for separating tables from other text.
- **Links:** [Repo](https://github.com/jsvine/pdfplumber)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43979022) · [2](https://news.ycombinator.com/item?id=33648211)
- **Popularity:** 10,946 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48668490) · [2](https://news.ycombinator.com/item?id=47805614) · [3](https://news.ycombinator.com/item?id=47186498) · [4](https://github.com/jsvine/pdfplumber/issues/912) · [5](https://github.com/jsvine/pdfplumber/issues/272)

### PP-DocLayout (L, M, S)

**neural-model** · by Baidu / PaddlePaddle · 1.2M (S) to about 31M (L) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** Family of detectors for 23 layout classes in three sizes, built to make large-scale data construction faster; PP-DocLayout_plus-L is the strongest and ONNX exports exist.
- **Good at:** A very small S model for edge use and a larger L model for accuracy.
- **Weak at:** Superseded by V3 for skewed pages and reading order.
- **What people say:** Practitioners say PP-DocLayoutV3 gives pretty good bounding boxes around headings and paragraphs, and one user runs a stripped-down version to avoid a huge dependency tree. It is commonly used as the detector/slicer in front of OCR models like Paddle-VL and GLM-OCR, which batch OCR over the clips to do well at a tiny size, and one commenter notes that most OCR failures come from poor region detection on complex documents rather than from recognition.
- **Links:** [Hugging Face](https://huggingface.co/PaddlePaddle/PP-DocLayout_plus-L) · [Paper](https://arxiv.org/pdf/2503.17213)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49386733) · [2](https://news.ycombinator.com/item?id=48654714) · [3](https://news.ycombinator.com/item?id=48100333) · [4](https://news.ycombinator.com/item?id=46866392)
- **Popularity:** 20 Hugging Face likes · 10,912 recent downloads · licence on record: apache-2.0

### PP-DocLayoutV3

**neural-model** · by Baidu / PaddlePaddle · 33M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Layout detector that predicts multi-point boxes for skewed or curved regions and recovers reading order in one pass; used as the layout stage in GLM-OCR and PaddleOCR-VL.
- **Good at:** Skewed and curved pages, reading order, ONNX and safetensors builds, tiny size.
- **Weak at:** Slower than YOLO-style detectors in one third-party speed test; little community writing beyond HN comments.
- **What people say:** An HN commenter calls it the model to use for splitting an image into text regions and keeps a stripped-down minimal port to avoid Paddle's dependency tree.
- **Links:** [Hugging Face](https://huggingface.co/PaddlePaddle/PP-DocLayoutV3) · [Repo](https://github.com/PaddlePaddle/PaddleOCR) · [Paper](https://arxiv.org/abs/2606.23344)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49386733)
- **Popularity:** 93,646 GitHub stars · 128 Hugging Face likes · 27,594 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “PP-DocLayoutV3 is specifically engineered to handle non-planar document images.” “It can directly predict multi-point bounding boxes for layout elements—as opposed to standard two-point boxes—and determine logical reading orders for skewed and curved surfaces within a single forward pass, significantly reducing cascading errors.” [source](https://huggingface.co/PaddlePaddle/PP-DocLayoutV3)
- **When to use it, from the project's page** (picked by a model, not rewritten): “PP-DocLayoutV3 is specifically engineered to handle non-planar document images.” [source](https://huggingface.co/PaddlePaddle/PP-DocLayoutV3)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48100333) · [2](https://news.ycombinator.com/item?id=48654714)

### PyMuPDF and PyMuPDF4LLM

**library** · by Artifex · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 (commercial licence available) · released 2012 · active

- **What it does:** Fast PDF parser, renderer and layout-aware text and table extractor, with a PyMuPDF4LLM layer that emits Markdown.
- **Good at:** Speed and completeness for digital PDFs.
- **Weak at:** AGPL licence is a blocker for some projects, which motivated MIT-licensed Rust alternatives.
- **What people say:** The author of a Rust PDF library on HN says PyMuPDF is fast but AGPL, which is why they built their own.
- **Links:** [Repo](https://github.com/pymupdf/PyMuPDF)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47137423)
- **Popularity:** 11,240 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “PyMuPDF is a layout-aware document engine for AI and a feature-rich Python toolkit for extracting, rendering and editing PDFs and other documents.” [source](https://github.com/pymupdf/PyMuPDF)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41106591) · [2](https://github.com/pymupdf/PyMuPDF/issues/546) · [3](https://github.com/pymupdf/PyMuPDF/issues/500) · [4](https://github.com/pymupdf/PyMuPDF/issues/501)

### pypdfium2

**library** · by community (pypdfium2-team) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: permissive (Apache-2.0 or BSD-3-Clause; wraps Chrome's PDFium) · released 2021-12 · active

- **What it does:** Python bindings to PDFium for fast, accurate page rendering and text extraction; the usual way to rasterise PDF pages for OCR models.
- **Good at:** Reliable rendering for the first step of any VLM pipeline.
- **Weak at:** Rendering and text only, no table logic.
- **What people say:** Practitioners describe this PDFium binding as solid and fast, and one pipeline author found it much faster than pdfminer and pdfplumber for text extraction from searchable PDFs. Reported problems include a memory leak when a page is read from a document with an active form environment, and install failures on Termux.
- **Links:** [Repo](https://github.com/pypdfium2-team/pypdfium2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43057663) · [2](https://github.com/pypdfium2-team/pypdfium2/issues/444) · [3](https://github.com/pypdfium2-team/pypdfium2/issues/332)
- **Popularity:** 875 GitHub stars
- **When to use it, from the project's page** (picked by a model, not rewritten): “As with Pillow, pypdfium2 provides helpers to get a numpy array view of a raw bitmap.” [source](https://github.com/pypdfium2-team/pypdfium2)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46599306)

### RapidLayout and RapidTable

**library** · by RapidAI (community) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2022-11 · maintained

- **What it does:** ONNX Runtime wrappers that run Paddle layout and table models (PP-Structure, SLANet and others) without the Paddle framework.
- **Good at:** Light CPU deployment of layout and table detection.
- **Weak at:** Small teams; docs mostly in Chinese.
- **What people say:** Users report that the unitable table model dropped rows on a long table (9 of 22 recognized), and that resizing the image did not help. The numpy below 2 pin blocked Python 3.13, and one user confirmed that loosening numpy to 2.2.4 made table parsing work again.
- **Links:** [Repo](https://github.com/RapidAI/RapidTable)
- **Discussion:** [1](https://github.com/RapidAI/RapidTable/issues/47) · [2](https://github.com/RapidAI/RapidTable/issues/71) · [3](https://github.com/RapidAI/RapidTable/pull/119) · [4](https://github.com/RapidAI/RapidTable/issues/58)
- **Popularity:** 439 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/RapidAI/RapidTable/issues/27)

### SLANet and SLANet_plus

**neural-model** · by Baidu / PaddlePaddle · 1.8M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: Apache-2.0 · released 2022 · maintained

- **What it does:** Extremely small table-structure recogniser used in PP-Structure, with ONNX and safetensors builds; RapidTable wraps it for ONNX Runtime.
- **Good at:** CPU-friendly table structure with HTML output at under 2M parameters.
- **Weak at:** Struggles with complex or borderless tables compared with VLM readers.
- **What people say:** The comments say little about SLANet's quality. They show RapidTable users asking whether table recognition runs on CPU by default, reporting that the package doesn't install on Python 3.13 because numpy is pinned below 2, and a contributor adding batch inference for the slanet-plus model. The long-table problem reported in the comments concerns the separate unitable model, not SLANet.
- **Links:** [Hugging Face](https://huggingface.co/PaddlePaddle/SLANet_plus_safetensors) · [Repo](https://github.com/RapidAI/RapidTable)
- **Discussion:** [1](https://github.com/RapidAI/RapidTable/issues/27) · [2](https://github.com/RapidAI/RapidTable/issues/71) · [3](https://github.com/RapidAI/RapidTable/pull/119) · [4](https://github.com/RapidAI/RapidTable/issues/47)
- **Popularity:** 439 GitHub stars · 1 Hugging Face likes · 2,323 recent downloads · licence on record: apache-2.0

### Surya layout2

**neural-model** · by Datalab · unknown params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: OpenRAIL-M (Datalab modified) · released 2026-07 · active

- **What it does:** Layout model of the Surya stack; returns label, box and reading-order index for text, tables, figures, headers, captions and equations.
- **Good at:** Gives reading order along with boxes.
- **Weak at:** Full label set and size not stated on card; commercial terms are the Datalab OpenRAIL-M variant.
- **What people say:** Commenters recommend Surya as a strong open-source toolkit for layout analysis, table parsing and OCR, with one user saying it is on par with Google Vision and potentially better at layout analysis. It is also named among tools for converting PDFs and scans to markdown, since Marker is built on it. The author notes that OCR is slow on CPU, though it is faster than Tesseract on GPU.
- **Links:** [Hugging Face](https://huggingface.co/datalab-to/surya_layout2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42469205) · [2](https://news.ycombinator.com/item?id=42665912) · [3](https://news.ycombinator.com/item?id=44936870) · [4](https://news.ycombinator.com/item?id=39970328)
- **Popularity:** 10 Hugging Face likes · 6,229 recent downloads · licence on record: openrail

### TableFormer (v1, Docling default)

**neural-model** · by IBM Research · tens of M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CDLA-Permissive-2.0 / Apache-2.0 (Docling models repo) · released 2024-07 · maintained

- **What it does:** The structure-recognition model inside Docling, with fast and accurate modes, matching predicted cells back to the PDF text.
- **Good at:** Well-integrated table extraction in the Docling toolkit, ONNX conversions by the community.
- **Weak at:** Superseded in spirit by V2 and by VLM table readers; borderless tables remain hard.
- **What people say:** Docling's tables are described as good on HN, with the caveat that other languages and scripts may fail.
- **Links:** [Hugging Face](https://huggingface.co/docling-project/docling-models) · [Repo](https://github.com/docling-project/docling) · [Paper](https://arxiv.org/pdf/2501.17887)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44266456)
- **Popularity:** 71,363 GitHub stars · 225 Hugging Face likes · 1,244,120 recent downloads · licence on record: cdla-permissive-2.0

### TableFormer V2

**neural-model** · by IBM Research / Docling project · 52M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Preview table-structure model that emits OTSL structure tokens plus one box per cell from a 448 pixel table crop; designed for quick CPU inference and GPU batching.
- **Good at:** Merged cells and header cells with cell boxes; fits Docling's pipeline.
- **Weak at:** Preview status (weights and options may change); inherits layout-stage errors since it sees only the crop; Docling still defaults to V1.
- **What people say:** Docling users on HN say Docling is good at tables in general.
- **Links:** [Hugging Face](https://huggingface.co/docling-project/TableFormerV2) · [Repo](https://github.com/docling-project/docling)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44266456)
- **Popularity:** 71,363 GitHub stars · 4 Hugging Face likes · 7,515 recent downloads · licence on record: apache-2.0

### Tabula (tabula-java and tabula-py)

**classical-method** · by Tabula project · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2012 · maintained

- **What it does:** Java engine (with a Python wrapper) that detects and extracts tables from text PDFs using ruling lines and spacing heuristics.
- **Good at:** Free, simple, used by journalists for years.
- **Weak at:** tabula-java last pushed March 2025; no page metadata; some users prefer Camelot.
- **What people say:** An HN reply says Camelot beats Tabula head to head and that Tabula gives no page metadata.
- **Links:** [Repo](https://github.com/tabulapdf/tabula-java)
- **Discussion:** [1](https://news.ycombinator.com/item?id=24466279)
- **Popularity:** 2,043 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/tabulapdf/tabula-java/issues/96)

### UniTable

**neural-model** · by Georgia Tech Polo Club · tens to hundreds of M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2024 · maintained

- **What it does:** Unified table model that does structure, cell content and bounding boxes as image-to-text tasks with a shared pre-trained encoder.
- **Good at:** Research-grade structure plus content in one model.
- **Weak at:** Research code, limited packaging.
- **What people say:** Open-parse's author called UniTable state of the art and "shockingly good" in accuracy, and another builder said they were eager to integrate it because basic layout libraries do poorly on non-trivial tables. GitHub issues report it works well on small tables but caps output at about 256 cells on large ones, and users also hit mismatched column headers, wrong structure or text on some inputs, and mismatched cell counts between the structure and bounding-box outputs. Others ask how to annotate data for fine-tuning, and one reports that their retrained weights output blank cell content.
- **Links:** [Repo](https://github.com/poloclub/unitable)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39969281) · [2](https://news.ycombinator.com/item?id=39880114) · [3](https://github.com/poloclub/unitable/issues/2) · [4](https://github.com/poloclub/unitable/issues/14) · [5](https://github.com/poloclub/unitable/issues/10) · [6](https://github.com/poloclub/unitable/issues/4)
- **Popularity:** 537 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Our framework unifies the training of all three TR tasks — extracting table structure, cell content, and cell bounding box (bbox) — into a unified task-agnostic training objective: language modeling.” [source](https://github.com/poloclub/unitable)

### Unstructured (open source)

**library** · by Unstructured · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022 · active

- **What it does:** ETL library that partitions PDFs, images and Office files into typed elements using layout models and OCR, for RAG ingestion.
- **Good at:** Broad file support and element typing, connectors.
- **Weak at:** Heavy installs; many users now go to Docling or VLM parsers for quality.
- **What people say:** Contributors have added a Pinecone destination connector to its ingest pipeline, which fits the typical use of feeding parsed documents into vector stores.
- **Links:** [Repo](https://github.com/Unstructured-IO/unstructured)
- **Discussion:** [1](https://github.com/Unstructured-IO/unstructured/pull/1774)
- **Popularity:** 15,812 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The unstructured library provides open-source components for ingesting and pre-processing images and text documents, such as PDFs, HTML, Word docs, and many more.” [source](https://github.com/Unstructured-IO/unstructured)

### YOLO11 / YOLO26 document layout (Armaggheddon)

**neural-model** · by community · nano/small/medium YOLO params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-09 · active

- **What it does:** Ultralytics YOLO fine-tunes on DocLayNet that detect 11 classes (text, title, section-header, table, picture, caption, list-item, formula, page header/footer, footnote). A YOLO26 version followed in 2026-03.
- **Good at:** Very small and fast; permissive licence on the weights.
- **Weak at:** Needs 1280 px input (quality drops at 640, especially footnotes and captions); note upstream Ultralytics code licence is AGPL.
- **What people say:** Users ask whether the YOLO26 version was fine-tuned on the same data, and the author later reports a YOLO26 fine-tune on DocLayNet v1.2. One thread reports an ImportError from a Colab notebook that the author says they do not recall sharing.
- **Links:** [Hugging Face](https://huggingface.co/Armaggheddon/yolo11-document-layout)
- **Family** (as declared on Hugging Face): fine-tuned from [Ultralytics/YOLO11](https://huggingface.co/Ultralytics/YOLO11); superseded by [Armaggheddon/yolo26-document-layout](https://huggingface.co/Armaggheddon/yolo26-document-layout)
- **Discussion:** [1](https://huggingface.co/Armaggheddon/yolo11-document-layout/discussions/1) · [2](https://huggingface.co/Armaggheddon/yolo11-document-layout/discussions/2)
- **Popularity:** 17 Hugging Face likes · 3,800 recent downloads · licence on record: mit

### LayoutLMv3 and LayoutXLM

**neural-model** · by Microsoft · about 133M (base) params · needs about 0.6 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2022-04 · superseded

- **What it does:** Pre-trained multimodal transformer that uses text, boxes and image patches for layout analysis, form understanding and document classification after fine-tuning.
- **Good at:** Many published fine-tunes for forms, invoices and layout.
- **Weak at:** Non-commercial licence; needs OCR boxes as input; old architecture.
- **What people say:** An HN commenter notes the Microsoft and IBM top-class parsers were non-commercial, which is why newly Apache or MIT options attract attention.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/layoutlmv3-base) · [Repo](https://github.com/microsoft/unilm)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45607613)
- **Popularity:** 22,254 GitHub stars · 518 Hugging Face likes · 610,464 recent downloads · licence on record: cc-by-nc-sa-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “LayoutLMv3 is a pre-trained multimodal Transformer for Document AI with unified text and image masking.” [source](https://huggingface.co/microsoft/layoutlmv3-base)

### Table Transformer (TATR)

**neural-model** · by Microsoft · 29M (structure model) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: MIT · released 2022-10 · stale

- **What it does:** DETR-based table detection and structure recognition models trained on PubTables-1M, with v1.1 variants for financial and general tables.
- **Good at:** The default free baseline; many tutorials, ONNX and browser ports.
- **Weak at:** Repository archived in June 2024; struggles on tables unlike its training data.
- **Research note (no link, unverified):** Still widely wrapped (gmft, tutorials) but no recent forum praise found.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/table-transformer-structure-recognition-v1.1-all) · [Repo](https://github.com/microsoft/table-transformer)
- **Popularity:** 2,948 GitHub stars · 83 Hugging Face likes · 121,316 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use the raw model for detecting tables in documents.” [source](https://huggingface.co/microsoft/table-transformer-structure-recognition-v1.1-all)

## Where to watch

- huggingface.co/docling-project
- huggingface.co/PaddlePaddle (PP-DocLayout, SLANet)
- github.com/opendatalab/OmniDocBench
- github.com/omnidocai/OmniDocStructBench community layout benchmark
- arXiv: Advanced Layout Analysis Models for Docling
- HN Show HN posts for new PDF libraries
