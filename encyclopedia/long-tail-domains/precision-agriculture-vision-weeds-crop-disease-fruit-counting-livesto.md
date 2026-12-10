# Precision agriculture vision (weeds, crop disease, fruit counting, livestock monitoring)

*Family: [Long-tail domains](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-02*

Uses cameras and small vision models to spot weeds, diagnose leaf disease, count fruit and track animals on farms.

**Uses:** Spot-spraying or laser weeding from a tractor- or robot-mounted camera; Leaf disease triage from a phone photo; Fruit detection and counting for yield estimates; Counting or tracking livestock and their movement

## State of play

The open picture is a mix of datasets, a few real devices and many small fine-tunes. OpenWeedLocator is the main open hardware weed detector (Raspberry Pi plus green detection to trigger spray relays). Detectors trained on the CropAndWeed or DeepWeeds data and leaf classifiers trained on PlantVillage are plentiful on Hugging Face, but PlantVillage is lab-style photos and the PlantDoc authors built their set from field-like images because of that gap. Fruit counting is mostly YOLO or Faster R-CNN fine-tunes (MinneApple for apples). Animal tracking relies on general pose tools (DeepLabCut, SLEAP) and DeepForest's aerial livestock model rather than farm-specific models. A few tiny vision-language models for plant disease have appeared as GGUF builds.

## What's still missing

Few open models trained on real field photos: most disease models are PlantVillage lab shots, and livestock-specific models (cattle ID, lameness, heat detection) are mostly absent. Fruit counting stays at the fine-tune level, with no maintained general model.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AgML](#agml) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [crop_leaf_diseases_vit](#crop_leaf_diseases_vit) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, browser | MIT (metadata; the card text says Apache 2.0) | maintained |
| [DeepForest (including a livestock model)](#deepforest-including-a-livestock-model) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [DeepLabCut](#deeplabcut) | library | 4 GB | ≤16 GB | nvidia, cpu | LGPL-3.0; SuperAnimal pretrained models are research use only | active |
| [OpenWeedLocator (OWL)](#openweedlocator-owl) | tool-app | 2 GB | ≤16 GB | cpu | MIT | active |
| [Pl@ntNet-300K v2 (plant species training code and models)](#plntnet-300k-v2-plant-species-training-code-and-models) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | BSD-2-Clause code; per-image data licences; DINOv3 initial weights are gated | active |
| [plant-disease-dinov2-small](#plant-disease-dinov2-small) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, phone | CC-BY-SA-4.0 | maintained |
| [Plant-Disease-Qwen3VL-2B (GGUF)](#plant-disease-qwen3vl-2b-gguf) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [SLEAP](#sleap) | library | 4 GB | ≤16 GB | nvidia, apple, cpu | BSD-3-Clause-Clear | active |
| [weedblaster-vision-yolov8s](#weedblaster-vision-yolov8s) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | AGPL-3.0 | maintained |
| [apple-detection-with-rtdetr-rd50vd-coco-o365](#apple-detection-with-rtdetr-rd50vd-coco-o365) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [DeepWeeds](#deepweeds) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | CC BY 4.0 for data, Apache-2.0 for the repository | stale |
| [MinneApple](#minneapple) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT (code) | stale |
| [mobilenet_v2_1.0_224-plant-disease-identification](#mobilenet_v2_10_224-plant-disease-identification) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, browser | other (check the card) | stale |

## Entries

### AgML

**library** · by Project AgML (University of California Davis and partners) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021-10 · active

- **What it does:** Python framework giving uniform access to public agricultural datasets (many on the Hugging Face Hub under Project-AgML), benchmarks and pretrained models, plus synthetic data tools. Works with PyTorch and TensorFlow.
- **Good at:** One loader for many farm datasets, including the large iNatAg collection.
- **Weak at:** The page does not list specific weed, fruit or disease models.
- **What people say:** One issue reports that synthetic masks from the AgML synthetic-data notebook came out as all-zero matrices for some samples, leaving a black image beside the correct one.
- **Links:** [Repo](https://github.com/Project-AgML/AgML)
- **Discussion:** [1](https://github.com/Project-AgML/AgML/issues/30)
- **Popularity:** 357 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “AgML is a comprehensive library for agricultural machine learning.” “AgML supports both the TensorFlow and PyTorch machine learning frameworks.” [source](https://github.com/Project-AgML/AgML)
- **Discussions that name it:** [1](https://github.com/Project-AgML/AgML/issues/73) · [2](https://github.com/Project-AgML/AgML/issues/39) · [3](https://github.com/Project-AgML/AgML/issues/41)

### crop_leaf_diseases_vit

**neural-model** · by community (wambugu71) · 5.5M params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: MIT (metadata; the card text says Apache 2.0) · released 2024-10 · maintained

- **What it does:** Tiny Vision Transformer fine-tuned on corn, potato, rice and wheat disease images (rust, blight, spot), with an ONNX build.
- **Good at:** Staple-crop coverage with a very small model.
- **Weak at:** Licence text is inconsistent; limited to the listed crops.
- **Research note (no link, unverified):** Popular on the Hub with a dozen likes.
- **Links:** [Hugging Face](https://huggingface.co/wambugu71/crop_leaf_diseases_vit)
- **Family** (as declared on Hugging Face): fine-tuned from [WinKawaks/vit-tiny-patch16-224](https://huggingface.co/WinKawaks/vit-tiny-patch16-224)
- **Popularity:** 12 Hugging Face likes · 449 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “This model is a Vision Transformer (ViT) designed to identify plant diseases in crops as part of a smart agricultural farming system.” “The model uses a Vision Transformer architecture to learn image representations and classify them into disease categories.” [source](https://huggingface.co/wambugu71/crop_leaf_diseases_vit)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model may exhibit bias toward the crops and diseases present in the training dataset, leading to lower performance on unrepresented diseases or crop varieties.” [source](https://huggingface.co/wambugu71/crop_leaf_diseases_vit)

### DeepForest (including a livestock model)

**library** · by Weecology (University of Florida) · about 32M (livestock weights) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2018 · active

- **What it does:** Python package for detecting ecological objects in aerial imagery. Pretrained models cover tree crowns, birds, nests and livestock, and you can fine-tune them.
- **Good at:** Counting animals from drone images with a ready livestock model.
- **Weak at:** The livestock model card on the Hub is empty; aerial only.
- **What people say:** A recent pull request adds a dedicated augmentation module with configurable zoom augmentations, aimed at helping the aerial models generalise across sensors and acquisition conditions.
- **Links:** [Hugging Face](https://huggingface.co/weecology/deepforest-livestock) · [Repo](https://github.com/weecology/DeepForest)
- **Discussion:** [1](https://github.com/weecology/DeepForest/pull/1089)
- **Popularity:** 797 GitHub stars · 3 Hugging Face likes · 759 recent downloads · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/weecology/DeepForest/pull/1125) · [2](https://github.com/weecology/DeepForest/pull/1057) · [3](https://github.com/weecology/DeepForest/pull/1210) · [4](https://github.com/weecology/DeepForest/pull/768)

### DeepLabCut

**library** · by DeepLabCut community (Mathis labs) · varies by backbone params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: LGPL-3.0; SuperAnimal pretrained models are research use only · released 2018 · active

- **What it does:** Markerless pose estimation for any animal you can label; SuperAnimal pretrained models cover quadrupeds and top-view mice; PyTorch is the main engine.
- **Good at:** Gait and behaviour tracking in animals, including from sparse labels.
- **Weak at:** Not livestock-specific; the page lists mice, rats, fish, horses and others but not cattle; pretrained animal models are non-commercial.
- **What people say:** Researchers praise DeepLabCut for good results from roughly 200 hand-labelled frames when contrast and lighting are decent, and for a GUI that suits non-programmers. Its pretrained ResNet-50 start is credited for strong out-of-the-box tracking, but training the ResNets needs capable hardware.
- **Links:** [Repo](https://github.com/DeepLabCut/DeepLabCut)
- **Discussion:** [1](https://news.ycombinator.com/item?id=28109760) · [2](https://news.ycombinator.com/item?id=21117461) · [3](https://news.ycombinator.com/item?id=27512773)
- **Popularity:** 5,855 GitHub stars · licence on record: LGPL-3.0

### OpenWeedLocator (OWL)

**tool-app** · by community (Guy Coleman and collaborators) · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021 · active

- **What it does:** Open-source camera weed detector on a Raspberry Pi with off-the-shelf and 3D-printable parts; green-detection algorithms trigger relay-controlled solenoids for spot spraying. An optional green-on-green component adds heavier dependencies.
- **Good at:** Fallow weed detection on cheap hardware at moving speeds; a buildable reference design.
- **Weak at:** Green-on-brown by default; telling weeds from crop (green-on-green) needs the optional extras; setup is a two-step install with a reboot.
- **What people say:** Users building OpenWeedLocator on a Raspberry Pi report trouble getting the camera view to focus, starting the software on boot, and using the recording flag. Multi-unit setups have no built-in communication, so each unit runs independently.
- **Links:** [Repo](https://github.com/geezacoleman/OpenWeedLocator)
- **Discussion:** [1](https://github.com/geezacoleman/OpenWeedLocator/issues/78) · [2](https://github.com/geezacoleman/OpenWeedLocator/issues/51) · [3](https://github.com/geezacoleman/OpenWeedLocator/issues/53) · [4](https://github.com/geezacoleman/OpenWeedLocator/issues/90) · [5](https://github.com/geezacoleman/OpenWeedLocator/issues/5)
- **Popularity:** 513 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “OWL is a camera-based weed detection system based on the Raspberry Pi that uses green-detection algorithms to trigger relay-controlled solenoids for spot spraying.” [source](https://github.com/geezacoleman/OpenWeedLocator)
- **Discussions that name it:** [1](https://github.com/geezacoleman/OpenWeedLocator/issues/104)

### Pl@ntNet-300K v2 (plant species training code and models)

**neural-model** · by Pl@ntNet · ConvNeXt-T/S/B and ViT-S/S+/B backbones params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: BSD-2-Clause code; per-image data licences; DINOv3 initial weights are gated · released 2026 · active

- **What it does:** Dataset of about 306,000 images of 1,000 plant species plus training and inference code and six fine-tuned models from DINOv3 backbones.
- **Good at:** Species identification, such as weeds and crops, with a real long-tailed set.
- **Weak at:** Species ID, not disease; DINOv3 weights need gated access.
- **What people say:** Users find the label files hard to use: the numeric class IDs have no clear mapping to species names, and some species appear under more than one label. Others have hit errors when running the demo and the training script on Windows with CUDA.
- **Links:** [Repo](https://github.com/PlantNet/PlantNet-300K)
- **Discussion:** [1](https://github.com/plantnet/PlantNet-300K/issues/11) · [2](https://github.com/plantnet/PlantNet-300K/issues/6) · [3](https://github.com/plantnet/PlantNet-300K/issues/16) · [4](https://github.com/plantnet/PlantNet-300K/issues/4) · [5](https://github.com/plantnet/PlantNet-300K/issues/3)
- **Popularity:** 271 GitHub stars · licence on record: BSD-2-Clause

### plant-disease-dinov2-small

**neural-model** · by community (rodynaemad) · 22M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: CC-BY-SA-4.0 · released 2026-10 · maintained

- **What it does:** DINOv2-small with a linear head that classifies single leaves into 38 crop-condition classes (26 diseases, 12 healthy) from PlantVillage.
- **Good at:** Small and fast; has a demo Space.
- **Weak at:** PlantVillage leaves are lab-style, so field photos with clutter will do worse; share-alike licence.
- **Research note (no link, unverified):** Built as a graduation project for a smart-agriculture system; a few likes.
- **Links:** [Hugging Face](https://huggingface.co/rodynaemad/plant-disease-dinov2-small)
- **Family** (as declared on Hugging Face): quantized from [DINOv2 (small, base) frozen features](../vision/image-classification.md#dinov2-small-base-frozen-features)
- **Popularity:** 2 Hugging Face likes · 242 recent downloads · licence on record: cc-by-sa-4.0

### Plant-Disease-Qwen3VL-2B (GGUF)

**neural-model** · by community (Rady10, quantised by mradermacher) · 2B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-04 · maintained

- **What it does:** Qwen3-VL 2B fine-tuned for plant disease questions on leaf photos, available in GGUF quantisations for llama.cpp.
- **Good at:** Free-text explanations from a phone-sized model.
- **Weak at:** Card is a quantisation stub with no training data or limits described.
- **Research note (no link, unverified):** Modest downloads.
- **Links:** [Hugging Face](https://huggingface.co/mradermacher/Plant-Disease-Qwen3VL-2B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Rady10/Plant-Disease-Qwen3VL-2B](https://huggingface.co/Rady10/Plant-Disease-Qwen3VL-2B)
- **Popularity:** 323 recent downloads · licence on record: apache-2.0

### SLEAP

**library** · by Talmo Lab (Salk Institute) · varies params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: BSD-3-Clause-Clear · released 2019 · active

- **What it does:** Multi-animal pose tracking framework with a labelling GUI, active learning and fast inference.
- **Good at:** Several animals in the same frame; short training times on one GPU.
- **Weak at:** Not farm-specific; you label your own animals.
- **What people say:** A recent pull request lets the sleap-track command run inference over every file in a directory instead of one video at a time.
- **Links:** [Repo](https://github.com/talmolab/sleap)
- **Discussion:** [1](https://github.com/talmolab/sleap/pull/1784)
- **Popularity:** 626 GitHub stars · licence on record: BSD-3-Clause-Clear
- **How it works, from the project's page** (picked by a model, not rewritten): “SLEAP is an open-source deep-learning based framework for multi-animal pose tracking (Pereira et al., Nature Methods, 2022).” [source](https://github.com/talmolab/sleap)
- **Discussions that name it:** [1](https://github.com/talmolab/sleap/pull/1894) · [2](https://github.com/talmolab/sleap/pull/2059)

### weedblaster-vision-yolov8s

**neural-model** · by community (NvMayMay) · about 11M (YOLOv8s) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: AGPL-3.0 · released 2026-02 · maintained

- **What it does:** YOLOv8s trained on the CropAndWeed data to separate eight crop species from a weed superclass for laser or spot weeding.
- **Good at:** Crop-versus-weed detection at 1280-pixel input for robotics prototypes.
- **Weak at:** Weed class is a single superclass; CropAndWeed itself is for non-commercial use; AGPL weights.
- **Research note (no link, unverified):** Author frames it as the vision backbone of a laser-weeding robot.
- **Links:** [Hugging Face](https://huggingface.co/NvMayMay/weedblaster-vision-yolov8s) · [Repo](https://github.com/cropandweed/cropandweed-dataset)
- **Popularity:** 140 GitHub stars · 2 Hugging Face likes · 292 recent downloads · licence on record: agpl-3.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Identifies 8 individual crop species and a weed superclass in real time to enable precision laser ablation without chemicals.” “Precision laser weeding eliminates chemical use entirely by targeting individual weed plants at the stem — but only if the vision system can reliably distinguish crops from weeds in real time, across variable field conditions.” [source](https://huggingface.co/NvMayMay/weedblaster-vision-yolov8s)
- **Discussions that name it:** [1](https://github.com/cropandweed/cropandweed-dataset/issues/4) · [2](https://github.com/cropandweed/cropandweed-dataset/issues/3) · [3](https://github.com/cropandweed/cropandweed-dataset/issues/9) · [4](https://github.com/cropandweed/cropandweed-dataset/issues/2) · [5](https://github.com/cropandweed/cropandweed-dataset/issues/1)

### apple-detection-with-rtdetr-rd50vd-coco-o365

**neural-model** · by community (firdhokk) · 42.9M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-01 · stale

- **What it does:** RT-DETR fine-tuned to detect apples.
- **Good at:** An example of a quick permissive fruit detector.
- **Weak at:** Card is auto-generated with no stated dataset.
- **Research note (no link, unverified):** Low use.
- **Links:** [Hugging Face](https://huggingface.co/firdhokk/apple-detection-with-rtdetr-rd50vd-coco-o365)
- **Family** (as declared on Hugging Face): fine-tuned from [PekingU/rtdetr_r50vd_coco_o365](https://huggingface.co/PekingU/rtdetr_r50vd_coco_o365)
- **Popularity:** 30 recent downloads · licence on record: apache-2.0

### DeepWeeds

**neural-model** · by Olsen et al. (James Cook University) · ResNet50 (about 25M) and InceptionV3 params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: CC BY 4.0 for data, Apache-2.0 for the repository · released 2019 · stale

- **What it does:** Dataset of 17,509 field images of eight Australian weed species plus negatives, with Keras ResNet50 and InceptionV3 models and a TensorRT inference engine for the Jetson TX2.
- **Good at:** Open, well-licensed weed-species classification data and a baseline.
- **Weak at:** Eight species in Queensland pasture only; images and models sit on Google Drive; the repo has just two commits.
- **Research note (no link, unverified):** Widely cited baseline; the repo shows a few open issues and no later updates.
- **Links:** [Repo](https://github.com/AlexOlsen/DeepWeeds)
- **Popularity:** 265 GitHub stars · licence on record: Apache-2.0

### MinneApple

**neural-model** · by University of Minnesota researchers · ResNet50 Faster R-CNN and Mask R-CNN params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT (code) · released 2019 · stale

- **What it does:** Benchmark dataset and baseline code for apple detection, segmentation and counting in orchard images.
- **Good at:** Open data and baselines for fruit counting.
- **Weak at:** Apples only; baselines are old two-stage detectors.
- **Research note (no link, unverified):** Widely used starting point; today people fine-tune YOLO or RT-DETR on it instead.
- **Links:** [Repo](https://github.com/nicolaihaeni/MinneApple)
- **Popularity:** 137 GitHub stars · licence on record: MIT

### mobilenet_v2_1.0_224-plant-disease-identification

**neural-model** · by community (linkanjarad) · about 2.2M params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: other (check the card) · released 2023-04 · stale

- **What it does:** MobileNetV2 fine-tuned on the Kaggle PlantVillage version (38 classes); an ONNX build exists for browsers.
- **Good at:** One of the lightest and most downloaded leaf-disease classifiers.
- **Weak at:** Same lab-image limit as all PlantVillage models; card says it is not a replacement for expert diagnosis; unclear licence.
- **Research note (no link, unverified):** Highest downloads among plant-disease models I listed.
- **Links:** [Hugging Face](https://huggingface.co/linkanjarad/mobilenet_v2_1.0_224-plant-disease-identification)
- **Popularity:** 65 Hugging Face likes · 1,468 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “For identifying common diseases in crops and assessing plant health.” [source](https://huggingface.co/linkanjarad/mobilenet_v2_1.0_224-plant-disease-identification)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Not to be used as a replacement for an actual diagnosis from experts.” [source](https://huggingface.co/linkanjarad/mobilenet_v2_1.0_224-plant-disease-identification)

## Where to watch

- Project-AgML on GitHub and Hugging Face
- OpenWeedLocator and the Coleman lab
- weecology and DeepLabCut releases
- r/computervision and r/PrecisionAg for farm hardware threads
