# OS built-in and SDK OCR (Apple Vision, Windows.Media.Ocr, ML Kit)

*Family: [How people use them (app-level categories)](README.md) · 12 entries · maturity: mature · researched 2026-12-02*

Uses the text-recognition engine that ships with the operating system or a platform SDK, so apps can read text from images on-device without bundling their own OCR model.

**Uses:** Copy text from screenshots (Live Text, PowerToys Text Extractor, Text-Grab); Receipt and business-card scanning in mobile apps; Pre-extracting text locally before sending a document to an LLM; Accessibility and screen-reader helpers

## State of play

Every major platform now has a free on-device OCR: Apple Vision and Live Text on iOS and macOS, Windows.Media.Ocr plus a newer NPU-only Windows App SDK text recogniser, and Google's ML Kit on Android and iOS. They are fast, cost nothing and keep images on the device, which is why hobby tools wrap them: ocrmac and a Claude Code MCP server for Apple Vision, winocr for Windows, and the Windows screen-grab tools PowerToys Text Extractor and Text-Grab. Their limits are the platform lock-in, a fixed language list (Windows needs OCR language packs installed; ML Kit has five script libraries), and weak structure: ML Kit issues show recurring complaints about rotation, vertical text, Arabic and Cyrillic coverage, and a commenter says ML Kit output is awkward for tables. Chrome's Shape Detection text detector was never standardised because results differ across platforms. Developers on Hacker News call Apple Vision fast and surprisingly accurate on Mac, but note it ties an app to macOS.

## What's still missing

No cross-platform view comparing these engines on real documents; most comparisons are old blog posts (ML Kit vs Tesseract in 2018). Closed model weights cannot be tuned or ported to Linux, so Linux has no OS-level OCR equivalent. This overlaps the existing Classic OCR engines category, which already lists Apple Vision, Windows.Media.Ocr and ML Kit; the extra value here is the Windows AI NPU API, Live Text and the wrappers and apps. Apple's doc pages returned only titles, so Apple version claims are limited to what the ocrmac README and OS docs summaries state.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Apple Vision text recognition (VNRecognizeTextRequest / RecognizeTextRequest)](#apple-vision-text-recognition-vnrecognizetextrequest--recognizetextrequest) | library | ? | ? | apple, phone, npu | Proprietary, ships with iOS, iPadOS, macOS and visionOS (free to use in apps) | active |
| [iOS-OCR-Server](#ios-ocr-server) | tool-app | ? | ? | apple, phone | unknown | maintained |
| [macos-vision-mcp](#macos-vision-mcp) | tool-app | ? | ? | apple | MIT | early |
| [ML Kit Text Recognition v2](#ml-kit-text-recognition-v2) | library | 0.1 GB | ≤16 GB | phone, cpu | Proprietary free SDK (ML Kit terms) | active |
| [ocrmac](#ocrmac) | library | ? | ? | apple | MIT | maintained |
| [PowerToys Text Extractor](#powertoys-text-extractor) | tool-app | ? | ? | cpu | MIT (PowerToys) | active |
| [Text-Grab](#text-grab) | tool-app | ? | ? | cpu, npu | MIT | active |
| [VisionKit Live Text (ImageAnalyzer) and RecognizeDocumentsRequest](#visionkit-live-text-imageanalyzer-and-recognizedocumentsrequest) | library | ? | ? | apple, phone, npu | Proprietary, ships with the OS | active |
| [Windows App SDK Text Recognition (TextRecognizer)](#windows-app-sdk-text-recognition-textrecognizer) | library | ? | ? | npu | Proprietary, part of Windows AI APIs | active |
| [Windows.Media.Ocr (OcrEngine)](#windowsmediaocr-ocrengine) | library | ? | ? | cpu | Proprietary, ships with Windows 10 and 11 | maintained |
| [winocr](#winocr) | library | ? | ? | cpu | MIT | maintained |
| [Shape Detection API TextDetector (Chrome)](#shape-detection-api-textdetector-chrome) | library | ? | ? | browser | Web API (browser feature, behind a flag) | stale |

## Entries

### Apple Vision text recognition (VNRecognizeTextRequest / RecognizeTextRequest)

**library** · by Apple · memory need unknown · runs on apple, phone, npu · licence: Proprietary, ships with iOS, iPadOS, macOS and visionOS (free to use in apps) · released 2019 · active

- **What it does:** On-device OCR in the Vision framework with fast and accurate levels, language correction, custom words and bounding boxes per line; a newer Swift-native RecognizeTextRequest follows the older Objective-C style request.
- **Good at:** Fast on Apple silicon, free, private, multilingual with an accurate mode.
- **Weak at:** Apple platforms only; output is flat lines with boxes and no document structure; model is closed so you cannot tune it.
- **What people say:** HN commenters call it fast and surprisingly accurate and say it is faster and more accurate on Apple silicon than Tesseract.js, which one developer used only to stay portable. Another warns OCR output is not reliable enough to discard the source image.
- **Links:** [Home](https://developer.apple.com/documentation/vision/recognizing-text-in-images)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44879659)

### iOS-OCR-Server

**tool-app** · by community (riddleling) · memory need unknown · runs on apple, phone · licence: unknown · released 2025-08 · maintained

- **What it does:** Turns an iPhone into a local OCR web server using the Vision framework so other machines can send images over the network.
- **Good at:** Lets non-Apple machines borrow Apple's OCR.
- **Weak at:** Phones are poor 24/7 servers; the author said early speed on an iPhone SE 2 was not great and improved after switching to RecognizeTextRequest.
- **What people say:** HN commenters asked about concurrency and said OCR is not reliable enough to isolate its output from the source image.
- **Links:** [Repo](https://github.com/riddleling/iOS-OCR-Server)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44879659)
- **Popularity:** 2,101 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Turn your iPhone into a powerful local OCR server using Apple's Vision Framework.” [source](https://github.com/riddleling/iOS-OCR-Server)
- **Discussions that name it:** [1](https://github.com/riddleling/iOS-OCR-Server/issues/5) · [2](https://github.com/riddleling/iOS-OCR-Server/issues/8) · [3](https://github.com/riddleling/iOS-OCR-Server/issues/1)

### macos-vision-mcp

**tool-app** · by community (woladi) · memory need unknown · runs on apple · licence: MIT · released 2026-06 · early

- **What it does:** MCP server for Claude Code that uses Apple Vision for offline OCR of images and PDFs, plus face, barcode and rectangle detection and UI-element lookup, so the model gets extracted text rather than the image.
- **Good at:** Keeps screenshots and documents local; shows the trend of using OS OCR as a pre-processing step for LLM agents.
- **Weak at:** Tiny project (single-digit stars); Mac only.
- **Research note (no link, unverified):** Posted as a Show HN with almost no discussion.
- **Links:** [Repo](https://github.com/woladi/macos-vision-mcp)
- **Popularity:** 8 GitHub stars · licence on record: MIT

### ML Kit Text Recognition v2

**library** · by Google · small (bundled about 4 MB per script per architecture, unbundled about 260 KB) params · needs about 0.1 GB of memory (estimate) · runs on phone, cpu · licence: Proprietary free SDK (ML Kit terms) · released unknown · active

- **What it does:** On-device OCR for Android and iOS with separate Latin, Chinese, Devanagari, Japanese and Korean libraries returning blocks, lines, words and symbols with boxes and detected language.
- **Good at:** Tiny model; real-time for Latin script on most devices; bundled or Play-services download.
- **Weak at:** Slower for non-Latin scripts; wants characters at least 16 by 16 pixels; recurring issues about rotation, vertical text, Arabic and Cyrillic gaps; poor on tabular output.
- **What people say:** GitHub issues complain about image rotation, vertical text, Chinese and Cyrillic coverage, missing Arabic support and startup crashes. A HN commenter on receipt parsing says the document-scanner output is hard to use for tables.
- **Links:** [Repo](https://github.com/googlesamples/mlkit) · [Home](https://developers.google.com/ml-kit/vision/text-recognition/v2)
- **Discussion:** [1](https://github.com/googlesamples/mlkit/issues) · [2](https://news.ycombinator.com/item?id=40867744)
- **Popularity:** 4,311 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/googlesamples/mlkit/issues/975) · [2](https://github.com/googlesamples/mlkit/issues/180) · [3](https://github.com/googlesamples/mlkit/issues/810)

### ocrmac

**library** · by community (straussmaximilian) · memory need unknown · runs on apple · licence: MIT · released unknown · maintained

- **What it does:** Small Python wrapper around Apple Vision and Live Text that returns text, confidence and bounding box per string.
- **Good at:** One pip install gives Python access to the best free OCR on a Mac.
- **Weak at:** macOS only; Live Text mode has no recognition level or confidence control.
- **Research note (no link, unverified):** No forum thread read; about 550 GitHub stars.
- **Links:** [Repo](https://github.com/straussmaximilian/ocrmac)
- **Popularity:** 554 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A small Python wrapper to extract text from images on a Mac system.” [source](https://github.com/straussmaximilian/ocrmac)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38846282) · [2](https://github.com/straussmaximilian/ocrmac/issues/1) · [3](https://github.com/straussmaximilian/ocrmac/issues/11) · [4](https://news.ycombinator.com/item?id=44936482)

### PowerToys Text Extractor

**tool-app** · by Microsoft (PowerToys, open source) · memory need unknown · runs on cpu · licence: MIT (PowerToys) · released unknown · active

- **What it does:** Win+Shift+T screen-region OCR that copies text to the clipboard, built on Text-Grab and the Windows OCR engine.
- **Good at:** Zero-install for PowerToys users; works on images and video frames.
- **Weak at:** Needs the language pack for your language; output needs proofreading; Microsoft suggests Snipping Tool for screenshots.
- **What people say:** A commenter reports good success for OCR on Windows 10, including pulling text out of an Android-only app run in an emulator.
- **Links:** [Home](https://learn.microsoft.com/en-us/windows/powertoys/text-extractor)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40557755)

### Text-Grab

**tool-app** · by Joe Finney (community) · memory need unknown · runs on cpu, npu · licence: MIT · released unknown · active

- **What it does:** Windows OCR utility offering Windows OCR, the NPU Windows AI engine, Tesseract and direct UI-Automation text reading, with templates, regex and folder batch processing.
- **Good at:** Chooses between four engines; works offline; scoop and choco installs.
- **Weak at:** Windows only; quality depends on the engine and language packs.
- **Research note (no link, unverified):** No forum thread read; PowerToys' Text Extractor is built from this code.
- **Links:** [Repo](https://github.com/TheJoeFin/Text-Grab)
- **Popularity:** 5,107 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “When text gets trapped inside images, videos, PDFs, and parts of apps where you cannot select it, Text Grab helps you get it back out.” [source](https://github.com/TheJoeFin/Text-Grab)
- **Discussions that name it:** [1](https://github.com/TheJoeFin/Text-Grab/issues/228) · [2](https://github.com/TheJoeFin/Text-Grab/issues/351)

### VisionKit Live Text (ImageAnalyzer) and RecognizeDocumentsRequest

**library** · by Apple · memory need unknown · runs on apple, phone, npu · licence: Proprietary, ships with the OS · released unknown · active

- **What it does:** Live Text lets users select and act on text in images; the ocrmac README says its Live Text path is stronger than the plain Vision OCR. Newer RecognizeDocumentsRequest returns structured paragraphs, lists and tables.
- **Good at:** Better recognition than the plain Vision call per the ocrmac README; structured document output in the newer request.
- **Weak at:** Needs recent OS versions and Apple silicon; Live Text via ocrmac gives no confidence scores; Apple's doc pages did not load in this run so versions are not verified here.
- **Research note (no link, unverified):** Only the ocrmac README remark was found; no forum comparison was read.
- **Links:** [Repo](https://github.com/straussmaximilian/ocrmac) · [Home](https://developer.apple.com/documentation/visionkit/enabling-live-text-interactions-with-images)
- **Popularity:** 554 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/straussmaximilian/ocrmac/issues/1) · [2](https://github.com/straussmaximilian/ocrmac/issues/11) · [3](https://github.com/straussmaximilian/ocrmac/issues/4) · [4](https://github.com/straussmaximilian/ocrmac/issues/19)

### Windows App SDK Text Recognition (TextRecognizer)

**library** · by Microsoft · memory need unknown · runs on npu · licence: Proprietary, part of Windows AI APIs · released unknown · active

- **What it does:** Newer Windows AI API that finds characters, words, lines and polygon boundaries with confidence values; it runs only on devices with an NPU (Copilot+ PCs).
- **Good at:** Per Microsoft, faster and more accurate than the legacy OcrEngine; word polygons and confidence.
- **Weak at:** Exclusively NPU machines; small or illegible text gives wrong results per the docs.
- **Research note (no link, unverified):** No forum discussion read; Text-Grab exposes it as its WinAI engine option.
- **Links:** [Home](https://learn.microsoft.com/en-us/windows/ai/apis/text-recognition)

### Windows.Media.Ocr (OcrEngine)

**library** · by Microsoft · memory need unknown · runs on cpu · licence: Proprietary, ships with Windows 10 and 11 · released 2015 · maintained

- **What it does:** Built-in Windows OCR returning lines and words with positions; languages come from the user profile or installed Language.OCR capability packs.
- **Good at:** Free, offline and used by PowerToys Text Extractor, Text-Grab and ShareX.
- **Weak at:** Only languages with OCR packs installed; Microsoft's newer Windows App SDK docs call it the legacy engine and say the newer NPU APIs are faster and more accurate.
- **What people say:** HN commenters say PowerToys' OCR uses the built-in Windows engine, the same as ShareX, and one had good success with it on Windows 10.
- **Links:** [Home](https://learn.microsoft.com/en-us/uwp/api/windows.media.ocr.ocrengine)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40557755)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40773688) · [2](https://news.ycombinator.com/item?id=40660605) · [3](https://news.ycombinator.com/item?id=23436306) · [4](https://news.ycombinator.com/item?id=10411664)

### winocr

**library** · by community (GitHub30) · memory need unknown · runs on cpu · licence: MIT · released unknown · maintained

- **What it does:** Python package that calls the Windows OCR engine on Pillow or OpenCV images and can serve it over a small web API.
- **Good at:** Gives scripts access to the built-in Windows engine.
- **Weak at:** Tiny project (about 26 stars); Windows only.
- **Research note (no link, unverified):** No discussion found.
- **Links:** [Repo](https://github.com/GitHub30/winocr)
- **Popularity:** 26 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/GitHub30/winocr/issues/6) · [2](https://github.com/GitHub30/winocr/issues/3)

### Shape Detection API TextDetector (Chrome)

**library** · by Chrome / WICG · memory need unknown · runs on browser · licence: Web API (browser feature, behind a flag) · released unknown · stale

- **What it does:** Experimental browser text detector that returns text boxes and on some platforms the recognised characters, using the operating system's OCR.
- **Good at:** No library download if a platform supports it.
- **Weak at:** Behind an experimental flag; spec says it is not stable enough across platforms and scripts, so text detection was moved out of the standard track.
- **Research note (no link, unverified):** No forum discussion read; the Chrome docs themselves say to handle NotSupportedError.
- **Links:** [Home](https://developer.chrome.com/docs/capabilities/shape-detection)

## Where to watch

- Apple Developer Vision release notes and WWDC
- Windows AI APIs docs and PowerToys repo
- googlesamples/mlkit issues
- r/macapps and r/LocalLLaMA OCR threads
