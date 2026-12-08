# Face recognition and clustering

*Family: [Vision](README.md) · 22 entries · maturity: mature · researched 2026-12-02*

Detects faces, turns each into an embedding, and matches or groups them by person.

**Uses:** People albums in photo libraries; Door cameras and NVR face labels; Face verification and access control; Dataset curation and character grouping

## State of play

Almost every self-hosted stack runs a detect-align-embed-cluster pipeline: Immich uses InsightFace models (buffalo_l by default) with a modified DBSCAN, Frigate offers a small FaceNet and a large ArcFace, and PhotoPrism and digiKam moved to YuNet plus SFace. The big trap is licensing: InsightFace code is MIT but its pretrained models, including buffalo_l, are non-commercial research only, so commercial projects look to YuNet, SFace and AuraFace. Newer research models (AdaFace, EdgeFace) are non-commercial or need a licence, and a Frigate maintainer's own test found AdaFace not better than its current models. Clustering quality, not the embedder, is the usual complaint in big libraries. Face recognition also carries real privacy-law exposure (BIPA, GDPR), so the catalog entry should be read with that in mind. Liveness (anti-spoofing) is the usual missing piece in DIY face recognition; the open option is small MiniFASNet-class models, which are weak against serious attacks.

## What's still missing

A clearly commercial-safe, top-accuracy face recogniser with clean training data; today's permissive options (SFace, AuraFace) trade some accuracy for licensing safety.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AdaFace (and CVLface toolkit)](#adaface-and-cvlface-toolkit) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia | non-commercial; commercial use needs an MSU licence (CVLface toolkit is MIT but datasets and models carry terms) | maintained |
| [AuraFace](#auraface) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [BlazeFace / MediaPipe Face Detector](#blazeface--mediapipe-face-detector) | neural-model | 20 MB | ≤16 GB | cpu, phone, browser, mcu, npu | Apache-2.0 | maintained |
| [CompreFace](#compreface) | tool-app | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [DBSCAN / HDBSCAN clustering of face embeddings](#dbscan--hdbscan-clustering-of-face-embeddings) | classical-method | 0.1 GB | ≤16 GB | cpu | BSD (scikit-learn implementations) | maintained |
| [DeepFace](#deepface) | library | 0.5 GB | ≤16 GB | cpu, nvidia | MIT; wrapped model licences vary | active |
| [digiKam face recognition](#digikam-face-recognition) | tool-app | 1 GB | ≤16 GB | cpu, nvidia | GPL (desktop app) | active |
| [EdgeFace](#edgeface) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, npu | CC BY-NC-SA 4.0 (HF); check repo LICENSE | maintained |
| [Frigate face recognition](#frigate-face-recognition) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, amd, npu | MIT (app); model terms per upstream | active |
| [Immich facial recognition](#immich-facial-recognition) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, amd, apple, npu | AGPL-3.0 (app); InsightFace models non-commercial | active |
| [InsightFace antelopev2](#insightface-antelopev2) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | non-commercial research only (same terms) | maintained |
| [InsightFace buffalo_l (SCRFD + ArcFace R50)](#insightface-buffalo_l-scrfd--arcface-r50) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple, npu | Models: non-commercial research only (contact InsightFace for licensing); code MIT | active |
| [PhotoPrism faces](#photoprism-faces) | tool-app | 1 GB | ≤16 GB | cpu | AGPL-3.0 (app) | active |
| [Qualcomm Lightweight-Face-Detection](#qualcomm-lightweight-face-detection) | neural-model | 50 MB | ≤16 GB | phone, npu, cpu | BSD-3-Clause | active |
| [RetinaFace (retina-face package)](#retinaface-retina-face-package) | library | 0.5 GB | ≤16 GB | cpu, nvidia | MIT (package); original RetinaFace is from insightface | maintained |
| [SCRFD face detector](#scrfd-face-detector) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, npu | non-commercial research only (InsightFace models) | maintained |
| [SFace (OpenCV Zoo)](#sface-opencv-zoo) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, npu | Apache-2.0 (per Facet licence table) | maintained |
| [YuNet (OpenCV Zoo)](#yunet-opencv-zoo) | neural-model | 50 MB | ≤16 GB | cpu, phone, mcu, npu | MIT (per Facet licence table) | maintained |
| [face_recognition (dlib)](#face_recognition-dlib) | library | 0.3 GB | ≤16 GB | cpu, nvidia, phone | MIT | stale |
| [FaceNet (facenet-pytorch, Inception-ResNet-V1)](#facenet-facenet-pytorch-inception-resnet-v1) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | MIT code; weights trained on VGGFace2 or CASIA-WebFace (check dataset terms) | stale |
| [Silent-Face-Anti-Spoofing (MiniFASNet)](#silent-face-anti-spoofing-minifasnet) | neural-model | 50 MB | ≤16 GB | cpu, phone | Apache-2.0 | stale |
| [Ultra-Light-Fast-Generic-Face-Detector (UltraFace)](#ultra-light-fast-generic-face-detector-ultraface) | neural-model | 20 MB | ≤16 GB | cpu, phone, mcu, npu | MIT | stale |

## Entries

### AdaFace (and CVLface toolkit)

**neural-model** · by Michigan State University · R18/R50/R100, ViT variants params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia · licence: non-commercial; commercial use needs an MSU licence (CVLface toolkit is MIT but datasets and models carry terms) · released 2022 · maintained

- **What it does:** Quality-adaptive margin loss producing models meant to cope with low-quality images; CVLface packages AdaFace, ArcFace and CosFace training and Hugging Face checkpoints.
- **Good at:** Research-grade checkpoints and a full training/eval toolkit.
- **Weak at:** Licence; in Frigate's pipeline the maintainer found it clearly weaker.
- **What people say:** A Frigate maintainer tested AdaFace as a replacement and found more false positives than ArcFace or FaceNet at the same compute; the proposer agreed it was a no-go for now.
- **Links:** [Hugging Face](https://huggingface.co/minchul/cvlface_adaface_ir50_webface4m) · [Repo](https://github.com/mk-minchul/AdaFace)
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/discussions/23848)
- **Popularity:** 996 GitHub stars · 4 Hugging Face likes · 459 recent downloads

### AuraFace

**neural-model** · by fal.ai · ResNet100 ArcFace params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024 · maintained

- **What it does:** ArcFace-style recogniser trained on commercially usable data so it can replace buffalo_l in products; loads through InsightFace's API.
- **Good at:** Clean licence story; drop-in for InsightFace pipelines.
- **Weak at:** Slightly less accurate than buffalo_l per a Hugging Face benchmark; its repo ships SCRFD, which is non-commercial.
- **What people say:** A GitHub issue lists YuNet plus AuraFace as the commercially usable alternative to InsightFace but marks the training-data terms as unverified.
- **Links:** [Hugging Face](https://huggingface.co/fal/AuraFace-v1)
- **Discussion:** [1](https://github.com/ncoevoet/facet/blob/master/docs/THIRD_PARTY_MODELS.md)
- **Popularity:** 183 Hugging Face likes · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “AuraFace is a highly discriminative face recognition model designed using the Additive Angular Margin Loss approach.” [source](https://huggingface.co/fal/AuraFace-v1)
- **When to use it, from the project's page** (picked by a model, not rewritten): “AuraFace is tailored for scenarios requiring robust and accurate face recognition capabilities with minimal computational overhead.” [source](https://huggingface.co/fal/AuraFace-v1)

### BlazeFace / MediaPipe Face Detector

**neural-model** · by Google · tiny params · needs about 20 MB of memory (estimate) · runs on cpu, phone, browser, mcu, npu · licence: Apache-2.0 · released 2019 · maintained

- **What it does:** Sub-millisecond mobile face detector with six facial landmarks; Qualcomm publishes NPU-optimised exports.
- **Good at:** Extremely fast detection on phones and browsers.
- **Weak at:** Short-range front-camera focus; no recogniser.
- **What people say:** Practitioners say BlazeFace and FaceMesh are fragile: they fail on upside-down faces and are not built for liveness, so printed photos of a face can be detected.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/MediaPipe-Face-Detection)
- **Discussion:** [1](https://news.ycombinator.com/item?id=24152244)
- **Popularity:** 41 Hugging Face likes · 520 recent downloads · licence on record: apache-2.0

### CompreFace

**tool-app** · by Exadel · FaceNet / InsightFace backends params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020 · maintained

- **What it does:** Dockerised REST service for detection, recognition, verification, landmarks, mask, pose, age and gender with user roles and a web UI.
- **Good at:** Turnkey API for non-ML teams; local-only data.
- **Weak at:** Needs AVX CPU; underlying models inherit licence issues.
- **What people say:** Launched on HN as a free self-hosted face service; still referenced alongside DeepFace.
- **Links:** [Repo](https://github.com/exadel-inc/CompreFace)
- **Discussion:** [1](https://news.ycombinator.com/item?id=26214038)
- **Popularity:** 8,443 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Exadel CompreFace is a free and open-source face recognition service that can be easily integrated into any system without prior machine learning skills.” [source](https://github.com/exadel-inc/CompreFace)

### DBSCAN / HDBSCAN clustering of face embeddings

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD (scikit-learn implementations) · released 1996 · maintained

- **What it does:** Density-based clustering that groups embeddings into people without knowing how many there are, leaving outliers unassigned; Immich and PhotoPrism both build on DBSCAN.
- **Good at:** No cluster count needed; handles outliers; cheap.
- **Weak at:** Sensitive to the distance and min-points settings; incremental updates need custom handling.
- **What people say:** Immich's docs advise gentle tuning: relax one setting when tightening another.
- **Links:** [Home](https://docs.immich.app/features/facial-recognition)
- **Discussion:** [1](https://docs.photoprism.app/developer-guide/vision/face-recognition/)

### DeepFace

**library** · by Sefik Ilkin Serengil · wraps many params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT; wrapped model licences vary · released 2020 · active

- **What it does:** Python library wrapping VGG-Face, FaceNet, ArcFace, SFace, GhostFaceNet and Buffalo_L with detectors such as RetinaFace, YuNet and YOLO; also age, gender, emotion and anti-spoofing.
- **Good at:** One-call experimentation across models; default ONNX install is lightweight.
- **Weak at:** Models carry different licences and datasets; accuracy claims are the project's own.
- **What people say:** Frequently suggested on HN as the developer-friendly library; its README tells users to check licence types for production.
- **Links:** [Repo](https://github.com/serengil/deepface)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42584896)
- **Popularity:** 23,768 GitHub stars · licence on record: MIT

### digiKam face recognition

**tool-app** · by digiKam / KDE · YuNet + SFace params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL (desktop app) · released 2025-01 · active

- **What it does:** Desktop face tagging with YuNet detection and SFace embeddings plus a new classifier and a face-image-quality filter for training data.
- **Good at:** Strong desktop DAM with offline face tagging.
- **Weak at:** Users report accuracy falling off in very large libraries.
- **What people say:** KDE bug reports mention recognition becoming useless with many faces, while the developer said the 8.5 engine rewrite tested around 95 percent accurate.
- **Links:** [Home](https://digikam.org/news/2025-03-15-8.6.0_release_announcement)
- **Discussion:** [1](https://bugs.kde.org/show_bug.cgi?id=498024)

### EdgeFace

**neural-model** · by Idiap Research Institute · 1.2M to 18.2M params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, npu · licence: CC BY-NC-SA 4.0 (HF); check repo LICENSE · released 2023 · maintained

- **What it does:** CNN-Transformer hybrid for edge devices in XXS, XS, S and Base sizes with quantised variants; won an IJCB 2023 efficient face recognition competition.
- **Good at:** Smallest strong face embedder; ideal for phones and microcontroller-class budgets.
- **Weak at:** Non-commercial licence on the HF weights.
- **Research note (no link, unverified):** Research community favourite for compact face models; few self-host projects ship it because of licence.
- **Links:** [Hugging Face](https://huggingface.co/Idiap/EdgeFace-XS-GAMMA) · [Repo](https://github.com/otroshi/edgeface) · [Paper](https://arxiv.org/abs/2307.01838)
- **Popularity:** 194 GitHub stars · 1 Hugging Face likes · licence on record: cc-by-nc-sa-4.0

### Frigate face recognition

**tool-app** · by Frigate · small FaceNet / large ArcFace params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, npu · licence: MIT (app); model terms per upstream · released 2025 · active

- **What it does:** NVR enrichment that recognises faces from tracked persons; small runs on CPU, large wants a GPU/NPU; recognition is decided across many frames.
- **Good at:** Camera-friendly integration; sub labels in events.
- **Weak at:** No negative training; needs diverse enrolment photos; needs a person detection first.
- **What people say:** Docs warn against bulk-importing library photos and note diversity matters more than volume.
- **Links:** [Home](https://docs.frigate.video/configuration/face_recognition)
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/discussions/23848)

### Immich facial recognition

**tool-app** · by Immich · buffalo_l default; buffalo_m/s selectable params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, npu · licence: AGPL-3.0 (app); InsightFace models non-commercial · released 2023 · active

- **What it does:** Photo-library face detection and clustering using a modified incremental DBSCAN with a core-point threshold, a max-distance setting and a minimum detection score.
- **Good at:** Polished people albums with tunable thresholds and manual correction.
- **Weak at:** Switching models means reclustering from scratch; quality depends on queue size.
- **What people say:** Maintainers say bulk imports can give weaker clusters and that changing the recognition model discards clusters. Users rate its AI features above PhotoPrism's.
- **Links:** [Repo](https://github.com/immich-app/immich) · [Home](https://docs.immich.app/features/facial-recognition)
- **Discussion:** [1](https://github.com/immich-app/immich/discussions/5028) · [2](https://news.ycombinator.com/item?id=44426233)
- **Popularity:** 120,746 GitHub stars · licence on record: AGPL-3.0

### InsightFace antelopev2

**neural-model** · by InsightFace · larger ResNet100 pack params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: non-commercial research only (same terms) · released 2022 · maintained

- **What it does:** Larger InsightFace pack trained on Glint360k; selectable in Immich.
- **Good at:** Larger backbone for tougher faces on paper.
- **Weak at:** Not shown to beat buffalo_l in practice; Immich users reported missed detections.
- **What people say:** An Immich maintainer said there was no evidence antelopev2 performs better and possible evidence of the opposite.
- **Links:** [Hugging Face](https://huggingface.co/immich-app/antelopev2)
- **Discussion:** [1](https://github.com/immich-app/immich/discussions/5028)
- **Popularity:** 44 Hugging Face likes · licence on record: other

### InsightFace buffalo_l (SCRFD + ArcFace R50)

**neural-model** · by InsightFace · ~0.3 GB model pack params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple, npu · licence: Models: non-commercial research only (contact InsightFace for licensing); code MIT · released 2021 · active

- **What it does:** The most widely deployed open face pack: SCRFD detection, 5-point landmarks and an ArcFace embedding; the default in Immich and used by many Stable Diffusion face tools.
- **Good at:** High accuracy, easy ONNX pack, broad community support.
- **Weak at:** Commercial use requires a separate licence; also trained on data with non-commercial terms.
- **What people say:** Immich users find buffalo_l the safe default; a bug report noted antelopev2 missed faces where buffalo_l worked.
- **Links:** [Hugging Face](https://huggingface.co/immich-app/buffalo_l) · [Repo](https://github.com/deepinsight/insightface)
- **Discussion:** [1](https://github.com/immich-app/immich/discussions/5028) · [2](https://github.com/immich-app/immich/issues/21651)
- **Popularity:** 30,351 GitHub stars · 61 Hugging Face likes · 9 recent downloads · licence on record: other

### PhotoPrism faces

**tool-app** · by PhotoPrism · YuNet + SFace (new libraries); FaceNet legacy params · needs about 1 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 (app) · released 2020 · active

- **What it does:** Detects faces, creates embeddings, clusters with DBSCAN and asks you to confirm names; offers a faces migrate command to switch embedding model while keeping names.
- **Good at:** Simple CPU-only people tagging with a manual confirm step.
- **Weak at:** Clustering slows as tagged faces grow; some users say it misses faces.
- **What people say:** HN: one user said it misses many faces and clustering pegs a core after a few thousand tagged faces; another said it works quite well.
- **Links:** [Home](https://docs.photoprism.app/user-guide/ai/face-recognition/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44426233)

### Qualcomm Lightweight-Face-Detection

**neural-model** · by Qualcomm · small params · needs about 50 MB of memory (estimate) · runs on phone, npu, cpu · licence: BSD-3-Clause · released 2026 · active

- **What it does:** Qualcomm-designed face detector trained on a proprietary face dataset; pre-exported for Snapdragon NPUs.
- **Good at:** Permissive licence and ready NPU assets.
- **Weak at:** Proprietary training data; little third-party testing.
- **Research note (no link, unverified):** No notable forum discussion found.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/Lightweight-Face-Detection)
- **Popularity:** 8 Hugging Face likes · 265 recent downloads · licence on record: bsd-3-clause

### RetinaFace (retina-face package)

**library** · by serengil (port of InsightFace RetinaFace) · ResNet-50 or MobileNet backbone params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (package); original RetinaFace is from insightface · released 2019 · maintained

- **What it does:** pip-installable face detector returning boxes, confidence and five landmarks, with an aligned-crop helper; runs on ONNX Runtime, TensorFlow or PyTorch.
- **Good at:** Easy install and good on small and rotated faces; pairs with DeepFace.
- **Weak at:** Slower than YuNet or UltraFace on CPU; original model weights come from the InsightFace project, so check their terms.
- **Research note (no link, unverified):** Default detector backend inside DeepFace; commonly the first thing people try when OpenCV Haar cascades miss faces.
- **Links:** [Repo](https://github.com/serengil/retinaface)
- **Popularity:** 2,074 GitHub stars · licence on record: MIT

### SCRFD face detector

**neural-model** · by InsightFace · 0.5G to 34G FLOP variants params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: non-commercial research only (InsightFace models) · released 2021 · maintained

- **What it does:** Efficient face and 5-point-landmark detector in size ladders; Immich hosts a 34G variant.
- **Good at:** Strong small-face detection per FLOP.
- **Weak at:** Non-commercial weights; AuraFace's repo bundles it, so you must pick your detector separately.
- **Research note (no link, unverified):** Common detector in pipelines; Hugging Face notes warn it stays non-commercial.
- **Links:** [Hugging Face](https://huggingface.co/immich-app/scrfd_34g_gnkps)
- **Popularity:** 4 Hugging Face likes · licence on record: mit

### SFace (OpenCV Zoo)

**neural-model** · by OpenCV Zoo contributors · small params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, npu · licence: Apache-2.0 (per Facet licence table) · released 2021 · maintained

- **What it does:** 128-d face recogniser from the OpenCV Zoo; paired with YuNet it forms a fully permissive pipeline.
- **Good at:** Permissive licence, tiny, CPU-friendly.
- **Weak at:** Less accurate than big ArcFace models.
- **What people say:** digiKam 8.5 switched from OpenFace to SFace as faster and more accurate; PhotoPrism uses it for new libraries.
- **Links:** [Repo](https://github.com/opencv/opencv_zoo)
- **Discussion:** [1](https://digikam.org/news/2025-03-15-8.6.0_release_announcement) · [2](https://docs.photoprism.app/user-guide/ai/face-recognition/)
- **Popularity:** 1,156 GitHub stars · licence on record: Apache-2.0

### YuNet (OpenCV Zoo)

**neural-model** · by Shiqi Yu / OpenCV · tiny (~75k) params · needs about 50 MB of memory (estimate) · runs on cpu, phone, mcu, npu · licence: MIT (per Facet licence table) · released 2023 · maintained

- **What it does:** Millisecond-level face detector in the OpenCV Zoo, int8 and block-quantised ONNX builds; used by digiKam and PhotoPrism.
- **Good at:** Very small, CPU-fast, runs inside OpenCV DNN, commercially usable.
- **Weak at:** Detects faces roughly 10 to 300 px; lacks a recogniser itself.
- **What people say:** Recommended as the commercial-safe detection replacement for InsightFace in Facet's docs; digiKam adopted it as default in 8.5.
- **Links:** [Hugging Face](https://huggingface.co/opencv/face_detection_yunet) · [Paper](https://link.springer.com/article/10.1007/s11633-023-1423-y)
- **Discussion:** [1](https://docs.photoprism.app/user-guide/ai/face-recognition/)
- **Popularity:** 45 Hugging Face likes
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45946601)

### face_recognition (dlib)

**library** · by Adam Geitgey / Davis King (dlib) · 128-d dlib ResNet params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: MIT · released 2017 · stale

- **What it does:** Friendly Python wrapper over dlib's detector, landmarks and 128-d encoder with CLI tools and Docker examples; also the engine of several Nextcloud and LibrePhotos setups.
- **Good at:** Easiest pip-install start for hobby face matching.
- **Weak at:** Trained mostly on adults, confuses children at the default threshold; bias across groups; hundreds of open issues; not officially Windows.
- **What people say:** The README itself warns about children and ethnic-group accuracy differences; newer ONNX models have replaced it in most apps.
- **Links:** [Repo](https://github.com/ageitgey/face_recognition)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44426233)
- **Popularity:** 56,924 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “Recognize who appears in each photo.” [source](https://github.com/ageitgey/face_recognition)

### FaceNet (facenet-pytorch, Inception-ResNet-V1)

**neural-model** · by Tim Esler (port of David Sandberg weights) · ~25M (107 MB file) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT code; weights trained on VGGFace2 or CASIA-WebFace (check dataset terms) · released 2019 · stale

- **What it does:** 512-d embeddings with MTCNN detection; the model behind Frigate's small face recogniser.
- **Good at:** Light and CPU-runnable; Frigate says small is efficient on most CPUs.
- **Weak at:** Older; dataset licensing murky.
- **What people say:** In a Frigate maintainer test FaceNet held up slightly better than ArcFace on one metric on their small dataset; ArcFace is still documented as the accuracy choice.
- **Links:** [Repo](https://github.com/timesler/facenet-pytorch)
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/discussions/23848)
- **Popularity:** 5,178 GitHub stars · licence on record: MIT

### Silent-Face-Anti-Spoofing (MiniFASNet)

**neural-model** · by Minivision · 0.41-0.44M params · needs about 50 MB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2020 · stale

- **What it does:** Passive liveness check that tells a live face from a printed photo, screen replay or mask in a single RGB image, using a Fourier-spectrum auxiliary loss. Downstream projects repackage it as ONNX.
- **Good at:** Tiny and fast on phones (README gives about 20 ms on a mid-range phone chip); no user action needed.
- **Weak at:** README warns results vary with camera and scene, needs a full frontal face under about 30 degrees of rotation, and the higher-accuracy model was not open-sourced.
- **Research note (no link, unverified):** Used as the open baseline in attendance and kiosk projects; the README itself cautions that it is not a guarantee against real attacks.
- **Links:** [Repo](https://github.com/minivision-ai/Silent-Face-Anti-Spoofing)
- **Popularity:** 1,860 GitHub stars · licence on record: Apache-2.0

### Ultra-Light-Fast-Generic-Face-Detector (UltraFace)

**neural-model** · by Linzaer · about 0.3M params · needs about 20 MB of memory (estimate) · runs on cpu, phone, mcu, npu · licence: MIT · released 2019 · stale

- **What it does:** A face detector of about 1 MB (300 KB int8) at about 100 MFLOPs for 320x240 input, with ncnn, MNN, ONNX and OpenCV DNN inference code.
- **Good at:** Extremely small and fast on phones, Raspberry Pi and microcontroller-class boards.
- **Weak at:** Misses small and hard faces; README says larger input improves recall but raises false positives on close faces; test environments are old (Python 3.6, PyTorch 1.2).
- **Research note (no link, unverified):** Still the model that appears in many embedded face-detection tutorials, though newer YuNet covers the same niche with active maintenance.
- **Links:** [Repo](https://github.com/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB)
- **Popularity:** 7,555 GitHub stars · licence on record: MIT

## Where to watch

- deepinsight/insightface releases and licence notes
- immich-app/immich discussions and docs
- blakeblackshear/frigate discussions
- opencv/opencv_zoo
- mk-minchul/CVLface
- digiKam bug tracker
- Idiap EdgeFace updates
