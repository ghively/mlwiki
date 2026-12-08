# Exercise pose and rep counting

*Family: [Long-tail domains](README.md) · 16 entries · maturity: mature · researched 2026-12-02*

Finds body joints in a camera feed and turns joint angles over time into counted repetitions and form feedback.

**Uses:** Home workout apps and webcam games; Rep counting for squats, push-ups and curls; Posture monitoring at a desk; Biomechanics from phone video; Form checks in physiotherapy

## State of play

Pose estimation itself is mature and cheap: MediaPipe's BlazePose bundle is under 6 MB, MoveNet runs in the browser, and the RTMPose family and Ultralytics YOLO pose models give accurate multi-person keypoints on a CPU or small GPU. The thing that is not a model is the counting: almost every working rep counter is a joint-angle rule (two thresholds and a state machine) or peak detection on an angle signal, wrapped around one of those pose models. Dedicated learned counters are rare; Google's RepNet counts repetitions of any kind of motion in video but is a research release. 2026 additions are Meta's Sapiens2 pose models (up to 308 keypoints but a custom licence) and Sports2D and Pose2Sim for kinematics. Open problems: occlusion and camera angle, exercise-specific thresholds, and licence traps (OpenPose is non-commercial, YOLO is AGPL, some whole-body weights come from non-commercial data). Pose estimation only supplies geometry: rep counts and form labels come from rules (joint angles plus peak detection) or small sequence models built on the keypoints, which is why a good counter depends more on that logic than on which pose model sits underneath.

## What's still missing

No maintained open learned rep counter or exercise form classifier that works out of the box; RepNet is a research colab and everything else is hand-tuned angle logic. Video language models are not a dependable way to count reps.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Joint-angle thresholds with peak detection (scipy.signal.find_peaks)](#joint-angle-thresholds-with-peak-detection-scipysignalfind_peaks) | classical-method | 10 MB | ≤16 GB | cpu, phone, browser, mcu | BSD-3-Clause (SciPy) | maintained |
| [MediaPipe Pose Landmarker (BlazePose GHUM 3D)](#mediapipe-pose-landmarker-blazepose-ghum-3d) | neural-model | 50 MB | ≤16 GB | cpu, phone, browser, nvidia, apple | Apache-2.0 | active |
| [MMAction2 skeleton action recognition (PoseC3D, ST-GCN)](#mmaction2-skeleton-action-recognition-posec3d-st-gcn) | library | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [MMPose](#mmpose) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [MotionBERT](#motionbert) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [MoveNet (Lightning and Thunder)](#movenet-lightning-and-thunder) | neural-model | 50 MB | ≤16 GB | cpu, phone, browser, nvidia | Apache-2.0 | maintained |
| [RTMPose, RTMO and RTMW with rtmlib](#rtmpose-rtmo-and-rtmw-with-rtmlib) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, phone, npu | Apache-2.0 code; some weights trained on non-commercial datasets, check each | active |
| [Sapiens2 pose (0.4B to 5B)](#sapiens2-pose-04b-to-5b) | neural-model | 1.5 GB | ≤16 GB | nvidia | Sapiens2 custom licence (not OSI; requires accepting terms, see LICENSE.md) | active |
| [Sports2D and Pose2Sim](#sports2d-and-pose2sim) | library | 1 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | active |
| [Ultralytics YOLO pose (YOLO11 and YOLO26) with AIGym rep counting](#ultralytics-yolo-pose-yolo11-and-yolo26-with-aigym-rep-counting) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone, npu | AGPL-3.0 (commercial licence sold separately) | active |
| [ViTPose and ViTPose++](#vitpose-and-vitpose) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | maintained |
| [DWPose](#dwpose) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [OpenPifPaf](#openpifpaf) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | AGPL-3.0-or-later (commercial terms offered separately) | stale |
| [OpenPose](#openpose) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | academic non-commercial licence (commercial licence sold separately) | superseded |
| [RepDetect (Android rep counter on MediaPipe)](#repdetect-android-rep-counter-on-mediapipe) | tool-app | 0.1 GB | ≤16 GB | phone | Apache-2.0 | stale |
| [RepNet (class-agnostic repetition counting)](#repnet-class-agnostic-repetition-counting) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 for the google-research colab; PyTorch port has no declared licence | stale |

## Entries

### Joint-angle thresholds with peak detection (scipy.signal.find_peaks)

**classical-method** · by community (SciPy) · needs about 10 MB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: BSD-3-Clause (SciPy) · released 1990 · maintained

- **What it does:** Compute a joint angle from three keypoints each frame, smooth it and count peaks or threshold crossings; the non-neural core of nearly every rep counter.
- **Good at:** Free, explainable and tunable per exercise; works with any pose model's output.
- **Weak at:** Needs per-exercise tuning, breaks with partial occlusion or a bad camera angle, and does not judge form by itself.
- **What people say:** Ultralytics' docs note that accuracy depends on camera angle, lighting and occlusion and that each exercise needs its own keypoints and angles, which matches what hobby projects report.
- **Links:** [Home](https://docs.ultralytics.com/guides/workouts-monitoring/)
- **Discussion:** [1](https://github.com/ultralytics/ultralytics/issues/13517)

### MediaPipe Pose Landmarker (BlazePose GHUM 3D)

**neural-model** · by Google · Lite / Full / Heavy variants (Lite bundle is 5.8 MB) params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, nvidia, apple · licence: Apache-2.0 · released 2020-06 · active

- **What it does:** A two-stage detector plus landmark network that returns 33 3D body landmarks and a segmentation mask from a webcam or video; the Lite bundle is under 6 MB.
- **Good at:** Fastest practical start for rep counters and fitness games on phones, browsers and low-end CPUs; official samples for Android, iOS, web and Python.
- **Weak at:** Single person focus; accuracy drops with occlusion, floor exercises and unusual camera angles.
- **What people say:** Hacker News show-and-tells like a chin-up game and workout-to-save-a-cat demo use it in the browser. The MediaPipe repository has a long tail of install and platform issues, notably Raspberry Pi and Jetson builds. MediaPipe is the usual pick for on-device apps in a browser tab or phone, and RTMPose for server or edge, per vendor-neutral comparison guides; users also stress that rep counting is rule or angle logic on top of keypoints, so model choice matters less than the counting logic.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/MediaPipe-PoseLandmarker-Lite) · [Repo](https://github.com/google-ai-edge/mediapipe) · [Paper](https://arxiv.org/abs/2006.10204) · [Home](https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44541006) · [2](https://github.com/google-ai-edge/mediapipe/issues/3130) · [3](https://www.forasoft.com/learn/ai-for-video-engineering/articles-ai/openpose-mediapipe-rtmpose-pose-tracking)
- **Popularity:** 37,998 GitHub stars · 7,985 recent downloads · licence on record: apache-2.0

### MMAction2 skeleton action recognition (PoseC3D, ST-GCN)

**library** · by OpenMMLab · small graph and 3D CNN models params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2020 · maintained

- **What it does:** A video understanding toolbox including skeleton-based action recognition that classifies which exercise is being done from a pose sequence.
- **Good at:** Deciding which exercise someone is doing when you cannot ask them; works from keypoints so it is light.
- **Weak at:** Needs labelled pose sequences for your exercises; not a ready exercise classifier.
- **What people say:** A request to add action recognition to YOLO pose discussed using ST-GCN for exactly this reason. No substantial direct community discussion found for MMAction2.
- **Links:** [Repo](https://github.com/open-mmlab/mmaction2)
- **Discussion:** [1](https://github.com/ultralytics/ultralytics/issues/6921)
- **Popularity:** 5,213 GitHub stars · licence on record: Apache-2.0

### MMPose

**library** · by OpenMMLab · n/a (RTMPose to HRNet and larger) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020-07 · maintained

- **What it does:** OpenMMLab toolbox with training and inference for 2D and 3D human, hand, face, whole-body and animal pose; home of RTMPose and RTMW.
- **Good at:** One config-driven codebase for many pose models and datasets, including fine-tuning on your own exercise keypoints.
- **Weak at:** Install against matching mmcv/mmengine versions is fiddly; development has slowed (last push 2025-08).
- **What people say:** Guides that compare pose stacks consistently say RTMPose via MMPose or rtmlib is the pick for server or edge video, and MediaPipe for in-browser or phone use.
- **Links:** [Repo](https://github.com/open-mmlab/mmpose)
- **Discussion:** [1](https://www.forasoft.com/learn/ai-for-video-engineering/articles-ai/openpose-mediapipe-rtmpose-pose-tracking)
- **Popularity:** 8,106 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MMPose is an open-source toolbox for pose estimation based on PyTorch.” [source](https://github.com/open-mmlab/mmpose)
- **When to use it, from the project's page** (picked by a model, not rewritten): “We support a wide spectrum of mainstream pose analysis tasks in current research community, including 2d multi-person human pose estimation, 2d hand pose estimation, 2d face landmark detection, 133 keypoint whole-body human pose estimation, 3d human mesh recovery, fashion landmark detection and animal pose estimation.” [source](https://github.com/open-mmlab/mmpose)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35226619) · [2](https://news.ycombinator.com/item?id=27518107) · [3](https://news.ycombinator.com/item?id=26232230) · [4](https://news.ycombinator.com/item?id=24716357) · [5](https://news.ycombinator.com/item?id=24684912)

### MotionBERT

**neural-model** · by Walter0807 (Zhu et al., Peking University) · ~40M params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022-05 · maintained

- **What it does:** Transformer that lifts a sequence of 2D keypoints to 3D skeleton motion and also supports action recognition and mesh recovery.
- **Good at:** Turning any 2D pose output into smoother 3D joint trajectories for form analysis.
- **Weak at:** Needs a separate 2D pose stage and clips of keypoints; not real-time on a phone.
- **What people say:** Users praise the 3D skeleton output lifted from 2D keypoints and share demos that look good. Others ask whether the Lite variant is fast enough for real-time use, how to map results to world coordinates, and what input JSON the in-the-wild inference needs.
- **Links:** [Repo](https://github.com/Walter0807/MotionBERT)
- **Discussion:** [1](https://github.com/Walter0807/MotionBERT/issues/31) · [2](https://github.com/Walter0807/MotionBERT/issues/29) · [3](https://github.com/Walter0807/MotionBERT/issues/28) · [4](https://github.com/Walter0807/MotionBERT/issues/16)
- **Popularity:** 1,469 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/Walter0807/MotionBERT/issues/76) · [2](https://github.com/Walter0807/MotionBERT/issues/51)

### MoveNet (Lightning and Thunder)

**neural-model** · by Google · small (Lightning is the fast variant) params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, nvidia · licence: Apache-2.0 · released 2021-05 · maintained

- **What it does:** A 17-keypoint single-person pose model with a fast Lightning and a more accurate Thunder variant, plus a multi-person Lightning model; TensorFlow.js, ONNX and Qualcomm builds exist.
- **Good at:** Smooth real-time browser pose tracking; very popular for posture and movement games.
- **Weak at:** Only 17 keypoints and no 3D landmarks or segmentation; the original TF.js models repo is lightly maintained.
- **What people say:** Hacker News projects use it for a body-controlled 3D Dino game and a webcam posture monitor; the Dino author notes players need the whole body in frame and a lot of room.
- **Links:** [Hugging Face](https://huggingface.co/Xenova/movenet-singlepose-lightning) · [Repo](https://github.com/tensorflow/tfjs-models)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43770162) · [2](https://news.ycombinator.com/item?id=46532966)
- **Popularity:** 14,816 GitHub stars · 187 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43826611) · [2](https://news.ycombinator.com/item?id=33773435)

### RTMPose, RTMO and RTMW with rtmlib

**neural-model** · by OpenMMLab (Shanghai AI Lab); rtmlib by Tau-J · from tiny to large (RTMPose-s up to RTMW-x) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, phone, npu · licence: Apache-2.0 code; some weights trained on non-commercial datasets, check each · released 2023-03 · active

- **What it does:** A real-time top-down pose family with RTMO for crowded one-stage detection and RTMW for whole-body keypoints including hands and face; rtmlib runs them with ONNX without mmcv, mmpose or mmdet.
- **Good at:** Best speed and accuracy balance for multi-person pose on CPUs and edge devices; many exports (LiteRT, ExecuTorch, Ambarella).
- **Weak at:** Weights may inherit dataset terms; the pipeline needs a separate person detector.
- **What people say:** The author clarified that the code is Apache-2.0 and commercial use is fine but weights trained on COCO-WholeBody need their own legal check; a user pointed out COCO itself is CC BY 4.0. Users also ask for newer detectors such as RF-DETR to be integrated.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/RTMPose-s-LiteRT) · [Repo](https://github.com/Tau-J/rtmlib) · [Home](https://github.com/open-mmlab/mmpose)
- **Discussion:** [1](https://github.com/Tau-J/rtmlib/issues/65) · [2](https://github.com/Tau-J/rtmlib/issues/71)
- **Popularity:** 708 GitHub stars · 256 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/Tau-J/rtmlib/issues/36) · [2](https://github.com/Tau-J/rtmlib/pull/68) · [3](https://github.com/Tau-J/rtmlib/pull/25)

### Sapiens2 pose (0.4B to 5B)

**neural-model** · by Meta · 0.4B / 0.8B / 1B / 5B params · needs about 1.5 GB of memory (estimate) · runs on nvidia · licence: Sapiens2 custom licence (not OSI; requires accepting terms, see LICENSE.md) · released 2026-04 · active

- **What it does:** High-resolution human-centric pose models predicting 308 keypoints including 274 face keypoints, plus hands and feet; top-down using an RTMDet person detector.
- **Good at:** Very detailed whole-body keypoints; the 0.4B and 0.8B sizes fit small GPUs.
- **Weak at:** Custom licence and heavy dependencies; the first-generation repo had installation problems and no webcam mode, with maintainers saying only the smaller models run in real time on a GPU.
- **What people say:** Issues on the first Sapiens release described pose inference taking hours in Colab, mismatched installs and a request for a webcam mode that the authors said was not planned.
- **Links:** [Hugging Face](https://huggingface.co/facebook/sapiens2-pose-0.4b) · [Repo](https://github.com/facebookresearch/sapiens2) · [Paper](https://arxiv.org/abs/2604.21681)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/sapiens2-pretrain-0.4b](https://huggingface.co/facebook/sapiens2-pretrain-0.4b)
- **Discussion:** [1](https://github.com/facebookresearch/sapiens/issues/91) · [2](https://github.com/facebookresearch/sapiens/issues/110)
- **Popularity:** 1,051 GitHub stars · 10 Hugging Face likes · 10,880 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://github.com/facebookresearch/sapiens2/issues/13)

### Sports2D and Pose2Sim

**library** · by community (David Pagnon) · n/a (uses RTMLib pose models) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2022 · active

- **What it does:** Sports2D turns a video or webcam stream into 2D pose and joint and segment angles; Pose2Sim goes from multi-camera pose to 3D OpenSim kinematics.
- **Good at:** Quantitative joint-angle output from ordinary video with a permissive licence; good for biomechanics and sports analysis rather than only counting.
- **Weak at:** Angle conventions can produce jumps and values over 360 degrees on running videos; Colab and tuple-index errors are common in early issues.
- **What people say:** Users report angle values that jump from about 120 to over 300 degrees for the same pose in running clips while walking videos were fine, and the author said he needed to look into the code.
- **Links:** [Repo](https://github.com/davidpagnon/Sports2D) · [Home](https://github.com/perfanalytics/pose2sim)
- **Discussion:** [1](https://github.com/davidpagnon/Sports2D/issues/31)
- **Popularity:** 362 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Sports2D automatically computes 2D keypoint trajectories, as well as joint and segment angles from a single video or a webcam.” [source](https://github.com/davidpagnon/Sports2D)
- **Discussions that name it:** [1](https://github.com/davidpagnon/Sports2D/issues/1) · [2](https://github.com/davidpagnon/Sports2D/issues/8) · [3](https://github.com/davidpagnon/Sports2D/issues/19)

### Ultralytics YOLO pose (YOLO11 and YOLO26) with AIGym rep counting

**neural-model** · by Ultralytics · nano from about 3M up params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, npu · licence: AGPL-3.0 (commercial licence sold separately) · released 2023-01 · active

- **What it does:** Fast multi-person 17-keypoint pose models; the AIGym solution counts reps from the angle between three keypoints crossing an up threshold and a down threshold (defaults 145 and 90 degrees), tuned per exercise.
- **Good at:** One package for detection, tracking, pose and a ready-made rep counter; exports to ONNX, ExecuTorch and many NPUs.
- **Weak at:** AGPL licence; counter needs hand-tuned keypoints and thresholds for each exercise; docs list push-ups, pull-ups, squats and ab workouts as suitable.
- **What people say:** Users in the issue tracker ask how to get hip, knee and neck angles from the AIGym example and the answer is to change the keypoint indices. A long-running request for a native action-recognition solution is still open, with the shipped work only an example folder. Comparison guides rate it fast with a good ecosystem but less accurate than RTMPose, and repeatedly flag the AGPL licence as the deciding factor for anyone selling an app.
- **Links:** [Hugging Face](https://huggingface.co/onnx-community/yolo26n-pose-ONNX) · [Repo](https://github.com/ultralytics/ultralytics) · [Home](https://docs.ultralytics.com/guides/workouts-monitoring/)
- **Discussion:** [1](https://github.com/ultralytics/ultralytics/issues/13517) · [2](https://github.com/ultralytics/ultralytics/issues/6921) · [3](https://www.forasoft.com/learn/ai-for-video-engineering/articles-ai/openpose-mediapipe-rtmpose-pose-tracking)
- **Popularity:** 63,976 GitHub stars · 2 Hugging Face likes · 223 recent downloads · licence on record: AGPL-3.0

### ViTPose and ViTPose++

**neural-model** · by ViTAE / University of Sydney (Hugging Face port) · 33M (small) to 86M (base) and larger params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2022-04 · maintained

- **What it does:** Plain vision-transformer pose estimators, available in transformers with small, base, large and huge sizes and a multi-dataset plus variant that covers human, animal and whole-body pose.
- **Good at:** High accuracy keypoints on a GPU with a clean transformers API; the base model has hundreds of thousands of downloads.
- **Weak at:** Top-down, needs a person detector; slower than RTMPose on CPU.
- **What people say:** Users hit checkpoint mismatches when loading the ViTPose+ weights and MMCV version assertion errors during install. The Hugging Face Transformers port is welcomed for easy inference in a few lines of code.
- **Links:** [Hugging Face](https://huggingface.co/usyd-community/vitpose-base-simple) · [Repo](https://github.com/ViTAE-Transformer/ViTPose)
- **Discussion:** [1](https://github.com/ViTAE-Transformer/ViTPose/issues/64) · [2](https://github.com/ViTAE-Transformer/ViTPose/issues/151) · [3](https://github.com/ViTAE-Transformer/ViTPose/issues/157)
- **Popularity:** 2,230 GitHub stars · 37 Hugging Face likes · 328,670 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The ViTPose model, developed by the ViTAE-Transformer team, is primarily designed for pose estimation tasks.” [source](https://huggingface.co/usyd-community/vitpose-base-simple)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Health and Fitness: The model can be utilized in fitness apps to track and analyze exercise poses, providing feedback on form and technique.” [source](https://huggingface.co/usyd-community/vitpose-base-simple)

### DWPose

**neural-model** · by IDEA Research · small to large (distilled whole-body) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-07 · stale

- **What it does:** Distilled whole-body (body, hands, face) pose estimator best known as the pose preprocessor for ControlNet image-generation workflows.
- **Good at:** Whole-body keypoints including fingers at modest cost.
- **Weak at:** Aimed at generation control rather than exercise analysis; repo has had no push since 2023-12.
- **Research note (no link, unverified):** Used mostly inside image-generation workflows rather than fitness projects.
- **Links:** [Repo](https://github.com/IDEA-Research/DWPose)
- **Popularity:** 2,875 GitHub stars · licence on record: Apache-2.0

### OpenPifPaf

**neural-model** · by VITA lab, EPFL (Sven Kreiss) · small (ResNet / ShuffleNet backbones) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: AGPL-3.0-or-later (commercial terms offered separately) · released 2019-02 · stale

- **What it does:** Bottom-up pose estimator that predicts body, foot and animal keypoints with part-association fields, built for crowded scenes.
- **Good at:** Many people in one frame without a person detector.
- **Weak at:** No push since 2024-08; AGPL licence; outclassed in speed by RTMO and YOLO pose.
- **Research note (no link, unverified):** Still cited in research and some sports tools but rarely chosen for new fitness apps.
- **Links:** [Repo](https://github.com/openpifpaf/openpifpaf)
- **Popularity:** 1,265 GitHub stars

### OpenPose

**neural-model** · by CMU Perceptual Computing Lab · tens of millions params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: academic non-commercial licence (commercial licence sold separately) · released 2017 · superseded

- **What it does:** The original real-time multi-person body, hand, face and foot keypoint library that started modern pose tools.
- **Good at:** Historic reference with many tutorials.
- **Weak at:** Non-commercial licence, heavy C++ build and last updated in 2024; newer RTMPose and MediaPipe are faster and easier.
- **What people say:** Still ranks high on GitHub by stars, but comparison guides treat it as the older option and recommend RTMPose for servers and MediaPipe for clients; its licence is also non-commercial unless paid for.
- **Links:** [Repo](https://github.com/CMU-Perceptual-Computing-Lab/openpose)
- **Discussion:** [1](https://www.forasoft.com/learn/ai-for-video-engineering/articles-ai/openpose-mediapipe-rtmpose-pose-tracking)
- **Popularity:** 34,631 GitHub stars

### RepDetect (Android rep counter on MediaPipe)

**tool-app** · by community · uses MediaPipe Pose params · needs about 0.1 GB of memory (estimate) · runs on phone · licence: Apache-2.0 · released 2023-12 · stale

- **What it does:** An Android app in Kotlin that counts workout reps from MediaPipe pose landmarks, a typical example of the angle-threshold approach.
- **Good at:** A readable reference implementation for building your own phone rep counter.
- **Weak at:** Small, unmaintained since 2023 and limited to the exercises it hard-codes.
- **Research note (no link, unverified):** Small community projects of this kind copy the same pattern (pose model plus joint-angle state machine), which is why the Atlas listing pairs MediaPipe with a rep detector. No substantial forum discussion found.
- **Links:** [Repo](https://github.com/giaongo/RepDetect)
- **Popularity:** 33 GitHub stars · licence on record: Apache-2.0

### RepNet (class-agnostic repetition counting)

**neural-model** · by Google Research (PyTorch port by materight) · ResNet-based video model params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 for the google-research colab; PyTorch port has no declared licence · released 2020-06 · stale

- **What it does:** Counts repetitions in any video, without knowing the activity, by building a self-similarity matrix of frame embeddings; Hugging Face hosts a converted checkpoint.
- **Good at:** Counting reps of unusual exercises with no pose model or per-exercise thresholds.
- **Weak at:** Research release as a Colab; reports of limited robustness on long or tricky clips are common in follow-up work.
- **Research note (no link, unverified):** No substantial forum discussion found; it is cited as the reference learned counter and ported by hobbyists rather than productised.
- **Links:** [Hugging Face](https://huggingface.co/materight/repnet) · [Repo](https://github.com/materight/RepNet-pytorch) · [Paper](https://arxiv.org/abs/2006.15418) · [Home](https://sites.google.com/view/repnet)
- **Popularity:** 42 GitHub stars

## Where to watch

- github.com/google-ai-edge/mediapipe
- github.com/open-mmlab/mmpose
- github.com/Tau-J/rtmlib
- github.com/ultralytics/ultralytics
- github.com/davidpagnon/Sports2D
- r/computervision and r/homegym style rep-counter posts
