# MediaPipe task bundles

*Family: [Ecosystems, hubs & catalogs](README.md) · 20 entries · maturity: moving-fast · researched 2026-12-02*

Ready-made, single-file model bundles (.task, .tflite, .litertlm) that Google's MediaPipe Tasks API loads to run vision, audio, text, embedding and small generative jobs on phones, browsers, desktops and boards.

**Uses:** hand, face and body tracking in webcams and phones; background blur and selfie segmentation; on-device sound, text and language classification; offline dictation, speech synthesis and RAG on a phone; gesture control of apps and games

## State of play

MediaPipe is now at 1.x (1.2.3 shipped 2026-11-11) and the Solutions guide lists 22 Tasks across vision, audio, text, retrieval and decision. The classic landmark and detector bundles (BlazeFace, Face Mesh, hand, pose, holistic, selfie segmentation, YAMNet, EfficientDet-Lite) are unchanged workhorses, and the 2023-era legacy mp.solutions API is officially unsupported since March 2023 even though old tutorials still use it. The new 2026 wave is generative and semantic: an on-device Audio Transcriber (Parakeet TDT), Text-to-Speech (Kokoro, PocketTTS, Phonon), Decision Maker (single-pass scoring of choices, booleans and rubrics), Semantic Retriever and Universal Embedder (EmbeddingGemma 2, text/image/audio in one space), and 200M Gemma proofreader and summarizer models. Bundles are now mirrored on Hugging Face under litert-community, which makes them easy to fetch without Google's CDN. Open problems people raise are landmark jitter, GPU delegates that silently fall back to CPU or fail on Jetson, Python-version wheel lag, and Model Maker (last PyPI release 2024-04) not covering pose or audio fine-tuning.

## What's still missing

No open pose model with COCO-17 skeleton, no multi-person landmark task, and no official fine-tuning path for the newer generative and decision tasks. Pose jitter is still unsolved in the model itself.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [MediaPipe Audio Classifier (YAMNet)](#mediapipe-audio-classifier-yamnet) | neural-model | 20 MB | ≤16 GB | cpu, phone, browser, apple, mcu, npu | Apache-2.0 (per litert-community HF card) | maintained |
| [MediaPipe Audio Transcriber (Parakeet TDT 0.6B v3 INT8)](#mediapipe-audio-transcriber-parakeet-tdt-06b-v3-int8) | neural-model | 1 GB | ≤16 GB | cpu, phone, browser, apple, nvidia, amd | CC-BY-4.0 (credit NVIDIA in your open-source notices) | active |
| [MediaPipe Decision Maker (Laya, GLiNER2.5-Decide, EmbeddingGemma)](#mediapipe-decision-maker-laya-gliner25-decide-embeddinggemma) | neural-model | 0.8 GB | ≤16 GB | cpu, phone, browser, apple | Laya bundle Apache-2.0; EmbeddingGemma and Gemma bundles under Gemma Terms | active |
| [MediaPipe Face Detector (BlazeFace short and full range)](#mediapipe-face-detector-blazeface-short-and-full-range) | neural-model | 50 MB | ≤16 GB | cpu, phone, browser, apple, nvidia, amd | Apache-2.0 (per litert-community HF card) | maintained |
| [MediaPipe Face Landmarker (Face Mesh V2 with blendshapes)](#mediapipe-face-landmarker-face-mesh-v2-with-blendshapes) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, browser, apple, nvidia, amd | Apache-2.0 (per litert-community HF card) | maintained |
| [MediaPipe framework and Tasks SDK](#mediapipe-framework-and-tasks-sdk) | library | ? | ? | cpu, phone, browser, apple, nvidia, amd | Apache-2.0 | active |
| [MediaPipe Gesture Recognizer](#mediapipe-gesture-recognizer) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, browser, apple, nvidia, amd | Apache-2.0 (per litert-community HF card) | maintained |
| [MediaPipe Hand Landmarker](#mediapipe-hand-landmarker) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, browser, apple, nvidia, amd | Apache-2.0 (per litert-community HF card) | maintained |
| [MediaPipe Holistic Landmarker](#mediapipe-holistic-landmarker) | neural-model | 0.2 GB | ≤16 GB | cpu, phone, browser, apple, nvidia, amd | Apache-2.0 (per litert-community HF card) | maintained |
| [MediaPipe Image Classifier and Image Embedder (EfficientNet-Lite0, MobileNet-V3)](#mediapipe-image-classifier-and-image-embedder-efficientnet-lite0-mobilenet-v3) | neural-model | 30 MB | ≤16 GB | cpu, phone, browser, apple, mcu | Apache-2.0 (per litert-community HF card) | maintained |
| [MediaPipe Image Segmenter (selfie, multiclass, hair, DeepLab-V3)](#mediapipe-image-segmenter-selfie-multiclass-hair-deeplab-v3) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, browser, apple, nvidia, amd | Apache-2.0 (per litert-community HF card) | maintained |
| [MediaPipe Interactive Segmenter (MagicTouch)](#mediapipe-interactive-segmenter-magictouch) | neural-model | 0.2 GB | ≤16 GB | cpu, phone, browser, apple, nvidia, amd | Apache-2.0 (per litert-community HF card) | active |
| [MediaPipe Object Detector (EfficientDet-Lite0 and Lite2)](#mediapipe-object-detector-efficientdet-lite0-and-lite2) | neural-model | 50 MB | ≤16 GB | cpu, phone, browser, apple, mcu | Apache-2.0 (per litert-community HF card) | maintained |
| [MediaPipe Pose Landmarker (BlazePose GHUM lite, full, heavy)](#mediapipe-pose-landmarker-blazepose-ghum-lite-full-heavy) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, browser, apple, nvidia, amd | Apache-2.0 (per litert-community HF card) | maintained |
| [MediaPipe Text Classifier, Text Embedder and Language Detector](#mediapipe-text-classifier-text-embedder-and-language-detector) | neural-model | 50 MB | ≤16 GB | cpu, phone, browser, apple | Apache-2.0 for MobileBERT, USE and language detector; Gemma Terms for the EmbeddingGemma bundle | maintained |
| [MediaPipe Text Proofreader and Text Summarizer (200M Gemma)](#mediapipe-text-proofreader-and-text-summarizer-200m-gemma) | neural-model | 0.35 GB | ≤16 GB | phone, apple, cpu | Gemma Terms of Use (Hugging Face cards; one Google page says Apache-2.0, so check the card) | active |
| [MediaPipe Text-to-Speech (Kokoro-82M, PocketTTS, Phonon-31M)](#mediapipe-text-to-speech-kokoro-82m-pockettts-phonon-31m) | neural-model | 0.5 GB | ≤16 GB | cpu, phone, browser, apple | Kokoro and Phonon Apache-2.0; PocketTTS CC-BY-4.0 (credit Kyutai) | active |
| [MediaPipe Universal Embedder and Semantic Retriever (EmbeddingGemma 2)](#mediapipe-universal-embedder-and-semantic-retriever-embeddinggemma-2) | neural-model | 1 GB | ≤16 GB | cpu, phone, browser, apple | Apache-2.0 (per MediaPipe docs) | active |
| [MediaPipe legacy Solutions (mp.solutions: Face Mesh, Hands, Pose, Holistic, Selfie Segmentation)](#mediapipe-legacy-solutions-mpsolutions-face-mesh-hands-pose-holistic-selfie-segmentation) | library | 0.1 GB | ≤16 GB | cpu, phone, browser | Apache-2.0 | superseded |
| [MediaPipe Model Maker](#mediapipe-model-maker) | library | ? | ? | cpu, nvidia | Apache-2.0 | stale |

## Entries

### MediaPipe Audio Classifier (YAMNet)

**neural-model** · by Google · about 3.7M params · needs about 20 MB of memory (estimate) · runs on cpu, phone, browser, apple, mcu, npu · licence: Apache-2.0 (per litert-community HF card) · released 2023 · maintained

- **What it does:** Labels audio clips or a live stream against 521 everyday sound classes such as speech, dog bark, siren and glass breaking.
- **Good at:** Sound-event awareness on a phone or Pi, on clips or a live stream.
- **Weak at:** Fixed AudioSet classes; mixed sound scenes get several weak labels instead of clean separation.
- **What people say:** A Model Maker thread says a custom audio classifier is not supported and the poster fell back to plain TensorFlow Lite training. YAMNet is also on Qualcomm AI Hub, which shows how widely it is reused.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/MediaPipe-AudioClassifier-YAMNet) · [Home](https://developers.google.com/edge/mediapipe/solutions/guide)
- **Discussion:** [1](https://github.com/google-ai-edge/mediapipe/issues/5162)
- **Popularity:** 4,433 recent downloads · licence on record: apache-2.0

### MediaPipe Audio Transcriber (Parakeet TDT 0.6B v3 INT8)

**neural-model** · by Google (model by NVIDIA) · 0.6B params · needs about 1 GB of memory (estimate) · runs on cpu, phone, browser, apple, nvidia, amd · licence: CC-BY-4.0 (credit NVIDIA in your open-source notices) · released 2026 · active

- **What it does:** Speech-to-text with punctuation and capitalisation for 25 European languages, packaged as one INT8 .litertlm file of about 615 MB with optional interim streaming results.
- **Good at:** Dictation and offline transcription inside an Android, iOS, web or Python app with one API.
- **Weak at:** Large first download; European languages only; Flutter GPU is limited to Apple platforms; the docs publish no accuracy or speed limits.
- **What people say:** Parakeet V3 is the model many Mac dictation tools already use, and users praise its near-instant output but note occasional stutter issues.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/parakeet-tdt-0.6b-v3) · [Home](https://developers.google.com/edge/mediapipe/solutions/audio/audio_transcriber)
- **Family** (as declared on Hugging Face): quantized from [Parakeet TDT 0.6B v3 (and v2)](../ecosystems-hubs-catalogs/nvidia-ngc-riva-tao.md#parakeet-tdt-06b-v3-and-v2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47040375)
- **Popularity:** 17 Hugging Face likes · 104,442 recent downloads · licence on record: cc-by-4.0

### MediaPipe Decision Maker (Laya, GLiNER2.5-Decide, EmbeddingGemma)

**neural-model** · by Google (Laya by Convai Innovations) · 149M to 740M (Laya 149M; Gemma 4 E2B or E4B optional) params · needs about 0.8 GB of memory (estimate) · runs on cpu, phone, browser, apple · licence: Laya bundle Apache-2.0; EmbeddingGemma and Gemma bundles under Gemma Terms · released 2026 · active

- **What it does:** Scores structured decisions in one forward pass instead of generating text: pick one of several options, answer a yes or no condition with a probability, or grade a rubric as an expected score.
- **Good at:** Fast, calibrated routing, triage and tagging where a small cross-encoder beats prompting a generative model; works on text and, with the larger EmbeddingGemma 2, on images and audio.
- **Weak at:** Cross-encoder windows are only 256 or 512 tokens; negated or unless-style conditions confuse the bi-encoder variants; Laya bundle is about 679 MB.
- **What people say:** Hacker News commenters discussing Google's cloud decisions API pointed straight at this on-device task as the local equivalent. A practitioner there warned that LLM yes and no log-probabilities are badly calibrated, which is the gap these models target, and another noted NLI models were the older version of the same idea.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/MediaPipe-DecisionMaker-Laya) · [Home](https://developers.google.com/edge/mediapipe/solutions/decision/decision_maker)
- **Family** (as declared on Hugging Face): quantized from [Laya (decision model)](../ecosystems-hubs-catalogs/ollama-library.md#laya-decision-model)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50456791)
- **Popularity:** 1,741 recent downloads · licence on record: apache-2.0

### MediaPipe Face Detector (BlazeFace short and full range)

**neural-model** · by Google · n/a (sub-1M) params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, apple, nvidia, amd · licence: Apache-2.0 (per litert-community HF card) · released 2023 · maintained

- **What it does:** Finds faces and returns a box plus six keypoints (eyes, nose, mouth, ear tragions). Two bundles: short range for selfie-distance faces and full range for faces further away.
- **Good at:** Very small and fast, so it works as the first stage in front of a landmarker or a face-recognition model on any phone or browser.
- **Weak at:** Boxes and six points only; no identity, age or expression. Short-range version misses small distant faces.
- **What people say:** Qualcomm AI Hub republishes it as MediaPipe-Face-Detection for Snapdragon NPUs. One GitHub user reports the Python face detection task running on CPU even though the GPU delegate was requested.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/MediaPipe-FaceDetector-BlazeFace-Short-Range) · [Home](https://developers.google.com/edge/mediapipe/solutions/guide)
- **Discussion:** [1](https://github.com/google-ai-edge/mediapipe/issues/5742)
- **Popularity:** 5,100 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Operating envelope: Designed for faces within ≈2 meters of the camera, where face bounding box sides are at least 20% of the corresponding image dimensions, at least 70% of the face lies within the frame, roll/pitch angles are within ±45°, and yaw is within ±90°.” [source](https://huggingface.co/litert-community/MediaPipe-FaceDetector-BlazeFace-Short-Range)

### MediaPipe Face Landmarker (Face Mesh V2 with blendshapes)

**neural-model** · by Google · n/a (few M) params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, apple, nvidia, amd · licence: Apache-2.0 (per litert-community HF card) · released 2023 · maintained

- **What it does:** Predicts 478 3D face landmarks, 52 ARKit-style expression blendshape weights and a head transformation matrix in real time from ordinary video.
- **Good at:** Driving avatars, face filters and gaze or expression tracking with no depth camera; the blendshapes plug straight into 3D character rigs.
- **Weak at:** Landmarks jitter on a still face unless you add your own smoothing; metric conversion of the normalised output is fiddly in the web build; one face model for every skin tone and camera is never perfect.
- **What people say:** The long-running complaint on GitHub is jitter in the landmark stream, and Google's answer has been to filter rather than retrain. Web developers ask how to turn normalised landmarks into metric space and end up reverse-engineering the facial transformation matrix.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/MediaPipe-FaceLandmarker) · [Home](https://developers.google.com/edge/mediapipe/solutions/guide)
- **Discussion:** [1](https://github.com/google-ai-edge/mediapipe/issues/4756) · [2](https://github.com/google-ai-edge/mediapipe/issues/4507)
- **Popularity:** 1 Hugging Face likes · 11,021 recent downloads · licence on record: apache-2.0

### MediaPipe framework and Tasks SDK

**library** · by Google · memory need unknown · runs on cpu, phone, browser, apple, nvidia, amd · licence: Apache-2.0 · released 2019 · active

- **What it does:** The runtime and graph framework behind all Tasks, with Python, Web, Android, iOS and Flutter packages. It now runs on LiteRT, the successor to TensorFlow Lite.
- **Good at:** One consistent API across five platforms; frequent releases (1.2.3 on 2026-11-11).
- **Weak at:** Python wheel lag for new Python versions; GPU delegate falls back to CPU or fails on Jetson; Bazel builds are heavy; Model Maker is effectively frozen.
- **What people say:** The classic error 'module mediapipe has no attribute solutions' still tops support threads because old tutorials use the legacy API. A Jetson user reports that GPU mode fails to initialise on arm64 and the team recorded it as a feature request.
- **Links:** [Repo](https://github.com/google-ai-edge/mediapipe) · [Home](https://developers.google.com/edge/mediapipe/solutions/guide)
- **Discussion:** [1](https://github.com/google-ai-edge/mediapipe/issues/1928) · [2](https://github.com/google-ai-edge/mediapipe/issues/5690) · [3](https://github.com/google-ai-edge/mediapipe/issues/5742)
- **Popularity:** 37,998 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google-ai-edge/mediapipe/issues/1325) · [2](https://github.com/google-ai-edge/mediapipe/issues/3130) · [3](https://github.com/google-ai-edge/mediapipe/issues/1162)

### MediaPipe Gesture Recognizer

**neural-model** · by Google · n/a (hand landmarker plus small classifier) params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, apple, nvidia, amd · licence: Apache-2.0 (per litert-community HF card) · released 2023 · maintained

- **What it does:** Chains the hand landmarker with a classifier that names common hand gestures (open palm, fist, thumbs up and similar) and returns them with the landmarks.
- **Good at:** Quick gesture-control prototypes; the classifier can be retrained for custom gestures with Model Maker.
- **Weak at:** A fixed small gesture vocabulary; custom gestures need your own labelled images and the aging Model Maker.
- **What people say:** Qualcomm AI Hub republishes the hand-gesture model as MediaPipe-Hand-Gesture-Recognition for Snapdragon NPUs. Model Maker users ask for newer backbones such as MobileNetV4 and say the tooling has not kept pace.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/MediaPipe-GestureRecognizer) · [Home](https://developers.google.com/edge/mediapipe/solutions/guide)
- **Discussion:** [1](https://github.com/google-ai-edge/mediapipe/issues/5538)
- **Popularity:** 1 Hugging Face likes · 5,391 recent downloads · licence on record: apache-2.0

### MediaPipe Hand Landmarker

**neural-model** · by Google · n/a (palm detector plus landmark net) params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, apple, nvidia, amd · licence: Apache-2.0 (per litert-community HF card) · released 2023 · maintained

- **What it does:** Palm detector plus a 21-point 3D hand landmark model that also reports left or right hand, for several hands at once.
- **Good at:** Webcam hand tracking, finger counting, air-drawing, sign-language and VR-style interaction on laptops and phones with no special hardware.
- **Weak at:** Hands held close to other hands or only partly in frame; first-person camera scenes; no wrist-to-forearm or full-arm pose.
- **What people say:** Hobbyist Show HN projects (a Linux desktop gesture controller, a webcam game controller, a vibe-coded physics demo driven by hand tracking) keep picking it as the first choice. An egocentric hand-tracking comparison reported it too weak to score when bystander hands were in view.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/MediaPipe-HandLandmarker-Full) · [Paper](https://research.google/blog/on-device-real-time-hand-tracking-with-mediapipe/) · [Home](https://developers.google.com/edge/mediapipe/solutions/guide)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50183076) · [2](https://news.ycombinator.com/item?id=40037619)
- **Popularity:** 10,325 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Intended applications: Predicting 2D screen and 3D world landmarks on prominently displayed hands in smartphone or webcam images and video streams for mobile AR, gesture recognition, and hand-control interfaces.” [source](https://huggingface.co/litert-community/MediaPipe-HandLandmarker-Full)

### MediaPipe Holistic Landmarker

**neural-model** · by Google · n/a (face, hand and pose nets combined) params · needs about 0.2 GB of memory (estimate) · runs on cpu, phone, browser, apple, nvidia, amd · licence: Apache-2.0 (per litert-community HF card) · released 2023 · maintained

- **What it does:** One pipeline that outputs face, both hands and body pose landmarks together for a single person.
- **Good at:** VTuber-style avatar driving and full-body motion capture from a plain webcam.
- **Weak at:** Only one person at a time and heavier than running one landmarker alone.
- **What people say:** Web developers asked early for a way to run Holistic in a Web Worker, which is still a common integration pain. It is the usual base for browser mocap toys.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/MediaPipe-HolisticLandmarker) · [Home](https://developers.google.com/edge/mediapipe/solutions/guide)
- **Discussion:** [1](https://github.com/google-ai-edge/mediapipe/issues/2506)
- **Popularity:** 3,084 recent downloads · licence on record: apache-2.0

### MediaPipe Image Classifier and Image Embedder (EfficientNet-Lite0, MobileNet-V3)

**neural-model** · by Google · about 5M params · needs about 30 MB of memory (estimate) · runs on cpu, phone, browser, apple, mcu · licence: Apache-2.0 (per litert-community HF card) · released 2023 · maintained

- **What it does:** Classifier labels an image with one of 1,000 ImageNet classes (5.4 MB int8). Embedder returns a feature vector for visual similarity search and can compare two images by cosine.
- **Good at:** Tiny download and trivial deployment; fine-tune the classifier head on a few hundred of your own photos with Model Maker.
- **Weak at:** ImageNet-era labels and features; modern CLIP or SigLIP embedders understand far more concepts.
- **Research note (no link, unverified):** Used mostly as teaching examples and for quick custom classifiers. For open-vocabulary search the community has moved to CLIP-family models, which Qualcomm AI Hub and Core ML both also ship.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/MediaPipe-ImageClassifier-EfficientNet-Lite0) · [Home](https://developers.google.com/edge/mediapipe/solutions/vision/image_classifier)
- **Popularity:** 2,919 recent downloads · licence on record: apache-2.0

### MediaPipe Image Segmenter (selfie, multiclass, hair, DeepLab-V3)

**neural-model** · by Google · n/a (about 16 MB multiclass model) params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, apple, nvidia, amd · licence: Apache-2.0 (per litert-community HF card) · released 2023 · maintained

- **What it does:** Pixel-level masks. The selfie multiclass bundle splits a person into background, hair, body skin, face skin, clothes and others; DeepLab-V3 gives general 20-class scenes; selfie square and landscape give a plain person mask.
- **Good at:** Video-call background blur and AR hair or clothes recolouring on-device at camera frame rate.
- **Weak at:** Small 256x256 masks have soft edges; fixed class sets; poor for anything but people and a few common objects.
- **Research note (no link, unverified):** The selfie model is also published by ONNX-community, Qualcomm AI Hub and Software Mansion (ExecuTorch), so many runtimes carry it.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/MediaPipe-ImageSegmenter-Selfie-Multiclass) · [Home](https://developers.google.com/edge/mediapipe/solutions/vision/image_segmenter)
- **Popularity:** 3,181 recent downloads · licence on record: apache-2.0

### MediaPipe Interactive Segmenter (MagicTouch)

**neural-model** · by Google · n/a (30.5 MB INT8 encoder plus decoder) params · needs about 0.2 GB of memory (estimate) · runs on cpu, phone, browser, apple, nvidia, amd · licence: Apache-2.0 (per litert-community HF card) · released 2026 · active

- **What it does:** Tap or scribble on an object and get its cut-out mask; the image is encoded once and each stroke only runs a small decoder, SAM-style but tiny.
- **Good at:** Photo-editing cut-outs in a browser or phone app at interactive speed.
- **Weak at:** 768x768 working resolution; masks are coarser than SAM-class models; one object per stroke set.
- **Research note (no link, unverified):** No sizeable forum thread yet; the bundle only reached the community hub in November 2026. Devs comparing with MobileSAM, EdgeTAM and FastSAM on Snapdragon will treat it as the smallest official option.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/MediaPipe-InteractiveSegmenter-MagicTouch) · [Home](https://developers.google.com/edge/mediapipe/solutions/vision/interactive_segmenter)
- **Popularity:** 3,089 recent downloads · licence on record: apache-2.0

### MediaPipe Object Detector (EfficientDet-Lite0 and Lite2)

**neural-model** · by Google · about 4M (Lite0) params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, apple, mcu · licence: Apache-2.0 (per litert-community HF card) · released 2023 · maintained

- **What it does:** COCO-style 80-class box detector in float16, float32 and int8 variants, wrapped with labels so the Tasks API can load it directly.
- **Good at:** Raspberry Pi and phone object detection with a one-line API; custom classes can be trained with Model Maker.
- **Weak at:** Older architecture than YOLO-family and RT-DETR models; accuracy on small objects is modest.
- **What people say:** Newer detectors (YOLO family, RF-DETR) are what Qualcomm AI Hub and Intel Geti now ship. Model Maker support for newer backbones such as MobileNetV4 is an open feature request.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/MediaPipe-ObjectDetector-EfficientDet-Lite0) · [Home](https://developers.google.com/edge/mediapipe/solutions/guide)
- **Discussion:** [1](https://github.com/google-ai-edge/mediapipe/issues/5538)
- **Popularity:** 5,849 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Intended applications: General-purpose multi-object localization and classification across common COCO categories (people, vehicles, animals, household items, food, etc.) in still images, video, and camera streams.” [source](https://huggingface.co/litert-community/MediaPipe-ObjectDetector-EfficientDet-Lite0)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Closed-vocabulary COCO detector (80 active object classes); objects outside COCO cannot be named.” “Not intended for safety-critical perception (autonomous driving, medical imaging, surveillance) without domain-specific fine-tuning and evaluation.” [source](https://huggingface.co/litert-community/MediaPipe-ObjectDetector-EfficientDet-Lite0)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43034693) · [2](https://news.ycombinator.com/item?id=24821762)

### MediaPipe Pose Landmarker (BlazePose GHUM lite, full, heavy)

**neural-model** · by Google · n/a (three sizes) params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, apple, nvidia, amd · licence: Apache-2.0 (per litert-community HF card) · released 2023 · maintained

- **What it does:** Tracks 33 body landmarks in image and world coordinates for one or a few people, with an optional person segmentation mask.
- **Good at:** Fitness, physio and dance apps where one person stands in front of a camera; the lite model is light enough for old phones.
- **Weak at:** Crowds, unusual or acrobatic poses and views from behind; jitter in the web build; not compatible with the 17-point COCO skeleton.
- **What people say:** Users want to fine-tune it because it underperforms on posterior views, but Model Maker does not support pose. Several GitHub threads over years say the jitter must be fixed in the model, not by filters.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/MediaPipe-PoseLandmarker-Lite) · [Paper](https://arxiv.org/abs/2006.10204) · [Home](https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker)
- **Discussion:** [1](https://github.com/google-ai-edge/mediapipe/issues/5295) · [2](https://github.com/google-ai-edge/mediapipe/issues/4507)
- **Popularity:** 7,985 recent downloads · licence on record: apache-2.0

### MediaPipe Text Classifier, Text Embedder and Language Detector

**neural-model** · by Google · 6M to 300M (MobileBERT 25.7 MB, USE 6.1 MB, EmbeddingGemma-300M) params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, apple · licence: Apache-2.0 for MobileBERT, USE and language detector; Gemma Terms for the EmbeddingGemma bundle · released 2023 · maintained

- **What it does:** Three small text tools: a MobileBERT sentiment classifier, a text embedder (100-dim Universal Sentence Encoder or the new EmbeddingGemma-300M bundle) and a detector for over 110 languages.
- **Good at:** Offline sentiment, language routing and semantic similarity inside apps with a few MB of model.
- **Weak at:** The sentiment model is English movie-review trained; USE vectors are short and old compared with modern embedders.
- **Research note (no link, unverified):** No forum threads found for these three tasks. The EmbeddingGemma bundle, under Gemma Terms rather than Apache-2.0, is where Google's text-embedding path now points.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/MediaPipe-LanguageDetector) · [Home](https://developers.google.com/edge/mediapipe/solutions/guide)
- **Popularity:** 1,910 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Not appropriate for human life-critical decisions, including financial, contractual, legal, or medical decisions.” [source](https://huggingface.co/litert-community/MediaPipe-LanguageDetector)

### MediaPipe Text Proofreader and Text Summarizer (200M Gemma)

**neural-model** · by Google · 0.2B params · needs about 0.35 GB of memory (estimate) · runs on phone, apple, cpu · licence: Gemma Terms of Use (Hugging Face cards; one Google page says Apache-2.0, so check the card) · released 2026 · active

- **What it does:** Two tiny mixed int4 and int8 Gemma models of about 118 MB each: one fixes spelling, grammar and style; the other writes a one or two sentence TLDR or 3 to 5 key points.
- **Good at:** Peak RAM around 200 to 350 MB, so they fit any phone and run offline.
- **Weak at:** No web build yet; English-centric small models; summaries and corrections are shallow compared with 1B-plus models.
- **Research note (no link, unverified):** Too new for forum discussion. The licence mismatch between Google's page and the Hugging Face cards is worth watching before shipping.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/MediaPipe-TextProofreader-200M) · [Home](https://developers.google.com/edge/mediapipe/solutions/text/text_proofreader)
- **Popularity:** 995 recent downloads · licence on record: gemma
- **When to use it, from the project's page** (picked by a model, not rewritten): “Intended applications: On-device grammar, spelling, and style proofreading while preserving the user's original meaning and tone without sending private text to the cloud.” [source](https://huggingface.co/litert-community/MediaPipe-TextProofreader-200M)

### MediaPipe Text-to-Speech (Kokoro-82M, PocketTTS, Phonon-31M)

**neural-model** · by Google (models by hexgrad, Kyutai and community) · 31M to 100M params · needs about 0.5 GB of memory (estimate) · runs on cpu, phone, browser, apple · licence: Kokoro and Phonon Apache-2.0; PocketTTS CC-BY-4.0 (credit Kyutai) · released 2026 · active

- **What it does:** Local text-to-speech that returns 24 kHz mono audio. Kokoro-82M (about 295 MB, 54 voices, 9 language variants), PocketTTS 100M (163 MB English or 760 MB multilingual) and the tiny English-only Phonon 31M (87 MB).
- **Good at:** One API across web, Android, iOS, Python and Flutter, so an app can ship offline voice without choosing a runtime.
- **Weak at:** You download and name the model files yourself; GPU only helps Kokoro and only on some platforms; each model covers a short language list.
- **Research note (no link, unverified):** Kokoro-82M already has Core ML (FluidInference and others) and OpenVINO conversions on Hugging Face. The tiny Phonon bundle is new enough that threads about it do not yet exist.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/Kokoro-82M) · [Home](https://developers.google.com/edge/mediapipe/solutions/audio/text_to_speech)
- **Family** (as declared on Hugging Face): quantized from [Kokoro-82M](../ecosystems-hubs-catalogs/hugging-face-hub.md#kokoro-82m)
- **Popularity:** 10 Hugging Face likes · 81,144 recent downloads · licence on record: apache-2.0

### MediaPipe Universal Embedder and Semantic Retriever (EmbeddingGemma 2)

**neural-model** · by Google · 270M, 440M or 740M params · needs about 1 GB of memory (estimate) · runs on cpu, phone, browser, apple · licence: Apache-2.0 (per MediaPipe docs) · released 2026 · active

- **What it does:** Embeds text, images and (in the 740M model) 16 kHz audio into one 768-dim space, and a retriever task stores vectors in SQLite or in memory and returns the nearest chunks for on-device RAG.
- **Good at:** Private semantic search over notes, photos and recordings on a phone or laptop without a vector-database server.
- **Weak at:** Vision needs the 440M or 740M model and audio only the 740M one; browsers keep the index in memory only; video is mentioned but not an accepted input.
- **What people say:** A developer indexed the entire Hacker News archive on a laptop integrated GPU through OpenVINO using EmbeddingGemma 2, a sign the family runs well outside Google runtimes. Commenters on the Decision API thread noted Google is plainly going multimedia with these embedders.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/embeddinggemma-2-740m-litert-lm) · [Home](https://developers.google.com/edge/mediapipe/solutions/retrieval/universal_embedder)
- **Family** (as declared on Hugging Face): fine-tuned from [embeddinggemma-2](../ecosystems-hubs-catalogs/ollama-library.md#embeddinggemma-2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50290767) · [2](https://news.ycombinator.com/item?id=50456791)
- **Popularity:** 55 Hugging Face likes · 150,736 recent downloads · licence on record: apache-2.0

### MediaPipe legacy Solutions (mp.solutions: Face Mesh, Hands, Pose, Holistic, Selfie Segmentation)

**library** · by Google · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 · released 2019 · superseded

- **What it does:** The original ready-made Python and JS solutions that wrapped each model in one call. Google ended support on 2023-03-01, kept the code and binaries as-is, and points to the matching Tasks (Face Landmarker, Hand Landmarker, Pose Landmarker, Holistic Landmarker).
- **Good at:** Still the shortest code for a webcam demo and the basis of thousands of tutorials and GitHub projects.
- **Weak at:** No fixes, no new Python versions, and a project that depends on it can break on a mediapipe upgrade.
- **What people say:** The import error 'module mediapipe has no attribute solutions' is a long-running GitHub thread, and its latest comment asks for Python 3.14 support.
- **Links:** [Home](https://developers.google.com/edge/mediapipe/solutions/guide)
- **Discussion:** [1](https://github.com/google-ai-edge/mediapipe/issues/1928)

### MediaPipe Model Maker

**library** · by Google · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2023 · stale

- **What it does:** Python transfer-learning toolkit that retrains MediaPipe image classifiers, object detectors, gesture recognisers and text classifiers on your own labelled data and exports a task bundle.
- **Good at:** Getting a custom classifier or gesture set working with a few hundred images and no deep-learning code.
- **Weak at:** Last PyPI release is 0.2.1.4 from April 2024; no pose, audio or newer backbones; install on Windows is a recurring complaint.
- **What people say:** Open requests ask for pose fine-tuning, MobileNetV4, and custom audio classifiers, and one poster went back to plain TensorFlow Lite. Nothing suggests Google plans to extend it.
- **Links:** [Repo](https://github.com/google-ai-edge/mediapipe) · [Home](https://developers.google.com/edge/mediapipe/solutions/guide)
- **Discussion:** [1](https://github.com/google-ai-edge/mediapipe/issues/5162) · [2](https://github.com/google-ai-edge/mediapipe/issues/5295) · [3](https://github.com/google-ai-edge/mediapipe/issues/5538)
- **Popularity:** 37,998 GitHub stars · licence on record: Apache-2.0

## Where to watch

- github.com/google-ai-edge/mediapipe releases and issues
- huggingface.co/litert-community (new bundles land here first)
- github.com/google-ai-edge/LiteRT-LM and litert-samples
- github.com/google-ai-edge/gallery (demo app)
- developers.google.com/edge/mediapipe/solutions/guide
- mediapipe-samples-web demo site
