# Math formula OCR

*Family: [Documents & text](README.md) · 12 entries · maturity: mature · researched 2026-12-02*

Converts an image of a mathematical expression (printed or handwritten) into LaTeX or MathML markup.

**Uses:** copying equations from textbooks and papers into LaTeX; scientific PDF to Markdown conversion; note-taking and homework tools; accessibility for maths content; pipelines that feed formulas to symbolic solvers

## State of play

Dedicated formula recognisers are small (tens to a few hundred million parameters) and run on CPU or a modest GPU: pix2tex (the early favourite), TexTeller, UniMERNet, PP-FormulaNet, Pix2Text's MFR models and the lighter MixTeX. Since 2025 most document-parsing VLMs (Chandra, Surya, PaddleOCR-VL, GLM-OCR, MinerU, olmOCR, Granite-Docling and its CodeFormula companion) also emit LaTeX for formulas, so many people no longer run a separate formula model; the dedicated ones stay useful when you only need crops and want speed, browser use or small installs. Practitioners mention commercial Mathpix as the quality reference and ask for local equivalents. Handwritten formulas are harder; Google's MathWriting dataset has led to small handwritten-formula fine-tunes, and a 20M-parameter research model (Texo) pushes size down. The Nougat line (for academic PDFs) has not been updated since early 2025 and its larger weights are non-commercial. Known open problems: long multi-line equations, matrices and commutative diagrams, and consistent LaTeX style so outputs compile.

## What's still missing

No open recogniser handles long multi-line equations, matrices and diagram-style maths reliably; handwritten-formula models are mostly research fine-tunes; code and weights for the smallest research models (Texo) were not confirmed.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CodeFormulaV2](#codeformulav2) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | CDLA-Permissive-2.0 | active |
| [Detexify](#detexify) | classical-method | 0.1 GB | ≤16 GB | browser, cpu | MIT | maintained |
| [MixTeX](#mixtex) | neural-model | 0.5 GB | ≤16 GB | cpu | AGPL-3.0 (repo); model card Apache-2.0 | maintained |
| [Pix2Text (MFR and MFD)](#pix2text-mfr-and-mfd) | library | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [PP-FormulaNet (S, M, L and plus)](#pp-formulanet-s-m-l-and-plus) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Small VLM LaTeX-OCR fine-tunes (Qwen3.5 0.8B to 4B, Qwen3-VL 2B)](#small-vlm-latex-ocr-fine-tunes-qwen35-08b-to-4b-qwen3-vl-2b) | neural-model | 1 GB | ≤16 GB | nvidia, apple, cpu | mostly Apache-2.0 | active |
| [Texo](#texo) | neural-model | 0.2 GB | ≤16 GB | cpu, browser | unknown (paper only seen) | active |
| [TexTeller](#texteller) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [UniMERNet (tiny, small, base)](#unimernet-tiny-small-base) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Nougat](#nougat) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | MIT code; small weights CC-BY-4.0, base weights CC-BY-NC-4.0 | stale |
| [pix2tex (LaTeX-OCR)](#pix2tex-latex-ocr) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [RapidLaTeXOCR](#rapidlatexocr) | library | 0.5 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### CodeFormulaV2

**neural-model** · by IBM Research / Docling project · 315M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CDLA-Permissive-2.0 · released 2025-08 · active

- **What it does:** Vision-language model inside Docling that reads code blocks and formulas from cropped regions and returns text or LaTeX.
- **Good at:** Handles both code listings and formulas in a pipeline; permissive licence.
- **Weak at:** Needs Docling's layout step; shutdown error reports in LM Studio use.
- **What people say:** A Docling issue from late 2026 mentions a clean-up error from the CodeFormula model object at interpreter exit; otherwise little discussion.
- **Links:** [Hugging Face](https://huggingface.co/docling-project/CodeFormulaV2) · [Repo](https://github.com/docling-project/docling)
- **Discussion:** [1](https://github.com/docling-project/docling/issues/3910)
- **Popularity:** 71,363 GitHub stars · 5 Hugging Face likes · 84,236 recent downloads · licence on record: cdla-permissive-2.0

### Detexify

**classical-method** · by community (Daniel Kirsch) · needs about 0.1 GB of memory (estimate) · runs on browser, cpu · licence: MIT · released unknown · maintained

- **What it does:** Classifier that finds the LaTeX command for a single symbol you draw, trained on user-submitted strokes; a lookup tool rather than a full equation reader.
- **Good at:** Finding the right symbol name quickly.
- **Weak at:** Symbols only, not whole equations.
- **What people say:** A well-liked HN item (170 points) from 2023 with praise as the way LaTeX users find symbols.
- **Links:** [Repo](https://github.com/kirel/detexify)
- **Discussion:** [1](https://news.ycombinator.com/item?id=38271534)
- **Popularity:** 851 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9989143) · [2](https://news.ycombinator.com/item?id=8492396) · [3](https://news.ycombinator.com/item?id=8404796) · [4](https://news.ycombinator.com/item?id=8321545) · [5](https://news.ycombinator.com/item?id=815189) · [6](https://news.ycombinator.com/item?id=7350450)

### MixTeX

**neural-model** · by community (RQLuo) · 86M params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 (repo); model card Apache-2.0 · released 2024-07 · maintained

- **What it does:** CPU-oriented multimodal LaTeX, Chinese-English text and table OCR with an ONNX build and a Rust GUI port (MixTex-rs-GUI).
- **Good at:** Runs well on ordinary laptops without a GPU; small download.
- **Weak at:** Mixed licence signals between repo and model card; last push April 2025.
- **What people say:** Users on the GitHub tracker express thanks for the open-source release and ask for a donation link. Most reports are setup trouble: the Windows exe failing at launch with an OpenSSL error, an onnxruntime DLL load failure, and confusion over running it on a Mac. One user found the released ONNX decoder inputs did not match the GUI code, and said that after patching the inputs it ran nearly twice as slow as the packaged exe with higher CPU use. Another asked how to train it to cover Japanese, Korean and other scripts.
- **Links:** [Hugging Face](https://huggingface.co/MixTex/ZhEn-Latex-OCR) · [Repo](https://github.com/RQLuo/MixTeX-Latex-OCR)
- **Discussion:** [1](https://github.com/RQLuo/MixTeX-Latex-OCR/issues/10) · [2](https://github.com/RQLuo/MixTeX-Latex-OCR/issues/20) · [3](https://github.com/RQLuo/MixTeX-Latex-OCR/issues/13) · [4](https://github.com/RQLuo/MixTeX-Latex-OCR/issues/30) · [5](https://github.com/RQLuo/MixTeX-Latex-OCR/issues/3) · [6](https://github.com/RQLuo/MixTeX-Latex-OCR/issues/8)
- **Popularity:** 1,635 GitHub stars · 34 Hugging Face likes · 234 recent downloads · licence on record: apache-2.0

### Pix2Text (MFR and MFD)

**library** · by community (breezedeus) · small to mid-size ONNX models params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2022 · active

- **What it does:** Python tool with small models for page layout, table recognition, formula detection and formula recognition (pix2text-mfr and mfr-1.5), outputting Markdown with LaTeX; an open alternative to Mathpix and SimpleTex.
- **Good at:** All-in-one small toolbox with ONNX models and bilingual support; version 1.1.7 released August 2026.
- **Weak at:** Quality below the biggest VLM parsers; Chinese-first docs.
- **What people say:** The Show HN for an open LaTeX OCR alternative to Mathpix and SimpleTex drew little discussion; no deeper thread read.
- **Links:** [Hugging Face](https://huggingface.co/breezedeus/pix2text-mfr-1.5) · [Repo](https://github.com/breezedeus/Pix2Text)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45901784)
- **Popularity:** 3,294 GitHub stars · 4 Hugging Face likes · 6,377 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “The resulting MFR model can be used to convert images of mathematical formulas into LaTeX text representation.” [source](https://huggingface.co/breezedeus/pix2text-mfr-1.5)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Purpose: This model is a mathematical formula recognition model, capable of converting input images of mathematical formulas into LaTeX text representation.” “It is capable of recognizing not only pure formula images but also mixed images containing text.” [source](https://huggingface.co/breezedeus/pix2text-mfr-1.5)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Limitation: Since the model is trained on images of mathematical formulas, it may not work when recognizing other types of images.” [source](https://huggingface.co/breezedeus/pix2text-mfr-1.5)
- **Discussions that name it:** [1](https://github.com/breezedeus/Pix2Text/issues/81) · [2](https://github.com/breezedeus/Pix2Text/issues/84) · [3](https://github.com/breezedeus/Pix2Text/issues/158) · [4](https://github.com/breezedeus/Pix2Text/issues/121) · [5](https://github.com/breezedeus/Pix2Text/issues/2)

### PP-FormulaNet (S, M, L and plus)

**neural-model** · by Baidu / PaddlePaddle · about 182M (plus-L); S and M smaller params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** Family of formula recognisers tuned for accuracy versus speed, with plus variants for harder real-world inputs, safetensors and GGUF builds.
- **Good at:** Size ladder from tiny to large in one family; fits PaddleOCR pipelines.
- **Weak at:** Paddle ecosystem; no independent head-to-head found.
- **Research note (no link, unverified):** No forum thread read; it appears as a baseline in small-model papers.
- **Links:** [Hugging Face](https://huggingface.co/PaddlePaddle/PP-FormulaNet_plus-L_safetensors) · [Repo](https://github.com/PaddlePaddle/PaddleOCR)
- **Popularity:** 93,646 GitHub stars · 1 Hugging Face likes · 1,757 recent downloads · licence on record: apache-2.0

### Small VLM LaTeX-OCR fine-tunes (Qwen3.5 0.8B to 4B, Qwen3-VL 2B)

**neural-model** · by community · 0.8B to 4B params · needs about 1 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: mostly Apache-2.0 · released 2025-11 · active

- **What it does:** Many small fine-tunes of general VLMs on the LaTeX-OCR dataset with GGUF builds, giving a llama.cpp-runnable formula reader.
- **Good at:** Runs on the same runtime as a person's other local VLMs.
- **Weak at:** Quality varies by fine-tune; cards are thin.
- **Research note (no link, unverified):** No forum thread read; they are frequent on the Hub but rarely evaluated.
- **Links:** [Hugging Face](https://huggingface.co/EmogheneAkpomedaye/Qwen3.5-0.8B-latex-ocr-v0.1-GGUF)
- **Family** (as declared on Hugging Face): fine-tuned from [unsloth/Qwen3.5-0.8B](https://huggingface.co/unsloth/Qwen3.5-0.8B)
- **Popularity:** 116 recent downloads · licence on record: apache-2.0

### Texo

**neural-model** · by Sicheng Mao · 20M params · needs about 0.2 GB of memory (estimate) · runs on cpu, browser · licence: unknown (paper only seen) · released 2026-02 · active

- **What it does:** Research model with an HGNetv2 CNN encoder and a two-layer MBart decoder that reaches the quality of small baselines such as UniMERNet-T and PP-FormulaNet-S at far smaller size, meant for real-time use on consumer hardware and in browsers; a handwritten-formula fine-tune on MathWriting is reported by a third-party project.
- **Good at:** Smallest recogniser found; browser demo.
- **Weak at:** Weights and licence were not confirmed from the paper page; early research status.
- **What people say:** The author describes Texo as a free, open-source alternative to Mathpix or SimpleTex: a roughly 20M-parameter model, distilled and fine-tuned from open-source SOTA models, that runs entirely in the browser after a one-time download of about 80MB. One weekend project reports using Texo (alongside YOLO region detection) to turn formulas and table structures in PDF pages into LaTeX and HTML for a clean reader view.
- **Links:** [Paper](https://arxiv.org/abs/2602.17189)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45780649) · [2](https://news.ycombinator.com/item?id=49060849)

### TexTeller

**neural-model** · by community (OleehyO) · 298M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-02 · maintained

- **What it does:** Image-to-LaTeX model trained on a large formula dataset with a detection step for full pages; version 3 has ONNX and GGUF community conversions.
- **Good at:** High accuracy on printed and mixed Chinese-English formulas for its size, ONNX builds for CPU.
- **Weak at:** About 300M parameters is larger than pix2tex; last code push August 2025.
- **What people say:** The GitHub issues show people trying to train and run TexTeller themselves, and running into trouble. Users report an ONNX startup crash on Windows from a DLL load failure, an NCCL error when training on a single GPU, and relative-import errors in PyCharm. Others ask whether the 80M-sample dataset will be open-sourced and want to import images from the clipboard rather than only from a folder.
- **Links:** [Hugging Face](https://huggingface.co/OleehyO/TexTeller) · [Repo](https://github.com/OleehyO/TexTeller)
- **Discussion:** [1](https://github.com/OleehyO/TexTeller/issues/97) · [2](https://github.com/OleehyO/TexTeller/issues/68) · [3](https://github.com/OleehyO/TexTeller/issues/63) · [4](https://github.com/OleehyO/TexTeller/issues/89) · [5](https://github.com/OleehyO/TexTeller/issues/125)
- **Popularity:** 767 GitHub stars · 46 Hugging Face likes · 44,954 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TexTeller is a ViT-based model designed for end-to-end formula recognition.” [source](https://huggingface.co/OleehyO/TexTeller)
- **Discussions that name it:** [1](https://github.com/OleehyO/TexTeller/issues/106)

### UniMERNet (tiny, small, base)

**neural-model** · by OpenDataLab · about 107M / 202M / 325M params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-04 · maintained

- **What it does:** Universal mathematical expression recogniser trained on a real-world dataset (UniMER-1M) covering printed, screen-captured, scanned and handwritten formulas; the formula model used in MinerU.
- **Good at:** Real-world formulas from photos and scans, three sizes to choose from.
- **Weak at:** Research packaging; last push September 2025.
- **What people say:** The GitHub issues are mostly about the CDM evaluation script rather than the recogniser itself. Several users report CDM returning nan, and one traced it to pdflatex failing because `\mathcolor` was undefined, fixing it by adding `\let\mathcolor\textcolor` to the templates in the cdm module. Others report a formula parsing error on a PDF and ask whether a stronger base model such as Qwen2-VL or Llama-3.2-Vision could improve results.
- **Links:** [Hugging Face](https://huggingface.co/wanderkid/unimernet_base) · [Repo](https://github.com/opendatalab/UniMERNet) · [Paper](https://arxiv.org/pdf/2404.15254)
- **Discussion:** [1](https://github.com/opendatalab/UniMERNet/issues/87) · [2](https://github.com/opendatalab/UniMERNet/issues/71) · [3](https://github.com/opendatalab/UniMERNet/issues/84) · [4](https://github.com/opendatalab/UniMERNet/issues/41) · [5](https://github.com/opendatalab/UniMERNet/issues/51)
- **Popularity:** 517 GitHub stars · 6 Hugging Face likes · 880 recent downloads · licence on record: apache-2.0

### Nougat

**neural-model** · by Meta AI · 247M (small) / 349M (base) params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT code; small weights CC-BY-4.0, base weights CC-BY-NC-4.0 · released 2023-08 · stale

- **What it does:** Academic-document transformer that converts whole scientific page images to Markdown with LaTeX maths and tables, trained on arXiv-style papers.
- **Good at:** Whole-page equations in papers, especially arXiv-like layouts.
- **Weak at:** Hallucination and repetition on non-arXiv pages; last push February 2025; base weights non-commercial.
- **What people say:** HN users say Nougat is best for formulas in papers but that Donut is better for invoices, and one commenter rated surya or nougat best for handwriting.
- **Links:** [Hugging Face](https://huggingface.co/facebook/nougat-small) · [Repo](https://github.com/facebookresearch/nougat) · [Paper](https://arxiv.org/pdf/2308.13418)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41203306) · [2](https://news.ycombinator.com/item?id=46058154)
- **Popularity:** 10,103 GitHub stars · 31 Hugging Face likes · 2,232 recent downloads · licence on record: cc-by-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Nougat is a Donut model trained to transcribe scientific PDFs into an easy-to-use markdown format.” “The model consists of a Swin Transformer as vision encoder, and an mBART model as text decoder.” “The model is trained to autoregressively predict the markdown given only the pixels of the PDF image as input.” [source](https://huggingface.co/facebook/nougat-small)

### pix2tex (LaTeX-OCR)

**neural-model** · by community (Lukas Blecher) · unknown (small ViT encoder with transformer decoder) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021 · stale

- **What it does:** ViT-based model that turns an image of a printed equation into LaTeX, with a desktop GUI and API; ONNX ports exist (RapidLaTeXOCR).
- **Good at:** Easy install, small, widely known and good on clean printed equations.
- **Weak at:** Last code push January 2025; weaker than newer formula models on real-world scans and handwriting.
- **What people say:** The HN launch thread asked about minimum local requirements and compared it to Mathpix, which one user says works very well on its free tier.
- **Links:** [Repo](https://github.com/lukas-blecher/LaTeX-OCR)
- **Discussion:** [1](https://news.ycombinator.com/item?id=38126623)
- **Popularity:** 16,642 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The goal of this project is to create a learning based system that takes an image of a math formula and returns corresponding LaTeX code.” “The model consist of a ViT encoder with a ResNet backbone and a Transformer decoder.” [source](https://github.com/lukas-blecher/LaTeX-OCR)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Still it's not perfect and might not be able to handle huge images optimally, so don't zoom in all the way before taking a picture.” [source](https://github.com/lukas-blecher/LaTeX-OCR)
- **Discussions that name it:** [1](https://github.com/lukas-blecher/LaTeX-OCR/issues/147) · [2](https://github.com/lukas-blecher/LaTeX-OCR/issues/67)

### RapidLaTeXOCR

**library** · by RapidAI (community) · n/a (LaTeX-OCR model in ONNX) params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · stale

- **What it does:** ONNX Runtime port of the pix2tex model so equation OCR runs without PyTorch.
- **Good at:** Light install and CPU use.
- **Weak at:** Last push November 2024; tracks the older pix2tex model.
- **Research note (no link, unverified):** No forum thread read.
- **Links:** [Repo](https://github.com/RapidAI/RapidLaTeXOCR)
- **Popularity:** 391 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/RapidAI/RapidLaTeXOCR/issues/29) · [2](https://github.com/RapidAI/RapidLaTeXOCR/issues/20) · [3](https://github.com/RapidAI/RapidLaTeXOCR/issues/1) · [4](https://github.com/RapidAI/RapidLaTeXOCR/issues/6)

## Where to watch

- github.com/opendatalab/UniMERNet
- github.com/breezedeus/Pix2Text
- huggingface.co/PaddlePaddle (PP-FormulaNet)
- Google MathWriting dataset and papers
- arXiv small formula recognition papers like Texo
- OmniDocBench formula leaderboard (read critically)
