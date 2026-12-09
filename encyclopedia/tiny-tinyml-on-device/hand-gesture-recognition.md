# Hand gesture recognition

*Family: [Tiny, TinyML & on-device](README.md) · 8 entries · maturity: mature · researched 2026-12-02*

Detects hands in camera images, locates finger joints and classifies the gesture (thumbs up, open palm, swipe) with models small enough for a phone, browser, Raspberry Pi or NPU.

**Uses:** touchless control of kiosks, TVs and apps; sign and gesture interfaces in AR and robotics; presentation and media control; accessibility input; game and creative interaction

## State of play

Almost everything on the open side is built on MediaPipe: a palm detector, a 21-keypoint hand landmark model and a small gesture classifier packaged as the Gesture Recognizer task for web, Android, iOS, Python and Flutter, with eight built-in gestures and a custom-classifier hook. Hobbyists commonly stack a tiny MLP or LSTM on MediaPipe keypoints to define their own gestures, and Qualcomm and OpenCV Zoo repackage the palm and hand models for NPUs and plain ONNX. For direct gesture detection without a landmark stage, the HaGRID dataset (33 gesture classes, over a million images) ships YOLOv10-based gesture detectors and MobileNetV3 classifiers, though under a share-alike dataset licence and AGPL-derived detector code. RTMPose offers a more accurate hand pose option for edge boxes. On microcontrollers camera-based hand recognition is effectively missing: embedded gesture sensing is done with IMUs, time-of-flight and radar instead (see the radar and activity-recognition categories). Open problems: robustness to skin tone, lighting and gloves, dynamic (motion) gestures, and licence clarity on bundled models.

## What's still missing

No open camera-based hand-gesture model for microcontrollers; embedded gesture products use IMU, time-of-flight or radar sensors, and the open MediaPipe stack needs a phone-class processor. Second pass found no additional open microcontroller-class camera gesture model; ToF and thermal-array gesture sensing is the realistic MCU route (see new categories).

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Community YOLO-nano hand-gesture fine-tunes](#community-yolo-nano-hand-gesture-fine-tunes) | neural-model | 50 MB | ≤16 GB | cpu, nvidia, phone | AGPL-3.0 (Ultralytics base); check each card | active |
| [HaGRID baselines (YOLOv10n gesture detector, MobileNetV3 classifier)](#hagrid-baselines-yolov10n-gesture-detector-mobilenetv3-classifier) | neural-model | 50 MB | ≤16 GB | cpu, nvidia, phone | Dataset and models CC BY-SA 4.0 (share-alike); YOLOv10-derived code carries the upstream licence | active |
| [hand-gesture-recognition-using-mediapipe (keypoint MLP/LSTM)](#hand-gesture-recognition-using-mediapipe-keypoint-mlplstm) | neural-model | 10 MB | ≤16 GB | cpu, phone | Apache-2.0 | maintained |
| [MediaPipe Gesture Recognizer / Hand Landmarker](#mediapipe-gesture-recognizer--hand-landmarker) | neural-model | 20 MB | ≤16 GB | phone, browser, cpu, npu, apple | Apache-2.0 | active |
| [MediaPipe Hand detection and gesture (Qualcomm AI Hub builds)](#mediapipe-hand-detection-and-gesture-qualcomm-ai-hub-builds) | neural-model | 20 MB | ≤16 GB | phone, npu | Apache-2.0 (Hand Detection card) | active |
| [OpenCV Zoo MP-PalmDet and MP-HandPose](#opencv-zoo-mp-palmdet-and-mp-handpose) | neural-model | 20 MB | ≤16 GB | cpu, phone | Apache-2.0 repository; model files keep their upstream (MediaPipe) terms | maintained |
| [RTMPose hand and whole-body (MMPose)](#rtmpose-hand-and-whole-body-mmpose) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, phone, npu | Apache-2.0 (MMPose) | maintained |
| [Skin-colour segmentation and convexity-defect finger counting (OpenCV)](#skin-colour-segmentation-and-convexity-defect-finger-counting-opencv) | classical-method | 10 MB | ≤16 GB | cpu, phone, mcu | Apache-2.0 (OpenCV) | maintained |

## Entries

### Community YOLO-nano hand-gesture fine-tunes

**neural-model** · by community · about 2-3M (nano) params · needs about 50 MB of memory (estimate) · runs on cpu, nvidia, phone · licence: AGPL-3.0 (Ultralytics base); check each card · released 2025 · active

- **What it does:** Hub repositories such as hand-gesture-yolo26n and several YOLOv8-tuned gesture detectors that classify gestures directly as detection classes.
- **Good at:** A one-model gesture detector that is quick to fine-tune.
- **Weak at:** Tiny download counts, mixed documentation, AGPL licence and fixed class lists.
- **Research note (no link, unverified):** A handful of low-activity repos; not a settled standard.
- **Links:** [Hugging Face](https://huggingface.co/SuperSura/hand-gesture-yolo26n)
- **Popularity:** 345 recent downloads · licence on record: apache-2.0

### HaGRID baselines (YOLOv10n gesture detector, MobileNetV3 classifier)

**neural-model** · by SberDevices / HaGRID authors · YOLOv10n about 2-3M; MobileNetV3 small/large params · needs about 50 MB of memory (estimate) · runs on cpu, nvidia, phone · licence: Dataset and models CC BY-SA 4.0 (share-alike); YOLOv10-derived code carries the upstream licence · released 2024-09 · active

- **What it does:** A dataset of over a million FullHD images of 33 hand-gesture classes plus no_gesture, with pretrained hand detectors, gesture detectors (YOLOv10n to x) and MobileNetV3 full-frame classifiers; a dynamic-gesture recogniser was added in February 2025.
- **Good at:** Direct detection of many gestures without a landmark stage; the largest open static-gesture dataset.
- **Weak at:** Indoor, adult-participant data; share-alike licence complicates commercial use; classifier models are single-gesture only.
- **What people say:** Users hit setup and demo errors, such as a UnicodeDecodeError when loading the config and warnings when running the MobileNetV3 demo on Windows. One reported that the pretrained classifier failed on simple gestures in new images outside the test set, and another found the subsample download link broken.
- **Links:** [Repo](https://github.com/hukenovs/hagrid)
- **Discussion:** [1](https://github.com/hukenovs/hagrid/issues/30) · [2](https://github.com/hukenovs/hagrid/issues/17) · [3](https://github.com/hukenovs/hagrid/issues/22) · [4](https://github.com/hukenovs/hagrid/issues/21)
- **Popularity:** 1,104 GitHub stars

### hand-gesture-recognition-using-mediapipe (keypoint MLP/LSTM)

**neural-model** · by Kazuhito Takahashi and community forks · tiny MLP (a few thousand weights) params · needs about 10 MB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2021 · maintained

- **What it does:** A sample project that feeds MediaPipe hand keypoints into a small MLP for hand signs (palm, fist, pointing) and index-fingertip trajectories into a classifier for motion gestures, with TFLite models and training notebooks.
- **Good at:** The simplest recipe to define your own gestures: collect keypoints, train a classifier in minutes, deploy as TFLite.
- **Weak at:** Depends on MediaPipe for detection; default classes are only three signs and four finger motions; the LSTM option needs tf-nightly.
- **Research note (no link, unverified):** Used as the template in many hobby gesture-control projects; the page does not describe the fork differences.
- **Links:** [Repo](https://github.com/PINTO0309/hand-gesture-recognition-using-mediapipe)
- **Popularity:** licence on record: Apache-2.0

### MediaPipe Gesture Recognizer / Hand Landmarker

**neural-model** · by Google (MediaPipe) · small CNNs (palm detector plus 21-point landmark model plus classifier) params · needs about 20 MB of memory (estimate) · runs on phone, browser, cpu, npu, apple · licence: Apache-2.0 · released 2019 · active

- **What it does:** A bundle (gesture_recognizer.task) combining a palm detector, a 21-keypoint hand landmark model and a classifier for eight built-in gestures (closed fist, open palm, pointing up, thumb down, thumb up, victory, ILoveYou, none), with tracking between frames and an option to add a custom classifier.
- **Good at:** The default, best-documented hand tracker with APIs for web, Android, iOS, Python and Flutter; works in real time on phones and in browsers.
- **Weak at:** Platform regressions (a macOS GPU path missing hands in 1.1.1, a packet ownership error with multiple hands, an unsigned Windows DLL blocked by Smart App Control); Python task garbage-collection deadlocks; fixed vocabulary of eight gestures.
- **What people say:** The tracker in late 2026 lists a macOS GPU regression where HandLandmarker and GestureRecognizer miss hands, a multi-hand tensor error in GestureRecognizer, Python deadlocks and segfaults, and licence questions about bundled models.
- **Links:** [Repo](https://github.com/google-ai-edge/mediapipe) · [Home](https://developers.google.com/edge/mediapipe/solutions/vision/gesture_recognizer)
- **Discussion:** [1](https://github.com/google-ai-edge/mediapipe/issues)
- **Popularity:** 37,998 GitHub stars · licence on record: Apache-2.0

### MediaPipe Hand detection and gesture (Qualcomm AI Hub builds)

**neural-model** · by Qualcomm · small CNNs params · needs about 20 MB of memory (estimate) · runs on phone, npu · licence: Apache-2.0 (Hand Detection card) · released 2024 · active

- **What it does:** Pre-exported MediaPipe hand detection and a hand-gesture-recognition model optimised for Snapdragon devices through Qualcomm AI Hub.
- **Good at:** Ready-made Snapdragon NPU deployment of the MediaPipe pipeline.
- **Weak at:** Qualcomm-targeted; requires AI Hub tooling for custom configurations.
- **What people say:** A developer built a browser demo that runs MediaPipe Hands on-device to trigger visual effects from a palm gesture, with the camera feed never leaving the device.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/MediaPipe-Hand-Detection)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46339780)
- **Popularity:** 43 Hugging Face likes · 796 recent downloads · licence on record: apache-2.0

### OpenCV Zoo MP-PalmDet and MP-HandPose

**neural-model** · by OpenCV · small CNNs params · needs about 20 MB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 repository; model files keep their upstream (MediaPipe) terms · released 2022 · maintained

- **What it does:** MediaPipe's palm detector and 21-keypoint hand pose in ONNX form, runnable from plain OpenCV DNN with no MediaPipe or TensorFlow install.
- **Good at:** Lightest dependency route to MediaPipe-quality hand keypoints on a Raspberry Pi.
- **Weak at:** Only detection and pose, no built-in gesture classifier; the zoo does not state per-model licences on its front page.
- **Research note (no link, unverified):** Suggested for 'no MediaPipe on this board' deployments.
- **Links:** [Repo](https://github.com/opencv/opencv_zoo)
- **Popularity:** 1,156 GitHub stars · licence on record: Apache-2.0

### RTMPose hand and whole-body (MMPose)

**neural-model** · by OpenMMLab · RTMPose-m hand (alpha); RTMPose-t/s/m whole-body; RTMDet-nano hand detector params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, phone, npu · licence: Apache-2.0 (MMPose) · released 2023 · maintained

- **What it does:** Real-time 21-keypoint hand pose (RTMPose-m with an RTMDet-nano 320x320 hand detector) and 133-point whole-body models, deployable with MMDeploy to ONNX Runtime, TensorRT, OpenVINO, ncnn, CoreML and RKNN, and with rtmlib without PyTorch.
- **Good at:** More accurate hand keypoints than MediaPipe on challenging poses with many export paths.
- **Weak at:** Hand model is labelled alpha; heavier setup than MediaPipe; no gesture classifier.
- **Research note (no link, unverified):** Used by robotics and motion-capture hobbyists as the open alternative to MediaPipe.
- **Links:** [Repo](https://github.com/open-mmlab/mmpose/tree/main/projects/rtmpose)
- **Popularity:** 8,106 GitHub stars · licence on record: Apache-2.0

### Skin-colour segmentation and convexity-defect finger counting (OpenCV)

**classical-method** · by OpenCV community · needs about 10 MB of memory (estimate) · runs on cpu, phone, mcu · licence: Apache-2.0 (OpenCV) · released 2008 · maintained

- **What it does:** Classic computer vision for hand gestures: segment skin in HSV or YCrCb, find the largest contour and count fingers via convex hull defects.
- **Good at:** No model, no training, runs on any CPU for a quick demo with a plain background.
- **Weak at:** Breaks with lighting changes, skin tone variety and clutter; only coarse gestures.
- **Research note (no link, unverified):** A perennial student-project technique; practitioners move to MediaPipe for anything real.

## Where to watch

- github.com/google-ai-edge/mediapipe
- github.com/hukenovs/hagrid
- Hugging Face qualcomm and opencv orgs
- OpenMMLab MMPose
- r/computervision and r/MachineLearning gesture threads
- radar and ToF gesture projects for MCU-class sensing
