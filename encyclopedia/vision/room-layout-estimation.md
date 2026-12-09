# Room layout estimation

*Family: [Vision](README.md) · 13 entries · maturity: early · researched 2026-12-02*

Recovers the structure of a room (wall corners, floor and ceiling, doors and windows) from a panorama, a point cloud or a scan.

**Uses:** Floor plans from scans; Renovation and real-estate tours; Robot navigation and scene understanding; Furniture or object placement in AR

## State of play

Two separate lines coexist. Single 360 panorama methods (LayoutNet, DuLa-Net, HorizonNet, AtlantaNet, LED2-Net, LGT-Net, DOPNet) are small, MIT-licensed and mostly frozen: the field is research-grade with repos that are years old, and some pretrained-model download links have broken. Point-cloud methods are newer and more capable: SpatialLM (Manycore, 2025) fine-tunes a small LLM (0.5B Qwen or 1B Llama) to emit walls, doors, windows and object boxes as text from a point cloud, and Meta's SceneScript does something similar for Project Aria. RoomFormer targets floor plans from point-density maps. Apple's RoomPlan is the practical consumer tool but is closed and needs a LiDAR iPhone or iPad. Datasets (Structured3D, Zillow Indoor, SpatialLM-Dataset) are better documented than the models.

## What's still missing

No maintained open small model turns a casual RGB video or a few photos directly into a clean floor plan with doors and windows; panorama layout models are frozen research code and the point-cloud ones need a good point cloud first. Permissive licences are rare (SpatialLM Qwen is non-commercial).

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Apple RoomPlan](#apple-roomplan) | tool-app | ? | ? | phone, apple | closed source Apple framework, free to use in iOS apps; needs a LiDAR iPhone or iPad | active |
| [DOPNet](#dopnet) | neural-model | 2 GB | ≤16 GB | nvidia | MIT | maintained |
| [HorizonNet](#horizonnet) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | MIT (weights licence not stated) | maintained |
| [LGT-Net](#lgt-net) | neural-model | 2 GB | ≤16 GB | nvidia | MIT | maintained |
| [PolyLayout](#polylayout) | neural-model | ? | ? | nvidia | unknown (code release not confirmed) | active |
| [SceneScript](#scenescript) | neural-model | ? | ? | nvidia | CC-BY-NC 4.0 | active |
| [SpatialLM](#spatiallm) | neural-model | 4 GB | ≤16 GB | nvidia | SpatialLM1.1-Qwen-0.5B: CC-BY-NC-4.0; Llama-1B variants follow the Llama 3.2 community licence | maintained |
| [AtlantaNet](#atlantanet) | neural-model | 1.5 GB | ≤16 GB | nvidia | MIT | stale |
| [DuLa-Net](#dula-net) | neural-model | 1 GB | ≤16 GB | nvidia | no licence stated | superseded |
| [HoHoNet](#hohonet) | neural-model | 1.5 GB | ≤16 GB | nvidia | MIT | stale |
| [LayoutNet and LayoutNet v2](#layoutnet-and-layoutnet-v2) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | superseded |
| [LED2-Net](#led2-net) | neural-model | 1.5 GB | ≤16 GB | nvidia | MIT | stale |
| [RoomFormer](#roomformer) | neural-model | 2 GB | ≤16 GB | nvidia | MIT | stale |

## Entries

### Apple RoomPlan

**tool-app** · by Apple · n/a (closed on-device models) params · memory need unknown · runs on phone, apple · licence: closed source Apple framework, free to use in iOS apps; needs a LiDAR iPhone or iPad · released 2022-06 · active

- **What it does:** iOS/iPadOS framework and scan UI that detects walls, doors, windows and furniture from camera plus LiDAR and returns a parametric room model exportable as USDZ; multi-room scanning was added in 2023.
- **Good at:** The practical working option for scanning rooms on a phone with parametric output.
- **Weak at:** Closed, Apple devices with LiDAR only; no access to the model.
- **Research note (no link, unverified):** Hacker News carried the WWDC announcement threads.
- **Links:** [Home](https://developer.apple.com/augmented-reality/roomplan)

### DOPNet

**neural-model** · by academic (Shen et al.) · unknown params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023-06 · maintained

- **What it does:** Disentangles orthogonal planes for panoramic layout estimation with cross-scale distortion awareness.
- **Good at:** Recent CVPR 2023 architecture with open code.
- **Weak at:** Little community use.
- **What people say:** A user reports poor inference results from the pretrained model on custom data, and the same poor output on the pano_s2d3d data, which they read as an untrained model.
- **Links:** [Repo](https://github.com/zhijieshen-bjtu/DOPNet) · [Paper](https://arxiv.org/abs/2303.00971)
- **Discussion:** [1](https://github.com/zhijieshen-bjtu/DOPNet/issues/1)
- **Popularity:** 57 GitHub stars · licence on record: MIT

### HorizonNet

**neural-model** · by academic (Sun et al.) · about 80M (ResNet-50 plus RNN) params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT (weights licence not stated) · released 2019-01 · maintained

- **What it does:** Predicts room layout from a 360 panorama as three 1D sequences (floor-wall, ceiling-wall boundary, corners) with Manhattan post-processing and a pano-stretch augmentation.
- **Good at:** Small, fast, and the best-known baseline with open code.
- **Weak at:** Needs pano pre-alignment by vanishing points; non-Manhattan rooms are hard; pretrained download links have broken at least once.
- **What people say:** Users report corners are wrong if you run inference on non-rectified panoramas without the vanishing-point pre-processing, and that the pretrained model download links stopped working.
- **Links:** [Repo](https://github.com/sunset1995/HorizonNet) · [Paper](https://arxiv.org/abs/1901.03861)
- **Discussion:** [1](https://github.com/sunset1995/HorizonNet/issues/22)
- **Popularity:** 373 GitHub stars · licence on record: MIT

### LGT-Net

**neural-model** · by academic (Jiang et al.) · about 130M params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2022-03 · maintained

- **What it does:** Transformer-based panoramic layout estimation that models geometry relations and horizon-depth with a SWG-Transformer.
- **Good at:** Stronger than HorizonNet according to later comparisons; MIT.
- **Weak at:** Small community; requires panorama input.
- **What people say:** A user reports an evaluation error on one sample, a wrong depth length, and asks whether the label annotation or the dataloader is at fault.
- **Links:** [Repo](https://github.com/zhigangjiang/LGT-Net) · [Paper](https://arxiv.org/abs/2203.01824)
- **Discussion:** [1](https://github.com/zhigangjiang/LGT-Net/issues/6)
- **Popularity:** 128 GitHub stars · licence on record: MIT

### PolyLayout

**neural-model** · by academic · unknown params · memory need unknown · runs on nvidia · licence: unknown (code release not confirmed) · released 2026-08 · active

- **What it does:** Estimates multi-room Manhattan layouts as 3D polygons and refines them jointly across rooms from sparse point clouds.
- **Good at:** Reported to work from low-density SLAM-style point clouds.
- **Weak at:** No confirmed code or weights found.
- **Research note (no link, unverified):** The paper positions SpatialLM as its closest related approach.
- **Links:** [Paper](https://arxiv.org/abs/2608.03323)

### SceneScript

**neural-model** · by Meta Reality Labs · unknown params · memory need unknown · runs on nvidia · licence: CC-BY-NC 4.0 · released 2024 · active

- **What it does:** Autoregressive model that writes a structured scene description (walls, doors, windows, boxes) from Project Aria point clouds.
- **Good at:** Accurate room geometry from semi-dense SLAM point clouds.
- **Weak at:** Accuracy drops when the point cloud comes from only a few images; non-commercial.
- **What people say:** A 2026 layout paper reports it is very accurate with semi-dense SLAM points but degrades when points come from only about ten images per room.
- **Links:** [Repo](https://github.com/facebookresearch/scenescript)
- **Discussion:** [1](https://arxiv.org/html/2608.03323)
- **Popularity:** 399 GitHub stars

### SpatialLM

**neural-model** · by Manycore Research · 0.5B (Qwen2.5 base) and 1B (Llama 3.2 base) params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: SpatialLM1.1-Qwen-0.5B: CC-BY-NC-4.0; Llama-1B variants follow the Llama 3.2 community licence · released 2025-03 · maintained

- **What it does:** Point-cloud LLM that outputs structured scene text: walls, doors, windows and oriented object boxes with categories; SpatialLM1.1 adds a Sonata point encoder and user-specified categories.
- **Good at:** Works with point clouds from video (via MASt3R-SLAM), RGB-D or LiDAR; small enough for a single consumer GPU; very popular (about 5k GitHub stars).
- **Weak at:** CUDA 12.4 stack with custom dependencies; the Qwen weights are non-commercial; users cannot reproduce some published scores.
- **What people say:** Users on the tracker ask how to reproduce the Structured3D fine-tuning results and the ScanNet object-detection numbers; the maintainers clarified training used only 90-degree rotations and slight scaling as augmentation.
- **Links:** [Hugging Face](https://huggingface.co/manycore-research/SpatialLM1.1-Qwen-0.5B) · [Repo](https://github.com/manycore-research/SpatialLM) · [Paper](https://arxiv.org/abs/2506.07491) · [Home](https://manycore-research.github.io/SpatialLM)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-0.5B-Instruct](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#qwen25-05b-instruct)
- **Discussion:** [1](https://github.com/manycore-research/SpatialLM/issues/79)
- **Popularity:** 5,192 GitHub stars · 44 Hugging Face likes · 2,917 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SpatialLM is a 3D large language model designed to process 3D point cloud data and generate structured 3D scene understanding outputs.” [source](https://huggingface.co/manycore-research/SpatialLM1.1-Qwen-0.5B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Layout Estimation: Detect walls, doors, windows.” [source](https://huggingface.co/manycore-research/SpatialLM1.1-Qwen-0.5B)

### AtlantaNet

**neural-model** · by CRS4 · ResNet-50 scale params · needs about 1.5 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2020-08 · stale

- **What it does:** Infers 3D layout from a single 360 image under the Atlanta (non-Manhattan vertical-wall) assumption.
- **Good at:** Handles non-Manhattan rooms.
- **Weak at:** Dated; limited upkeep.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/crs4/AtlantaNet)
- **Popularity:** 84 GitHub stars · licence on record: MIT

### DuLa-Net

**neural-model** · by academic (Yang et al.) · small CNN params · needs about 1 GB of memory (estimate) · runs on nvidia · licence: no licence stated · released 2018-11 · superseded

- **What it does:** Uses a dual projection (panorama and ceiling view) to estimate Manhattan room layouts.
- **Good at:** Historical baseline.
- **Weak at:** Demo code only, no licence.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/SunDaDenny/DuLa-Net) · [Paper](https://arxiv.org/abs/1811.11977)
- **Popularity:** 110 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “By this repo you can estimate the 3D room layout from a single indoor RGB panorama.” [source](https://github.com/SunDaDenny/DuLa-Net)

### HoHoNet

**neural-model** · by academic (Sun et al.) · ResNet-50 scale params · needs about 1.5 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2021-02 · stale

- **What it does:** 360 indoor holistic understanding from latent horizontal features: layout, depth and semantic segmentation from one network.
- **Good at:** Multi-task panorama understanding.
- **Weak at:** Repo untouched since 2023.
- **Links:** [Repo](https://github.com/sunset1995/HoHoNet)
- **Popularity:** 130 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/sunset1995/HoHoNet/issues/5) · [2](https://github.com/sunset1995/HoHoNet/issues/4) · [3](https://github.com/sunset1995/HoHoNet/issues/8) · [4](https://github.com/sunset1995/HoHoNet/issues/6) · [5](https://github.com/sunset1995/HoHoNet/issues/3)

### LayoutNet and LayoutNet v2

**neural-model** · by academic (Zou et al.) · small CNN params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2018-03 · superseded

- **What it does:** Original deep panoramic layout network; v2 also compares DuLa-Net and HorizonNet in one framework.
- **Good at:** Historical baseline with a comparative study.
- **Weak at:** Superseded; Torch (Lua) original.
- **Links:** [Repo](https://github.com/zouchuhang/LayoutNetv2) · [Paper](https://arxiv.org/abs/1910.04099)
- **Popularity:** 239 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/zouchuhang/LayoutNetv2/issues/7) · [2](https://github.com/zouchuhang/LayoutNetv2/issues/12) · [3](https://github.com/zouchuhang/LayoutNetv2/issues/5) · [4](https://github.com/zouchuhang/LayoutNetv2/issues/6) · [5](https://github.com/zouchuhang/LayoutNetv2/issues/3)

### LED2-Net

**neural-model** · by academic (Wang et al.) · ResNet-50 scale params · needs about 1.5 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2021-06 · stale

- **What it does:** Monocular 360 layout estimation with differentiable depth rendering of the layout.
- **Good at:** Handles layout as depth so it also gives a room depth map.
- **Weak at:** Repo quiet since early 2024.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/fuenwang/LED2-Net)
- **Popularity:** 115 GitHub stars · licence on record: MIT

### RoomFormer

**neural-model** · by academic (Yue et al.) · about 40M params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023-03 · stale

- **What it does:** Single-stage floor-plan reconstruction from point-density images using two-level queries for rooms and corners.
- **Good at:** Very fast according to later comparisons; outputs vector polygons.
- **Weak at:** Struggles with sparse low-density point clouds.
- **What people say:** A 2026 multi-room layout paper calls it by far the fastest baseline but says it struggles with relatively low-density point clouds.
- **Links:** [Repo](https://github.com/ywyue/RoomFormer)
- **Discussion:** [1](https://arxiv.org/html/2608.03323)
- **Popularity:** 346 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ywyue/RoomFormer/issues/22) · [2](https://github.com/ywyue/RoomFormer/issues/19) · [3](https://github.com/ywyue/RoomFormer/issues/10) · [4](https://github.com/ywyue/RoomFormer/issues/20) · [5](https://github.com/ywyue/RoomFormer/issues/28)

## Where to watch

- manycore-research (SpatialLM, SpatialGen)
- facebookresearch/scenescript and projectaria_tools
- ywyue/RoomFormer
- arXiv cs.CV indoor layout
- r/computervision
