# Document image pre-processing (orientation, deskew, dewarp, binarisation)

*Family: [Documents & text](README.md) · 15 entries · maturity: mature · researched 2026-12-02*

Cleans up a page image before OCR by fixing rotation, skew, page curl and perspective, and separating ink from background.

**Uses:** Straightening phone-captured pages; Auto-rotating scanned batches with mixed orientation; Binarising faded archive scans for OCR; Flattening curled book pages

## State of play

Right-angle orientation is solved with tiny classifiers (PP-LCNet at about 7 MB, docTR's MobileNet heads, Tesseract OSD). Fine skew is still usually handled by classical code (projection profiles, Hough, Fourier methods) in libraries like deskew and jdeskew, or by OCRmyPDF and unpaper. Page dewarping has deep options (UVDoc, DocTr, DocScanner, DewarpNet, DvD) next to the classical page_dewarp cubic-sheet fitter. Binarisation is dominated by classical thresholds (Otsu, Sauvola, Wolf) with a few neural historic-document binarisers. Modern VLM OCR models often skip these stages, but they still help older engines and noisy photos.

## What's still missing

No single open model does skew, dewarp and illumination correction jointly with a clear permissive licence; fine-skew deep models are scarce and most pipelines still lean on classical code.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Classical binarisation (Otsu, Sauvola, Wolf) in scikit-image, OpenCV and Leptonica](#classical-binarisation-otsu-sauvola-wolf-in-scikit-image-opencv-and-leptonica) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, browser, mcu | BSD / Apache-2.0 depending on library | maintained |
| [deskew (sbrunner)](#deskew-sbrunner) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [DocTr / DocScanner](#doctr--docscanner) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | no clear licence (GitHub shows NOASSERTION) | maintained |
| [docTR page and crop orientation models](#doctr-page-and-crop-orientation-models) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | active |
| [DvD (generative document dewarping)](#dvd-generative-document-dewarping) | neural-model | ? | ? | nvidia | AGPL-3.0 | active |
| [jdeskew (Adaptive Radial Projection)](#jdeskew-adaptive-radial-projection) | classical-method | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [OCRmyPDF (with unpaper)](#ocrmypdf-with-unpaper) | tool-app | 1 GB | ≤16 GB | cpu | MPL-2.0 | active |
| [PP-LCNet_x1_0_doc_ori](#pp-lcnet_x1_0_doc_ori) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, npu | Apache-2.0 | active |
| [PP-LCNet_x1_0_textline_ori](#pp-lcnet_x1_0_textline_ori) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, npu | Apache-2.0 | active |
| [sbb_binarization](#sbb_binarization) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [ScanTailor Advanced](#scantailor-advanced) | tool-app | 0.5 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [Tesseract OSD (orientation and script detection)](#tesseract-osd-orientation-and-script-detection) | classical-method | 0.2 GB | ≤16 GB | cpu, phone, browser | Apache-2.0 | maintained |
| [UVDoc](#uvdoc) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [DewarpNet](#dewarpnet) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [page_dewarp](#page_dewarp) | classical-method | 0.5 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### Classical binarisation (Otsu, Sauvola, Wolf) in scikit-image, OpenCV and Leptonica

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: BSD / Apache-2.0 depending on library · released 1979-2000s · maintained

- **What it does:** Global (Otsu) and local-adaptive (Sauvola, Wolf, Niblack) thresholding turns a grey page into black and white, available in scikit-image, OpenCV and Leptonica (which Tesseract uses).
- **Good at:** Instant, no model download; adequate for most clean scans.
- **Weak at:** Breaks on uneven lighting, bleed-through and very faded ink.
- **Research note (no link, unverified):** Still the first thing most OCR guides recommend before trying neural cleaners.
- **Links:** [Repo](https://github.com/scikit-image/scikit-image) · [Home](https://github.com/DanBloomberg/leptonica)
- **Popularity:** 6,645 GitHub stars

### deskew (sbrunner)

**library** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019-04 · active

- **What it does:** Python library that estimates the skew angle of a scanned document with a Hough-line approach and rotates it back.
- **Good at:** Fast, dependency-light fine deskew for clean scans.
- **Weak at:** Struggles with photos, heavy noise and pages dominated by images.
- **What people say:** Users report it straightens skewed scans but does not fix a 90-degree rotation, where text can end up running the wrong way. It is often paired with unpaper as a standard clean-up step before OCR.
- **Links:** [Repo](https://github.com/sbrunner/deskew)
- **Discussion:** [1](https://github.com/sbrunner/deskew/issues/9) · [2](https://news.ycombinator.com/item?id=9776143)
- **Popularity:** 530 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/sbrunner/deskew/pull/716)

### DocTr / DocScanner

**neural-model** · by University of Science and Technology of China (fh2019ustc) · tens of millions params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: no clear licence (GitHub shows NOASSERTION) · released 2021-10 · maintained

- **What it does:** Transformer-based (DocTr) and progressive-refinement (DocScanner) document rectification models, with a companion illumination-correction network.
- **Good at:** Strong research baselines for geometric unwarping and shadow removal.
- **Weak at:** No explicit licence in the repos; research code, not packaged for production.
- **What people say:** Users ask for the training code, report that the inference script calls .cuda() and fails on CPU-only PyTorch installs, and find that outputs from the released model do not match the results shipped alongside it. Reproducing the illumination-correction training also raises dataset questions.
- **Links:** [Repo](https://github.com/fh2019ustc/DocTr)
- **Discussion:** [1](https://github.com/fh2019ustc/DocTr/issues/14) · [2](https://github.com/fh2019ustc/DocTr/issues/25) · [3](https://github.com/fh2019ustc/DocTr/issues/16) · [4](https://github.com/fh2019ustc/DocTr/issues/18) · [5](https://github.com/fh2019ustc/DocTr/issues/9)
- **Popularity:** 448 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “DocTr consists of two main components: a geometric unwarping transformer (GeoTr) and an illumination correction transformer (IllTr).” [source](https://github.com/fh2019ustc/DocTr)

### docTR page and crop orientation models

**neural-model** · by Mindee · MobileNetV3-small head params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2023 · active

- **What it does:** docTR ships MobileNetV3-small classifiers that detect page orientation (0/90/180/270) and crop orientation; ONNX (OnnxTR) builds and Arabic fine-tunes exist on the Hub.
- **Good at:** Small and easy to enable inside docTR's OCR predictor; ONNX variants run without a deep-learning framework.
- **Weak at:** Coarse right-angle orientation only.
- **What people say:** A contributor added a rotate_page function that tracks page-level angles for docTR, kept disabled by default. The thread concerns that one orientation feature, not the classifier models themselves.
- **Links:** [Hugging Face](https://huggingface.co/Felix92/onnxtr-mobilenet-v3-small-page-orientation) · [Repo](https://github.com/mindee/doctr)
- **Discussion:** [1](https://github.com/mindee/doctr/pull/488)
- **Popularity:** 6,447 GitHub stars · 1 Hugging Face likes · 378 recent downloads · licence on record: apache-2.0

### DvD (generative document dewarping)

**neural-model** · by Hanquan Sanren et al. · not stated params · memory need unknown · runs on nvidia · licence: AGPL-3.0 · released 2025 · active

- **What it does:** SIGGRAPH Asia 2025 method that uses a generative approach to dewarping with a released implementation.
- **Good at:** Recent research approach aimed at harder distortions.
- **Weak at:** Small community (about 37 stars) and AGPL licence.
- **Research note (no link, unverified):** No practitioner discussion found.
- **Links:** [Repo](https://github.com/hanquansanren/DvD)
- **Popularity:** 37 GitHub stars · licence on record: AGPL-3.0

### jdeskew (Adaptive Radial Projection)

**classical-method** · by Pham Quang Luan et al. · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021-10 · maintained

- **What it does:** Skew estimation using adaptive radial projection on the Fourier magnitude spectrum, from an ICIP 2022 paper; pip-installable.
- **Good at:** Skew estimation over a wide angle range without training.
- **Weak at:** Best on text-dense pages; no unwarping.
- **What people say:** The main contributor activity on record is a pull request adding type hints and speeding up the radial projection code.
- **Links:** [Repo](https://github.com/phamquiluan/jdeskew)
- **Discussion:** [1](https://github.com/phamquiluan/jdeskew/pull/27)
- **Popularity:** 172 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/phamquiluan/jdeskew/issues/20) · [2](https://github.com/phamquiluan/jdeskew/issues/15)

### OCRmyPDF (with unpaper)

**tool-app** · by James Barlow and contributors · needs about 1 GB of memory (estimate) · runs on cpu · licence: MPL-2.0 · released 2013-12 · active

- **What it does:** Adds a text layer to scanned PDFs and offers automatic rotation (via Tesseract OSD), deskew and optional unpaper clean-up before OCR.
- **Good at:** One command that wires orientation, deskew and OCR together for whole archives.
- **Weak at:** Page-level pre-processing is coarse; no neural dewarping.
- **What people say:** Practitioners use it with Tesseract to add a searchable text layer to scanned PDFs, and note that it replaces image-only pages with text layers. Some users look for alternatives that run well on consumer hardware without heavy customization, and one reported good local results with an Apple OCR plugin on macOS 13 or later. A feature request asks for much smaller output files by trading away image quality.
- **Links:** [Repo](https://github.com/ocrmypdf/OCRmyPDF)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47577356) · [2](https://news.ycombinator.com/item?id=46046731) · [3](https://news.ycombinator.com/item?id=46041979) · [4](https://github.com/ocrmypdf/OCRmyPDF/issues/541)
- **Popularity:** 35,460 GitHub stars · licence on record: MPL-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OCRmyPDF adds an OCR text layer to scanned PDF files, allowing them to be searched or copy-pasted.” [source](https://github.com/ocrmypdf/OCRmyPDF)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49298573)

### PP-LCNet_x1_0_doc_ori

**neural-model** · by PaddlePaddle (Baidu) · about 7 MB model params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** Classifies a whole document image into 0, 90, 180 or 270 degrees so it can be rotated upright before OCR. Used as the first step of PaddleOCR's doc_preprocessor pipeline.
- **Good at:** Tiny and fast; drop-in for scans and ID photos with mixed orientation.
- **Weak at:** Only four right-angle classes; does not estimate arbitrary skew. The card says a single model is limited and the pipeline handles harder cases.
- **Research note (no link, unverified):** Widely downloaded because it is the default orientation stage in PaddleOCR 3.x; no complaints found in this sweep.
- **Links:** [Hugging Face](https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_doc_ori) · [Repo](https://github.com/PaddlePaddle/PaddleOCR)
- **Popularity:** 93,646 GitHub stars · 24 Hugging Face likes · 314,672 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The Document Image Orientation Classification Module is primarily designed to distinguish the orientation of document images and correct them through post-processing.” “A document image classification model based on PP-LCNet_x1_0, with four categories: 0°, 90°, 180°, and 270°.” “The Document Image Preprocessing Pipeline integrates two key functions: document orientation classification and geometric distortion correction.” [source](https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_doc_ori)

### PP-LCNet_x1_0_textline_ori

**neural-model** · by PaddlePaddle (Baidu) · small CNN params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** Tells whether a cropped text line is upright or upside down (0 or 180 degrees) so recognition runs the right way round.
- **Good at:** Fixing flipped lines after text detection; very cheap.
- **Weak at:** Line-level only; does not handle vertical text beyond what it was trained for.
- **Research note (no link, unverified):** Part of the standard PP-OCR pipeline; little separate discussion.
- **Links:** [Hugging Face](https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_textline_ori) · [Repo](https://github.com/PaddlePaddle/PaddleOCR)
- **Popularity:** 93,646 GitHub stars · 8 Hugging Face likes · 101,766 recent downloads · licence on record: apache-2.0

### sbb_binarization

**neural-model** · by Staatsbibliothek zu Berlin (qurator-spk) · small U-Net-style CNN params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2019-12 · maintained

- **What it does:** Pixel-wise neural binarisation of document images, developed for historical prints and used in the OCR-D toolchain.
- **Good at:** Faded, stained or show-through historical pages where thresholds fail.
- **Weak at:** Slower than classical thresholding; trained for historical material.
- **What people say:** Users report the sbb_binarize command failing on image input with unhelpful errors, and a published model archive containing a stray __MACOSX folder that breaks the OCR-D wrapper. Maintainers pinned library versions because newer releases could not load the serialized h5 models.
- **Links:** [Repo](https://github.com/qurator-spk/sbb_binarization)
- **Discussion:** [1](https://github.com/qurator-spk/sbb_binarization/issues/30) · [2](https://github.com/qurator-spk/sbb_binarization/issues/55) · [3](https://github.com/qurator-spk/sbb_binarization/pull/44)
- **Popularity:** 80 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/qurator-spk/sbb_binarization/pull/59) · [2](https://github.com/qurator-spk/sbb_binarization/pull/70)

### ScanTailor Advanced

**tool-app** · by community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2022-02 · maintained

- **What it does:** Desktop tool for interactive batch post-processing of scans: deskew, margin cropping, dewarping and binarisation.
- **Good at:** Human-in-the-loop clean-up of book scans before OCR.
- **Weak at:** Manual and not scriptable at scale.
- **What people say:** Often recommended as the tool for interactive deskew, unwarping and margin cleanup of book scans, and the maintained fork is the one people name. Some run the Linux build on macOS through Docker and XQuartz, and an open pull request adds a manual and automatic oblique deskew option.
- **Links:** [Repo](https://github.com/ScanTailor-Advanced/scantailor-advanced)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47565740) · [2](https://news.ycombinator.com/item?id=35507506) · [3](https://news.ycombinator.com/item?id=30810548) · [4](https://github.com/ScanTailor-Advanced/scantailor-advanced/pull/110)
- **Popularity:** 361 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ScanTailor is an interactive post-processing tool for scanned pages.” [source](https://github.com/ScanTailor-Advanced/scantailor-advanced)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41590769) · [2](https://news.ycombinator.com/item?id=36103201)

### Tesseract OSD (orientation and script detection)

**classical-method** · by Tesseract OCR community · needs about 0.2 GB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 · released 2006 · maintained

- **What it does:** Tesseract's page segmentation mode 0 estimates page rotation and writing script from a page image using the osd traineddata file.
- **Good at:** Already installed with most OCR stacks; OCRmyPDF uses it for auto-rotation.
- **Weak at:** Needs enough text on the page; unreliable on sparse pages, forms or tables.
- **Research note (no link, unverified):** The common first answer for rotating scans, with the usual caveat that it fails on pages with little text.
- **Links:** [Repo](https://github.com/tesseract-ocr/tesseract) · [Home](https://github.com/tesseract-ocr/tessdoc)
- **Popularity:** 77,771 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=26522743) · [2](https://news.ycombinator.com/item?id=41588624) · [3](https://news.ycombinator.com/item?id=9776155)

### UVDoc

**neural-model** · by PaddlePaddle (Baidu), method from the UVDoc paper · small CNN params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** Document unwarping model that corrects curl, perspective and distortion so text lines become straight. Available through PaddleOCR (text_image_unwarping), as ONNX and as safetensors, and enabled in PP-StructureV3 with use_doc_unwarping.
- **Good at:** Flattening phone photos and curved pages before OCR; ONNX and GGUF ports make it easy to embed.
- **Weak at:** Can blur or distort text if applied to already flat pages; output quality still depends on input resolution.
- **Research note (no link, unverified):** Downloaded hundreds of thousands of times because PaddleOCR pulls it automatically; the card reports only one error figure on the DocUNet set.
- **Links:** [Hugging Face](https://huggingface.co/PaddlePaddle/UVDoc) · [Repo](https://github.com/PaddlePaddle/PaddleOCR)
- **Popularity:** 93,646 GitHub stars · 14 Hugging Face likes · 434,498 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50720906)

### DewarpNet

**neural-model** · by Stony Brook CVLab · tens of millions params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2019-10 · stale

- **What it does:** Single-image document unwarping using stacked 3D and 2D regression networks, with the Doc3D synthetic training dataset.
- **Good at:** Established method with permissive code licence and a public dataset.
- **Weak at:** Superseded by later rectification models; little maintenance.
- **Research note (no link, unverified):** Mostly cited as the origin of Doc3D data and a historical baseline.
- **Links:** [Repo](https://github.com/cvlab-stonybrook/DewarpNet)
- **Popularity:** 629 GitHub stars · licence on record: MIT

### page_dewarp

**classical-method** · by Matt Zucker · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2016-08 · stale

- **What it does:** Fits a cubic-sheet model to detected text lines and optimises it to flatten a photographed page, with no neural network.
- **Good at:** Good results on text-heavy book pages and handwritten notes with no GPU.
- **Weak at:** Fails when text lines are sparse or the page has large figures; slow optimisation and manual tuning.
- **Research note (no link, unverified):** A well-known no-training answer to the dewarping question, though the repo has not seen a recent release.
- **Links:** [Repo](https://github.com/mzucker/page_dewarp)
- **Popularity:** 1,533 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=23272710) · [2](https://github.com/mzucker/page_dewarp/issues/11) · [3](https://github.com/mzucker/page_dewarp/issues/22) · [4](https://github.com/mzucker/page_dewarp/issues/21) · [5](https://github.com/mzucker/page_dewarp/pull/20)

## Where to watch

- PaddlePaddle / PaddleOCR (doc_preprocessor)
- mindee/doctr
- OCR-D project
- Hugging Face tags: image-classification + document orientation
