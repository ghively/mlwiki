# Keypoint and pose estimation

*Family: [Vision](README.md) · 19 entries · maturity: mature · researched 2026-12-02*

Finds body, hand, face or animal landmarks (joints, eyes, paws) in an image or video frame.

**Uses:** Fitness rep counting and form checking; Sports and clinical movement analysis; Animation and avatar capture; ControlNet pose conditioning for image generation; Animal behaviour tracking in lab and field footage

## State of play

Pose is a solved-enough problem for everyday use: Google's MediaPipe landmarkers are the default for phones, browsers and single-person fitness apps, while RTMPose (via the pip-installable rtmlib) is what most people reach for when they need multi-person or whole-body results on a CPU or small GPU. ViTPose is the heavier, Transformers-native option for GPU servers, and Meta's Sapiens2 (April 2026) pushes to 308 whole-body keypoints but is a big ViT with a custom licence. Ultralytics YOLO pose and the new RF-DETR keypoint preview are one-stage alternatives; the YOLO family is AGPL, which is the most common licence trap. The standing caveat is training-data licences: several open RTMPose-family weights were trained on non-commercial datasets such as COCO-WholeBody, so 'Apache-2.0 code' does not always mean 'free for products'. Open problems are acrobatic or upside-down poses, heavy occlusion, and animals outside a handful of species. Older research systems such as AlphaPose remain available but their non-commercial terms and quiet repos make them mostly a baseline today.

## What's still missing

No permissively licensed, CPU-friendly, truly multi-person whole-body 3D model; most strong whole-body weights come with non-commercial dataset or custom licence strings.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [DeepLabCut (with SuperAnimal models)](#deeplabcut-with-superanimal-models) | library | 2 GB | ≤16 GB | nvidia, cpu, apple | LGPL-3.0 code; SuperAnimal weights research-only (non-commercial) | active |
| [DWPose](#dwpose) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [MediaPipe Face, Hand and Holistic Landmarkers](#mediapipe-face-hand-and-holistic-landmarkers) | neural-model | 50 MB | ≤16 GB | cpu, phone, browser, apple | Apache-2.0 (per HF model cards) | maintained |
| [MediaPipe Pose Landmarker (BlazePose)](#mediapipe-pose-landmarker-blazepose) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, browser, apple, nvidia, amd | Apache-2.0 (per HF model cards) | maintained |
| [Pose2Sim](#pose2sim) | tool-app | 2 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause; the default RTMPose Whole_body model is restricted to non-commercial use (training dataset) | active |
| [Qualcomm AI Hub pose exports (RTMPose-Body2d, LiteHRNet, PoseNet)](#qualcomm-ai-hub-pose-exports-rtmpose-body2d-litehrnet-posenet) | neural-model | 0.1 GB | ≤16 GB | phone, npu, cpu | Apache-2.0 (per HF card for RTMPose-Body2d) | active |
| [RF-DETR Keypoint (Preview)](#rf-detr-keypoint-preview) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [rtmlib](#rtmlib) | library | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 code; some weights from non-commercial datasets (README warns) | active |
| [RTMPose (MMPose)](#rtmpose-mmpose) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, phone, npu, apple | Apache-2.0 code; check dataset terms of each checkpoint | maintained |
| [RTMW / RTMO (whole-body and one-stage RTM models)](#rtmw--rtmo-whole-body-and-one-stage-rtm-models) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (HF card); trained on COCO-WholeBody | maintained |
| [SAM 3D Body](#sam-3d-body) | neural-model | 3 GB | ≤16 GB | nvidia | SAM License (custom); gated HF checkpoints | active |
| [Sapiens2 pose](#sapiens2-pose) | neural-model | 1.5 GB | ≤16 GB | nvidia | Sapiens2 License (custom; read before commercial use) | active |
| [SLEAP](#sleap) | library | 2 GB | ≤16 GB | nvidia, cpu, apple | BSD-3-Clause Clear | active |
| [SynthPose (ViTPose-huge fine-tune)](#synthpose-vitpose-huge-fine-tune) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Ultralytics YOLO pose (YOLO11 / YOLO26-pose)](#ultralytics-yolo-pose-yolo11--yolo26-pose) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple, phone, npu | AGPL-3.0 (enterprise licence sold separately) | active |
| [ViTPose](#vitpose) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | maintained |
| [AlphaPose](#alphapose) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | free for non-commercial use only; commercial use needs a separate agreement from the authors | stale |
| [MoveNet (Lightning / Thunder)](#movenet-lightning--thunder) | neural-model | 50 MB | ≤16 GB | cpu, phone, browser, mcu | Apache-2.0 (per NVIDIA NGC mirror of the model card) | stale |
| [OpenPose](#openpose) | neural-model | 2 GB | ≤16 GB | nvidia, amd, cpu | Academic / non-commercial; commercial licence sold via CMU | superseded |

## Entries

### DeepLabCut (with SuperAnimal models)

**library** · by DeepLabCut team / Mathis lab · varies (RTMPose-based in v3) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: LGPL-3.0 code; SuperAnimal weights research-only (non-commercial) · released 2018 · active

- **What it does:** Train or use pose models for any animal or object; SuperAnimal-Quadruped and SuperAnimal-TopViewMouse are pretrained foundation models; v3 moved to PyTorch.
- **Good at:** Custom animal keypoints with few labels; large user base in neuroscience and ecology.
- **Weak at:** Non-commercial SuperAnimal weights; TensorFlow backend is being retired.
- **Research note (no link, unverified):** Maintainers advertise 2-5 day issue responses and an active community; most users are labs.
- **Links:** [Repo](https://github.com/DeepLabCut/DeepLabCut)
- **Popularity:** 5,855 GitHub stars · licence on record: LGPL-3.0

### DWPose

**neural-model** · by IDEA Research · tiny to large (distilled) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-08 · maintained

- **What it does:** Whole-body pose distilled in two stages from a big teacher; mostly used as the replacement for OpenPose in ControlNet and ComfyUI pose pre-processing.
- **Good at:** Better hands and faces than OpenPose for image-generation conditioning; ONNX branch runs without mmcv.
- **Weak at:** Aimed at conditioning not measurement; last news items are from 2023.
- **What people say:** Users use it as the pose input for ControlNet-style image generation, and one commenter names it alongside OpenPose for pose guidance. One user reports the demo output is very good but the ONNX branch gives different hand results.
- **Links:** [Hugging Face](https://huggingface.co/yzd-v/DWPose) · [Repo](https://github.com/IDEA-Research/DWPose)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39689519) · [2](https://news.ycombinator.com/item?id=43070604) · [3](https://github.com/IDEA-Research/DWPose/issues/16)
- **Popularity:** 2,875 GitHub stars · 137 Hugging Face likes · licence on record: apache-2.0

### MediaPipe Face, Hand and Holistic Landmarkers

**neural-model** · by Google · n/a (face bundle is 3.76 MB) params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, apple · licence: Apache-2.0 (per HF model cards) · released 2019 · maintained

- **What it does:** On-device landmark bundles: face (BlazeFace detection, 478-point mesh with iris, 52 blendshape coefficients), hand (21 points) and a Holistic bundle that combines body, hands and face.
- **Good at:** Tiny, real-time face mesh and expression coefficients for avatars and AR; hand tracking for gesture UIs.
- **Weak at:** Not meant for identification; accuracy drops with heavy occlusion, extreme angles and small faces.
- **Research note (no link, unverified):** Commonly used as the go-to lightweight landmark stack in hobby and web projects; the same mediapipe packaging churn that affects the pose API applies here.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/MediaPipe-FaceLandmarker) · [Home](https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker)
- **Popularity:** 1 Hugging Face likes · 11,021 recent downloads · licence on record: apache-2.0

### MediaPipe Pose Landmarker (BlazePose)

**neural-model** · by Google · n/a (lite/full/heavy, FP16) params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, apple, nvidia, amd · licence: Apache-2.0 (per HF model cards) · released 2020 · maintained

- **What it does:** Two-stage detector plus landmarker that returns 33 3D body landmarks per person, with an optional segmentation mask. Ships as Tasks bundles for Android, iOS, web, Python and Flutter.
- **Good at:** Very fast single-person tracking on phones, browsers and plain CPUs; easy to ship; also reports real-world metric coordinates.
- **Weak at:** Built for fitness-style single or few people; struggles in crowds and with unusual orientations; not COCO-17 compatible.
- **What people say:** Pose2Sim's README calls BlazePose very fast and fully Python, but says rtmlib is more accurate except for acrobatic movements. One developer dropped it because current mediapipe releases no longer bundle the legacy solutions.pose API.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/MediaPipe-PoseLandmarker-Lite) · [Paper](https://arxiv.org/abs/2006.10204) · [Home](https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker)
- **Discussion:** [1](https://github.com/perfanalytics/pose2sim) · [2](https://github.com/jephphdyoung/swingai/pull/4)
- **Popularity:** 7,985 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Intended applications: Real-time 3D full-body pose estimation for single-person fitness, repetition counting, angle/distance analysis, gesture recognition, and mobile AR.” [source](https://huggingface.co/litert-community/MediaPipe-PoseLandmarker-Lite)

### Pose2Sim

**tool-app** · by community (perfanalytics) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause; the default RTMPose Whole_body model is restricted to non-commercial use (training dataset) · released unknown · active

- **What it does:** Workflow for markerless 3D kinematics from two or more calibrated cameras: 2D pose (RTMPose by default), triangulation, filtering and OpenSim joint angles, for humans or animals.
- **Good at:** End-to-end pipeline from multi-camera video to biomechanical motion files.
- **Weak at:** Needs at least two calibrated viewpoints (chessboard/ChArUco or known points); a full install can reach about 14 GB of disk, under 2 GB for a minimal CPU install.
- **What people say:** Its README steers users to rtmlib over MediaPipe for accuracy, except acrobatic movement.
- **Links:** [Repo](https://github.com/perfanalytics/pose2sim)
- **Discussion:** [1](https://github.com/perfanalytics/pose2sim)
- **Popularity:** 910 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Pose2Sim provides a workflow for 3D markerless kinematics (human or animal), as an alternative to traditional marker-based MoCap methods.” [source](https://github.com/perfanalytics/pose2sim)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Any combination of phones, webcams, or GoPros can be used with fully clothed subjects, so it is particularly adapted to the sports field, the doctor's office, or for outdoor 3D animation capture.” [source](https://github.com/perfanalytics/pose2sim)

### Qualcomm AI Hub pose exports (RTMPose-Body2d, LiteHRNet, PoseNet)

**neural-model** · by Qualcomm · small (mobile) params · needs about 0.1 GB of memory (estimate) · runs on phone, npu, cpu · licence: Apache-2.0 (per HF card for RTMPose-Body2d) · released 2026-12 · active

- **What it does:** Pre-compiled pose models for Snapdragon NPUs in ONNX/QNN formats, including a Qualcomm export of RTMPose.
- **Good at:** Drop-in on-NPU deployment with published per-chipset assets.
- **Weak at:** Tied to the Qualcomm toolchain for best speed; the underlying model weights keep their original dataset caveats.
- **Research note (no link, unverified):** Not much community discussion; the interest is mainly from Android and edge developers.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/RTMPose-Body2d)
- **Popularity:** 11 Hugging Face likes · 28 recent downloads · licence on record: apache-2.0

### RF-DETR Keypoint (Preview)

**neural-model** · by Roboflow · 40.7M params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** DETR-style detector extended with a person-keypoint head, pretrained on COCO person keypoints, shipped in the rfdetr package.
- **Good at:** Permissive licence for a modern one-stage pose model, which is rare next to AGPL YOLO.
- **Weak at:** Marked Preview; little third-party experience yet; 17-point body only.
- **What people say:** Roboflow's own pose-model roundup features it as an Apache alternative to YOLO pose; independent user reports are still thin.
- **Links:** [Repo](https://github.com/roboflow/rf-detr)
- **Discussion:** [1](https://blog.roboflow.com/best-pose-estimation-models/)
- **Popularity:** 10,223 GitHub stars · licence on record: Apache-2.0

### rtmlib

**library** · by community (Tau-J) · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 code; some weights from non-commercial datasets (README warns) · released 2023 · active

- **What it does:** Runs RTMPose, RTMW, RTMO, DWPose and ViTPose via onnxruntime, OpenCV or OpenVINO with only numpy, OpenCV and onnxruntime as dependencies; has Body, Hand, Wholebody, Animal and tracker APIs plus a 3D whole-body demo.
- **Good at:** Painless install and CPU inference of the RTMPose family without mmcv/mmpose/mmdet; auto-downloads weights with a Hugging Face fallback.
- **Weak at:** Thin wrapper: licensing of the underlying weights is left to you; fewer research knobs than MMPose.
- **What people say:** Pose2Sim and several hobby projects use it as their 2D pose backend; developers cite its small dependency footprint as the reason.
- **Links:** [Repo](https://github.com/Tau-J/rtmlib)
- **Discussion:** [1](https://github.com/perfanalytics/pose2sim)
- **Popularity:** 708 GitHub stars · licence on record: Apache-2.0

### RTMPose (MMPose)

**neural-model** · by OpenMMLab / Shanghai AI Lab · t/s/m/l sizes (a few M to ~60M) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, phone, npu, apple · licence: Apache-2.0 code; check dataset terms of each checkpoint · released 2023-03 · maintained

- **What it does:** Top-down real-time multi-person pose models using SimCC keypoint heads, in body, hand, 26-point body and 133-point whole-body flavours. MMPose also packages RTMO (one-stage) and RTMW.
- **Good at:** Best accuracy-per-millisecond among the permissively licensed families; runs on CPU, mobile and TensorRT; many ready checkpoints.
- **Weak at:** Needs a separate person detector; the full MMPose/mmcv install is finicky; some released weights come from non-commercial datasets.
- **What people say:** Practitioners recommend RTMPose for CPU/edge multi-person work and say the full mmcv stack is painful, which is why rtmlib exists. In one small hand-run comparison it beat MediaPipe on joint placement but was slower end to end because of the detector.
- **Links:** [Hugging Face](https://huggingface.co/Tau-J/RTMPose) · [Repo](https://github.com/open-mmlab/mmpose) · [Paper](https://arxiv.org/abs/2303.07399)
- **Discussion:** [1](https://github.com/jephphdyoung/swingai/pull/4) · [2](https://github.com/perfanalytics/pose2sim)
- **Popularity:** 8,106 GitHub stars · 1 Hugging Face likes · licence on record: apache-2.0

### RTMW / RTMO (whole-body and one-stage RTM models)

**neural-model** · by OpenMMLab · ~57M (RTMW-l) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (HF card); trained on COCO-WholeBody · released 2024 · maintained

- **What it does:** RTMW gives 133-keypoint whole-body (body, hands, face, feet); RTMO is a one-stage multi-person estimator that skips the separate detector.
- **Good at:** Hands and face on top of the body skeleton in one pass; RTMO avoids a detector stage in crowded scenes.
- **Weak at:** Larger than plain RTMPose; dataset licence caveat applies; whole-body accuracy on small hands is limited.
- **Research note (no link, unverified):** A Hugging Face mirror of RTMW-l is one of the more downloaded keypoint repos, suggesting broad use for whole-body capture; users still pair it with a detector like RTMDet or YOLOX.
- **Links:** [Hugging Face](https://huggingface.co/akore/rtmw-l-256x192) · [Paper](https://arxiv.org/abs/2407.08634)
- **Popularity:** 2 Hugging Face likes · 70,200 recent downloads · licence on record: apache-2.0

### SAM 3D Body

**neural-model** · by Meta · 631M (ViT-H) / 840M (DINOv3-H+) params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: SAM License (custom); gated HF checkpoints · released 2025-11 · active

- **What it does:** Recovers a full-body 3D human mesh (body, feet, hands) from one image using the Momentum Human Rig, with optional 2D keypoint or mask prompts.
- **Good at:** Single-image 3D body and hands without multi-camera rigs; prompt-able like SAM.
- **Weak at:** Gated weights with a custom licence; needs a person detector and a field-of-view estimator; GPU-oriented.
- **What people say:** Users build on it for image-to-mesh and keypoint pipelines, including a Gradio/Rerun playground, a combined SAM3 demo that exports GLB meshes, and a Blender add-on. Reported friction includes Windows setup problems and unclear conversion of its MHR output to SMPL-X parameters.
- **Links:** [Hugging Face](https://huggingface.co/facebook/sam-3d-body-dinov3) · [Repo](https://github.com/facebookresearch/sam-3d-body) · [Paper](https://arxiv.org/abs/2602.15989)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46089699) · [2](https://news.ycombinator.com/item?id=46079945) · [3](https://github.com/facebookresearch/sam-3d-body/issues/72) · [4](https://github.com/facebookresearch/sam-3d-body/issues/58) · [5](https://github.com/facebookresearch/sam-3d-body/issues/68)
- **Popularity:** 3,789 GitHub stars · 2,281 Hugging Face likes · 25,805 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “SAM 3D Body (3DB) is a promptable model for single-image full-body 3D human mesh recovery (HMR).” [source](https://github.com/facebookresearch/sam-3d-body)

### Sapiens2 pose

**neural-model** · by Meta · 0.4B / 0.8B / 1B / 5B params · needs about 1.5 GB of memory (estimate) · runs on nvidia · licence: Sapiens2 License (custom; read before commercial use) · released 2026-04 · active

- **What it does:** Human-centric ViT family with a 308-keypoint head (274 face points plus hands and feet), also sold as segmentation, normals, pointmap and matting checkpoints. Top-down, using RTMDet for boxes.
- **Good at:** Very dense whole-body and face keypoints at high input resolution (1024x768).
- **Weak at:** Heavy compute; GPU-only quick start (needs recent Python and PyTorch); custom licence.
- **What people say:** Users say the results look great and ask for the albedo and 4K downstream checkpoints that the paper describes but the release does not include.
- **Links:** [Hugging Face](https://huggingface.co/facebook/sapiens2-pose-0.4b) · [Repo](https://github.com/facebookresearch/sapiens2) · [Paper](https://arxiv.org/abs/2604.21681)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/sapiens2-pretrain-0.4b](https://huggingface.co/facebook/sapiens2-pretrain-0.4b)
- **Discussion:** [1](https://github.com/facebookresearch/sapiens2/issues/1)
- **Popularity:** 1,051 GitHub stars · 10 Hugging Face likes · 10,880 recent downloads · licence on record: other

### SLEAP

**library** · by Talmo Lab (Salk Institute) · varies params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: BSD-3-Clause Clear · released 2019 · active

- **What it does:** Multi-animal pose tracking with a labelling GUI, active learning and proofreading tools.
- **Good at:** Social animals with identity tracking; training in tens of minutes on one GPU.
- **Weak at:** You label your own data; no big pretrained universal model.
- **Research note (no link, unverified):** Widely used in lab behaviour work as the multi-animal alternative to DeepLabCut.
- **Links:** [Repo](https://github.com/talmolab/sleap)
- **Popularity:** 626 GitHub stars · licence on record: BSD-3-Clause-Clear
- **How it works, from the project's page** (picked by a model, not rewritten): “SLEAP is an open-source deep-learning based framework for multi-animal pose tracking (Pereira et al., Nature Methods, 2022).” [source](https://github.com/talmolab/sleap)

### SynthPose (ViTPose-huge fine-tune)

**neural-model** · by Stanford MIMI · 637M params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** ViTPose++ huge fine-tuned on synthetic data to predict a larger anatomical marker set for biomechanics and markerless motion capture.
- **Good at:** Marker positions closer to what movement-science tools need than COCO-17.
- **Weak at:** Large model; narrow audience; needs a person detector.
- **Research note (no link, unverified):** Mainly discussed in biomechanics circles; a hosted demo Space exists.
- **Links:** [Hugging Face](https://huggingface.co/stanfordmimi/synthpose-vitpose-huge-hf) · [Paper](https://arxiv.org/abs/2406.09788)
- **Family** (as declared on Hugging Face): fine-tuned from [usyd-community/vitpose-plus-huge](https://huggingface.co/usyd-community/vitpose-plus-huge)
- **Popularity:** 4 Hugging Face likes · 2,579 recent downloads · licence on record: apache-2.0

### Ultralytics YOLO pose (YOLO11 / YOLO26-pose)

**neural-model** · by Ultralytics · 2.9M (nano) up to x params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, npu · licence: AGPL-3.0 (enterprise licence sold separately) · released 2026 · active

- **What it does:** One-stage person detection plus 17 COCO keypoints in a single network, with exports to ONNX, TensorRT, CoreML, ExecuTorch and many NPU toolchains.
- **Good at:** Easiest tooling and the widest set of export targets; very small nano model.
- **Weak at:** AGPL makes commercial closed-source use awkward; one guide ranks accuracy below RTMPose.
- **What people say:** Described as fast with the best ecosystem but less accurate than RTMPose, and the AGPL point is the usual warning for anyone shipping a product.
- **Links:** [Hugging Face](https://huggingface.co/software-mansion/YOLO26-pose-ExecuTorch) · [Repo](https://github.com/ultralytics/ultralytics)
- **Discussion:** [1](https://blog.roboflow.com/best-pose-estimation-models/)
- **Popularity:** 63,976 GitHub stars · 1,288 recent downloads · licence on record: agpl-3.0

### ViTPose

**neural-model** · by University of Sydney / usyd-community · 86M (base) to 637M (huge) params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2022 · maintained

- **What it does:** Plain Vision Transformer backbone with a light pose head; available natively in Hugging Face Transformers (base, large, huge, plus ViTPose++ variants).
- **Good at:** Simple, well-supported GPU pose with a clean Transformers API and ONNX exports.
- **Weak at:** Heavier than RTMPose for the same job; top-down, so it needs a detector.
- **What people say:** Seen as the accurate-but-heavier choice; a 2026 guide suggests RTMPose on CPU/edge and ViTPose on a GPU server.
- **Links:** [Hugging Face](https://huggingface.co/usyd-community/vitpose-base-simple) · [Paper](https://arxiv.org/abs/2204.12484)
- **Discussion:** [1](https://blog.roboflow.com/best-pose-estimation-models/)
- **Popularity:** 37 Hugging Face likes · 328,670 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49702489)

### AlphaPose

**neural-model** · by MVIG-SJTU · detector plus pose net (tens of M) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: free for non-commercial use only; commercial use needs a separate agreement from the authors · released 2016 · stale

- **What it does:** Multi-person top-down pose estimator and tracker with COCO 17, Halpe 26 and Halpe 136 whole-body keypoint sets, PoseFlow tracking and HybrIK 3D body mesh.
- **Good at:** Many keypoint formats including whole-body and crowded scenes; built-in tracking.
- **Weak at:** Non-commercial licence; heavy install; newest README news item is from late 2022 so it looks quiet next to RTMPose.
- **Research note (no link, unverified):** Still cited as a classic baseline, but the licence terms push product builders to RTMPose or ViTPose instead.
- **Links:** [Repo](https://github.com/MVIG-SJTU/AlphaPose)
- **Popularity:** 8,633 GitHub stars

### MoveNet (Lightning / Thunder)

**neural-model** · by Google · n/a (MobileNetV2 + FPN) params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: Apache-2.0 (per NVIDIA NGC mirror of the model card) · released 2021-05 · stale

- **What it does:** Single-person 17-keypoint model in two sizes: Lightning (192x192) for latency, Thunder (256x256) for accuracy; trained on COCO plus an internal fitness/dance/yoga set.
- **Good at:** Tiny and fast on phones and browsers; the TFLite pose sample is built on it.
- **Weak at:** One person at a time; superseded by BlazePose/RTMPose for most uses.
- **Research note (no link, unverified):** Frequently used in teaching and TFLite demos; fewer new projects choose it now.
- **Links:** [Home](https://blog.tensorflow.org/2021/05/next-generation-pose-detection-with-movenet-and-tensorflowjs.html)

### OpenPose

**neural-model** · by CMU Perceptual Computing Lab · needs about 2 GB of memory (estimate) · runs on nvidia, amd, cpu · licence: Academic / non-commercial; commercial licence sold via CMU · released 2017 · superseded

- **What it does:** The original real-time multi-person 2D pose system: 25-point body, hands and 70-point face, plus multi-camera 3D triangulation.
- **Good at:** Historic reference with a calibration toolbox and 3D triangulation; huge back-catalogue of tutorials.
- **Weak at:** Non-commercial licence; slower and less accurate than RTMPose-class models; heavy C++/Caffe build.
- **Research note (no link, unverified):** Still shows up in old tutorials; new projects overwhelmingly pick RTMPose, MediaPipe or YOLO instead.
- **Links:** [Repo](https://github.com/CMU-Perceptual-Computing-Lab/openpose)
- **Popularity:** 34,631 GitHub stars

## Where to watch

- open-mmlab/mmpose and Tau-J/rtmlib
- google-ai-edge/mediapipe and litert-community on Hugging Face
- facebookresearch/sapiens2
- roboflow/rf-detr
- HF keypoint-detection pipeline tag
- r/computervision
- Pose2Sim and DeepLabCut issue trackers
