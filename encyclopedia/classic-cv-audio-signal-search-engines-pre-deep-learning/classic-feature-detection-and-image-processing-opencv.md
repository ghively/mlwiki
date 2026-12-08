# Classic feature detection and image processing (OpenCV)

*Family: [Classic CV, audio signal & search engines (pre-deep-learning)](README.md) · 32 entries · maturity: mature · researched 2026-12-02*

Finds corners, edges, blobs and keypoints in images and transforms pixels with hand-designed maths (filters, morphology, geometry) rather than learned weights.

**Uses:** panorama stitching and image alignment; aligning scanned documents to templates before OCR; camera calibration and fiducial-marker tracking; pre-processing for neural pipelines; keypoint matching feeding SfM and SLAM; barcode reading and near-duplicate image hashing

## State of play

OpenCV 5.0.0 shipped on 2026-06-06 (5.1.0 followed on 2026-11-06), the first major version since 4.0: it needs C++17, drops the legacy C API, splits calib3d into calib, geometry, stereo and ptcloud, renames features2d to features, and moves SURF, BRIEF, FREAK, Haar cascades, HOG, the ml module and G-API out to opencv_contrib (SIFT, ORB, FAST and MSER stay in the main repo). Its new DNN engine is CPU-only for now, so GPU users are told to keep the classic engine or route through ONNX Runtime. Around it the Python stack (scikit-image, Kornia, Pillow, libvips) covers most day-to-day image processing, and Albumentations has changed licence. The big trend is learned local features (SuperPoint plus LightGlue, XFeat, and the new LoMa matcher, which COLMAP 4.2 now loads) replacing SIFT and ORB inside structure-from-motion, while classic detectors stay the default where there are no weights to ship, no GPU, or a tiny CPU budget. Open problems are mostly licensing (several learned extractors carry non-commercial weights) and API churn between OpenCV 4 and 5.

## What's still missing

No open, permissively licensed learned keypoint extractor matches SuperPoint quality with a clean commercial licence except XFeat and the new commercially-trained LoMa weights; classic-feature tutorials are still mostly written for OpenCV 4 and are going stale for 5.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AKAZE, KAZE and BRISK](#akaze-kaze-and-brisk) | classical-method | 50 MB | ≤16 GB | cpu, phone | Free; implementations in OpenCV (Apache-2.0) | maintained |
| [Albumentations and AlbumentationsX](#albumentations-and-albumentationsx) | library | 0.2 GB | ≤16 GB | cpu | Original repo MIT but archived 2025-06; successor AlbumentationsX is AGPL-3.0 or commercial | maintained |
| [ALIKED](#aliked) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | BSD-3-Clause | maintained |
| [AprilTag and OpenCV ArUco fiducial markers](#apriltag-and-opencv-aruco-fiducial-markers) | classical-method | 50 MB | ≤16 GB | cpu, phone, mcu | BSD-2-Clause (AprilTag C library); ArUco in OpenCV under Apache-2.0 | maintained |
| [BoofCV](#boofcv) | library | 0.2 GB | ≤16 GB | cpu, phone | Apache-2.0 | active |
| [Canny, Sobel and Hough transforms](#canny-sobel-and-hough-transforms) | classical-method | 50 MB | ≤16 GB | cpu, nvidia, apple, phone, mcu | Free; implementations in OpenCV (Apache-2.0) and scikit-image (BSD-3-Clause) | mature |
| [DeDoDe (detect, do not describe)](#dedode-detect-do-not-describe) | neural-model | 2 GB | ≤16 GB | nvidia | MIT (DINOv2-based descriptor-G under Apache-2.0) | maintained |
| [DISK (learned keypoints)](#disk-learned-keypoints) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [dlib](#dlib) | library | 0.2 GB | ≤16 GB | cpu, nvidia | BSL-1.0 (Boost) | maintained |
| [EfficientLoFTR](#efficientloftr) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | see repo LICENSE (not confirmed) | active |
| [FAST, Harris, Shi-Tomasi corners and MSER regions](#fast-harris-shi-tomasi-corners-and-mser-regions) | classical-method | 50 MB | ≤16 GB | cpu, phone, mcu | Free; implementations in OpenCV (Apache-2.0) | mature |
| [Halide](#halide) | library | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser, npu | MIT | active |
| [imagehash (perceptual hashes)](#imagehash-perceptual-hashes) | library | 50 MB | ≤16 GB | cpu | BSD-2-Clause | active |
| [ImageMagick](#imagemagick) | tool-app | 0.1 GB | ≤16 GB | cpu, apple, phone | ImageMagick License (permissive, Apache-style) | active |
| [Kornia](#kornia) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [libvips](#libvips) | library | 0.1 GB | ≤16 GB | cpu, apple, phone | LGPL-2.1-or-later | active |
| [LoMa (local feature matching revisited)](#loma-local-feature-matching-revisited) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT code; extra weights trained only on commercially licensed data released separately | active |
| [OpenCV](#opencv) | library | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | Apache-2.0 | active |
| [OpenCV Zoo (ONNX models for cv.dnn)](#opencv-zoo-onnx-models-for-cvdnn) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, phone, npu | Apache-2.0 for the repo; each model keeps its own licence | maintained |
| [ORB (oriented FAST and rotated BRIEF)](#orb-oriented-fast-and-rotated-brief) | classical-method | 50 MB | ≤16 GB | cpu, nvidia, apple, phone, mcu | Free; implementation in OpenCV (Apache-2.0) | maintained |
| [Pillow](#pillow) | library | 50 MB | ≤16 GB | cpu | HPND (permissive, MIT-style) | active |
| [PoseLib](#poselib) | library | 0.2 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [RoMa and RoMa v2 (dense feature matchers)](#roma-and-roma-v2-dense-feature-matchers) | neural-model | ? | ? | nvidia | MIT | active |
| [scikit-image](#scikit-image) | library | 0.2 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [SIFT (scale-invariant feature transform)](#sift-scale-invariant-feature-transform) | classical-method | 0.1 GB | ≤16 GB | cpu, nvidia, apple, phone | Patent US6711293 expired March 2020; free implementations in OpenCV (Apache-2.0), VLFeat (BSD-2-Clause) and COLMAP (BSD-3-Clause) | maintained |
| [SuperPoint with LightGlue](#superpoint-with-lightglue) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, browser | LightGlue code and weights Apache-2.0; SuperPoint weights under the Magic Leap licence (not commercial-friendly) | active |
| [XFeat](#xfeat) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [YuNet (face detector in OpenCV Zoo)](#yunet-face-detector-in-opencv-zoo) | neural-model | 50 MB | ≤16 GB | cpu, phone, npu | BSD-style (libfacedetection licence); check the OpenCV Zoo model folder | active |
| [zxing-cpp and ZBar (barcode and QR readers)](#zxing-cpp-and-zbar-barcode-and-qr-readers) | library | 50 MB | ≤16 GB | cpu, phone, browser | zxing-cpp Apache-2.0; ZBar LGPL-2.1 | active |
| [Haar cascades and HOG with SVM](#haar-cascades-and-hog-with-svm) | classical-method | 50 MB | ≤16 GB | cpu, phone, browser | Free; implementations in OpenCV (Apache-2.0), classifier XMLs under their own free terms | superseded |
| [SuperGlue](#superglue) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Magic Leap research licence (non-commercial) | superseded |
| [VLFeat](#vlfeat) | library | 0.1 GB | ≤16 GB | cpu | BSD-2-Clause | stale |

## Entries

### AKAZE, KAZE and BRISK

**classical-method** · by Various (KAZE: Alcantarilla et al.; BRISK: Leutenegger et al.) · needs about 50 MB of memory (estimate) · runs on cpu, phone · licence: Free; implementations in OpenCV (Apache-2.0) · released 2012 · maintained

- **What it does:** Alternative keypoint detectors and descriptors built into OpenCV: KAZE and AKAZE detect in a nonlinear scale space that keeps edges sharp, BRISK uses a sampling pattern for fast binary descriptors.
- **Good at:** A middle ground between ORB speed and SIFT robustness, no patent worries, AKAZE binary descriptors are cheap to match.
- **Weak at:** Less widely supported by SfM and SLAM toolchains than SIFT or ORB, so fewer pre-built pipelines and tutorials.
- **Research note (no link, unverified):** No forum thread read for this entry. They are listed in OpenCV 5's features module alongside SIFT and ORB.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### Albumentations and AlbumentationsX

**library** · by Albumentations team · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Original repo MIT but archived 2025-06; successor AlbumentationsX is AGPL-3.0 or commercial · released 2018 · maintained

- **What it does:** Fast image augmentation (flips, crops, colour, blur, geometric warps) for training detectors and segmenters, preserving masks and boxes.
- **Good at:** Rich, fast augmentation pipelines on CPU.
- **Weak at:** The licence changed: the MIT project is archived and the actively developed fork is AGPL or paid.
- **What people say:** After the original Albumentations was described as no longer maintained, a fork called AlbumentationsX appeared as a drop-in replacement. A commenter says the fork's dual AGPL licence makes it unlikely to be usable in many projects. A maintainer said the project needed donations to keep up with its backlog, and recent AlbumentationsX changes add a dithering transform and speed up RGB uint8 transforms.
- **Links:** [Repo](https://github.com/albumentations-team/AlbumentationsX)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44452954) · [2](https://news.ycombinator.com/item?id=44541951) · [3](https://news.ycombinator.com/item?id=32985231) · [4](https://github.com/albumentations-team/AlbumentationsX/pull/695) · [5](https://github.com/albumentations-team/AlbumentationsX/pull/74)
- **Popularity:** 605 GitHub stars · licence on record: AGPL-3.0

### ALIKED

**neural-model** · by Shiaoming (community research group) · light CNN, variants t16/n16/n16rot/n32 params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: BSD-3-Clause · released 2023 · maintained

- **What it does:** Keypoint detector and descriptor extractor with a sparse deformable descriptor head, built to be light and supported by LightGlue; the n16rot variant is trained with rotation augmentation.
- **Good at:** Lightweight, fast extraction with permissive licence; handles viewpoint change.
- **Weak at:** Large in-plane rotations still hurt; fewer ready-made integrations than SuperPoint.
- **What people say:** The GitHub issues show people wanting to use ALIKED beyond the demo: swapping it in for SuperPoint when training matchers like SuperGlue, exporting the n16rot model to TorchScript for C++, and asking for the training code. Reported friction includes trouble compiling the custom ops on Windows, difficulty with the TorchScript export, and one user who measured SuperPoint as faster than ALIKED-N(16) on the same images and keypoint count.
- **Links:** [Hugging Face](https://huggingface.co/kornia/lightglue) · [Repo](https://github.com/Shiaoming/ALIKED)
- **Discussion:** [1](https://github.com/Shiaoming/ALIKED/issues/7) · [2](https://github.com/Shiaoming/ALIKED/issues/4) · [3](https://github.com/Shiaoming/ALIKED/issues/2) · [4](https://github.com/Shiaoming/ALIKED/issues/14) · [5](https://github.com/Shiaoming/ALIKED/issues/8)
- **Popularity:** 408 GitHub stars · licence on record: apache-2.0

### AprilTag and OpenCV ArUco fiducial markers

**classical-method** · by University of Michigan APRIL lab; OpenCV · needs about 50 MB of memory (estimate) · runs on cpu, phone, mcu · licence: BSD-2-Clause (AprilTag C library); ArUco in OpenCV under Apache-2.0 · released 2011 · maintained

- **What it does:** Printed square markers with a coded pattern that can be found and posed in a camera image, giving exact positions for robots, calibration targets and tracking rigs.
- **Good at:** Reliable pose from a single tag with no training, tiny compute, widely used as ground truth in robotics and for ceiling or floor landmarks.
- **Weak at:** Needs tags placed in the scene; lighting glare and motion blur break detection.
- **What people say:** A Hacker News project used AprilTags on the body for VR full-body tracking, and a commenter noted the Luxonis OAK camera team was adding on-camera AprilTag detection, showing the appeal of cheap markers over depth rigs.
- **Links:** [Repo](https://github.com/AprilRobotics/apriltag) · [Home](https://april.eecs.umich.edu/software/apriltag)
- **Discussion:** [1](https://news.ycombinator.com/item?id=28252049)
- **Popularity:** 2,638 GitHub stars
- **Discussions that name it:** [1](https://github.com/AprilRobotics/apriltag/issues/109) · [2](https://github.com/AprilRobotics/apriltag/pull/95) · [3](https://github.com/AprilRobotics/apriltag/issues/16)

### BoofCV

**library** · by Peter Abeles · needs about 0.2 GB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2011 · active

- **What it does:** A pure Java computer-vision library covering feature detection, SfM, calibration, fiducials (QR, ArUco-style markers), tracking and image processing.
- **Good at:** Gives JVM and Android developers a native option without JNI, with fiducials and calibration included.
- **Weak at:** Smaller community than OpenCV; fewer tutorials.
- **What people say:** Fans call BoofCV an impressive, pure-Java computer-vision library; one user found it fast enough to build searchable PDFs, and another praises its demo app for tuning algorithm parameters live. The main complaint is that using it for simple image work drags in machine-learning and unrelated dependencies, and Java module support was a pain to add.
- **Links:** [Repo](https://github.com/lessthanoptimal/BoofCV) · [Home](https://boofcv.org)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37548300) · [2](https://news.ycombinator.com/item?id=29164837) · [3](https://news.ycombinator.com/item?id=37546739) · [4](https://news.ycombinator.com/item?id=28593502) · [5](https://github.com/lessthanoptimal/BoofCV/issues/171)
- **Popularity:** 1,206 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “BoofCV is an open source real-time computer vision library written entirely in Java and released under the Apache License 2.0.” [source](https://github.com/lessthanoptimal/BoofCV)

### Canny, Sobel and Hough transforms

**classical-method** · by Various (Canny; Hough; Duda and Hart) · needs about 50 MB of memory (estimate) · runs on cpu, nvidia, apple, phone, mcu · licence: Free; implementations in OpenCV (Apache-2.0) and scikit-image (BSD-3-Clause) · released 1986 · mature

- **What it does:** Edge maps (Canny, Sobel) and shape voting (Hough lines and circles) that turn pixels into geometric primitives for lane finding, document edges, coin counting and gauge reading.
- **Good at:** Instant, explainable results on clean images; the textbook starting point for industrial inspection and robot vision.
- **Weak at:** Thresholds must be hand-tuned per scene and fail on clutter, shadows and noise where small learned segmenters are more reliable.
- **What people say:** On the OpenCV 5 thread one reader says they use Laplacian variance for automatic focusing of a stepper-driven lens and contour and blob finding for crude colour segmentation, the typical hobby and shop-floor uses.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48421858)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49051352)

### DeDoDe (detect, do not describe)

**neural-model** · by Johan Edstedt et al. · n/a (detector plus DINOv2-based descriptor) params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: MIT (DINOv2-based descriptor-G under Apache-2.0) · released 2023 · maintained

- **What it does:** Splits keypoint detection from description so detectors learn 3D-consistent, repeatable points; integrated into Kornia.
- **Good at:** Repeatable, 3D-consistent keypoints for SfM; MIT licence.
- **Weak at:** Heavier than ORB/ALIKED; a 2026 preprint notes LightGlue trained for DeDoDe did not work as well as with SuperPoint or ALIKED.
- **What people say:** The GitHub issues show people interested in DeDoDe but running into practical friction. Users report being unable to reproduce the MegaDepth-1500 evaluation results, getting no matches from the demo script, and hitting a Tensor `mT` attribute error in the sample. Others say the detector L and descriptor B models are too heavy for mobile or CPU use (about 5.4 fps at 640x480 even with TensorRT fp16) and ask for small/tiny versions, as well as for fine-tuning guidance for a medical use case.
- **Links:** [Repo](https://github.com/Parskatt/DeDoDe)
- **Discussion:** [1](https://github.com/Parskatt/DeDoDe/issues/12) · [2](https://github.com/Parskatt/DeDoDe/issues/21) · [3](https://github.com/Parskatt/DeDoDe/issues/30) · [4](https://github.com/Parskatt/DeDoDe/issues/10) · [5](https://github.com/Parskatt/DeDoDe/issues/8)
- **Popularity:** 502 GitHub stars · licence on record: MIT

### DISK (learned keypoints)

**neural-model** · by EPFL CVLab · small CNN (U-Net) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2020 · maintained

- **What it does:** Learns keypoint detection and descriptors with policy-gradient training; it is the Apache-licensed extractor that LightGlue supports as the clean-licence alternative to SuperPoint.
- **Good at:** Dense, repeatable keypoints on hard outdoor and photogrammetry image sets; permissive licence.
- **Weak at:** Larger keypoint counts than SIFT/ORB slow downstream matching; research repo with little tooling.
- **What people say:** The GitHub issues show researchers trying to reproduce and build on DISK, asking about training variance, why it trains on triplets rather than image pairs, and why detection scores look like unnormalized values instead of probabilities. They also report practical friction: unspecified library versions in requirements, a feature-map size error when running detection, and a request for the MegaDepth training dataset after its official site went offline.
- **Links:** [Repo](https://github.com/cvlab-epfl/disk)
- **Discussion:** [1](https://github.com/cvlab-epfl/disk/issues/18) · [2](https://github.com/cvlab-epfl/disk/issues/11) · [3](https://github.com/cvlab-epfl/disk/issues/15) · [4](https://github.com/cvlab-epfl/disk/issues/7) · [5](https://github.com/cvlab-epfl/disk/issues/5) · [6](https://github.com/cvlab-epfl/disk/issues/27)
- **Popularity:** 386 GitHub stars · licence on record: Apache-2.0

### dlib

**library** · by Davis King · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: BSL-1.0 (Boost) · released 2006 · maintained

- **What it does:** A C++ toolkit with Python bindings: HOG face detector, 68-point landmark shape predictor, correlation tracker, SVMs and optimisers, and a small deep-learning core.
- **Good at:** Landmark and tracking building blocks that run in real time on CPU, permissive licence, the engine behind the popular face_recognition wrapper.
- **Weak at:** Building from source can be painful on Windows; classic detectors are less accurate than modern small CNNs.
- **What people say:** A 2015 Hacker News tutorial on face swapping with Python, dlib and OpenCV drew hundreds of points, showing how long dlib's landmark predictor has anchored hobby face projects.
- **Links:** [Repo](https://github.com/davisking/dlib) · [Home](https://dlib.net)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9974498)
- **Popularity:** 14,484 GitHub stars · licence on record: BSL-1.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9778492) · [2](https://news.ycombinator.com/item?id=8559649)

### EfficientLoFTR

**neural-model** · by Zhejiang University (zju3dv) · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: see repo LICENSE (not confirmed) · released 2024 · active

- **What it does:** Detector-free semi-dense matcher that gives matches with near sparse-method speed; a full and an optimised model are provided, and it is in Hugging Face Transformers since July 2025.
- **Good at:** Semi-dense matches on low-texture scenes at modest cost; mixed precision modes.
- **Weak at:** Trained on MegaDepth so best outdoors; licence not confirmed from the page.
- **What people say:** Practitioners raise some pointed concerns: one issue argues the paper's speed comparison is overstated because inference time was measured at a lower resolution than the accuracy figures, and that at the matching resolution it is much slower than LightGlue. Others report that visual localization with Hierarchical-Localization did not beat LoFTR under the same configs and gave sparser 3D reconstructions, and ask for training code, ONNX export for C++ use, and help with training errors.
- **Links:** [Repo](https://github.com/zju3dv/EfficientLoFTR)
- **Discussion:** [1](https://github.com/zju3dv/EfficientLoFTR/issues/1) · [2](https://github.com/zju3dv/EfficientLoFTR/issues/55) · [3](https://github.com/zju3dv/EfficientLoFTR/issues/10) · [4](https://github.com/zju3dv/EfficientLoFTR/issues/29) · [5](https://github.com/zju3dv/EfficientLoFTR/issues/56)
- **Popularity:** 1,071 GitHub stars

### FAST, Harris, Shi-Tomasi corners and MSER regions

**classical-method** · by Various (Harris and Stephens; Shi and Tomasi; Rosten; Matas et al.) · needs about 50 MB of memory (estimate) · runs on cpu, phone, mcu · licence: Free; implementations in OpenCV (Apache-2.0) · released 1988 · mature

- **What it does:** Single-purpose detectors: corner finders (FAST, Harris, goodFeaturesToTrack) for tracking and calibration, and MSER for stable bright or dark regions such as text or markers.
- **Good at:** Microsecond-scale corner finding on tiny hardware, building blocks for optical-flow tracking and visual odometry, no weights.
- **Weak at:** Detect only, with no descriptor; poor invariance to scale change on their own.
- **Research note (no link, unverified):** No forum thread read for this entry. OpenCV 5's migration guide confirms FAST, goodFeaturesToTrack and MSER remain in the main repository.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### Halide

**library** · by MIT CSAIL, Google, Adobe and contributors · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser, npu · licence: MIT · released 2012 · active

- **What it does:** A C++-embedded language that separates what an image pipeline computes from how it is scheduled, compiling to fast code for CPUs, GPUs and DSPs.
- **Good at:** Squeezing image pipelines onto phones, DSPs and GPUs with one algorithm description.
- **Weak at:** Steep learning curve; it is a compiler toolkit, not a ready-made algorithm library.
- **What people say:** Commenters praise Halide as a handy, highly optimised way to write image-processing code that runs on CUDA, Android, iOS and GLSL targets. Others note it is domain-specific and will not help with general-purpose code, and its source is recommended for seeing LLVM in practice.
- **Links:** [Repo](https://github.com/halide/Halide) · [Home](https://halide-lang.org)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9761123) · [2](https://news.ycombinator.com/item?id=9398053) · [3](https://news.ycombinator.com/item?id=9999864)
- **Popularity:** 6,647 GitHub stars

### imagehash (perceptual hashes)

**library** · by Johannes Buchner · needs about 50 MB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2013 · active

- **What it does:** Python implementations of average, difference, perceptual (DCT) and wavelet hashes that turn an image into a short code so near-duplicates are close in Hamming distance.
- **Good at:** Quick duplicate-photo detection and reverse-image indexing without any model.
- **Weak at:** Fooled by crops, rotations and heavy edits; no semantic understanding.
- **What people say:** A widely shared Hacker News write-up from OkCupid evaluated perceptual hashes on real photo data, and a commenter asked how to store and search near matches efficiently across terabytes, which is the hard part beyond computing the hash.
- **Links:** [Repo](https://github.com/JohannesBuchner/imagehash)
- **Discussion:** [1](https://news.ycombinator.com/item?id=14475858)
- **Popularity:** 3,890 GitHub stars · licence on record: BSD-2-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9868607) · [2](https://github.com/JohannesBuchner/imagehash/issues/30) · [3](https://github.com/JohannesBuchner/imagehash/pull/14)

### ImageMagick

**tool-app** · by ImageMagick Studio LLC · needs about 0.1 GB of memory (estimate) · runs on cpu, apple, phone · licence: ImageMagick License (permissive, Apache-style) · released 1990 · active

- **What it does:** The long-standing command-line suite and library for converting, resizing, compositing and editing images in hundreds of formats.
- **Good at:** Batch conversion and scripting, sheer format coverage.
- **Weak at:** Higher memory use than libvips on huge images; its coder breadth has made hardened security policies advisable for untrusted uploads.
- **What people say:** Commenters say ImageMagick is fine if it meets your needs, but call it slow, leaky and a pain to run in production at scale. A GitHub issue asks for HEIF support because Apple devices adopted the format.
- **Links:** [Repo](https://github.com/ImageMagick/ImageMagick) · [Home](https://imagemagick.org)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9965561) · [2](https://github.com/ImageMagick/ImageMagick/issues/507)
- **Popularity:** 17,993 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “ImageMagick® is a free and open-source software suite, used for editing and manipulating digital images.” “ImageMagick includes a command-line interface for executing complex image processing tasks, as well as APIs for integrating its features into software applications.” [source](https://github.com/ImageMagick/ImageMagick)
- **When to use it, from the project's page** (picked by a model, not rewritten): “ImageMagick is widely used in industries such as web development, graphic design, and video editing, as well as in scientific research, medical imaging, and astronomy.” [source](https://github.com/ImageMagick/ImageMagick)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9973349) · [2](https://news.ycombinator.com/item?id=9968890) · [3](https://github.com/ImageMagick/ImageMagick/issues/6377) · [4](https://github.com/ImageMagick/ImageMagick/issues/8766)

### Kornia

**library** · by Kornia / community · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2018 · active

- **What it does:** A differentiable computer-vision library on PyTorch: GPU image filters, geometric transforms, RANSAC, camera models, plus wrappers for learned local features such as DISK, ALIKED, XFeat, DeDoDe, LoFTR and LightGlue.
- **Good at:** Runs classic operations on the GPU inside a training loop, a single dependency for augmentation, feature extraction and matching in PyTorch.
- **Weak at:** Heavier than OpenCV for plain inference; some model wrappers inherit non-commercial weight licences from their authors.
- **What people say:** In an early Hacker News thread a reader said they were interested but struggled to think of use cases beyond feature extraction, augmentation and registration, which is still where it is mostly used.
- **Links:** [Repo](https://github.com/kornia/kornia) · [Home](https://kornia.readthedocs.io)
- **Discussion:** [1](https://news.ycombinator.com/item?id=31322136)
- **Popularity:** 12,499 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Kornia is a differentiable computer vision library that provides a rich set of differentiable image processing and geometric vision algorithms.” “Kornia provides a comprehensive suite of image processing operators, all differentiable and ready to integrate into deep learning pipelines.” [source](https://github.com/kornia/kornia)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44236411) · [2](https://news.ycombinator.com/item?id=48487777)

### libvips

**library** · by John Cupitt and contributors · needs about 0.1 GB of memory (estimate) · runs on cpu, apple, phone · licence: LGPL-2.1-or-later · released 1989 · active

- **What it does:** A demand-driven, streaming image processing library that works on tiles, so it uses little memory even on huge images; bindings for Python (pyvips), Go, Ruby, Node and others.
- **Good at:** Large images and image pyramids, low memory, fast thumbnailing and format conversion in web services.
- **Weak at:** Smaller algorithm catalogue than OpenCV or scikit-image, no feature detection; native build can be fiddly from Go via cgo.
- **What people say:** A Hacker News reader used it from Go to convert full-page PDFs to dithered black and white for thermal printers inside an HTTP request, though getting started was rough; another used it for museum image pyramids at sizes where other tools fall over.
- **Links:** [Repo](https://github.com/libvips/libvips) · [Home](https://www.libvips.org)
- **Discussion:** [1](https://news.ycombinator.com/item?id=38905517)
- **Popularity:** 11,855 GitHub stars · licence on record: LGPL-2.1
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9245040) · [2](https://news.ycombinator.com/item?id=6420916) · [3](https://news.ycombinator.com/item?id=49978683)

### LoMa (local feature matching revisited)

**neural-model** · by Chalmers, Linkoping, Amsterdam and Lund universities · family of sizes (B, L, G, plus rotation-invariant R) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT code; extra weights trained only on commercially licensed data released separately · released 2026-04 · active

- **What it does:** A LightGlue-style local feature matcher family, ECCV 2026 oral, that predicts matches between keypoints and optionally affine maps for each match. COLMAP 4.2 added it through ONNX for feature extraction and matching.
- **Good at:** Drop-in for SfM and visual localization (hloc and vismatch integrations), a rotation-invariant variant for aerial and satellite images, and a commercially safe weight set.
- **Weak at:** Very new, so community experience is thin; larger variants need a GPU.
- **What people say:** Users on GitHub praise LoMa's matching quality on tough image pairs, with one saying it works better than ever. The most common request is a lightweight descriptor, since the large DINOv2-L backbone (about 1.1GB of weights) blocks CPU-only, resource-limited and in-browser deployment. Others ask for the training code, details of the training data pipeline, and Hugging Face checkpoints, and a contributor added an ONNX export and C++ inference layer for Jetson-class devices.
- **Links:** [Hugging Face](https://huggingface.co/vismatch/loma) · [Repo](https://github.com/davnords/LoMa) · [Paper](https://arxiv.org/abs/2604.04931) · [Home](https://www.davnords.com/loma)
- **Discussion:** [1](https://github.com/davnords/LoMa/issues/6) · [2](https://github.com/davnords/LoMa/issues/7) · [3](https://github.com/davnords/LoMa/issues/5) · [4](https://github.com/davnords/LoMa/issues/12) · [5](https://github.com/davnords/LoMa/issues/2) · [6](https://github.com/davnords/LoMa/pull/10)
- **Popularity:** 518 GitHub stars · 1 Hugging Face likes · 1,643 recent downloads · licence on record: mit

### OpenCV

**library** · by OpenCV.org / community · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: Apache-2.0 · released 2000 · active

- **What it does:** The default computer-vision library: image and video I/O, filtering, geometry, calibration, feature detection and matching, optical flow, background subtraction and a small DNN runner. Version 5 (2026) restructures modules, removes the C API and adds a new CPU-only DNN engine that can also load vision-language models.
- **Good at:** Loading and writing images and video in a few lines, a huge catalogue of tested classic algorithms, runs everywhere from a Raspberry Pi to a phone to a browser (WebAssembly build), stable bindings for Python, C++, Java and JavaScript.
- **Weak at:** Version 4 to 5 migration breaks code that used Haar cascades, HOG, the ml module, SURF or the Darknet and Caffe loaders; the DNN module is not the fastest way to run modern networks; GPU inference needs the classic engine or an ONNX Runtime build.
- **What people say:** On the OpenCV 5 Hacker News thread one reader calls it hands down the best library for simply loading images and video, others are glad of the speed-up on CPU inference but question why the project builds its own ONNX engine instead of wrapping ONNX Runtime or LiteRT, and note the new engine is CPU-only. The older 'Where is OpenCV 5?' thread shows the project had to crowdfund the release, which readers found striking for a library this widely used.
- **Links:** [Repo](https://github.com/opencv/opencv) · [Home](https://opencv.org/opencv-5/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48421858) · [2](https://news.ycombinator.com/item?id=38430074)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9979019) · [2](https://news.ycombinator.com/item?id=9975275)

### OpenCV Zoo (ONNX models for cv.dnn)

**neural-model** · by OpenCV · varies per model, mostly under 50M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, phone, npu · licence: Apache-2.0 for the repo; each model keeps its own licence · released 2021-07 · maintained

- **What it does:** A curated set of small ONNX models that run through OpenCV's DNN module, including YuNet face detection, SFace recognition, PP-HumanSeg, EfficientSAM, licence-plate detection and RAFT optical flow, now hosted on the OpenCV Hugging Face organisation.
- **Good at:** Gives OpenCV users ready-made small networks with demo scripts and per-device timing tables, including RISC-V and NPU boards.
- **Weak at:** Small and uneven selection compared with Hugging Face; the GitHub repo now points to Hugging Face for downloads.
- **What people say:** No forum thread read for this entry. On the OpenCV 5 thread a reader asked how to get started detecting objects in OpenCV without hunting for a model, which is the gap the zoo fills.
- **Links:** [Hugging Face](https://huggingface.co/opencv) · [Repo](https://github.com/opencv/opencv_zoo)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48421858)
- **Popularity:** 1,156 GitHub stars · licence on record: Apache-2.0

### ORB (oriented FAST and rotated BRIEF)

**classical-method** · by OpenCV Labs · needs about 50 MB of memory (estimate) · runs on cpu, nvidia, apple, phone, mcu · licence: Free; implementation in OpenCV (Apache-2.0) · released 2011 · maintained

- **What it does:** A fast corner detector plus a 256-bit binary descriptor that is rotation-aware and compared with Hamming distance. It is the front end of the ORB-SLAM family and stella_vslam.
- **Good at:** Very fast on tiny CPUs, no patent history, compact descriptors that match with cheap bit operations, good enough for real-time tracking in SLAM.
- **Weak at:** Less distinctive than SIFT or learned features, weaker under big scale or viewpoint change and in blurry or low-texture frames.
- **Research note (no link, unverified):** No forum thread read specifically on ORB itself. In the SLAM projects that depend on it (ORB-SLAM3, stella_vslam) issue threads mostly concern building, calibration and IMU setup rather than the feature itself, and users tune the number of extracted ORB features to fit CPU budgets.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### Pillow

**library** · by Python Pillow contributors · needs about 50 MB of memory (estimate) · runs on cpu · licence: HPND (permissive, MIT-style) · released 2010 · active

- **What it does:** The standard Python imaging library: open, convert, resize, crop, draw on and save many image formats.
- **Good at:** Format coverage, simple API, ubiquitous dependency of ML data loaders.
- **Weak at:** Not a computer-vision library (no feature detection or video) and slower than libvips on very large images.
- **What people say:** A pull request adds an AVIF plugin to Pillow that handles encoding and decoding, including image sequences, using libavif.
- **Links:** [Repo](https://github.com/python-pillow/Pillow) · [Home](https://python-pillow.org)
- **Discussion:** [1](https://github.com/python-pillow/Pillow/pull/5201)
- **Popularity:** 14,034 GitHub stars
- **Discussions that name it:** [1](https://github.com/python-pillow/Pillow/pull/6966) · [2](https://github.com/python-pillow/Pillow/pull/7848)

### PoseLib

**library** · by Viktor Larsson and contributors · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2020-01 · active

- **What it does:** C++ library of minimal solvers and LO-RANSAC estimators for absolute pose, relative pose, homography and generalised cameras, with Python bindings and COLMAP-compatible camera models.
- **Good at:** Fast robust geometry estimation, tiny dependency set (Eigen).
- **Weak at:** No feature extraction; you must supply matches.
- **What people say:** A contributor PR adds a six-point relative-pose solver for two cameras with equal unknown focal lengths, plus a robust estimation step.
- **Links:** [Repo](https://github.com/PoseLib/PoseLib)
- **Discussion:** [1](https://github.com/PoseLib/PoseLib/pull/92)
- **Popularity:** 1,238 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/PoseLib/PoseLib/pull/146) · [2](https://github.com/PoseLib/PoseLib/pull/152) · [3](https://github.com/PoseLib/PoseLib/pull/166) · [4](https://github.com/PoseLib/PoseLib/pull/206)

### RoMa and RoMa v2 (dense feature matchers)

**neural-model** · by Linkoping University (Edstedt et al.) · hundreds of millions (varies) params · memory need unknown · runs on nvidia · licence: MIT · released 2023-05 · active

- **What it does:** Dense matchers that predict a correspondence for every pixel plus a confidence, rather than a sparse keypoint set, aimed at very wide viewpoint and lighting change.
- **Good at:** Hard pairs where sparse keypoints fail, useful as an upgrade path for tricky SfM pairs.
- **Weak at:** Heavier and slower than sparse matchers; GPU recommended.
- **Research note (no link, unverified):** No forum thread read for this entry. The LoMa authors position their sparse matcher as a lighter alternative to RoMa and RoMa v2.
- **Links:** [Repo](https://github.com/Parskatt/RoMa)
- **Popularity:** 1,349 GitHub stars · licence on record: MIT

### scikit-image

**library** · by scikit-image community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2011 · active

- **What it does:** Pure-Python and Cython image processing on NumPy arrays: filters, segmentation (watershed, random walker), morphology, feature detection (ORB, BRIEF, HOG, Gabor), restoration and transforms.
- **Good at:** Readable algorithms with good documentation, natural fit for scientific notebooks and microscopy, easy to install without compiling anything.
- **Weak at:** No GPU and no video I/O; slower than OpenCV for large real-time workloads.
- **What people say:** No practitioner thread read. A Hacker News item records that the project pulled a patented algorithm out of a pull request shortly before merge, a sign of strict licence hygiene.
- **Links:** [Repo](https://github.com/scikit-image/scikit-image) · [Home](https://scikit-image.org)
- **Discussion:** [1](https://news.ycombinator.com/item?id=25610244)
- **Popularity:** 6,645 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=7350841) · [2](https://news.ycombinator.com/item?id=7539343) · [3](https://news.ycombinator.com/item?id=9973891)

### SIFT (scale-invariant feature transform)

**classical-method** · by David Lowe / University of British Columbia · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Patent US6711293 expired March 2020; free implementations in OpenCV (Apache-2.0), VLFeat (BSD-2-Clause) and COLMAP (BSD-3-Clause) · released 1999 · maintained

- **What it does:** Detects blobs at many scales and describes them with a 128-number gradient histogram that survives scale, rotation and moderate lighting or viewpoint change. Still the reference sparse feature for matching photos.
- **Good at:** Robust matching across scale and rotation, no training or weights, default feature inside COLMAP and many photogrammetry stacks, good for aligning documents to templates.
- **Weak at:** Slower than binary descriptors like ORB, struggles with extreme viewpoint or day-night change and textureless scenes where learned features do better.
- **What people say:** When the patent lapsed, a Hacker News reader said they use SIFT for aligning input documents onto templates for OCR and that it works really well, while another argued many better detectors have appeared in fifteen years so the expiry changes little for the field. Another asked whether OpenCV could now move it into the free core modules; the 5.0 migration guide lists SIFT as staying in the main repository.
- **Links:** [Repo](https://github.com/opencv/opencv) · [Home](https://patents.google.com/patent/US6711293B1/en)
- **Discussion:** [1](https://news.ycombinator.com/item?id=22519866)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### SuperPoint with LightGlue

**neural-model** · by Magic Leap (SuperPoint); ETH Zurich CVG (LightGlue) · about 1.3M (SuperPoint) plus about 12M (LightGlue) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: LightGlue code and weights Apache-2.0; SuperPoint weights under the Magic Leap licence (not commercial-friendly) · released 2023-06 · active

- **What it does:** SuperPoint finds and describes keypoints with a small CNN; LightGlue matches them with an adaptive-depth transformer that stops early on easy pairs. The pair is the most common learned replacement for SIFT plus nearest-neighbour matching.
- **Good at:** Matching hard pairs (viewpoint, lighting) that fool SIFT, drop-in for SfM through hloc, available in Hugging Face Transformers and Kornia.
- **Weak at:** SuperPoint weight licence blocks some commercial use; needs a GPU for comfortable speed on large image sets.
- **What people say:** A GitHub issue asked whether SuperPoint plus LightGlue is safe commercially; the maintainer replied that Apache-2.0 covers only the LightGlue code and weights, not the extractor weights such as superpoint_v1.pth.
- **Links:** [Hugging Face](https://huggingface.co/ETH-CVG/lightglue_superpoint) · [Repo](https://github.com/cvg/LightGlue)
- **Discussion:** [1](https://github.com/cvg/LightGlue/issues/38)
- **Popularity:** 4,914 GitHub stars · 77 Hugging Face likes · 23,892 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is useful for tasks such as image matching, homography estimation, etc.” “LightGlue is designed for feature matching and pose estimation tasks in computer vision.” [source](https://huggingface.co/ETH-CVG/lightglue_superpoint)

### XFeat

**neural-model** · by Verlab, UFMG Brazil · under 1M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-04 · maintained

- **What it does:** A deliberately tiny learned keypoint detector and descriptor that runs sparse inference on a laptop CPU and has a matching mode; a smaller LightGlue variant was trained for it.
- **Good at:** Learned-feature quality at CPU cost, compact 64-dimension descriptors, permissive licence.
- **Weak at:** Less robust than full SuperPoint plus LightGlue on the hardest pairs; the authors say their smaller LightGlue trades accuracy for speed.
- **What people say:** In the XFeat plus LightGlue issue the author explained that a user's observation that SuperPoint plus LightGlue still beats it comes from the smaller matcher and the much more compact 64-dimension descriptor versus 256, so expect a speed and size trade.
- **Links:** [Repo](https://github.com/verlab/accelerated_features)
- **Discussion:** [1](https://github.com/verlab/accelerated_features/issues/34)
- **Popularity:** 1,774 GitHub stars · licence on record: Apache-2.0

### YuNet (face detector in OpenCV Zoo)

**neural-model** · by Shiqi Yu lab, SUSTech · tiny (well under 1M) params · needs about 50 MB of memory (estimate) · runs on cpu, phone, npu · licence: BSD-style (libfacedetection licence); check the OpenCV Zoo model folder · released unknown · active

- **What it does:** A very small CNN face detector with five landmarks, shipped as an ONNX file and called through cv2.FaceDetectorYN; it is the replacement OpenCV recommends for Haar cascades.
- **Good at:** Real-time on a plain CPU or a single-board computer, ONNX distribution, no cloud, works as a drop-in cascade replacement.
- **Weak at:** Faces only; the newest YuNet with dynamic input shape is not supported by OpenCV DNN, which needs the exact fixed input shape.
- **What people say:** One commenter uses YuNet as a first stage: it finds faces, they crop them out and run a second detection step on the crops. Issues on the related libfacedetection repo report that real-world speed fell well short of the published figures, on a Raspberry Pi 3 B+, on Windows, and on a laptop running at only about 10 Hz in release mode. One user also asked about using it on thermal images.
- **Links:** [Hugging Face](https://huggingface.co/opencv) · [Repo](https://github.com/ShiqiYu/libfacedetection)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45946601) · [2](https://github.com/ShiqiYu/libfacedetection/issues/238) · [3](https://github.com/ShiqiYu/libfacedetection/issues/240) · [4](https://github.com/ShiqiYu/libfacedetection/issues/317) · [5](https://github.com/ShiqiYu/libfacedetection/issues/214)
- **Popularity:** 12,834 GitHub stars

### zxing-cpp and ZBar (barcode and QR readers)

**library** · by zxing-cpp contributors; ZBar contributors · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser · licence: zxing-cpp Apache-2.0; ZBar LGPL-2.1 · released 2016 · active

- **What it does:** Find and decode 1D barcodes and 2D codes (QR, Data Matrix, Aztec, PDF417) from camera frames or image files.
- **Good at:** Fast single-pass decoding with no training, bindings for Python, WebAssembly and mobile, handles many symbologies.
- **Weak at:** Struggles with badly blurred or heavily damaged codes; ZBar is older and has fewer symbologies.
- **What people say:** Commenters point to zxing-cpp's code as a readable classical-vision example that is functional if not the most robust. One says ZBar gained a binary-data decoding mode through their patches. The zxing-cpp Python bindings moved to nanobind for better IDE stubs, and a user notes its writer API pulls in the reader code.
- **Links:** [Repo](https://github.com/zxing-cpp/zxing-cpp)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44655611) · [2](https://news.ycombinator.com/item?id=32852104) · [3](https://github.com/zxing-cpp/zxing-cpp/pull/948) · [4](https://github.com/zxing-cpp/zxing-cpp/issues/883)
- **Popularity:** 2,125 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ZXing-C++ / zxing-cpp ("zebra crossing") is an open-source, multi-format linear/matrix barcode image processing library implemented in C++.” [source](https://github.com/zxing-cpp/zxing-cpp)

### Haar cascades and HOG with SVM

**classical-method** · by Viola and Jones; Dalal and Triggs (OpenCV implementations) · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser · licence: Free; implementations in OpenCV (Apache-2.0), classifier XMLs under their own free terms · released 2001 · superseded

- **What it does:** The pre-deep-learning face and pedestrian detectors: boosted cascades of simple rectangle features (Haar) and gradient-histogram features with a linear classifier (HOG).
- **Good at:** Run in a few milliseconds on a weak CPU with no GPU and no model download; still taught widely.
- **Weak at:** Many false positives and misses on non-frontal faces, small objects and poor lighting; OpenCV 5 moved both to opencv_contrib (xobjdetect) and tells new projects to use the YuNet DNN detector instead.
- **Research note (no link, unverified):** No forum thread read. The OpenCV 4-to-5 migration guide is explicit that CascadeClassifier and HOGDescriptor are now contrib-only and recommends FaceDetectorYN (YuNet) for new work.
- **Links:** [Repo](https://github.com/opencv/opencv_contrib) · [Home](https://github.com/opencv/opencv/wiki/OpenCV-4-to-5-migration)
- **Popularity:** 10,247 GitHub stars · licence on record: Apache-2.0

### SuperGlue

**neural-model** · by Magic Leap and ETH Zurich · about 12M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Magic Leap research licence (non-commercial) · released 2020-03 · superseded

- **What it does:** The graph-neural-network matcher that made learned matching mainstream; superseded by LightGlue, which is faster and has a permissive licence for its own weights.
- **Good at:** Strong matches in its day, still in older pipelines such as RTAB-Map's optional matcher.
- **Weak at:** Non-commercial licence, slower than LightGlue, no longer developed (last code push 2024).
- **What people say:** A long RTAB-Map issue titled 'Loop detection freezing with SuperGlue' shows users hit integration trouble when wiring it into SLAM loop closure.
- **Links:** [Repo](https://github.com/magicleap/SuperGluePretrainedNetwork)
- **Discussion:** [1](https://github.com/introlab/rtabmap/issues/896)
- **Popularity:** 4,115 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “The SuperGlue network is a Graph Neural Network combined with an Optimal Matching layer that is trained to perform matching on two sets of sparse image features.” “SuperGlue operates as a "middle-end," performing context aggregation, matching, and filtering in a single end-to-end architecture.” [source](https://github.com/magicleap/SuperGluePretrainedNetwork)

### VLFeat

**library** · by Andrea Vedaldi and Brian Fulkerson · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2008 · stale

- **What it does:** A C library with clean reference implementations of SIFT, HOG, MSER, k-means, Fisher vectors and quick-shift; its SIFT is vendored inside COLMAP.
- **Good at:** Reference-quality classic algorithms and a portable C core.
- **Weak at:** No code push since 2022; most users now rely on OpenCV or COLMAP's own copy.
- **Research note (no link, unverified):** No forum thread read. COLMAP's README still credits vlfeat among the building blocks it depends on.
- **Links:** [Repo](https://github.com/vlfeat/vlfeat) · [Home](https://www.vlfeat.org)
- **Popularity:** 1,650 GitHub stars · licence on record: BSD-2-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=4181866) · [2](https://news.ycombinator.com/item?id=3711240) · [3](https://github.com/vlfeat/vlfeat/issues/214) · [4](https://github.com/vlfeat/vlfeat/issues/151) · [5](https://github.com/vlfeat/vlfeat/issues/168)

## Where to watch

- github.com/opencv/opencv releases and the 4-to-5 migration wiki
- huggingface.co/opencv (OpenCV Zoo models)
- github.com/cvg (LightGlue, hloc, glue-factory)
- github.com/kornia/kornia
- r/computervision
- r/opencv
- OpenCV forum (forum.opencv.org)
