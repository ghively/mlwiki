# Espressif ESP-SR / ESP-DL / ESP-WHO

*Family: [Ecosystems, hubs & catalogs](README.md) · 16 entries · maturity: moving-fast · researched 2026-12-02*

Espressif's microcontroller-class AI stack: ESP-SR for wake words, voice activity, noise and echo handling and offline voice commands; ESP-DL for running quantized neural networks on ESP32-S3, ESP32-P4 and ESP32-S31; and ESP-WHO for ready camera applications built on ESP-DL.

**Uses:** always-on wake word and offline voice commands on a few-dollar chip; smart speakers and toys with echo cancellation and beamforming; face, person, hand-gesture and pet detection on camera boards; tiny OCR and object detection on ESP32-P4 dev kits; custom sensor models such as EEG or motion classifiers

## State of play

ESP-SR 2.x is active: v2.6.0 (Oct 2026) adds WakeNet10s that runs on chips without SIMD such as ESP32, ESP32-C3, C5 and C6, WakeNet10 now covers eight languages, a new AEC for full-duplex use and GSC beamforming arrived in 2026, and TTS Pipeline V3 trains wake words from synthetic speech for Chinese, English, Japanese and French. ESP-DL 3.3 uses a FlatBuffers .espdl format and the ESP-PPQ quantizer with 8-bit, 16-bit and mixed w8a16 schemes, and its model zoo is a set of ESP-IDF components: YOLO11n and YOLO26 detection, pose and segmentation, face detection and recognition, tiny 0.36M-parameter ESPDet-Pico detectors, hand gestures, a MobileNetV2 classifier, person re-identification, speaker verification, classical motion and colour detection, and PP-OCR v6 tiny on ESP32-P4. ESP-WHO was refactored around ESP-DL and ESP32-P4 and drops several older chips. Licensing is the main trap: ESP-SR and ESP-WHO use an 'Espressif MIT' licence whose permission is granted for use on Espressif products, and the Ultralytics-derived esp-detection is AGPL-3.0. Practitioners report that wake word training is closed (custom wake words need Espressif's service or the free community-request process), and that quantizing custom models still takes patient debugging.

## What's still missing

No open recipe for training WakeNet models locally and no permissively licensed (non-AGPL) object-detection models for ESP chips. ESP-SR offers wake words and commands only; there is no general speech-to-text model for ESP chips, and command recognition covers Chinese and English only.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Audio Front-End (AFE) and VADNet](#audio-front-end-afe-and-vadnet) | neural-model | 3 MB | ≤16 GB | mcu | Espressif MIT licence | active |
| [ESP-Detection and ESPDet-Pico (cat, dog, hand, pedestrian detectors)](#esp-detection-and-espdet-pico-cat-dog-hand-pedestrian-detectors) | neural-model | 4 MB | ≤16 GB | mcu | AGPL-3.0 (based on Ultralytics YOLO11) | maintained |
| [ESP-DL (deep learning inference library) and ESP-PPQ](#esp-dl-deep-learning-inference-library-and-esp-ppq) | library | 10 MB | ≤16 GB | mcu | MIT (ESP-DL); Apache-2.0 (ESP-PPQ) | active |
| [ESP-DL hand gesture, MobileNetV2 classifier, person re-identification and speaker verification models](#esp-dl-hand-gesture-mobilenetv2-classifier-person-re-identification-and-speaker-verification-models) | neural-model | 8 MB | ≤16 GB | mcu | ESP-DL MIT (per-model upstream licences not individually checked) | active |
| [ESP-DL motion detection and colour detection (classical methods)](#esp-dl-motion-detection-and-colour-detection-classical-methods) | classical-method | 2 MB | ≤16 GB | mcu | MIT (ESP-DL); colour detection uses OpenCV-mobile | active |
| [ESP-DL YOLO11n and YOLO26 detection, pose and segmentation models](#esp-dl-yolo11n-and-yolo26-detection-pose-and-segmentation-models) | neural-model | 16 MB | ≤16 GB | mcu | ESP-DL code MIT; Ultralytics-derived weights follow AGPL-3.0 (confirm before shipping; esp-detection states AGPL) | active |
| [ESP-NN, esp-tflite-micro and ESP-DSP](#esp-nn-esp-tflite-micro-and-esp-dsp) | library | ? | ? | mcu | Apache-2.0 | active |
| [ESP-Skainet (voice assistant examples)](#esp-skainet-voice-assistant-examples) | library | ? | ? | mcu | Espressif licence (GitHub reports NOASSERTION) | maintained |
| [ESP-SR speech recognition framework](#esp-sr-speech-recognition-framework) | library | 1 MB | ≤16 GB | mcu | Espressif MIT licence (permission granted for use on Espressif products; GitHub reports no standard SPDX id); wake word models share the licence and are free for commercial use per Espressif | active |
| [ESP-WHO (camera AI application framework)](#esp-who-camera-ai-application-framework) | library | ? | ? | mcu | Espressif MIT licence (GitHub reports NOASSERTION) | maintained |
| [Espressif wake word customization and TTS-trained wake words](#espressif-wake-word-customization-and-tts-trained-wake-words) | tool-app | ? | ? | mcu | Free community wake words under a submission agreement; custom wake words go through Espressif's customization service (fees not verified) | active |
| [Human face detection and recognition (MSR+MNP two-stage and ESPDet-Pico face)](#human-face-detection-and-recognition-msrmnp-two-stage-and-espdet-pico-face) | neural-model | 8 MB | ≤16 GB | mcu | ESP-DL MIT; ESPDet-Pico derived from Ultralytics (AGPL per esp-detection) | active |
| [microWakeWord (community TFLite wake words for ESP32-S3)](#microwakeword-community-tflite-wake-words-for-esp32-s3) | library | 1 MB | ≤16 GB | mcu | Apache-2.0 | active |
| [MultiNet (offline speech command recognition: mn5q8, mn6, mn7)](#multinet-offline-speech-command-recognition-mn5q8-mn6-mn7) | neural-model | 5 MB | ≤16 GB | mcu | Espressif MIT licence | active |
| [PP-OCRv6 tiny on ESP32-P4](#pp-ocrv6-tiny-on-esp32-p4) | neural-model | 30 MB | ≤16 GB | mcu | Apache-2.0 upstream PaddleOCR; check Espressif component | active |
| [WakeNet (WakeNet9, 9s, 9l, 10, 10s wake word models)](#wakenet-wakenet9-9s-9l-10-10s-wake-word-models) | neural-model | 1 MB | ≤16 GB | mcu | Same Espressif MIT licence as ESP-SR; free for commercial use per the wake word thread | active |

## Entries

### Audio Front-End (AFE) and VADNet

**neural-model** · by Espressif · needs about 3 MB of memory (estimate) · runs on mcu · licence: Espressif MIT licence · released unknown · active

- **What it does:** Pipeline of acoustic echo cancellation, voice activity detection, blind source separation, noise suppression (classic and NSNet deep suppression), GSC beamforming and direction of arrival. VADNet (Feb 2025) replaces WebRTC VAD with a small neural detector.
- **Good at:** Clean microphone input for wake words in devices that also play audio; the two-mic AFE is certified for Alexa built-in.
- **Weak at:** Echo residue is common when the audio hardware path is not ideal; VAD cache returned silence in some versions until fixed in 2.1.5.
- **What people say:** An issue from a user of the xiaozhi-esp32 open assistant project reports leftover echo after AEC with a single mic plus a loopback channel and posted raw, loopback and processed recordings. A VAD issue about the cache containing silence was fixed in v2.1.5.
- **Links:** [Repo](https://github.com/espressif/esp-sr) · [Home](https://docs.espressif.com/projects/esp-sr/en/latest/esp32s3/audio_front_end/README.html)
- **Discussion:** [1](https://github.com/espressif/esp-sr/issues/206) · [2](https://github.com/espressif/esp-sr/issues/168)
- **Popularity:** 1,599 GitHub stars

### ESP-Detection and ESPDet-Pico (cat, dog, hand, pedestrian detectors)

**neural-model** · by Espressif · 0.36M params · needs about 4 MB of memory (estimate) · runs on mcu · licence: AGPL-3.0 (based on Ultralytics YOLO11) · released 2025-04 · maintained

- **What it does:** Training repo and ultra-light single-class detectors (0.36M parameters at 224 input) for cats, dogs, hands and pedestrians, exportable to ESP-DL.
- **Good at:** Training a custom single-object detector (for example a pet feeder trigger) that runs on an ESP32-S3 or P4.
- **Weak at:** AGPL-3.0 licence is a barrier to closed products; one class per model; repo has had few updates since March 2026.
- **What people say:** The comments are all GitHub issues, mostly about setup and deployment friction rather than praise. Users report dependency conflicts on pip install (onnxruntime vs esp-ppq), Python 3.8 compatibility bugs in the training script, and an out-of-box cat detection example that didn't work on the ESP32-P4 board. Others hit problems after quantizing and deploying: detection boxes came out much too small, and a custom YOLO11 digit model crashed with TIE728 acceleration on ESP32-S3 and ran slowly without it; one user also asked for the Pico model to be updated to YOLO26.
- **Links:** [Repo](https://github.com/espressif/esp-detection)
- **Discussion:** [1](https://github.com/espressif/esp-detection/issues/16) · [2](https://github.com/espressif/esp-detection/issues/2) · [3](https://github.com/espressif/esp-detection/issues/8) · [4](https://github.com/espressif/esp-detection/issues/7) · [5](https://github.com/espressif/esp-detection/issues/11) · [6](https://github.com/espressif/esp-detection/issues/17)
- **Popularity:** 186 GitHub stars · licence on record: AGPL-3.0

### ESP-DL (deep learning inference library) and ESP-PPQ

**library** · by Espressif · needs about 10 MB of memory (estimate) · runs on mcu · licence: MIT (ESP-DL); Apache-2.0 (ESP-PPQ) · released unknown · active

- **What it does:** ESP-IDF inference library with a FlatBuffers .espdl model format, int8, int16 and mixed w8a16 quantization, a static memory planner, dual-core scheduling, 8-bit LUT activations and per-channel quantization on ESP32-P4. ESP-PPQ quantizes ONNX, PyTorch and TensorFlow models; AutoQuant and agent skills search quantization settings automatically.
- **Good at:** Getting a small CNN or GRU model running on ESP32-S3 or P4 with a documented path from PyTorch; Oct 2026 operator work gave up to roughly 3x speedups on S3.
- **Weak at:** Operator coverage gaps (unsupported-operator reports are common); quantized output can differ from the simulated graph; a 5-class model quantized to always output one class; some Chinese-language only discussions.
- **What people say:** Open issues include a GRU model whose ESP32-S3 result differs from the quantized graph, a TCN failing to quantize with 'input does not bind exponents', and an EEGNet quantization problem. Espressif replies that int8 operators align with ESP-PPQ and int16 differ by about one unit.
- **Links:** [Repo](https://github.com/espressif/esp-dl) · [Home](https://docs.espressif.com/projects/esp-dl/en/latest/index.html)
- **Discussion:** [1](https://github.com/espressif/esp-dl/issues/287) · [2](https://github.com/espressif/esp-dl/issues/251) · [3](https://github.com/espressif/esp-dl/issues/241) · [4](https://github.com/espressif/esp-dl/issues/194)
- **Popularity:** 1,248 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “ESP-DL is a lightweight and efficient neural network inference framework designed specifically for ESP series chips.” “ESP-PPQ serves as the quantization tool for ESP-DL, capable of quantizing models from ONNX, Pytorch, and TensorFlow, and exporting them into the ESP-DL standard model format.” [source](https://github.com/espressif/esp-dl)
- **Discussions that name it:** [1](https://github.com/espressif/esp-dl/issues/66) · [2](https://github.com/espressif/esp-dl/pull/286) · [3](https://github.com/espressif/esp-dl/issues/59) · [4](https://github.com/espressif/esp-dl/issues/277)

### ESP-DL hand gesture, MobileNetV2 classifier, person re-identification and speaker verification models

**neural-model** · by Espressif · needs about 8 MB of memory (estimate) · runs on mcu · licence: ESP-DL MIT (per-model upstream licences not individually checked) · released unknown · active

- **What it does:** Hand gesture classifier (8-plus gestures) fed by a hand detector, a 1000-class MobileNetV2, a person re-identification feature extractor and a voiceprint verification model (ESP32-S31 and P4 only).
- **Good at:** Gesture control and voice-print unlock demos on camera or mic boards.
- **Weak at:** Small gesture vocabulary; ImageNet labels rarely match a product; speaker verification needs the newer chips.
- **Research note (no link, unverified):** The comments are about quantizing and deploying custom models with ESP-DL in general, not about these gesture, MobileNetV2, re-identification or speaker verification models. They report problems such as a quantized 5-class model always outputting the same class, wrong forward results, and quantization tool errors, so they say nothing useful about this entry.
- **Links:** [Repo](https://github.com/espressif/esp-dl/tree/master/models)
- **Popularity:** 1,248 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/espressif/esp-dl/issues/241) · [2](https://github.com/espressif/esp-dl/issues/66)

### ESP-DL motion detection and colour detection (classical methods)

**classical-method** · by Espressif · needs about 2 MB of memory (estimate) · runs on mcu · licence: MIT (ESP-DL); colour detection uses OpenCV-mobile · released unknown · active

- **What it does:** Frame-differencing motion detection and colour-threshold object tracking that run on all ESP32 chips including the ones with no AI acceleration.
- **Good at:** Cheap triggers (is something moving, track the red ball) before spending cycles on a neural model.
- **Weak at:** Sensitive to lighting and camera noise; no object identity.
- **Research note (no link, unverified):** ESP-WHO's refactor note says its old colour-detection example is not available in the new branch.
- **Links:** [Repo](https://github.com/espressif/esp-dl/tree/master/models/motion_detect)
- **Popularity:** 1,248 GitHub stars · licence on record: MIT

### ESP-DL YOLO11n and YOLO26 detection, pose and segmentation models

**neural-model** · by Espressif (models from Ultralytics) · about 2.6M (YOLO11n); YOLO26 nano class params · needs about 16 MB of memory (estimate) · runs on mcu · licence: ESP-DL code MIT; Ultralytics-derived weights follow AGPL-3.0 (confirm before shipping; esp-detection states AGPL) · released 2025-02 · active

- **What it does:** int8 COCO 80-class YOLO11n detector (640 and 320 input), YOLO11n-Pose, YOLO11n-Seg and the NMS-free YOLO26 for ESP32-S3, ESP32-S31 and ESP32-P4 as ESP-IDF components.
- **Good at:** Proof that a full COCO detector runs on a microcontroller; useful at the 320 input size on P4.
- **Weak at:** At 640x640 on ESP32-S3 a frame takes multiple seconds, so it is not real-time there; needs 8 to 32 MB PSRAM.
- **What people say:** A contributor PR for YOLO26n on ESP32-P4/S3 says the NMS-free model runs faster and a bit more accurately than the existing yolo11n baseline once a full quantization pipeline (PTQ, TQT, LUT fusion) is used. Other issue reports are about general ESP-DL quantization problems, such as a quantized model always outputting one class and wrong forward results, rather than these YOLO models specifically.
- **Links:** [Repo](https://github.com/espressif/esp-dl/tree/master/models/coco_detect)
- **Discussion:** [1](https://github.com/espressif/esp-dl/pull/286) · [2](https://github.com/espressif/esp-dl/issues/241) · [3](https://github.com/espressif/esp-dl/issues/66)
- **Popularity:** 1,248 GitHub stars · licence on record: MIT

### ESP-NN, esp-tflite-micro and ESP-DSP

**library** · by Espressif · memory need unknown · runs on mcu · licence: Apache-2.0 · released unknown · active

- **What it does:** ESP-NN supplies optimised neural-network kernels, esp-tflite-micro is TensorFlow Lite for Microcontrollers for ESP chips, and ESP-DSP gives FFT, filters and other classical signal-processing blocks.
- **Good at:** TFLite Micro compatibility for existing models and classical DSP (FFT, filters) before or instead of a neural net.
- **Weak at:** ESP-DSP was last pushed in May 2026.
- **What people say:** Commenters credit esp-nn with well-optimised low-level kernels on the ESP32-S3 vector instructions, and one calls it a good starting point for TinyML work. One commenter who read its code found it aimed more at DSP workloads than at neural networks.
- **Links:** [Repo](https://github.com/espressif/esp-tflite-micro)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39025682) · [2](https://news.ycombinator.com/item?id=34226647) · [3](https://news.ycombinator.com/item?id=39039807)
- **Popularity:** 725 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/espressif/esp-tflite-micro/issues/30) · [2](https://github.com/espressif/esp-tflite-micro/issues/27) · [3](https://github.com/espressif/esp-tflite-micro/issues/108) · [4](https://github.com/espressif/esp-tflite-micro/pull/107)

### ESP-Skainet (voice assistant examples)

**library** · by Espressif · memory need unknown · runs on mcu · licence: Espressif licence (GitHub reports NOASSERTION) · released unknown · maintained

- **What it does:** Example projects that combine wake word, command recognition and AFE for ESP32-S3 boards such as the Korvo family.
- **Good at:** Starting point for building a voice-controlled device.
- **Weak at:** README claim of up to 200 commands is older than ESP-SR's 300; ESP32-S3 recommended.
- **Links:** [Repo](https://github.com/espressif/esp-skainet)
- **Popularity:** 1,009 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “ESP-Skainet is Espressif's intelligent voice assistant, which currently supports the Wake Word Engine and Speech Commands Recognition.” “ESP-Skainet enables convenient development of wake word detection and speech command recognition applications based on Espressif's ESP32 series chips.” [source](https://github.com/espressif/esp-skainet)
- **When to use it, from the project's page** (picked by a model, not rewritten): “With ESP-Skainet, you can easily build wake word and command recognition solutions.” [source](https://github.com/espressif/esp-skainet)
- **Discussions that name it:** [1](https://github.com/espressif/esp-skainet/issues/42) · [2](https://github.com/espressif/esp-skainet/issues/101) · [3](https://github.com/espressif/esp-skainet/issues/88) · [4](https://github.com/espressif/esp-skainet/issues/45) · [5](https://github.com/espressif/esp-skainet/issues/18)

### ESP-SR speech recognition framework

**library** · by Espressif · needs about 1 MB of memory (estimate) · runs on mcu · licence: Espressif MIT licence (permission granted for use on Espressif products; GitHub reports no standard SPDX id); wake word models share the licence and are free for commercial use per Espressif · released 2018 · active

- **What it does:** ESP-IDF component bundling the audio front-end (AFE), WakeNet wake word engine, VADNet voice activity detector, MultiNet offline command recognition and a speech synthesis module. V2.0 shipped in Feb 2025 and v2.6.0 in Oct 2026.
- **Good at:** Full offline voice pipeline on an ESP32-S3 or ESP32-P4 board; the two-mic AFE is qualified for Amazon Alexa built-in devices.
- **Weak at:** Licence is tied to Espressif hardware; training code for wake words is not open, and the GitHub thread asking for local training got the answer that the training part is not open-sourced.
- **What people say:** On HN a commenter says wake word is not expensive because it can be done on an ESP32, while another notes that generating wake word data is a heavy process. A Chinese-language issue asking to train wake words locally was answered that you may swap in other open wake word models but Espressif's training is not open.
- **Links:** [Repo](https://github.com/espressif/esp-sr) · [Home](https://docs.espressif.com/projects/esp-sr/en/latest/esp32s3/index.html)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46629682) · [2](https://news.ycombinator.com/item?id=36481263) · [3](https://github.com/espressif/esp-sr/issues/146)
- **Popularity:** 1,599 GitHub stars
- **Discussions that name it:** [1](https://github.com/espressif/esp-sr/issues/176) · [2](https://github.com/espressif/esp-sr/issues/206) · [3](https://github.com/espressif/esp-sr/issues/100)

### ESP-WHO (camera AI application framework)

**library** · by Espressif · memory need unknown · runs on mcu · licence: Espressif MIT licence (GitHub reports NOASSERTION) · released unknown · maintained

- **What it does:** Example-driven framework built on ESP-DL for face detection and recognition, pedestrian detection, object detection and tracking, QR-code recognition and PP-OCR, for ESP32-S3-EYE, Korvo-2 and ESP32-P4 boards; supports ESP-IDF 5.4 to 6.1 and LVGL displays.
- **Good at:** Ready camera applications with an asynchronous camera and model pipeline for higher frame rates.
- **Weak at:** ESP32, ESP32-S2 and some old examples (cat face, colour detect) are not available in the refactored branch; build and pin-configuration issues dominate the tracker.
- **What people say:** Open issues ask where to configure the LCD, camera and buttons on an ESP32-S3 and report a compilation error with ESP-IDF 6.0 (xCoreID).
- **Links:** [Repo](https://github.com/espressif/esp-who)
- **Discussion:** [1](https://github.com/espressif/esp-who/issues/314) · [2](https://github.com/espressif/esp-who/issues/331)
- **Popularity:** 2,188 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=33740356) · [2](https://github.com/espressif/esp-who/issues/188) · [3](https://github.com/espressif/esp-who/issues/30)

### Espressif wake word customization and TTS-trained wake words

**tool-app** · by Espressif · memory need unknown · runs on mcu · licence: Free community wake words under a submission agreement; custom wake words go through Espressif's customization service (fees not verified) · released 2024 · active

- **What it does:** Espressif trains WakeNet models for requested wake words using synthetic TTS samples (Pipeline V2, then V3 for Chinese, English, Japanese and French), or through a separate customization service for more exclusive wake words.
- **Good at:** Quickly getting a branded or localised wake word without recording thousands of people.
- **Weak at:** No open training script; a submission agreement and project or vote requirement apply.
- **What people say:** Users keep requesting wake words in the megathread and ask for local training; Espressif says the training pipeline is not open-sourced.
- **Links:** [Home](https://docs.espressif.com/projects/esp-sr/en/latest/esp32s3/wake_word_engine/ESP_Wake_Words_Customization.html)
- **Discussion:** [1](https://github.com/espressif/esp-sr/issues/88) · [2](https://github.com/espressif/esp-sr/issues/146)

### Human face detection and recognition (MSR+MNP two-stage and ESPDet-Pico face)

**neural-model** · by Espressif · sub-1M params · needs about 8 MB of memory (estimate) · runs on mcu · licence: ESP-DL MIT; ESPDet-Pico derived from Ultralytics (AGPL per esp-detection) · released unknown · active

- **What it does:** A two-stage face detector (candidate finder MSR then refiner MNP) and single-stage ESPDet-Pico face detectors at 224 or 416 input, plus a feature-extraction and ID-matching face recognition model with an on-device feature database.
- **Good at:** Face lock, attendance and access-control demos on camera boards without a server.
- **Weak at:** Low-resolution inputs on a microcontroller; recognition depends on lighting and enrolment quality.
- **What people say:** ESP-WHO's most common issues are build failures and camera pin configuration rather than model quality.
- **Links:** [Repo](https://github.com/espressif/esp-dl/tree/master/models/human_face_detect)
- **Discussion:** [1](https://github.com/espressif/esp-who/issues/188) · [2](https://github.com/espressif/esp-who/issues/314)
- **Popularity:** 1,248 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/espressif/esp-dl/issues/241) · [2](https://github.com/espressif/esp-dl/issues/66) · [3](https://github.com/espressif/esp-dl/issues/277)

### microWakeWord (community TFLite wake words for ESP32-S3)

**library** · by community · n/a (microcontroller scale) params · needs about 1 MB of memory (estimate) · runs on mcu · licence: Apache-2.0 · released 2024-02 · active

- **What it does:** A TensorFlow wake word training framework using synthetic sample generation, aimed at microcontrollers; an open alternative to Espressif's closed wake word training.
- **Good at:** Training your own wake word with open code and running it as a TFLite Micro model on ESP32-S3 devices.
- **Weak at:** The research did not verify device support or accuracy claims beyond the repo description.
- **What people say:** A Show HN in February 2024 introduced it as a TensorFlow Lite for microcontrollers model.
- **Links:** [Repo](https://github.com/kahrendt/microWakeWord)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39462845)
- **Popularity:** 46 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50566992) · [2](https://news.ycombinator.com/item?id=47411044)

### MultiNet (offline speech command recognition: mn5q8, mn6, mn7)

**neural-model** · by Espressif · needs about 5 MB of memory (estimate) · runs on mcu · licence: Espressif MIT licence · released unknown · active

- **What it does:** Recognises up to 300 Chinese or English spoken commands you add at run time as text, with no retraining; mn7 is the newest and the only version on ESP32-P4 and ESP32-S31, while ESP32-S3 also supports mn5q8 and mn6.
- **Good at:** Smart-home style commands (turn on the bedroom light) completely offline on a microcontroller.
- **Weak at:** Chinese and English only; limited command count; no free-form speech (use a cloud or larger ASR for that).
- **Research note (no link, unverified):** ESP-Skainet ships WakeNet plus MultiNet examples.
- **Links:** [Repo](https://github.com/espressif/esp-sr) · [Home](https://docs.espressif.com/projects/esp-sr/en/latest/esp32s3/speech_command_recognition/README.html)
- **Popularity:** 1,599 GitHub stars
- **Discussions that name it:** [1](https://github.com/espressif/esp-sr/issues/102) · [2](https://github.com/espressif/esp-sr/issues/100)

### PP-OCRv6 tiny on ESP32-P4

**neural-model** · by Espressif (model by Baidu PaddlePaddle) · needs about 30 MB of memory (estimate) · runs on mcu · licence: Apache-2.0 upstream PaddleOCR; check Espressif component · released 2026-07 · active

- **What it does:** On-device recognition of Chinese, English and 46 Latin-script languages from camera frames on an ESP32-P4.
- **Good at:** Reading labels, meters and signs without a network.
- **Weak at:** ESP32-P4 only.
- **Research note (no link, unverified):** New in July 2026, with an ESP-WHO example.
- **Links:** [Repo](https://github.com/espressif/esp-dl/tree/master/models/pp_ocr_v6)
- **Popularity:** 1,248 GitHub stars · licence on record: MIT

### WakeNet (WakeNet9, 9s, 9l, 10, 10s wake word models)

**neural-model** · by Espressif · n/a (sub-megabyte class) params · needs about 1 MB of memory (estimate) · runs on mcu · licence: Same Espressif MIT licence as ESP-SR; free for commercial use per the wake word thread · released 2018 · active

- **What it does:** Small always-on wake word detectors. WakeNet9 and 9l (9l is tuned for very fast speech and costs about 1.3x the CPU and memory) are the full versions; 9s and 10s run without PSRAM or SIMD (ESP32-C3, C5, C6, ESP32). WakeNet10 comes in w16a16 and w8a16 quantization and covers Chinese, English, Japanese, French, German, Spanish, Portuguese and Russian.
- **Good at:** Ready wake words such as Hi ESP, Hi Lexin, Alexa, Nihao Xiaozhi and localized Hello ESP phrases at no cost.
- **Weak at:** Only the supplied wake words and Espressif-trained custom ones; Arabic and Korean still planned; brand wake words need rights holders' permission.
- **What people say:** The community request thread has 617 comments; Espressif says TTS-trained models reach a large fraction of the quality of human-recorded ones and new wake words now require a project link or more than five upvotes.
- **Links:** [Repo](https://github.com/espressif/esp-sr) · [Home](https://docs.espressif.com/projects/esp-sr/en/latest/esp32s3/wake_word_engine/README.html)
- **Discussion:** [1](https://github.com/espressif/esp-sr/issues/88) · [2](https://github.com/espressif/esp-sr/issues/146)
- **Popularity:** 1,599 GitHub stars
- **Discussions that name it:** [1](https://github.com/espressif/esp-sr/issues/176) · [2](https://github.com/espressif/esp-sr/issues/102)

## Where to watch

- github.com/espressif/esp-sr (CHANGELOG and issue #88 wake word requests)
- github.com/espressif/esp-dl (news section)
- github.com/espressif/esp-who
- components.espressif.com (model components)
- github.com/espressif/esp-detection
- github.com/78/xiaozhi-esp32 (large community voice-assistant project built on ESP-SR)
- Espressif developer forum and ESP32.com
