# Scene text detection and recognition

*Family: [Vision](README.md) · 10 entries · maturity: mature · researched 2026-12-02*

Finds and reads text in natural photos such as street signs, shop fronts, product packaging and licence plates, not just clean scanned pages.

**Uses:** Reading signs and packaging for search or accessibility; Indexing street imagery; Retail shelf and label capture; Reading text on phones or Raspberry Pi cameras; Preprocessing for translation

## State of play

PaddleOCR (Apache-2.0) is the most active open stack, with PP-OCRv5 and a newer PP-OCRv6 family at 1.5M, 7.7M and 34.5M parameters, ONNX/OpenVINO export, and a browser SDK. RapidOCR packages those models for ONNX Runtime on CPU, and EasyOCR (CRAFT plus CRNN) remains the beginner default although its last release was 2024. Research models such as PARSeq, SVTRv2 (OpenOCR), CLIP4STR and docTR's architectures give higher accuracy on hard in-the-wild text but are less packaged. Tesseract is classic and works on clean text, not on cluttered scenes. Open problems are curved and artistic text, low-resource scripts, and end-to-end text spotting (OpenOCR lists detection and spotting as TODO).

## What's still missing

No compact open end-to-end text spotter that is as easy to install as EasyOCR but maintained and accurate on curved scene text; VLM-based OCR (Qwen3-VL and PaddleOCR-VL) is not yet compared fairly against these small models.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CLIP4STR](#clip4str) | neural-model | 3 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [docTR](#doctr) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [OpenOCR (SVTRv2)](#openocr-svtrv2) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [PaddleOCR (PP-OCRv5 / PP-OCRv6)](#paddleocr-pp-ocrv5--pp-ocrv6) | library | 1 GB | ≤16 GB | cpu, nvidia, browser, npu, phone | Apache-2.0 | active |
| [PARSeq](#parseq) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [RapidOCR](#rapidocr) | library | 0.5 GB | ≤16 GB | cpu, nvidia, phone, browser | Apache-2.0 (models derived from PaddleOCR, also Apache-2.0) | active |
| [Tesseract](#tesseract) | library | 0.3 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [CRAFT](#craft) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [DBNet / DBNet++](#dbnet--dbnet) | neural-model | 1 GB | ≤16 GB | nvidia | not shown on the repo page read | stale |
| [EasyOCR](#easyocr) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |

## Entries

### CLIP4STR

**neural-model** · by community re-implementation (VamosC) · CLIP ViT-B/16, L/14 and OpenCLIP ViT-H backbones params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** Scene text recogniser using a pretrained vision-language model with a visual branch and a cross-modal refine branch.
- **Good at:** Hard occluded and artistic text where CLIP knowledge helps.
- **Weak at:** Training assumes 8 GPUs; recognition only.
- **What people say:** A user reported an error when running CLIP4STR inference with a released checkpoint through the provided read script.
- **Links:** [Repo](https://github.com/VamosC/CLIP4STR)
- **Discussion:** [1](https://github.com/VamosC/CLIP4STR/issues/10)
- **Popularity:** 154 GitHub stars · licence on record: Apache-2.0

### docTR

**library** · by Mindee · mix (DBNet, LinkNet, FAST detectors; CRNN, SAR, MASTER, ViTSTR, PARSeq, VIPTR recognisers) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2021 · active

- **What it does:** Two-stage OCR library with swappable detection and recognition architectures, with a Hugging Face demo.
- **Good at:** Choosing architectures freely; clean Python API.
- **Weak at:** Needs Python 3.11 or later; aimed more at documents than street scenes.
- **What people say:** Users ask how to recognise text in PDFs rotated at arbitrary angles, since the library only handles upright text well. One thread reports a DLL load failure for onnx_cpp2py_export on Windows.
- **Links:** [Repo](https://github.com/mindee/doctr)
- **Discussion:** [1](https://stackoverflow.com/questions/76702297) · [2](https://stackoverflow.com/questions/78996950)
- **Popularity:** 6,447 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “End-to-End OCR is achieved in docTR using a two-stage approach: text detection (localizing words), then text recognition (identify all characters in the word).” [source](https://github.com/mindee/doctr)

### OpenOCR (SVTRv2)

**neural-model** · by FVL Lab, Fudan University · UniRec-0.1B is 0.1B; SVTRv2 size not stated params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024 · active

- **What it does:** Open toolkit with scene-text recognisers such as SVTRv2 (CTC) trained on real-world data, plus ONNX export and server and mobile OCR variants.
- **Good at:** Reading in-the-wild text; one of the deepest reproductions list for scene text recognition.
- **Weak at:** Detection and spotting are TODO; accuracy claims are self-reported.
- **What people say:** A user training the SVTRv2 recogniser config reports running out of GPU memory, or training stopping, once they change the rec_svtrv2_ch.yml settings, while the ResNet34 version trains without problems.
- **Links:** [Repo](https://github.com/Topdu/OpenOCR)
- **Discussion:** [1](https://github.com/Topdu/OpenOCR/issues/23)
- **Popularity:** 1,504 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It focuses on 「General-OCR」 tasks, including Text Detection and Recognition, Formula and Table Recognition, as well as Document Parsing and Understanding.” [source](https://github.com/Topdu/OpenOCR)

### PaddleOCR (PP-OCRv5 / PP-OCRv6)

**library** · by Baidu PaddlePaddle · PP-OCRv6 tiers 1.5M / 7.7M / 34.5M; v5 multilingual recogniser about 2M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, browser, npu, phone · licence: Apache-2.0 · released 2020 · active

- **What it does:** Full OCR toolkit with detection plus recognition, scene-text-capable models for 100+ languages, and ONNX, OpenVINO and TensorRT export; also bigger PaddleOCR-VL document models.
- **Good at:** Small fast models that handle IDs, street views and industrial text on CPU; the most actively maintained.
- **Weak at:** PaddlePaddle dependency; recent issues mention silent network calls with no offline flag, and VL model repetition.
- **What people say:** Issue themes: Python 3.14 wheels, dependency CVE pinning, no offline mode for air-gapped use, and PaddleOCR-VL output looping until the token limit.
- **Links:** [Repo](https://github.com/PaddlePaddle/PaddleOCR)
- **Discussion:** [1](https://github.com/PaddlePaddle/PaddleOCR/issues)
- **Popularity:** 93,646 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50711882) · [2](https://news.ycombinator.com/item?id=50711685) · [3](https://news.ycombinator.com/item?id=49956215)

### PARSeq

**neural-model** · by Darwin Bautista · 23.8M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2022-07 · maintained

- **What it does:** Scene text recogniser using a permuted-language-model transformer that can decode autoregressively, in parallel, and with refinement.
- **Good at:** Accurate reading of cropped word images with torch.hub loading; small and fast.
- **Weak at:** Recognition only (needs a detector); examples show character slips on hard crops.
- **What people say:** A GitHub user asked whether the PARSeq model can be exported to ONNX, which suggests interest in deploying it outside PyTorch.
- **Links:** [Repo](https://github.com/baudm/parseq)
- **Discussion:** [1](https://github.com/baudm/parseq/issues/12)
- **Popularity:** 750 GitHub stars · licence on record: Apache-2.0

### RapidOCR

**library** · by RapidAI (community) · PaddleOCR models converted to ONNX params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, phone, browser · licence: Apache-2.0 (models derived from PaddleOCR, also Apache-2.0) · released 2021 · active

- **What it does:** Runs PaddleOCR-derived detection and recognition through ONNX Runtime, OpenVINO or MNN so no PaddlePaddle install is needed.
- **Good at:** pip install and run on CPU; also has Android, iOS, C++ and .NET ports.
- **Weak at:** Main docs are in Chinese; model licensing follows upstream.
- **Research note (no link, unverified):** About 8.7k stars.
- **Links:** [Repo](https://github.com/RapidAI/RapidOCR)
- **Popularity:** 8,696 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49429823) · [2](https://news.ycombinator.com/item?id=46333378)

### Tesseract

**library** · by Tesseract OCR community (originally HP, then Google) · LSTM line recogniser (sizes vary by language pack) params · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2006 · maintained

- **What it does:** Classic OCR engine with an LSTM recogniser for 100+ languages; line-based and best with clean, well-lit text.
- **Good at:** Ubiquitous and light; good on scans and screenshots.
- **Weak at:** The project does not address natural scenes; clutter, curved text and perspective need preprocessing.
- **What people say:** One thread asks which image-processing steps improve Tesseract accuracy on pixelated, fax-like scans. A Gaussian blur gave only a small gain.
- **Links:** [Repo](https://github.com/tesseract-ocr/tesseract)
- **Discussion:** [1](https://stackoverflow.com/questions/9480013)
- **Popularity:** 77,771 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9828789) · [2](https://news.ycombinator.com/item?id=9782832) · [3](https://news.ycombinator.com/item?id=9813402)

### CRAFT

**neural-model** · by Naver Clova · unknown params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2019-06 · stale

- **What it does:** Detector that finds text by scoring character regions and the links between them, handling curved and irregular text.
- **Good at:** Robust text localisation in photos; the detector inside EasyOCR.
- **Weak at:** No training code in the repo; old PyTorch minimums; weights on Google Drive.
- **Research note (no link, unverified):** 97 issues on the repo page.
- **Links:** [Repo](https://github.com/clovaai/CRAFT-pytorch)
- **Popularity:** 3,410 GitHub stars · licence on record: MIT

### DBNet / DBNet++

**neural-model** · by Minghui Liao et al. · ResNet18 and ResNet50 backbones params · needs about 1 GB of memory (estimate) · runs on nvidia · licence: not shown on the repo page read · released 2020 · stale

- **What it does:** Real-time arbitrary-shape text detector using differentiable binarisation; the basis of PaddleOCR's and docTR's detectors.
- **Good at:** Fast detection of curved text.
- **Weak at:** Needs a deformable conv build with old CUDA and PyTorch 1.2; box threshold must be tuned per dataset.
- **Research note (no link, unverified):** 198 open issues.
- **Links:** [Repo](https://github.com/MhLiao/DB)
- **Popularity:** 2,271 GitHub stars

### EasyOCR

**library** · by Jaided AI · CRAFT detector plus CRNN recogniser params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2020 · stale

- **What it does:** Beginner-friendly OCR library for 80+ languages using the CRAFT detector and CRNN recognisers.
- **Good at:** Three lines of Python for decent reading of signs and photos in many languages.
- **Weak at:** Last release 1.7.2 in Sept 2024; handwritten text is still upcoming; some language pairs cannot be loaded together.
- **What people say:** Open issues include users asking whether the repo is dead and whether maintainers are active, plus Japanese and Arabic accuracy problems and requests for ONNX export. The maintainers say issues older than six months are auto-closed.
- **Links:** [Repo](https://github.com/JaidedAI/EasyOCR)
- **Discussion:** [1](https://github.com/JaidedAI/EasyOCR/issues)
- **Popularity:** 30,189 GitHub stars · licence on record: Apache-2.0

## Where to watch

- github.com/PaddlePaddle/PaddleOCR
- github.com/Topdu/OpenOCR
- r/computervision and r/LocalLLaMA OCR threads
- ICDAR competitions
