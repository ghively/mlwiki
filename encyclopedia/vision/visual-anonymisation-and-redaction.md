# Visual anonymisation and redaction

*Family: [Vision](README.md) · 13 entries · maturity: mature · researched 2026-12-02*

Finds faces, licence plates and on-screen personal data (names, emails, IDs in screenshots) in images and video and blurs, masks or removes them.

**Uses:** blurring faces in dashcam, body-cam and street footage; publishing research or customer screenshots without PII; redacting scanned documents and DICOM medical images; GDPR-style video anonymisation; privacy-preserving dataset release

## State of play

Face and plate redaction is a solved plumbing problem: a small detector (YuNet, SCRFD, RetinaFace, YOLO-face, or Meta's EgoBlur) plus a blur filter, packaged in CLIs such as deface. The hard part is recall, because one missed face or plate defeats the purpose, so most guidance is to lower thresholds and blur generously. Screenshot and document PII redaction is a two-stage pipeline: OCR (Tesseract, PaddleOCR, docTR, EasyOCR) then a text PII recogniser, which is what Microsoft Presidio's image redactor does, though it is still labelled beta. Licences matter: SCRFD weights are non-commercial, YOLO-face repos are GPL, and EgoBlur model downloads sit behind a request form.

## What's still missing

No benchmarked, high-recall open pipeline for screenshot PII redaction that goes beyond OCR plus regex and spaCy; Presidio's image module remains beta. Open face blurring with person-specific exemptions (blur everyone except me) needs custom recognition glue.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [deface](#deface) | tool-app | 0.2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [EgoBlur](#egoblur) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 code; models downloaded after a request form | active |
| [MediaPipe Face Detector (BlazeFace)](#mediapipe-face-detector-blazeface) | neural-model | 20 MB | ≤16 GB | cpu, phone, browser, apple | Apache-2.0 | maintained |
| [OpenCV license plate detection (YuNet-based)](#opencv-license-plate-detection-yunet-based) | neural-model | 50 MB | ≤16 GB | cpu, phone | Apache-2.0 (OpenCV Zoo; check model card) | maintained |
| [PaddleOCR / docTR / EasyOCR](#paddleocr--doctr--easyocr) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Presidio Image Redactor](#presidio-image-redactor) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [SCRFD (InsightFace)](#scrfd-insightface) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple | MIT code; models and training data non-commercial research only | maintained |
| [Tesseract OCR](#tesseract-ocr) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [YuNet (OpenCV Zoo)](#yunet-opencv-zoo) | neural-model | 50 MB | ≤16 GB | cpu, phone, browser, mcu | MIT | active |
| [Haar and HOG classical face detectors (OpenCV, dlib)](#haar-and-hog-classical-face-detectors-opencv-dlib) | classical-method | 10 MB | ≤16 GB | cpu, mcu, phone | Apache-2.0 (OpenCV); BSL-1.0 (dlib) | superseded |
| [RetinaFace (Pytorch_Retinaface)](#retinaface-pytorch_retinaface) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | MIT code (training data terms apply) | stale |
| [understand.ai anonymizer](#understandai-anonymizer) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | superseded |
| [YOLOv8-face / YOLO5Face](#yolov8-face--yolo5face) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple | GPL-3.0 (repos); Ultralytics base is AGPL-3.0 | stale |

## Entries

### deface

**tool-app** · by ORB-HD · small ONNX face detector params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020 · maintained

- **What it does:** Command-line tool that detects faces in images and videos with an ONNX model and applies blurring or black boxes, with webcam preview and optional GPU acceleration; audio tracks are dropped by default.
- **Good at:** One-command video anonymisation with sane defaults.
- **Weak at:** No GUI, no way to exempt chosen faces because the detector has no recognition; GPU provider setup is fiddly.
- **What people say:** Requests keep coming for letting specific people stay unblurred and for a GUI or mobile app; the maintainer explains that would need face recognition and a rewrite.
- **Links:** [Repo](https://github.com/ORB-HD/deface)
- **Discussion:** [1](https://github.com/ORB-HD/deface/issues/51) · [2](https://github.com/ORB-HD/deface/issues/55)
- **Popularity:** 1,650 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “It works by first detecting all human faces in each video frame and then applying an anonymization filter (blurring or black boxes) on each detected face region.” [source](https://github.com/ORB-HD/deface)

### EgoBlur

**neural-model** · by Meta (Project Aria) · unknown (Gen1 and Gen2 detectors) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 code; models downloaded after a request form · released 2023 · active

- **What it does:** Open face and licence-plate detection and blurring for images, video and Aria VRS recordings, with separate model generations for Aria Gen1 and Gen2 devices.
- **Good at:** Built for egocentric and wearable footage where faces and plates are small or in motion; ships end-to-end CLIs.
- **Weak at:** Model access depends on a web form that users reported as broken; tooling and libtorch/CUDA versions were out of date for some Gen1 users; a memory-leak and a segfault issue were opened.
- **What people say:** Users reported being unable to download the models because the form or buttons failed, and that the Gen1 C++ tools lagged behind projectaria_tools updates.
- **Links:** [Repo](https://github.com/facebookresearch/EgoBlur) · [Paper](https://arxiv.org/abs/2308.13093)
- **Discussion:** [1](https://github.com/facebookresearch/EgoBlur/issues/32)
- **Popularity:** 321 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44898326) · [2](https://news.ycombinator.com/item?id=44898190) · [3](https://news.ycombinator.com/item?id=44331567)

### MediaPipe Face Detector (BlazeFace)

**neural-model** · by Google · tiny params · needs about 20 MB of memory (estimate) · runs on cpu, phone, browser, apple · licence: Apache-2.0 · released 2019 · maintained

- **What it does:** Very fast phone and browser face detector with six keypoints, available as a short-range and a full-range model.
- **Good at:** Real-time live-stream face blurring on a phone or in a web page.
- **Weak at:** Short-range model misses small and distant faces, which hurts redaction recall.
- **What people say:** Practitioners report install and build friction: a pip install with no matching package, a ModuleNotFoundError on a Raspberry Pi 3, and difficulty linking the C++ examples into a Visual Studio project. A browser face-detector graph also failed when WebGL 2 was unavailable.
- **Links:** [Repo](https://github.com/google-ai-edge/mediapipe)
- **Discussion:** [1](https://github.com/google-ai-edge/mediapipe/issues/1325) · [2](https://github.com/google-ai-edge/mediapipe/issues/3130) · [3](https://github.com/google-ai-edge/mediapipe/issues/1162) · [4](https://news.ycombinator.com/item?id=41849994)
- **Popularity:** 37,998 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41850132) · [2](https://news.ycombinator.com/item?id=41849900) · [3](https://news.ycombinator.com/item?id=42920974)

### OpenCV license plate detection (YuNet-based)

**neural-model** · by OpenCV · under 0.1M params · needs about 50 MB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 (OpenCV Zoo; check model card) · released 2025-06 · maintained

- **What it does:** A YuNet variant in the OpenCV model zoo that detects licence plates so they can be blurred or cropped for OCR.
- **Good at:** Tiny CPU-only plate detector with no extra framework.
- **Weak at:** Little documentation; training data coverage by region is not clear.
- **Research note (no link, unverified):** Too new for feedback; included as the zero-dependency plate option.
- **Links:** [Hugging Face](https://huggingface.co/opencv/license_plate_detection_yunet) · [Repo](https://github.com/opencv/opencv_zoo)
- **Popularity:** 1,156 GitHub stars · 4 Hugging Face likes · licence on record: Apache-2.0

### PaddleOCR / docTR / EasyOCR

**neural-model** · by Baidu / Mindee / JaidedAI · small detector plus recogniser (a few to tens of MB) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020 · active

- **What it does:** Deep-learning OCR toolkits that find and read text in photos and screenshots; any can replace Tesseract as the front end of a PII redaction pipeline.
- **Good at:** Better text detection on scene images, mixed layouts and many scripts than Tesseract.
- **Weak at:** Heavier install than Tesseract; Presidio has no first-class integration with some of them.
- **What people say:** EasyOCR is named as the popular choice when you have Python and PyTorch, with PaddleOCR and docTR as other common picks. One user who OCRed mostly typed 1960s documents compared several engines, and PaddleOCR deployment threads complain that the inference library is large and CPU use rises without a speedup.
- **Links:** [Repo](https://github.com/PaddlePaddle/PaddleOCR)
- **Discussion:** [1](https://news.ycombinator.com/item?id=36572654) · [2](https://news.ycombinator.com/item?id=36575222) · [3](https://github.com/PaddlePaddle/PaddleOCR/issues/2123)
- **Popularity:** 93,646 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Document VLM: PaddleOCR-VL-1.8 (0.9B) combines PP-DocLayoutV4 layout analysis with region-level recognition and multi-page post-processing.” [source](https://github.com/PaddlePaddle/PaddleOCR)

### Presidio Image Redactor

**library** · by Microsoft (now the data-privacy-stack org) · OCR plus spaCy NER (en_core_web_lg) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018 · active

- **What it does:** Detects PII text in images by running OCR (Tesseract), analysing the text with Presidio's recognisers and drawing boxes over matches; a DICOM variant redacts burned-in text in medical images.
- **Good at:** Redacting names, emails, card numbers and similar patterns in screenshots and scans, with customisable recognisers.
- **Weak at:** Documentation labels the image module beta and not production ready; recall depends on OCR quality; DICOM mode only handles pixel data, not metadata.
- **Research note (no link, unverified):** The default open answer for screenshot PII redaction but practitioners treat it as a starting point and add manual review; the repository has moved organisations.
- **Links:** [Repo](https://github.com/microsoft/presidio)
- **Popularity:** 12,168 GitHub stars · licence on record: MIT

### SCRFD (InsightFace)

**neural-model** · by InsightFace · 0.5 to 34 GFLOP family, 0.6M to 10M params params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT code; models and training data non-commercial research only · released 2021 · maintained

- **What it does:** ICLR 2022 efficient face detector with several size tiers and five-point landmarks, available through the InsightFace Python package and UniFace.
- **Good at:** Excellent accuracy per FLOP, including small and difficult faces, so recall for blurring is high.
- **Weak at:** Models are non-commercial; commercial users must contact InsightFace.
- **Research note (no link, unverified):** Standard choice for high-recall face blur and face-swap pre-processing; the licence line on the InsightFace README is what people most often have to re-read.
- **Links:** [Repo](https://github.com/deepinsight/insightface) · [Paper](https://arxiv.org/abs/2105.04714)
- **Popularity:** 30,351 GitHub stars

### Tesseract OCR

**library** · by Tesseract OCR community (originally HP, then Google) · LSTM models of a few MB per language params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2006 · active

- **What it does:** Classic open-source OCR engine, the default text finder for Presidio and most redaction scripts.
- **Good at:** Clean scans and screenshots in many languages on CPU.
- **Weak at:** Struggles with photos, low-contrast UI text and unusual fonts; layout analysis is basic.
- **Research note (no link, unverified):** Stable, ubiquitous and the usual baseline that newer OCR is compared with.
- **Links:** [Repo](https://github.com/tesseract-ocr/tesseract)
- **Popularity:** 77,771 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Tesseract 4 adds a new neural net (LSTM) based OCR engine which is focused on line recognition, but also still supports the legacy Tesseract OCR engine of Tesseract 3 which works by recognizing character patterns.” [source](https://github.com/tesseract-ocr/tesseract)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Tesseract can be trained to recognize other languages.” [source](https://github.com/tesseract-ocr/tesseract)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9828789) · [2](https://news.ycombinator.com/item?id=9776155)

### YuNet (OpenCV Zoo)

**neural-model** · by Shiqi Yu / OpenCV · under 0.1M params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: MIT · released 2023 · active

- **What it does:** Tiny millisecond-level face detector with five landmarks, bundled in OpenCV (cv2.FaceDetectorYN) with float, int8 and dynamic-shape builds; a sibling model detects licence plates.
- **Good at:** Very fast CPU face detection for blur pipelines and edge devices; detects faces from about 10 to 300 px.
- **Weak at:** Tuned for small and mid-sized faces; large close-up faces and heavy occlusion are missed more often than with SCRFD or RetinaFace.
- **What people say:** The usual recommendation for a dependency-light face detector in OpenCV projects; libfacedetection's own issues show speed on a Raspberry Pi 3B+ falling short of expectations.
- **Links:** [Hugging Face](https://huggingface.co/opencv/face_detection_yunet) · [Repo](https://github.com/opencv/opencv_zoo) · [Paper](https://link.springer.com/article/10.1007/s11633-023-1423-y)
- **Discussion:** [1](https://github.com/ShiqiYu/libfacedetection/issues/238)
- **Popularity:** 1,156 GitHub stars · 45 Hugging Face likes · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45946601)

### Haar and HOG classical face detectors (OpenCV, dlib)

**classical-method** · by OpenCV / dlib · needs about 10 MB of memory (estimate) · runs on cpu, mcu, phone · licence: Apache-2.0 (OpenCV); BSL-1.0 (dlib) · released 2001 · superseded

- **What it does:** Cascade and HOG-based face detectors that need no neural network.
- **Good at:** Runs on the weakest hardware.
- **Weak at:** Misses non-frontal and small faces, so unsuitable when recall matters for redaction.
- **Research note (no link, unverified):** Kept mainly for tutorials and microcontroller demos.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### RetinaFace (Pytorch_Retinaface)

**neural-model** · by biubug6 (community) · 0.4M (MobileNet-0.25) to 27M (ResNet-50) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT code (training data terms apply) · released 2019 · stale

- **What it does:** PyTorch implementation of RetinaFace with a tiny MobileNet-0.25 variant and a ResNet-50 variant for face boxes and five landmarks.
- **Good at:** Reliable detection of faces at many scales on CPU or GPU; many ports.
- **Weak at:** Unmaintained since 2023; surpassed by SCRFD on speed-accuracy.
- **Research note (no link, unverified):** Common default in older blur and recognition pipelines.
- **Links:** [Repo](https://github.com/biubug6/Pytorch_Retinaface)
- **Popularity:** 2,978 GitHub stars · licence on record: MIT

### understand.ai anonymizer

**neural-model** · by understand.ai · two segmentation-style networks params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2019 · superseded

- **What it does:** Archived tool that obfuscated faces and licence plates in street-scene images using two detection models.
- **Good at:** A reference design for plate and face blurring on driving data.
- **Weak at:** Archived and unmaintained since 2022.
- **Research note (no link, unverified):** Still found in older dataset-release pipelines; newer work uses YuNet, SCRFD or EgoBlur.
- **Links:** [Repo](https://github.com/understand-ai/anonymizer)
- **Popularity:** 275 GitHub stars · licence on record: Apache-2.0

### YOLOv8-face / YOLO5Face

**neural-model** · by derronqi, deepcam-cn (community) · nano to large variants params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: GPL-3.0 (repos); Ultralytics base is AGPL-3.0 · released 2021 · stale

- **What it does:** Face detectors built on YOLOv5 and YOLOv8 that also output facial landmarks.
- **Good at:** Fits easily into existing Ultralytics video pipelines.
- **Weak at:** Copyleft licences (GPL or AGPL) constrain commercial products; repos have not been touched since 2024.
- **Research note (no link, unverified):** Many redaction scripts use them because Ultralytics tooling is familiar.
- **Links:** [Repo](https://github.com/derronqi/yolov8-face)
- **Popularity:** 840 GitHub stars · licence on record: GPL-3.0

## Where to watch

- opencv/opencv_zoo
- facebookresearch/EgoBlur and projectaria_tools
- data-privacy-stack/presidio (formerly microsoft/presidio)
- ORB-HD/deface
- r/privacy and r/selfhosted for video anonymisation threads
- Home Assistant and Frigate communities for local face and plate masking
