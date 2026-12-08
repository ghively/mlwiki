# Barcode, QR code and machine-readable-zone reading

*Family: [Documents & text](README.md) · 16 entries · maturity: mature · researched 2026-12-02*

Finds and decodes 1D/2D barcodes, QR codes and the machine-readable zone on passports and ID cards from an image.

**Uses:** Scanning shipping and retail labels; Reading Data Matrix on parts; Extracting MRZ data from passport photos; Splitting scanned batches by separator QR codes

## State of play

Decoding is a classical-algorithm space: zxing-cpp is the actively developed open choice with bindings for Python, Rust, Go, .NET, Android, iOS and WebAssembly, while ZBar remains common on Linux and in older Python code. OpenCV has built-in QR detectors and a CNN-assisted WeChat QR module in opencv_contrib. Deep learning mainly helps find hard-to-locate codes (YOLO barcode detectors, classical localisers like BarBeR). MRZ reading is OCR on a standardised font: PassportEye wraps Tesseract, fastmrz is a lightweight alternative and mobile SDKs exist for scanning. Damaged, tiny or blurred codes remain the hard cases.

## What's still missing

No strong open neural decoder for damaged or tiny barcodes; open MRZ readers are Tesseract-based and lag modern OCR VLMs on messy photos.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BarBeR](#barber) | classical-method | 0.2 GB | ≤16 GB | cpu | AGPL-3.0 | maintained |
| [fastmrz](#fastmrz) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [html5-qrcode](#html5-qrcode) | library | 50 MB | ≤16 GB | browser, phone | Apache-2.0 | maintained |
| [OpenCV QRCodeDetector and WeChat QR module](#opencv-qrcodedetector-and-wechat-qr-module) | library | 0.2 GB | ≤16 GB | cpu, phone | Apache-2.0 | active |
| [PassportEye](#passporteye) | library | 0.5 GB | ≤16 GB | cpu | MIT | maintained |
| [QKMRZScanner](#qkmrzscanner) | library | 0.1 GB | ≤16 GB | phone, apple | MIT | maintained |
| [Quagga2](#quagga2) | library | 50 MB | ≤16 GB | browser | MIT | active |
| [rxing](#rxing) | library | 50 MB | ≤16 GB | cpu, phone, browser | Apache-2.0 | active |
| [YOLOv8s barcode detector (Piero2411)](#yolov8s-barcode-detector-piero2411) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | AGPL-3.0 | active |
| [ZBar](#zbar) | library | 50 MB | ≤16 GB | cpu, phone | LGPL-2.1 | maintained |
| [ZXing (Java)](#zxing-java) | library | 50 MB | ≤16 GB | cpu, phone | Apache-2.0 | maintained |
| [zxing-cpp](#zxing-cpp) | library | 50 MB | ≤16 GB | cpu, phone, browser, mcu | Apache-2.0 | active |
| [zxing-js](#zxing-js) | library | 50 MB | ≤16 GB | browser, cpu | Apache-2.0 | maintained |
| [mrz (Arg0s1080)](#mrz-arg0s1080) | library | 10 MB | ≤16 GB | cpu | GPL-3.0 | stale |
| [pyzbar](#pyzbar) | library | 50 MB | ≤16 GB | cpu | MIT | stale |
| [zbar-wasm](#zbar-wasm) | library | 50 MB | ≤16 GB | browser | LGPL-2.1 | stale |

## Entries

### BarBeR

**classical-method** · by Henvezz95 (University research) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2023-07 · maintained

- **What it does:** Collection of 1D and 2D barcode localisation algorithms (classical and learned) with a benchmark dataset, to find where a code is before decoding.
- **Good at:** Compares many localisation methods in one codebase.
- **Weak at:** Research code; AGPL.
- **What people say:** The benchmark dataset link was reported dead, and a user asked for an updated location.
- **Links:** [Repo](https://github.com/Henvezz95/BarBeR)
- **Discussion:** [1](https://github.com/Henvezz95/BarBeR/issues/1)
- **Popularity:** 35 GitHub stars · licence on record: AGPL-3.0

### fastmrz

**library** · by Sivakumar Mahalingam · small segmentation model plus OCR params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2023 · active

- **What it does:** Extracts the MRZ from passport or ID document images using a lightweight detector and OCR, aimed at speed.
- **Good at:** Lighter and faster alternative to PassportEye.
- **Weak at:** Small project with limited public testing.
- **What people say:** A user reports it works well on passports but fails on ID cards, returning a no-MRZ-detected error.
- **Links:** [Repo](https://github.com/sivakumar-mahalingam/fastmrz)
- **Discussion:** [1](https://github.com/sivakumar-mahalingam/fastmrz/issues/6)
- **Popularity:** 175 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/sivakumar-mahalingam/fastmrz/issues/9) · [2](https://github.com/sivakumar-mahalingam/fastmrz/issues/20) · [3](https://github.com/sivakumar-mahalingam/fastmrz/issues/19) · [4](https://github.com/sivakumar-mahalingam/fastmrz/issues/2)

### html5-qrcode

**library** · by Minhaz (mebjas) · needs about 50 MB of memory (estimate) · runs on browser, phone · licence: Apache-2.0 · released 2015-10 · maintained

- **What it does:** Cross-platform HTML5 QR and barcode scanning widget with camera UI.
- **Good at:** Drop-in scanner UI for web apps.
- **Weak at:** Depends on browser camera support; decoding quality limited by the underlying engine.
- **What people say:** One developer used it to build a phone browser scanner, and it is named as a free open-source option that wraps a JavaScript port of ZXing. Reported problems include a console error loop of 'No MultiFormat Readers' messages on desktop Chrome, and a request to translate its UI strings.
- **Links:** [Repo](https://github.com/mebjas/html5-qrcode)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43625802) · [2](https://news.ycombinator.com/item?id=28462294) · [3](https://github.com/mebjas/html5-qrcode/issues/202) · [4](https://github.com/mebjas/html5-qrcode/issues/132)
- **Popularity:** 6,256 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/mebjas/html5-qrcode/issues/484) · [2](https://news.ycombinator.com/item?id=37163746)

### OpenCV QRCodeDetector and WeChat QR module

**library** · by OpenCV / Tencent WeChat · small CNN (WeChat module) params · needs about 0.2 GB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2018 · active

- **What it does:** OpenCV ships a built-in QR detector/decoder; the wechat_qrcode module in opencv_contrib adds a CNN-assisted detector with super-resolution for small or blurry codes.
- **Good at:** Already in the OpenCV install most vision projects have; WeChat module handles small codes better than the plain detector.
- **Weak at:** QR only (no 1D barcodes); the built-in detector is less robust than ZXing/WeChat on poor images.
- **Research note (no link, unverified):** Common recommendation when QR must be read inside an OpenCV pipeline, with ZXing as the next step when it fails.
- **Links:** [Repo](https://github.com/opencv/opencv_contrib)
- **Popularity:** 10,247 GitHub stars · licence on record: Apache-2.0

### PassportEye

**library** · by Konstantin Tretyakov · classical image processing plus Tesseract params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2016 · maintained

- **What it does:** Python package that locates the MRZ on a passport, visa or ID image, OCRs it with Tesseract and validates the check digits.
- **Good at:** Finds the MRZ anywhere on the page without a template; easy to run from the command line.
- **Weak at:** Slow (the README says 10 seconds or more for some documents); about 80% success on clearly visible MRZs in the author's tests; fails when the MRZ sits right next to other printed content.
- **What people say:** Users found that adding the OCRB Tesseract language file gave a noticeable accuracy boost though it hallucinated filler characters; another thread shows MRZs too close to the card border breaking detection and the maintainer lacking resources to fix it. Install problems with scientific Python dependencies are a recurring theme.
- **Links:** [Repo](https://github.com/konstantint/PassportEye)
- **Discussion:** [1](https://github.com/konstantint/PassportEye/issues/11) · [2](https://github.com/konstantint/PassportEye/issues/63)
- **Popularity:** 472 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The package provides tools for recognizing machine readable zones (MRZ) from scanned identification documents.” [source](https://github.com/konstantint/PassportEye)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The recognition procedure may be rather slow - around 10 or more seconds for some documents.” [source](https://github.com/konstantint/PassportEye)
- **Discussions that name it:** [1](https://github.com/konstantint/PassportEye/issues/29) · [2](https://github.com/konstantint/PassportEye/issues/6)

### QKMRZScanner

**library** · by Matej Dorcak (Mattijah) · Vision + Tesseract params · needs about 0.1 GB of memory (estimate) · runs on phone, apple · licence: MIT · released 2018 · maintained

- **What it does:** iOS library for live camera scanning of MRZ on passports, IDs and visas.
- **Good at:** On-device camera scanning with a ready-made UI.
- **Weak at:** iOS only.
- **What people say:** Users praise its live accuracy but report it is slow to recognise. Reported problems include a SwiftUI crash, a Tesseract LSTM load error, an archive failure against the libtesseract minimum OS version in Xcode 15.3, and memory growing during continuous scanning.
- **Links:** [Repo](https://github.com/Mattijah/QKMRZScanner)
- **Discussion:** [1](https://github.com/Mattijah/QKMRZScanner/issues/2) · [2](https://github.com/Mattijah/QKMRZScanner/issues/10) · [3](https://github.com/Mattijah/QKMRZScanner/issues/9) · [4](https://github.com/Mattijah/QKMRZScanner/issues/35) · [5](https://github.com/Mattijah/QKMRZScanner/issues/8)
- **Popularity:** 150 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Mattijah/QKMRZScanner/issues/15)

### Quagga2

**library** · by Eric Blade and contributors · needs about 50 MB of memory (estimate) · runs on browser · licence: MIT · released 2015-09 · active

- **What it does:** JavaScript/TypeScript barcode scanner for browsers that locates and decodes 1D barcodes from a live camera or images.
- **Good at:** Live webcam scanning of 1D codes in a web page.
- **Weak at:** 1D formats only; accuracy depends heavily on camera quality.
- **What people say:** Early commenters described QuaggaJS as the step that locates barcodes, which ZXing does not do, and one suggested pairing it with a hand-made ZXing-style decoder. A contributor added a Pharmacode reader in a pull request.
- **Links:** [Repo](https://github.com/ericblade/quagga2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=8660014) · [2](https://github.com/ericblade/quagga2/pull/636)
- **Popularity:** 912 GitHub stars · licence on record: MIT

### rxing

**library** · by community · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 · released 2022-08 · active

- **What it does:** Rust port of ZXing for reading and writing barcodes.
- **Good at:** Memory-safe native library for Rust and WebAssembly builds.
- **Weak at:** Smaller community than zxing-cpp.
- **Research note (no link, unverified):** Preferred by Rust developers who want to avoid C++ dependencies.
- **Links:** [Repo](https://github.com/rxing-core/rxing)
- **Popularity:** 340 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/rxing-core/rxing/issues/1) · [2](https://github.com/rxing-core/rxing/issues/27) · [3](https://github.com/rxing-core/rxing/issues/74)

### YOLOv8s barcode detector (Piero2411)

**neural-model** · by community · 11M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: AGPL-3.0 · released 2025-07 · active

- **What it does:** YOLOv8-small object detector that locates barcodes in images so a decoder (ZBar, ZXing) can be run on the crop.
- **Good at:** Finding small or off-centre barcodes in cluttered photos; the most downloaded barcode detector on the Hub.
- **Weak at:** Localises only; AGPL licence from Ultralytics.
- **Research note (no link, unverified):** Typical pipeline pairs a YOLO barcode detector with pyzbar or zxing, as in several GitHub demos.
- **Links:** [Hugging Face](https://huggingface.co/Piero2411/YOLOV8s-Barcode-Detection)
- **Family** (as declared on Hugging Face): fine-tuned from [Ultralytics YOLO11 / YOLOv8 nano](../tiny-tinyml-on-device/tiny-object-detection-cpu-npu.md#ultralytics-yolo11--yolov8-nano)
- **Popularity:** 10 Hugging Face likes · 11,942 recent downloads · licence on record: agpl-3.0

### ZBar

**library** · by community (mchehab maintained fork) · needs about 50 MB of memory (estimate) · runs on cpu, phone · licence: LGPL-2.1 · released 2007 · maintained

- **What it does:** C barcode reader for images, video and webcams with bindings and a command-line tool, with an active fork after the original project went quiet.
- **Good at:** Fast on clean 1D barcodes and QR; widely packaged by Linux distributions.
- **Weak at:** Fewer 2D formats than zxing-cpp (no Aztec or Data Matrix); LGPL.
- **What people say:** Maintainer threads concern Debian packaging and distribution, reflecting its role as a system library; the original ZBar repo has been dormant since 2024.
- **Links:** [Repo](https://github.com/mchehab/zbar)
- **Discussion:** [1](https://github.com/mchehab/zbar/issues/15) · [2](https://github.com/mchehab/zbar/issues/79)
- **Popularity:** 1,394 GitHub stars · licence on record: LGPL-2.1
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8663892) · [2](https://news.ycombinator.com/item?id=8658238)

### ZXing (Java)

**library** · by ZXing authors · needs about 50 MB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2007 · maintained

- **What it does:** The original Java barcode library behind a large share of Android scanners.
- **Good at:** Universal support and documentation.
- **Weak at:** The C++ port has newer formats and speed improvements.
- **What people say:** Practitioners recall the Android Barcode Reader app built on ZXing working reliably, while early iPhone apps built on ZXing only read QR codes and lacked EAN/UPC support.
- **Links:** [Repo](https://github.com/zxing/zxing)
- **Discussion:** [1](https://news.ycombinator.com/item?id=866905) · [2](https://news.ycombinator.com/item?id=866965) · [3](https://news.ycombinator.com/item?id=926070)
- **Popularity:** 34,374 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=866827) · [2](https://github.com/zxing/zxing/pull/1445) · [3](https://github.com/zxing/zxing/pull/1476)

### zxing-cpp

**library** · by community (zxing-cpp) · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: Apache-2.0 · released 2016 · active

- **What it does:** C++ port of ZXing that reads and writes many 1D and 2D formats (QR including Micro and rMQR, Data Matrix, Aztec, PDF417, Code 128/39/93, EAN/UPC, DataBar, Codabar, ITF, partial MaxiCode). Wrappers cover Python, Rust, Go, .NET, Kotlin, Android, iOS and WebAssembly.
- **Good at:** Broad format coverage, no third-party dependencies, fast, packaged in vcpkg, Conan, Homebrew and Linux distributions.
- **Weak at:** MaxiCode only partly supported; some formats are write-only or read-only; heavy damage still defeats it.
- **What people say:** The project's own issue tracker shows active API redesign work (the writer API discussion) and heavy Qt usage; maintainers respond quickly.
- **Links:** [Repo](https://github.com/zxing-cpp/zxing-cpp)
- **Discussion:** [1](https://github.com/zxing-cpp/zxing-cpp/issues/128) · [2](https://github.com/zxing-cpp/zxing-cpp/issues/883)
- **Popularity:** 2,125 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ZXing-C++ / zxing-cpp ("zebra crossing") is an open-source, multi-format linear/matrix barcode image processing library implemented in C++.” “It can both read and write barcodes in a number of formats.” [source](https://github.com/zxing-cpp/zxing-cpp)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44655611) · [2](https://news.ycombinator.com/item?id=44655043) · [3](https://news.ycombinator.com/item?id=33104266)

### zxing-js

**library** · by zxing-js community · needs about 50 MB of memory (estimate) · runs on browser, cpu · licence: Apache-2.0 · released 2017-12 · maintained

- **What it does:** TypeScript/JavaScript port of ZXing for in-browser and Node barcode scanning.
- **Good at:** No server needed; used under several web scanner libraries.
- **Weak at:** Slower and less sensitive than the C++ build compiled to WebAssembly.
- **What people say:** Users say it decodes QR and Code 128 well in the browser, but scanning depends heavily on camera resolution and needs a high-resolution capture for PDF417. One team found it needed perfectly sized, flat, glare-free codes and moved to a paid SDK. Open issues ask for PDF417 support, and a pull request adds Aztec 2D.
- **Links:** [Repo](https://github.com/zxing-js/library)
- **Discussion:** [1](https://news.ycombinator.com/item?id=38915158) · [2](https://news.ycombinator.com/item?id=30621488) · [3](https://news.ycombinator.com/item?id=30623002) · [4](https://github.com/zxing-js/library/issues/59) · [5](https://github.com/zxing-js/library/pull/294)
- **Popularity:** 2,949 GitHub stars · licence on record: Apache-2.0

### mrz (Arg0s1080)

**library** · by community · needs about 10 MB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2020 · stale

- **What it does:** Python library that generates and validates machine readable zones for travel documents (TD1, TD2, TD3, MRVA/B) and checks check digits.
- **Good at:** Validating OCR output from any MRZ reader before trusting it.
- **Weak at:** Does not read images; GPL.
- **Research note (no link, unverified):** Used as the validation step after OCR.
- **Links:** [Repo](https://github.com/Arg0s1080/mrz)
- **Popularity:** 397 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/Arg0s1080/mrz/issues/21) · [2](https://github.com/Arg0s1080/mrz/issues/4)

### pyzbar

**library** · by Natural History Museum · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2016-11 · stale

- **What it does:** ctypes Python wrapper around ZBar for reading 1D barcodes and QR codes.
- **Good at:** Simplest Python route to ZBar.
- **Weak at:** No release since 2023; installation needs the system ZBar library.
- **Research note (no link, unverified):** Ubiquitous in tutorials; many projects now suggest zxing-cpp's Python module.
- **Links:** [Repo](https://github.com/NaturalHistoryMuseum/pyzbar)
- **Popularity:** 830 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/NaturalHistoryMuseum/pyzbar/issues/93) · [2](https://github.com/NaturalHistoryMuseum/pyzbar/issues/37) · [3](https://github.com/NaturalHistoryMuseum/pyzbar/issues/40)

### zbar-wasm

**library** · by undecaf · needs about 50 MB of memory (estimate) · runs on browser · licence: LGPL-2.1 · released 2021-12 · stale

- **What it does:** WebAssembly build of ZBar for in-browser scanning.
- **Good at:** Fast browser decoding of 1D barcodes and QR.
- **Weak at:** No release since mid-2024.
- **Research note (no link, unverified):** Used as an alternative to zxing-js where speed matters.
- **Links:** [Repo](https://github.com/undecaf/zbar-wasm)
- **Popularity:** 196 GitHub stars · licence on record: LGPL-2.1
- **Discussions that name it:** [1](https://github.com/undecaf/zbar-wasm/issues/1) · [2](https://github.com/undecaf/zbar-wasm/issues/17) · [3](https://github.com/undecaf/zbar-wasm/issues/19)

## Where to watch

- zxing-cpp releases
- opencv_contrib wechat_qrcode
- ICAO MRZ document 9303 implementations
- r/computervision barcode threads
