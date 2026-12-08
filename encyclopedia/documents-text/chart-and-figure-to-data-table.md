# Chart and figure to data table

*Family: [Documents & text](README.md) · 16 entries · maturity: moving-fast · researched 2026-12-02*

Reads a chart image (bar, line, pie, scatter) and writes out the underlying numbers as a table, CSV or SVG instead of just describing it.

**Uses:** Turning charts in scanned reports or PDFs into spreadsheet rows; Feeding chart data into RAG pipelines alongside the text; Recovering data from old papers where only the plot survives; Redrawing a chart as editable SVG

## State of play

Chart derendering went from specialised image-to-text models (DePlot, MatCha, UniChart, about 0.3B) to small vision-language models fine-tuned for chart-to-table (PP-Chart2Table, Granite chart2csv, PyMuPDF Chart) that slot into document parsers like PaddleOCR PP-StructureV3 and Docling. dots.mocr added chart-to-SVG as a general feature of a 3B document model. Most of these are 1-4B and fit on a single consumer GPU or in a quantized GGUF. Weak spots are charts with many series, dense scatter plots, overlapping labels and charts without printed values, where models tend to invent plausible numbers. Classical semi-automatic digitisers (WebPlotDigitizer) remain the accurate route when a human can click axes.

## What's still missing

No open model is trusted for faithful numeric extraction from dense, photographed or multi-series charts; all published numbers come from synthetic or in-house sets. Chart-to-SVG exists only as a side feature of dots.mocr.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [chart-to-table-multilingual-small](#chart-to-table-multilingual-small) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [chart2table-qwen3.5-4b-v1](#chart2table-qwen35-4b-v1) | neural-model | 4 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [ChartGemma](#chartgemma) | neural-model | 3 GB | ≤16 GB | nvidia, apple | MIT (card tag); base PaliGemma carries Gemma terms | maintained |
| [ChartVerse (2B / 8B)](#chartverse-2b--8b) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 (2B GGUF card) | active |
| [dots.mocr](#dotsmocr) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | MIT | active |
| [dots.mocr-svg](#dotsmocr-svg) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | MIT | active |
| [Granite Vision 3.3 2B chart2csv (preview)](#granite-vision-33-2b-chart2csv-preview) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [InternVL3.5-38B (Q4_K_M)](#internvl35-38b-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [PP-Chart2Table](#pp-chart2table) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [PyMuPDF Chart 0.1.0](#pymupdf-chart-010) | neural-model | 2 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Qwen3-VL-32B-Instruct (Q4_K_M)](#qwen3-vl-32b-instruct-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [WebPlotDigitizer](#webplotdigitizer) | tool-app | 0.5 GB | ≤16 GB | browser, cpu | AGPL-3.0 | active |
| [DePlot](#deplot) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | superseded |
| [MatCha](#matcha) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | superseded |
| [TinyChart-3B-768](#tinychart-3b-768) | neural-model | 3 GB | ≤16 GB | nvidia | not stated on the HF card | stale |
| [UniChart](#unichart) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | GPL-3.0 (HF checkpoint tag); repo MIT | stale |

## Entries

### chart-to-table-multilingual-small

**neural-model** · by northlight-ai · 0.26B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-12 · active

- **What it does:** A 257M parameter chart-to-table model aimed at multiple languages, published this month.
- **Good at:** Tiny footprint that should run on CPU.
- **Weak at:** Brand new with almost no usage; behaviour on real charts unknown.
- **Research note (no link, unverified):** No community feedback yet.
- **Links:** [Hugging Face](https://huggingface.co/northlight-ai/chart-to-table-multilingual-small)
- **Family** (as declared on Hugging Face): quantized from [Granite-Docling-258M](../documents-text/document-ocr-and-parsing-small-vlms.md#granite-docling-258m)
- **Popularity:** 27 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It outputs clean GitHub-Flavored Markdown tables that preserve native-script headers and categories while normalizing locale-formatted numbers (German 2.098,25 €, French 2 098,25 €, Spanish 12,4 %, English $1,234.56) into canonical dot-decimal floats (2098.25, 12.4%, 1234.56) directly parseable by pandas, SQL, and downstream LLMs.” [source](https://huggingface.co/northlight-ai/chart-to-table-multilingual-small)

### chart2table-qwen3.5-4b-v1

**neural-model** · by Samsung SAIL Montreal · 4B params · needs about 4 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** Qwen3.5-based 4B VLM fine-tuned to turn charts into tables.
- **Good at:** Open weights on a current small multimodal base.
- **Weak at:** No downloads or discussion recorded yet; unverified quality.
- **Research note (no link, unverified):** No community feedback found.
- **Links:** [Hugging Face](https://huggingface.co/SamsungSAILMontreal/chart2table-qwen3.5-4b-v1)
- **Family** (as declared on Hugging Face): adapter on [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Popularity:** licence on record: apache-2.0

### ChartGemma

**neural-model** · by Ahmed Masry et al. · 3B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple · licence: MIT (card tag); base PaliGemma carries Gemma terms · released 2024-06 · maintained

- **What it does:** PaliGemma-based chart understanding model instruction-tuned on data generated from chart images, for QA, summarisation and chart-to-table style prompts.
- **Good at:** General chart reasoning and instruction following at 3B.
- **Weak at:** Not trained purely for faithful table dumps; may paraphrase or approximate values.
- **Research note (no link, unverified):** Used as a reference small chart VLM; a handful of community fine-tunes (for example Indonesian charts) exist.
- **Links:** [Hugging Face](https://huggingface.co/ahmed-masry/chartgemma)
- **Popularity:** 45 Hugging Face likes · 585 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Rather than relying on underlying data tables, ChartGemma is trained on instruction-tuning data generated directly from chart images, thus capturing both high-level trends and low-level visual information from a diverse set of charts.” [source](https://huggingface.co/ahmed-masry/chartgemma)

### ChartVerse (2B / 8B)

**neural-model** · by community (prithivMLmods GGUF builds) · 2B and 8B params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 (2B GGUF card) · released 2026-01 · active

- **What it does:** Chart-reasoning VLMs distributed as quantized GGUF for llama.cpp-style runtimes.
- **Good at:** Runs locally in quantized form; useful for chart question answering and table-style prompts.
- **Weak at:** Third-party GGUF repackaging; little documentation of chart-to-table fidelity.
- **Research note (no link, unverified):** Quantized builds have a few hundred to a thousand downloads; no practitioner write-ups found.
- **Links:** [Hugging Face](https://huggingface.co/prithivMLmods/ChartVerse-2B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [opendatalab/ChartVerse-2B](https://huggingface.co/opendatalab/ChartVerse-2B)
- **Popularity:** 2 Hugging Face likes · 1,019 recent downloads · licence on record: apache-2.0

### dots.mocr

**neural-model** · by rednote-hilab (dots team) · 3B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2026-03 · active

- **What it does:** Multilingual document-parsing VLM (successor of dots.ocr) that also converts structured graphics such as charts, UI layouts and scientific figures directly into SVG code. A sibling dots.mocr-svg is tuned for image-to-SVG.
- **Good at:** Document parsing in many languages plus chart/figure to SVG from one model; GGUF and MLX 4-bit/8-bit builds exist so it can run quantized on small GPUs and Macs.
- **Weak at:** Primarily a document parser; a GitHub issue reports garbage and repeated text on scene-text photos, and the maintainers say it is not tuned for scene spotting. SVG output is not the same as a clean numeric table.
- **What people say:** A user report on the repo shows hallucinated text on non-document images, with the maintainers answering that the model targets documents and suggesting a vLLM version bug as another possible cause.
- **Links:** [Hugging Face](https://huggingface.co/dots-studio/dots.mocr) · [Repo](https://github.com/studio-dots-ai/dots.mocr) · [Paper](https://arxiv.org/abs/2603.13032v1)
- **Discussion:** [1](https://github.com/studio-dots-ai/dots.mocr/issues/1)
- **Popularity:** 427 GitHub stars · 204 Hugging Face likes · 58,491 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/studio-dots-ai/dots.mocr/issues/3)

### dots.mocr-svg

**neural-model** · by rednote-hilab (dots team) · 3B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2026-03 · active

- **What it does:** Variant of dots.mocr optimised for robust image-to-SVG parsing of charts, diagrams and UI graphics.
- **Good at:** Producing editable vector output for structured graphics; quantized GGUF builds are on the Hub.
- **Weak at:** Output is vector markup rather than a data table, so numbers still have to be read from the SVG; limited independent testing seen.
- **What people say:** People running the dots.mocr base model under vLLM report hallucinated or repeated-character output that ignores the prompt, and layout prompts that tag real text as a picture. Another user asks when the code and dataset will be released.
- **Links:** [Hugging Face](https://huggingface.co/dots-studio/dots.mocr-svg) · [Repo](https://github.com/studio-dots-ai/dots.mocr)
- **Discussion:** [1](https://github.com/studio-dots-ai/dots.mocr/issues/1) · [2](https://github.com/studio-dots-ai/dots.mocr/issues/3) · [3](https://github.com/studio-dots-ai/dots.mocr/issues/2)
- **Popularity:** 427 GitHub stars · 40 Hugging Face likes · 187 recent downloads · licence on record: mit

### Granite Vision 3.3 2B chart2csv (preview)

**neural-model** · by IBM · 3.0B (card name says 2B) params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Fine-tune of granite-vision-3.3-2b that outputs machine-readable CSV from chart images. Trained on code-guided synthetic chart data (ChartGen method) to improve numeric fidelity and cut hallucination. A GGUF build is published.
- **Good at:** CSV output that plugs into Docling's chart-extraction example; permissive licence; synthetic training aimed at faithful numbers.
- **Weak at:** Marked as a preview; trained on synthetic charts so real-world scanned or photographed charts may differ; no independent evaluation found.
- **Research note (no link, unverified):** The card positions it as the chart step of Docling-based pipelines. No forum threads comparing it with PP-Chart2Table were found.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-vision-3.3-2b-chart2csv-preview) · [Repo](https://github.com/docling-project/docling/blob/main/docs/examples/chart_extraction.py) · [Paper](https://arxiv.org/abs/2507.19492)
- **Family** (as declared on Hugging Face): fine-tuned from [ibm-granite/granite-vision-3.3-2b](https://huggingface.co/ibm-granite/granite-vision-3.3-2b)
- **Popularity:** 71,363 GitHub stars · 17 Hugging Face likes · 2,825 recent downloads · licence on record: apache-2.0

### InternVL3.5-38B (Q4_K_M)

**neural-model** · by OpenGVLab · 38B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** Large open VLM with strong document and chart handling.
- **Good at:** Charts, OCR-heavy images, multi-page reasoning.
- **Weak at:** Llama.cpp vision support lags; Q4_K_M 19.8 GB.
- **Links:** [Hugging Face](https://huggingface.co/bartowski/OpenGVLab_InternVL3_5-38B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [OpenGVLab/InternVL3_5-38B](https://huggingface.co/OpenGVLab/InternVL3_5-38B)
- **Popularity:** 2,094 recent downloads

### PP-Chart2Table

**neural-model** · by PaddlePaddle (Baidu) · small VLM (count not stated on card) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** Chart-parsing model that turns a chart image into a pipe-separated data table. It ships as a module of PaddleOCR / PaddleX and as the chart step inside PP-StructureV3.
- **Good at:** Chinese and English charts inside a full document-parsing pipeline; easy to call from PaddleOCR.
- **Weak at:** The card itself says a single model's ability is limited and hard cases are left to the pipeline; supports Chinese and English only; claims come from the team's in-house benchmark.
- **Research note (no link, unverified):** The model card is candid that it is one stage of a pipeline rather than a stand-alone solution. No independent forum comparison was found in this sweep.
- **Links:** [Hugging Face](https://huggingface.co/PaddlePaddle/PP-Chart2Table) · [Repo](https://github.com/PaddlePaddle/PaddleOCR)
- **Popularity:** 93,646 GitHub stars · 8 Hugging Face likes · 6,143 recent downloads · licence on record: apache-2.0

### PyMuPDF Chart 0.1.0

**neural-model** · by Artifex · 0.9B params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Vision-language model fine-tuned from PaddleOCR-VL that reads one chart image at a time and writes its data as a table, meant to be used from PyMuPDF to convert charts found on PDF pages.
- **Good at:** Very small memory use (about 2 GB of GPU memory per the card); English and Korean; tied into the PyMuPDF PDF toolkit.
- **Weak at:** CUDA GPU required, CPU inference is not supported; needs a very recent transformers release; version 0.1.0 so unproven.
- **Research note (no link, unverified):** Brand new at the time of this sweep; no community feedback found.
- **Links:** [Hugging Face](https://huggingface.co/artifex-software/pymupdf-chart-to-table)
- **Popularity:** 1 Hugging Face likes · 114 recent downloads · licence on record: apache-2.0

### Qwen3-VL-32B-Instruct (Q4_K_M)

**neural-model** · by Alibaba Qwen · 32B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** General vision-language model that reads scanned pages, tables, charts and screenshots and answers in text or Markdown.
- **Good at:** Dense-layout page reading, multi-language OCR, chart questions, following extraction instructions.
- **Weak at:** Slow on CPU; Q4_K_M weights 19.8 GB plus image tokens leave little headroom on 24 GB.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-VL-32B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct)
- **Popularity:** 23 Hugging Face likes · 65,107 recent downloads · licence on record: apache-2.0

### WebPlotDigitizer

**tool-app** · by automeris.io (Ankit Rohatgi) · needs about 0.5 GB of memory (estimate) · runs on browser, cpu · licence: AGPL-3.0 · released 2010 · active

- **What it does:** Computer-vision-assisted tool where you calibrate axes on a plot image and it extracts data points, curves and bars; runs locally in the browser or as a desktop app.
- **Good at:** Accurate recovery of scatter, line and bar data when a person supervises; no hallucinated values.
- **Weak at:** Manual calibration per chart; not suited to bulk automatic extraction.
- **What people say:** Practitioners use it to pull data out of plot images, including datasheet curves, and one says it works great. Some note that later versions stopped being open source and moved to a paid, login-gated build with AI advertising terms, and look for alternatives such as Engauge Digitizer.
- **Links:** [Repo](https://github.com/automeris-io/WebPlotDigitizer)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40078354) · [2](https://news.ycombinator.com/item?id=28194130) · [3](https://news.ycombinator.com/item?id=40584132) · [4](https://news.ycombinator.com/item?id=34795458) · [5](https://github.com/automeris-io/WebPlotDigitizer/pull/211)
- **Popularity:** 3,200 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “WebPlotDigitizer is a computer vision assisted software that helps extract numerical data from images of a variety of data visualizations.” [source](https://github.com/automeris-io/WebPlotDigitizer)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43962700)

### DePlot

**neural-model** · by Google Research · 0.28B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023-04 · superseded

- **What it does:** Pix2Struct-based plot-to-table translator that outputs a linearised data table, designed to be chained with an LLM for chart question answering.
- **Good at:** Small enough for CPU; a long-standing baseline with many fine-tunes and an ONNX port; clean Apache licence.
- **Weak at:** Struggles with unusual chart styles, many series and non-English text; superseded by chart-tuned VLMs.
- **Research note (no link, unverified):** Still the most downloaded chart-to-table checkpoint on the Hub, which suggests many pipelines still depend on it even though newer models exist.
- **Links:** [Hugging Face](https://huggingface.co/google/deplot) · [Repo](https://github.com/google-research/pix2struct)
- **Popularity:** 694 GitHub stars · 327 Hugging Face likes · 31,635 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We decompose the challenge of visual language reasoning into two steps: (1) plot-to-text translation, and (2) reasoning over the translated text.” [source](https://huggingface.co/google/deplot)

### MatCha

**neural-model** · by Google Research · 0.28B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023-04 · superseded

- **What it does:** Pix2Struct pretrained further on chart derendering and maths reasoning; checkpoints for ChartQA and chart summarisation (Statista, Pew) are published.
- **Good at:** Chart question answering and chart captioning at small size; base for later fine-tunes (for example Kaggle chart-derendering work).
- **Weak at:** Not a table extractor out of the box; old and outclassed by instruction-following VLMs.
- **Research note (no link, unverified):** Mostly seen as a fine-tuning base in competition code rather than a finished tool.
- **Links:** [Hugging Face](https://huggingface.co/google/matcha-base) · [Repo](https://github.com/google-research/pix2struct)
- **Popularity:** 694 GitHub stars · 29 Hugging Face likes · 340 recent downloads · licence on record: apache-2.0

### TinyChart-3B-768

**neural-model** · by mPLUG (Alibaba) · 3B params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: not stated on the HF card · released 2024-04 · stale

- **What it does:** Efficient chart-understanding VLM using visual token merging and program-of-thoughts learning for numeric reasoning over charts.
- **Good at:** Chart QA with computed answers at small size.
- **Weak at:** Licence unclear on the Hub; older and not maintained as a table extractor.
- **Research note (no link, unverified):** Appears mostly as a base for community fine-tunes; little current discussion.
- **Links:** [Hugging Face](https://huggingface.co/mPLUG/TinyChart-3B-768)
- **Popularity:** 7 Hugging Face likes · 261 recent downloads

### UniChart

**neural-model** · by York University / MBZUAI (vis-nlp) · about 0.2B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 (HF checkpoint tag); repo MIT · released 2023-05 · stale

- **What it does:** Chart-specific encoder-decoder pretrained on large chart corpora for chart-to-table, summarisation and QA.
- **Good at:** Small chart-specialised model with variants for table extraction.
- **Weak at:** Licence inconsistency between the Hub tag and the repo; low activity; trained mostly on clean synthetic or web charts.
- **Research note (no link, unverified):** Appears in competition and research code; no recent practitioner threads found.
- **Links:** [Hugging Face](https://huggingface.co/ahmed-masry/unichart-base-960) · [Repo](https://github.com/vis-nlp/UniChart)
- **Popularity:** 90 GitHub stars · 3 Hugging Face likes · 319 recent downloads · licence on record: gpl-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “UniChart encodes the relevant text, data, and visual elements of charts and then uses a chart-grounded text decoder to generate the expected output in natural language.” [source](https://huggingface.co/ahmed-masry/unichart-base-960)

## Where to watch

- PaddlePaddle / PaddleOCR releases
- docling-project (chart extraction examples)
- rednote-hilab / dots team
- ibm-granite on the Hub
- Hugging Face tags: chart-to-table, chart2code
