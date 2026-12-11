# Classic OCR engines

*Family: [How people use them (app-level categories)](README.md) · 18 entries · maturity: mature · researched 2026-12-02*

Turns images and scans of printed (and sometimes handwritten) text into machine-readable text, using LSTM or CNN recognisers rather than large vision-language models.

**Uses:** Searchable PDFs; Scanning books and invoices; Screenshots and photo text; In-browser and on-device OCR; Historical-document recognition

## State of play

Tesseract with OCRmyPDF remains the default CPU baseline, but practitioners describe it as weak on photos, non-white backgrounds, handwriting, vertical Japanese and small numerals, and heavily dependent on 300 DPI input and preprocessing. PaddleOCR (PP-OCRv5 and the new PP-OCRv6 with 1.5M to 34.5M parameter models) and its ONNX port RapidOCR are the main neural challengers on CPU; EasyOCR, docTR, ocrs and Surya fill other niches; Kraken and Calamari serve historical scripts. OCRopus is archived. OS engines (Apple Vision, Windows.Media.Ocr, Google ML Kit) are praised for quality on their own platforms. Vision-language OCR models are eating the hard cases but need far more memory.

## What's still missing

No classic (non-VLM) engine reads handwriting well; Tesseract has no real photo or scene-text mode; EasyOCR is stale; and there is no neutral CPU speed-and-quality comparison available without benchmark numbers.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Apple Vision text recognition (VNRecognizeTextRequest)](#apple-vision-text-recognition-vnrecognizetextrequest) | library | ? | ? | apple | Apple SDK (proprietary, free with the OS) | active |
| [Calamari](#calamari) | library | 0.5 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | maintained |
| [docTR](#doctr) | library | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Falcon-OCR](#falcon-ocr) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Google ML Kit Text Recognition v2](#google-ml-kit-text-recognition-v2) | library | ? | ? | phone | proprietary Google SDK; terms not stated on the page read | active |
| [GOT-OCR 2.0](#got-ocr-20) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Kraken](#kraken) | library | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [manga-ocr](#manga-ocr) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [OCRmyPDF](#ocrmypdf) | tool-app | 0.3 GB | ≤16 GB | cpu, apple | MPL-2.0 (core), MIT for some non-core, CC-BY-SA-4.0 docs | active |
| [ocrs](#ocrs) | library | 0.1 GB | ≤16 GB | cpu, browser | Apache-2.0 or MIT | active |
| [PaddleOCR (PP-OCRv5 and PP-OCRv6)](#paddleocr-pp-ocrv5-and-pp-ocrv6) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, npu | Apache-2.0 | active |
| [RapidOCR](#rapidocr) | library | 0.1 GB | ≤16 GB | cpu, phone, nvidia | Apache-2.0 (converted models redistributed under the same terms) | active |
| [Surya OCR](#surya-ocr) | neural-model | 4.5 GB | ≤16 GB | nvidia, apple, cpu | code Apache-2.0; model weights under a modified AI Pubs Open RAIL-M licence, free for research, personal use and startups under $5M funding or revenue | active |
| [Tesseract](#tesseract) | library | 0.2 GB | ≤16 GB | cpu | Apache-2.0 (Leptonica is BSD 2-clause) | active |
| [tesseract.js](#tesseractjs) | library | 0.1 GB | ≤16 GB | browser, cpu | Apache-2.0 | active |
| [Windows.Media.Ocr (OcrEngine)](#windowsmediaocr-ocrengine) | library | ? | ? | cpu | Windows API (proprietary, free with the OS) | maintained |
| [EasyOCR](#easyocr) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [OCRopus / OCRopy](#ocropus--ocropy) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | superseded |

## Entries

### Apple Vision text recognition (VNRecognizeTextRequest)

**library** · by Apple · memory need unknown · runs on apple · licence: Apple SDK (proprietary, free with the OS) · released 2019 · active

- **What it does:** On-device OCR in the Vision framework with accurate and fast recognition levels and language correction; powers Live Text and tools like TextSniper; OCRmyPDF has an AppleOCR plugin.
- **Good at:** Described by Hacker News users as the best-quality OCR they had seen on Apple devices.
- **Weak at:** Struggles with vertical Japanese and does not readily expose bounding rectangles; Apple platforms only. The research read the Hacker News thread, not Apple's page body.
- **What people say:** Hacker News users praised Apple Live Text and said newer Apple OS releases handle photos automatically.
- **Links:** [Home](https://developer.apple.com/documentation/vision/recognizing-text-in-images)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41203306) · [2](https://news.ycombinator.com/item?id=27876383)

### Calamari

**library** · by community (Calamari-OCR) · line-based recogniser built on OCRopy and Kraken ideas params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2017 · maintained

- **What it does:** Line-based automatic text recognition engine with a command-line interface and pretrained models in separate repositories.
- **Good at:** Trainable for historical prints.
- **Weak at:** GPL; small community.
- **What people say:** A user who finished training found it unclear how to turn the saved checkpoints into a usable model and asked for more detailed documentation.
- **Links:** [Repo](https://github.com/Calamari-OCR/calamari)
- **Discussion:** [1](https://github.com/Calamari-OCR/calamari/issues/215)
- **Popularity:** 1,205 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/Calamari-OCR/calamari/issues/3)

### docTR

**library** · by Mindee, now t2k GmbH · detection (DBNet, LinkNet, FAST), recognition (CRNN, SAR, MASTER, ViTSTR, PARSeq, VIPTR), plus layout, table and formula models params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021 · active

- **What it does:** PyTorch OCR library with swappable detection and recognition models and newer layout analysis, table structure and formula recognition.
- **Good at:** Modular, trainable, documented.
- **Weak at:** Needs Python 3.11 or newer; language coverage not stated on the README.
- **What people say:** A pull request adds a rotate_page function for page-level orientation, disabled by default in the predictor.
- **Links:** [Repo](https://github.com/mindee/doctr)
- **Discussion:** [1](https://github.com/mindee/doctr/pull/488)
- **Popularity:** 6,447 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “End-to-End OCR is achieved in docTR using a two-stage approach: text detection (localizing words), then text recognition (identify all characters in the word).” [source](https://github.com/mindee/doctr)

### Falcon-OCR

**neural-model** · by TII (tiiuae) · 0.27B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Very small vision-language OCR and document-understanding model that loads through Transformers with custom code.
- **Good at:** Small enough for CPU or edge GPUs.
- **Weak at:** New and thinly documented; the research read only the Hub card.
- **What people say:** Users ask whether the Arabic variant can be run on premises under its license, and ask for fine-tuning scripts, which the maintainers say are coming. One thread from a PaddleOCR researcher asks the project to credit the PP-DocLayoutV3 layout model it builds on.
- **Links:** [Hugging Face](https://huggingface.co/tiiuae/Falcon-OCR)
- **Discussion:** [1](https://huggingface.co/tiiuae/Falcon-OCR/discussions/17) · [2](https://huggingface.co/tiiuae/Falcon-OCR/discussions/10) · [3](https://huggingface.co/tiiuae/Falcon-OCR/discussions/11)
- **Popularity:** 180 Hugging Face likes · 5,250 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Falcon OCR is a 270M parameter early-fusion vision-language model for document OCR.” “Falcon OCR takes a different approach: a single Transformer processes image patches and text tokens in a shared parameter space from the first layer, using a hybrid attention mask where image tokens attend bidirectionally and text tokens decode causally conditioned on the image.” [source](https://huggingface.co/tiiuae/Falcon-OCR)

### Google ML Kit Text Recognition v2

**library** · by Google · memory need unknown · runs on phone · licence: proprietary Google SDK; terms not stated on the page read · released 2021 · active

- **What it does:** On-device Android and iOS text recognition for Chinese, Devanagari, Japanese, Korean and Latin scripts in real time.
- **Good at:** Real-time camera OCR on phones.
- **Weak at:** Closed SDK; the research could not confirm bundled versus downloaded model from the page.
- **What people say:** A Hacker News commenter noted Firefox ScreenshotGo on Android used Google ML Kit.
- **Links:** [Home](https://developers.google.com/ml-kit/vision/text-recognition/v2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=27876383)

### GOT-OCR 2.0

**neural-model** · by StepFun · 0.72B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-09 · maintained

- **What it does:** Unified end-to-end OCR 2.0 model that reads documents, sheet music, formulas and charts into text or formatted output.
- **Good at:** One small model for plain text, formulas and tables.
- **Weak at:** Older; newer 0.2-3B document VLMs have overtaken it for layout work.
- **Research note (no link, unverified):** Listing and model card only.
- **Links:** [Hugging Face](https://huggingface.co/stepfun-ai/GOT-OCR2_0)
- **Popularity:** 1,563 Hugging Face likes · 115,318 recent downloads · licence on record: apache-2.0

### Kraken

**library** · by community (mittagessen) · trainable layout and line recognisers params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2015 · active

- **What it does:** Turn-key OCR for historical and non-Latin scripts with trainable layout analysis, right-to-left and top-to-bottom support and ALTO, PageXML and hOCR output.
- **Good at:** Manuscripts and minority scripts where Tesseract has no model.
- **Weak at:** Linux and macOS with Python 3.10 to 3.13; research-oriented.
- **What people say:** A user reported that dev-set training scores dropped after moving between Kraken versions, which they traced to dependency changes.
- **Links:** [Repo](https://github.com/mittagessen/kraken)
- **Discussion:** [1](https://github.com/mittagessen/kraken/issues/421)
- **Popularity:** 1,121 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/mittagessen/kraken/pull/555)

### manga-ocr

**neural-model** · by community (kha-white) · n/a (vision-encoder-decoder) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022-03 · maintained

- **What it does:** Japanese text recognition trained on manga109s that copes with vertical text, furigana and stylised comic fonts; widely used in manga-reading and language-learning clipboard tools.
- **Good at:** Manga and comic Japanese, which general OCR handles badly.
- **Weak at:** Japanese only; not for plain documents.
- **What people say:** One user reports using it for Japanese OCR alongside the Cutlet library for romaji conversion in a study workflow.
- **Links:** [Hugging Face](https://huggingface.co/kha-white/manga-ocr-base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45182532)
- **Popularity:** 187 Hugging Face likes · 240,868 recent downloads · licence on record: apache-2.0

### OCRmyPDF

**tool-app** · by community (James Barlow) · n/a (wraps Tesseract; plugins for EasyOCR, PaddleOCR and Apple Vision) params · needs about 0.3 GB of memory (estimate) · runs on cpu, apple · licence: MPL-2.0 (core), MIT for some non-core, CC-BY-SA-4.0 docs · released 2014 · active

- **What it does:** Command-line tool that adds an invisible OCR text layer to scanned PDFs, producing searchable PDF/A with deskew, rotate and parallel processing.
- **Good at:** Battle-tested for archives; the OCR engine behind paperless-ngx and Docspell.
- **Weak at:** Needs Ghostscript and Tesseract installed; accuracy bounded by the engine.
- **What people say:** Recommended for adding text layers; a Hacker News commenter noted paperless-ngx can do the OCR integration itself.
- **Links:** [Repo](https://github.com/ocrmypdf/OCRmyPDF)
- **Discussion:** [1](https://news.ycombinator.com/item?id=30868355) · [2](https://news.ycombinator.com/item?id=27876383)
- **Popularity:** 35,460 GitHub stars · licence on record: MPL-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OCRmyPDF adds an OCR text layer to scanned PDF files, allowing them to be searched or copy-pasted.” “OCRmyPDF uses Tesseract for OCR, and relies on its language packs.” [source](https://github.com/ocrmypdf/OCRmyPDF)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Scales properly to handle files with thousands of pages.” [source](https://github.com/ocrmypdf/OCRmyPDF)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49298573) · [2](https://news.ycombinator.com/item?id=47577356) · [3](https://news.ycombinator.com/item?id=9615313)

### ocrs

**library** · by community (Robert Knight) · small ONNX models run by the RTen engine params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 or MIT · released 2024 · active

- **What it does:** Rust library and CLI for OCR with neural nets trained in PyTorch and exported to ONNX; WebAssembly is a stated goal.
- **Good at:** Single static Rust binary, no Python.
- **Weak at:** Early preview that the README says makes more errors than commercial engines.
- **What people say:** A user running ocrs on alphabet-only images got many digit-for-letter errors such as 0 for O, 1 for l and 5 for s, and asked for a character whitelist.
- **Links:** [Repo](https://github.com/robertknight/ocrs)
- **Discussion:** [1](https://github.com/robertknight/ocrs/issues/114)
- **Popularity:** 1,927 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/robertknight/ocrs/issues/211)

### PaddleOCR (PP-OCRv5 and PP-OCRv6)

**neural-model** · by Baidu (PaddlePaddle) · PP-OCRv6 tiny 1.5M, small 7.7M, medium 34.5M; PP-OCRv5 multilingual about 2M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: Apache-2.0 · released 2026-06 (PP-OCRv6) · active

- **What it does:** Detection plus recognition OCR pipeline with a single unified model covering 50 languages (Chinese, English, Japanese and 46 Latin-script languages) in PP-OCRv6 and 109 languages in PP-OCRv5 multilingual; runs via OpenVINO, ONNX Runtime or TensorRT.
- **Good at:** Strong on receipts, menus, photos and Chinese; tiny models; good on CPU with ONNX.
- **Weak at:** Hard to set up in some environments; designed more for receipts than books according to a commenter; PP-OCRv4 detection troubled one user.
- **What people say:** Hacker News users reported better results than Tesseract after custom segmentation and pairing PaddleOCR with an LLM; one found it hard to set up and slow on CPU.
- **Links:** [Repo](https://github.com/PaddlePaddle/PaddleOCR)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41203306) · [2](https://news.ycombinator.com/item?id=27876383)
- **Popularity:** 93,646 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50711882) · [2](https://news.ycombinator.com/item?id=50711685) · [3](https://news.ycombinator.com/item?id=49956215)

### RapidOCR

**library** · by community (RapidAI) · PaddleOCR models converted to ONNX and other formats params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, nvidia · licence: Apache-2.0 (converted models redistributed under the same terms) · released 2021 · active

- **What it does:** Fast offline OCR toolkit that runs PaddleOCR models through ONNX Runtime, OpenVINO, MNN, PaddlePaddle, TensorRT or PyTorch, with Android and iOS folders and ports in C++, Java and C#.
- **Good at:** Easiest way to get PaddleOCR quality without installing PaddlePaddle.
- **Weak at:** Default recognition is Chinese plus English; other languages come from a model list.
- **What people say:** One benchmark found Tesseract more accurate and faster than RapidOCR on clean rendered text, with RapidOCR much weaker on blurred input. Another commenter said RapidOCR was the one Paddle-based setup that worked on their machine. A Docker deployment of its API hit dependency and memory problems.
- **Links:** [Repo](https://github.com/RapidAI/RapidOCR)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49429823) · [2](https://news.ycombinator.com/item?id=46333378) · [3](https://github.com/RapidAI/RapidOCR/issues/223)
- **Popularity:** 8,696 GitHub stars · licence on record: Apache-2.0

### Surya OCR

**neural-model** · by Datalab (Vik Paruchuri) · 689M params · needs about 4.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: code Apache-2.0; model weights under a modified AI Pubs Open RAIL-M licence, free for research, personal use and startups under $5M funding or revenue · released 2023 · active

- **What it does:** Document OCR with layout analysis and reading order, table recognition to HTML and inline LaTeX math across 90+ languages; a GGUF build exists and peak memory on an M4 Max was around 4.3 to 4.8 GB.
- **Good at:** Layout, reading order and tables with a Python package; works on Apple silicon.
- **Weak at:** Weights licence restricts larger commercial use; some languages (Arabic, Bengali) are weaker.
- **What people say:** Its author told a Hacker News thread it benchmarks close to Google Cloud on modern documents with older documents still improving.
- **Links:** [Repo](https://github.com/VikParuchuri/surya)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41203306)
- **Popularity:** 21,638 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41059187) · [2](https://github.com/datalab-to/surya/issues/450)

### Tesseract

**library** · by Tesseract OCR project (originally HP, then Google) · LSTM line recogniser plus legacy engine params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (Leptonica is BSD 2-clause) · released 2021-11 (5.0) · active

- **What it does:** The standard open OCR engine with an LSTM line recogniser (and an optional legacy mode) and more than 100 languages.
- **Good at:** Fast on CPU, reliable on clean 300 DPI scans, huge ecosystem and language data.
- **Weak at:** Photos, coloured backgrounds, handwriting, vertical Japanese, rotated labels; misreads small characters like a leading plus sign; needs preprocessing.
- **What people say:** Hacker News users call it fast on CPU but low accuracy with no better free CPU alternative, one saw a plus read as a 4 half the time, another said most problems are low DPI; some say it is the middle component of an OCR solution, not the whole thing.
- **Links:** [Repo](https://github.com/tesseract-ocr/tesseract)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41203306) · [2](https://news.ycombinator.com/item?id=27876383)
- **Popularity:** 77,771 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Tesseract 4 adds a new neural net (LSTM) based OCR engine which is focused on line recognition, but also still supports the legacy Tesseract OCR engine of Tesseract 3 which works by recognizing character patterns.” [source](https://github.com/tesseract-ocr/tesseract)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9828789) · [2](https://news.ycombinator.com/item?id=9782832) · [3](https://news.ycombinator.com/item?id=9813402)

### tesseract.js

**library** · by community (Naptha) · WebAssembly port of Tesseract params · needs about 0.1 GB of memory (estimate) · runs on browser, cpu · licence: Apache-2.0 · released 2015 · active

- **What it does:** Pure JavaScript OCR for browsers and Node.js wrapping a WebAssembly Tesseract with more than 100 languages; v7 needs Node 16 or newer; no PDF input.
- **Good at:** OCR in a web page with no server.
- **Weak at:** Slower than native Tesseract; a commenter saw it read the same image differently than the original; no PDF support.
- **What people say:** About 39k stars; used when OCR has to run client-side.
- **Links:** [Repo](https://github.com/naptha/tesseract.js)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41203306)
- **Popularity:** 38,884 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Tesseract.js aims to bring the Tesseract OCR engine (a separate project) to the browser and Node.js, and works by wrapping a WebAssembly port of Tesseract.” [source](https://github.com/naptha/tesseract.js)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49954873) · [2](https://github.com/naptha/tesseract.js/issues/804) · [3](https://github.com/naptha/tesseract.js/issues/346)

### Windows.Media.Ocr (OcrEngine)

**library** · by Microsoft · memory need unknown · runs on cpu · licence: Windows API (proprietary, free with the OS) · released 2015 · maintained

- **What it does:** Built-in Windows 10 and later OCR API returning lines, words and positions using the OCR languages installed on the device.
- **Good at:** No install, on-device.
- **Weak at:** Only languages with an installed OCR pack; no layout or table understanding.
- **What people say:** Commenters note that Windows has shipped this OCR API since Windows 10 and that PowerToys' text extractor uses it. One complains that Windows does not expose it to users without a third-party program, and an older commenter said the earlier OCR runtime licence barred server use, which they believed Windows 10 had dropped.
- **Links:** [Home](https://learn.microsoft.com/en-us/uwp/api/windows.media.ocr.ocrengine)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40773688) · [2](https://news.ycombinator.com/item?id=40660605) · [3](https://news.ycombinator.com/item?id=10411664)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40557755) · [2](https://news.ycombinator.com/item?id=23436306)

### EasyOCR

**library** · by Jaided AI · CRAFT detector plus CRNN recogniser params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020 · stale

- **What it does:** PyTorch OCR library for 80+ languages and scripts using a CRAFT text detector and a CRNN recogniser; GPU by default, CPU with gpu=False.
- **Good at:** Easy Python API; recommended for photos where Tesseract fails.
- **Weak at:** Last release 1.7.2 in September 2024; handwriting still listed as upcoming; one user found it took far too long on CPU and another found output worse than Tesseract on punctuation and paragraphs.
- **What people say:** Mixed on Hacker News: one user found it more accurate than Tesseract on photos, others reported slow CPU runs and poor paragraph detection.
- **Links:** [Repo](https://github.com/JaidedAI/EasyOCR)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41203306) · [2](https://news.ycombinator.com/item?id=27876383)
- **Popularity:** 30,189 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49429823) · [2](https://news.ycombinator.com/item?id=49419604) · [3](https://news.ycombinator.com/item?id=49421222) · [4](https://github.com/JaidedAI/EasyOCR/issues/746) · [5](https://github.com/JaidedAI/EasyOCR/issues/1077)

### OCRopus / OCRopy

**library** · by community (tmbdev) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2007 · superseded

- **What it does:** Collection of document analysis programs, not a turn-key OCR system; the repo was archived read-only on 2026-04-27 and points to CLSTM as the replacement.
- **Good at:** Historical importance; ancestor of Calamari and Kraken.
- **Weak at:** Archived and deprecated.
- **What people say:** A Hacker News commenter noted it appears less actively maintained than Tesseract.
- **Links:** [Repo](https://github.com/ocropus/ocropy)
- **Discussion:** [1](https://news.ycombinator.com/item?id=27876383)
- **Popularity:** 3,458 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/ocropus-archive/DUP-ocropy/pull/319) · [2](https://news.ycombinator.com/item?id=9776241)

## Where to watch

- github.com/tesseract-ocr/tesseract releases
- github.com/PaddlePaddle/PaddleOCR releases
- github.com/ocrmypdf/OCRmyPDF
- huggingface.co models tagged ocr
- Hacker News OCR threads
- r/OCR
