# Tree crowns and aerial wildlife counting

*Family: [Geospatial & earth observation](README.md) · 20 entries · maturity: mature · researched 2026-12-02*

Detects individual tree crowns, birds, livestock or large mammals in drone and aerial images, and in some cases estimates canopy height, so they can be mapped or counted.

**Uses:** Forest inventory and canopy mapping from drone orthomosaics; Counting nesting birds or colonies from UAV surveys; Livestock and wildlife herd counts; Dead-tree and species screening; Canopy height from plain RGB imagery

## State of play

DeepForest from the Weecology lab is the default: a torchvision detector of about 32M parameters with released tree, bird, livestock and (new in 2026) tree-point models, designed to be fine-tuned on your own imagery. For dense tropical canopies and outlines rather than boxes, Detectree2 (Mask R-CNN on Detectron2) and the newer CanopyRS pipeline (detectors plus SAM 2 or SAM 3 for masks, with the SelvaBox tropical dataset) are the open alternatives. For African mammals and herd counting HerdNet (point or density based, 18M parameters) is the specialist, but its pretrained weights are non-commercial. Canopy height from RGB is covered by Meta's HighResCanopyHeight (Apache-2.0) and several US-specific NAIP models, while classic LiDAR workflows still run on lidR in R. The practical lesson from maintainers and users is that pretrained crown detectors transfer unevenly: on coarse imagery such as 60 cm NAIP one user found a simple NDVI threshold plus SAM 2 beat the stock model, and the maintainer's advice was to fine-tune on a few hand-labelled tiles and tune patch size and IoU thresholds. The 3D side has moved quickly: TreeLearn, SegmentAnyTree and ForestFormer3D segment individual trees from laser-scanner point clouds with open weights (MIT, MIT and non-commercial respectively), while lasR, treeseg and PyCrown remain the classical, CPU-only options. The README caveats are consistent: sparse-convolution builds are fragile and need an NVIDIA GPU, and none states a VRAM figure.

## What's still missing

There is no open, commercially licensed aerial mammal counter (HerdNet weights are non-commercial), no good open model for thermal-infrared wildlife, and no maintained one-click tool that does crown plus species classification. I could not read Reddit or Hacker News threads in this run, so practitioner voice here comes from GitHub discussions only. No open 3D tree model states a verified VRAM requirement, and none of the LiDAR tools was run on a 16 GB card in this pass.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AIDE (aerial wildlife detection)](#aide-aerial-wildlife-detection) | tool-app | 8 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [CanopyRS](#canopyrs) | library | 8 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [DeepForest](#deepforest) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [DeepForest bird detector](#deepforest-bird-detector) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [DeepForest livestock detector](#deepforest-livestock-detector) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | not stated on the Hub card (repo is MIT) | maintained |
| [DeepForest tree crown model](#deepforest-tree-crown-model) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [Detectree2](#detectree2) | neural-model | 8 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [ForestFormer3D](#forestformer3d) | neural-model | ? | ? | nvidia | CC-BY-NC-4.0 (non-commercial, inherited from OneFormer3D) | active |
| [HerdNet](#herdnet) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT code; pretrained weights CC-BY-NC-SA-4.0 (academic, non-commercial only) | maintained |
| [High Resolution Canopy Height model](#high-resolution-canopy-height-model) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | Apache-2.0 (code and weights) | maintained |
| [lasR](#lasr) | library | 2 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [lidR](#lidr) | library | 8 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [NDVI threshold with local-maxima and watershed crowns](#ndvi-threshold-with-local-maxima-and-watershed-crowns) | classical-method | 1 GB | ≤16 GB | cpu, browser | n/a (method; implementations in scikit-image, rasterio, OpenCV are open) | maintained |
| [SegmentAnyTree](#segmentanytree) | neural-model | ? | ? | nvidia | MIT | maintained |
| [TreeCrownDelineation (AWF-GAUG)](#treecrowndelineation-awf-gaug) | neural-model | ? | ? | nvidia, cpu | MIT | maintained |
| [TreeLearn](#treelearn) | neural-model | ? | ? | nvidia | MIT | maintained |
| [BirdDetector (original)](#birddetector-original) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | superseded |
| [Global Canopy Height Model (Lang et al.)](#global-canopy-height-model-lang-et-al) | neural-model | ? | ? | nvidia, cpu | MIT | stale |
| [PyCrown](#pycrown) | classical-method | 1 GB | ≤16 GB | cpu | GPL-3.0 | stale |
| [treeseg](#treeseg) | classical-method | 2 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### AIDE (aerial wildlife detection)

**tool-app** · by Microsoft (Benjamin Kellenberger) · built-in ResNet, Faster R-CNN, RetinaNet, DeepLabV3+ options params · needs about 8 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released unknown · maintained

- **What it does:** Web annotation framework with an active-learning loop: you label a few images, a model trains and proposes labels, and the system picks the next images to review; built for wildlife surveys in aerial imagery.
- **Good at:** Cuts annotation effort for new species or sensors; Docker and distributed workers supported.
- **Weak at:** Server-style setup; no hardware guidance in the README.
- **What people say:** One user reports that images uploaded to the labelling interface could not be viewed.
- **Links:** [Repo](https://github.com/microsoft/aerial_wildlife_detection)
- **Discussion:** [1](https://github.com/microsoft/aerial_wildlife_detection/issues/27)
- **Popularity:** 252 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “AIDE is two things in one: a tool for manually annotating images and a tool for training and running machine (deep) learning models .” “More generally, AIDE is a modular Web framework for labeling image datasets with AI assistance.” [source](https://github.com/microsoft/aerial_wildlife_detection)
- **When to use it, from the project's page** (picked by a model, not rewritten): “AIDE is configurable for a variety of tasks, but it is particularly intended for ecological applications, such as the acceleration wildlife surveys that use aerial images.” [source](https://github.com/microsoft/aerial_wildlife_detection)
- **Discussions that name it:** [1](https://github.com/microsoft/aerial_wildlife_detection/issues/22) · [2](https://github.com/microsoft/aerial_wildlife_detection/issues/44)

### CanopyRS

**library** · by Hugo Baudchon et al. (Mila / Universite de Montreal) · chains detectors (Faster/Mask R-CNN, RetinaNet, DINO) with segmenters (Mask2Former, SAM 2, SAM 3) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released unknown · active

- **What it does:** Pipeline for tree detection and segmentation in high-resolution orthomosaics across forest biomes, released with the SelvaBox tropical crown dataset (ICLR 2026) and the SelvaMask segmentation set.
- **Good at:** Open boxes-then-masks recipe with a SelvaBox DINO detector feeding SAM 2; Apache-2.0; free Colab T4 is enough for small tests.
- **Weak at:** Requires CUDA 12.6; classification is not implemented yet; Colab cannot handle large orthomosaics and setup takes about 20 minutes.
- **What people say:** A new user reports a fresh conda install failing with 'Not compiled with GPU support' from the deformable attention layer in the detrex dependency.
- **Links:** [Repo](https://github.com/hugobaudchon/CanopyRS)
- **Discussion:** [1](https://github.com/hugobaudchon/CanopyRS/issues/18)
- **Popularity:** 58 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “CanopyRS (Canopy Remote Sensing) is a pipeline designed for processing high-resolution geospatial orthomosaics to detect, segment, and (in the future) classify trees of various forest biomes.” “The pipeline includes components for tiling, detecting, aggregating, and segmenting trees in orthomosaics.” [source](https://github.com/hugobaudchon/CanopyRS)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50669787)

### DeepForest

**library** · by Weecology (University of Florida) · about 32M for the box models, 57M for the tree-point model params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released unknown · active

- **What it does:** Python package for airborne RGB machine learning built on torchvision detection models; ships pretrained tree-crown, bird, livestock, nest and dead-tree models and tooling to fine-tune on your own annotations.
- **Good at:** Quick start with released weights on the Hub; tiled prediction over large orthomosaics; easy fine-tuning; MIT licence.
- **Weak at:** Pretrained tree model is tuned to the NEON-style imagery it was trained on and can underperform on coarser or different sensors; GitHub discussions show install friction on Intel Macs and questions about CPU-only prediction.
- **What people say:** A long discussion thread reports poor results on 60 cm NAIP imagery (a user found NDVI thresholding plus SAM 2 did better); the lead maintainer's reply is to fine-tune on hand-labelled data and tune patch size and IoU threshold. Other threads ask about CPU-only prediction and installing on x86 Macs.
- **Links:** [Hugging Face](https://huggingface.co/weecology/deepforest-tree) · [Repo](https://github.com/weecology/DeepForest)
- **Discussion:** [1](https://github.com/weecology/DeepForest/discussions/807) · [2](https://github.com/weecology/DeepForest/discussions/1243) · [3](https://github.com/weecology/DeepForest/discussions/1328)
- **Popularity:** 797 GitHub stars · 12 Hugging Face likes · 164,705 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “The prebuilt model uses a semi-supervised approach in which millions of moderate quality annotations are generated using a LiDAR unsupervised tree detection algorithm, followed by hand-annotations of RGB imagery from select sites.” [source](https://huggingface.co/weecology/deepforest-tree)
- **Discussions that name it:** [1](https://github.com/weecology/DeepForest/pull/1089) · [2](https://github.com/weecology/DeepForest/pull/1125) · [3](https://github.com/weecology/DeepForest/pull/1057) · [4](https://github.com/weecology/DeepForest/pull/1210) · [5](https://github.com/weecology/DeepForest/pull/768)

### DeepForest bird detector

**neural-model** · by Weecology · 32.3M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-07 · maintained

- **What it does:** A general bird detector trained on over 250,000 annotations from 13 projects, meant to work on new aerial data without local training and to improve sharply with about a thousand local annotations.
- **Good at:** Colony and waterbird surveys from UAVs; usable zero-shot as a first pass; fine-tunes well.
- **Weak at:** Zero-shot recall and precision are modest; species identification needs a separate classifier.
- **What people say:** A discussion thread asks for a flock and group detector and another asks for bird annotation data, showing users extending it to new cases.
- **Links:** [Hugging Face](https://huggingface.co/weecology/deepforest-bird) · [Repo](https://github.com/weecology/DeepForest)
- **Discussion:** [1](https://github.com/weecology/DeepForest/discussions/1312) · [2](https://github.com/weecology/DeepForest/discussions/1333)
- **Popularity:** 797 GitHub stars · 4 Hugging Face likes · 1,701 recent downloads · licence on record: mit

### DeepForest livestock detector

**neural-model** · by Weecology · 32.3M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: not stated on the Hub card (repo is MIT) · released 2024-08 · maintained

- **What it does:** Detector for cattle and other livestock in aerial imagery released alongside the tree and bird models.
- **Good at:** Simple herd counting from drone tiles.
- **Weak at:** Narrow training imagery; weights licence unstated on the card.
- **Research note (no link, unverified):** No forum thread read for this entry.
- **Links:** [Hugging Face](https://huggingface.co/weecology/deepforest-livestock) · [Repo](https://github.com/weecology/DeepForest)
- **Popularity:** 797 GitHub stars · 3 Hugging Face likes · 759 recent downloads · licence on record: MIT

### DeepForest tree crown model

**neural-model** · by Weecology · 32.3M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-07 · active

- **What it does:** The released RetinaNet-style detector that draws boxes around individual tree crowns in high-resolution RGB aerial imagery.
- **Good at:** Open weights with by far the most Hub downloads of any tree-crown detector (160k+); a standard starting point for fine-tuning.
- **Weak at:** Boxes, not outlines; transfers unevenly across sensors and forest types.
- **What people say:** Same NAIP discussion as DeepForest: usable after fine-tuning, disappointing out of the box on coarse imagery.
- **Links:** [Hugging Face](https://huggingface.co/weecology/deepforest-tree) · [Repo](https://github.com/weecology/DeepForest)
- **Discussion:** [1](https://github.com/weecology/DeepForest/discussions/807)
- **Popularity:** 797 GitHub stars · 12 Hugging Face likes · 164,705 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/weecology/DeepForest/pull/1089) · [2](https://github.com/weecology/DeepForest/pull/1125) · [3](https://github.com/weecology/DeepForest/pull/1057) · [4](https://github.com/weecology/DeepForest/pull/1210) · [5](https://github.com/weecology/DeepForest/pull/768)

### Detectree2

**neural-model** · by Patrick Ball et al. (Cambridge, ecosystem science) · Mask R-CNN (Detectron2); size not stated params · needs about 8 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released unknown · maintained

- **What it does:** Delineates individual tree crowns as polygons in aerial RGB and multispectral orthomosaics, aimed at dense tropical forest, with a model garden of pretrained models.
- **Good at:** Crown outlines rather than boxes; tropical canopy; trained models you can start from.
- **Weak at:** Detectron2 must be installed separately and matched to your CUDA; GDAL stack is awkward; multi-class and species labels are still 'in development'; notebooks are not updated often.
- **Research note (no link, unverified):** Independent users validated it on a Japanese deciduous forest from UAV RGB; installation (Detectron2, GDAL, rasterio) is the recurring complaint in its README and issues.
- **Links:** [Repo](https://github.com/PatBall1/detectree2)
- **Popularity:** 277 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Python package for automatic tree crown delineation in aerial RGB and multispectral imagery based on Mask R-CNN.” “Accurate delineation of individual tree crowns in tropical forests from aerial RGB imagery using Mask R-CNN.” [source](https://github.com/PatBall1/detectree2)
- **Discussions that name it:** [1](https://github.com/PatBall1/detectree2/issues/163) · [2](https://github.com/PatBall1/detectree2/issues/143) · [3](https://github.com/PatBall1/detectree2/issues/142) · [4](https://github.com/PatBall1/detectree2/issues/226)

### ForestFormer3D

**neural-model** · by SmartForest (NMBU) · n/a (OneFormer3D based) params · memory need unknown · runs on nvidia · licence: CC-BY-NC-4.0 (non-commercial, inherited from OneFormer3D) · released 2025 · active

- **What it does:** ICCV 2025 end-to-end model that does tree instance and semantic (ground, wood, leaf) segmentation of forest point clouds; weights and dataset on Zenodo.
- **Good at:** Joint instance and semantic output; chunked cylinder inference lets you trade accuracy for memory on small GPUs.
- **Weak at:** Non-commercial; fiddly Docker setup with patched site-packages paths; only .ply out of the box; dense plots miss trees without a second pass.
- **Research note (no link, unverified):** The README itself documents the hardcoded paths and OOM workarounds (lower chunk, num_points, cylinder radius); trained on a single A100, no small-GPU figure.
- **Links:** [Repo](https://github.com/SmartForest-no/ForestFormer3D)
- **Popularity:** 137 GitHub stars
- **Discussions that name it:** [1](https://github.com/SmartForest-no/ForestFormer3D/issues/11) · [2](https://github.com/SmartForest-no/ForestFormer3D/issues/18) · [3](https://github.com/SmartForest-no/ForestFormer3D/issues/15) · [4](https://github.com/SmartForest-no/ForestFormer3D/issues/24) · [5](https://github.com/SmartForest-no/ForestFormer3D/issues/17)

### HerdNet

**neural-model** · by Alexandre Delplanque (University of Liege) · 18M params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT code; pretrained weights CC-BY-NC-SA-4.0 (academic, non-commercial only) · released unknown · maintained

- **What it does:** Point and density based detector that counts African mammals (elephants, buffalo, kob, topi, warthog, waterbuck, plus a desert camel/donkey/sheep/goat model) in large aerial survey images.
- **Good at:** Dense herds where boxes overlap; counting rather than boxing; small model.
- **Weak at:** Non-commercial weights; quickstart assumes CUDA; species confusion in the desert model.
- **What people say:** A GitHub user reported being unable to reproduce the HerdNet training results from the repository, even after following its patch-generation tool.
- **Links:** [Repo](https://github.com/Alexandre-Delplanque/HerdNet)
- **Discussion:** [1](https://github.com/Alexandre-Delplanque/HerdNet/issues/13)
- **Popularity:** 58 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Alexandre-Delplanque/HerdNet/issues/7) · [2](https://github.com/Alexandre-Delplanque/HerdNet/issues/11) · [3](https://github.com/Alexandre-Delplanque/HerdNet/issues/5) · [4](https://github.com/Alexandre-Delplanque/HerdNet/issues/9)

### High Resolution Canopy Height model

**neural-model** · by Meta AI Research / WRI · ViT-huge, ViT-large variants (checkpoints 2.9 GB, 749 MB compressed, 400 MB) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 (code and weights) · released unknown · maintained

- **What it does:** Predicts canopy height from plain RGB satellite or aerial imagery using a self-supervised ViT backbone and a decoder trained on aerial lidar.
- **Good at:** Canopy height without lidar; the compressed checkpoint was tested on CPU.
- **Weak at:** Backbone trained mostly on vegetated tiles; GEDI correction step not released; accuracy outside the paper's regions is not established.
- **What people say:** Users report that tile predictions jump at boundaries when stitched together, that the backbone code is missing imports, and that the repository is incomplete and hard to run. One user found embeddings differed between runs with the same weights.
- **Links:** [Repo](https://github.com/facebookresearch/HighResCanopyHeight)
- **Discussion:** [1](https://github.com/facebookresearch/HighResCanopyHeight/issues/14) · [2](https://github.com/facebookresearch/HighResCanopyHeight/issues/4) · [3](https://github.com/facebookresearch/HighResCanopyHeight/issues/8) · [4](https://github.com/facebookresearch/HighResCanopyHeight/issues/3) · [5](https://github.com/facebookresearch/HighResCanopyHeight/issues/7)
- **Popularity:** 374 GitHub stars · licence on record: Apache-2.0

### lasR

**library** · by r-lidar (Jean-Romain Roussel) · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2023-11 · active

- **What it does:** Fast pipeable airborne-LiDAR toolkit in C++ with an R interface: ground classification, normalisation, canopy height models and classical tree segmentation, successor to lidR workflows.
- **Good at:** Fast out-of-memory pipelines over large tiles; no GPU needed.
- **Weak at:** GPL licence; classical algorithms, not deep-learning crown detection.
- **Links:** [Repo](https://github.com/r-lidar/lasR)
- **Popularity:** 94 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The lasr library (pronounced "laser") is a C++ library for large scale airborne point cloud processing with C++, R and Python APIs.” “It can read and write .las, .laz, .copc.laz (local and remote storage) and .pcd files, compute metrics using an area-based approach, generate digital canopy models, segment individual trees, decimate point data, and process collections of files using multicore processing strategies.” [source](https://github.com/r-lidar/lasR)
- **Discussions that name it:** [1](https://github.com/r-lidar/lasR/pull/165) · [2](https://github.com/r-lidar/lasR/issues/247)

### lidR

**library** · by Jean-Romain Roussel and r-lidar · needs about 8 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released unknown · active

- **What it does:** R package for airborne LiDAR: ground classification, canopy height models, individual tree detection and segmentation with classical algorithms (local maxima, watershed, region growing), no neural network needed.
- **Good at:** The established, citable way to segment trees from point clouds; runs on CPU; large tutorial book.
- **Weak at:** Needs LiDAR (or photogrammetric point clouds), not plain RGB; GPL licence.
- **What people say:** A Windows user reports readLAS() failing with a logical assignment error in lidR 3.2.0.
- **Links:** [Repo](https://github.com/r-lidar/lidR)
- **Discussion:** [1](https://github.com/r-lidar/lidR/issues/485)
- **Popularity:** 718 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/r-lidar/lidR/issues/81) · [2](https://github.com/r-lidar/lidR/issues/392)

### NDVI threshold with local-maxima and watershed crowns

**classical-method** · by community · needs about 1 GB of memory (estimate) · runs on cpu, browser · licence: n/a (method; implementations in scikit-image, rasterio, OpenCV are open) · released unknown · maintained

- **What it does:** Classical image processing: threshold vegetation from NDVI or a canopy height model, find tree tops as local maxima, then grow crowns with watershed; optionally refine masks with SAM.
- **Good at:** No training data, runs on a laptop CPU; can beat a mismatched neural model on coarse imagery.
- **Weak at:** Merges touching crowns; needs a near-infrared band or CHM; sensitive to thresholds.
- **What people say:** A DeepForest user reported that NDVI thresholding, centroids and SAM 2 outperformed the pretrained detector on 60 cm NAIP tiles.
- **Links:** [Repo](https://github.com/weecology/DeepForest)
- **Discussion:** [1](https://github.com/weecology/DeepForest/discussions/807)
- **Popularity:** 797 GitHub stars · licence on record: MIT

### SegmentAnyTree

**neural-model** · by SmartForest (NMBU / Maciej Wielgosz et al.) · memory need unknown · runs on nvidia · licence: MIT · released 2024 · maintained

- **What it does:** Sensor- and platform-agnostic tree instance segmentation for laser-scanning point clouds (airborne, terrestrial, drone), shipped as a Docker image.
- **Good at:** One model for ALS, TLS and drone data; accepts LAS, LAZ, PLY and ZIP; docker pull and run.
- **Weak at:** Linux only; Windows untested and Minkowski Engine may not build; no VRAM figure published; the CUDA 11.8 image is described as not well tested.
- **Research note (no link, unverified):** README says Linux only and asks users to file issues in the repo; a community post-processing repo (sat_pp) exists to match its output to reference trees.
- **Links:** [Repo](https://github.com/SmartForest-no/SegmentAnyTree)
- **Popularity:** 174 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/SmartForest-no/SegmentAnyTree/issues/31) · [2](https://github.com/SmartForest-no/SegmentAnyTree/issues/10) · [3](https://github.com/SmartForest-no/SegmentAnyTree/issues/13) · [4](https://github.com/SmartForest-no/SegmentAnyTree/issues/15) · [5](https://github.com/SmartForest-no/SegmentAnyTree/issues/1)

### TreeCrownDelineation (AWF-GAUG)

**neural-model** · by Forest research institute Goettingen (AWF) · U-Net based (size not read) params · memory need unknown · runs on nvidia, cpu · licence: MIT · released unknown · maintained

- **What it does:** Individual tree crown delineation in optical remote sensing images combining a neural network with classical post-processing; recent commits in 2026.
- **Good at:** Open MIT implementation aimed at forestry practitioners.
- **Weak at:** Only the repository description was read here; details unverified.
- **Research note (no link, unverified):** No forum thread read for this entry.
- **Links:** [Repo](https://github.com/AWF-GAUG/TreeCrownDelineation)
- **Popularity:** 118 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This package performs automatic delineation of individual tree crowns in remote sensing imagery.” [source](https://github.com/AWF-GAUG/TreeCrownDelineation)
- **Discussions that name it:** [1](https://github.com/AWF-GAUG/TreeCrownDelineation/issues/17) · [2](https://github.com/AWF-GAUG/TreeCrownDelineation/issues/14) · [3](https://github.com/AWF-GAUG/TreeCrownDelineation/issues/3) · [4](https://github.com/AWF-GAUG/TreeCrownDelineation/issues/11) · [5](https://github.com/AWF-GAUG/TreeCrownDelineation/issues/15)

### TreeLearn

**neural-model** · by ecker-lab (Univ. of Gottingen) · n/a (sparse-conv 3D network) params · memory need unknown · runs on nvidia · licence: MIT · released 2024 · maintained

- **What it does:** Segments individual trees in forest point clouds from ground-based laser scanning, with pretrained weights and a fully automatic pipeline.
- **Good at:** Open weights, MIT, handles whole plots; authors report it beats the older SegmentAnyTree, ForAINet and TLS2Trees on their data.
- **Weak at:** Needs an NVIDIA GPU with a matching spconv build; Colab demo currently broken by a CUDA 12.2 and spconv mismatch; the README says without fine-tuning it only matches the algorithm that made its labels.
- **Research note (no link, unverified):** README warns of a broken Colab demo and spconv version fiddling; three open issues; no external threads read.
- **Links:** [Repo](https://github.com/ecker-lab/TreeLearn)
- **Popularity:** 161 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “In this study, we propose TreeLearn, a deep learning-based approach for tree instance segmentation of forest point clouds.” “TreeLearn is trained on already segmented point clouds in a data-driven manner, making it less reliant on predefined features and algorithms.” [source](https://github.com/ecker-lab/TreeLearn)
- **Discussions that name it:** [1](https://github.com/ecker-lab/TreeLearn/issues/6) · [2](https://github.com/ecker-lab/TreeLearn/issues/16) · [3](https://github.com/ecker-lab/TreeLearn/issues/17) · [4](https://github.com/ecker-lab/TreeLearn/issues/18) · [5](https://github.com/ecker-lab/TreeLearn/issues/11)

### BirdDetector (original)

**neural-model** · by Weecology · RetinaNet (size not read) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released unknown · superseded

- **What it does:** The original global bird detector for DeepForest-pytorch; replaced by the Hub-hosted deepforest-bird model.
- **Good at:** Historical reference.
- **Weak at:** GPL licence; repository untouched since 2023.
- **Research note (no link, unverified):** No forum thread read for this entry.
- **Links:** [Repo](https://github.com/weecology/BirdDetector)
- **Popularity:** 12 GitHub stars · licence on record: GPL-3.0

### Global Canopy Height Model (Lang et al.)

**neural-model** · by ETH Zurich (Nico Lang) · CNN ensemble (size not read) params · memory need unknown · runs on nvidia, cpu · licence: MIT · released unknown · stale

- **What it does:** Estimates 10 m global canopy height from Sentinel-2 using GEDI lidar as training signal; the code behind a widely used global map.
- **Good at:** Global 10 m coverage; open code.
- **Weak at:** Sentinel-2 resolution; repository untouched since 2023.
- **Research note (no link, unverified):** No forum thread read for this entry.
- **Links:** [Repo](https://github.com/langnico/global-canopy-height-model)
- **Popularity:** 195 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The model estimates canopy top height for every Sentinel-2 image pixel and was trained using sparse GEDI LIDAR data as a reference.” [source](https://github.com/langnico/global-canopy-height-model)

### PyCrown

**classical-method** · by Manaaki Whenua (manaakiwhenua) · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2020 · stale

- **What it does:** Fast raster-based individual tree segmentation for LiDAR canopy height models.
- **Good at:** Light, CPU-only, quick on large rasters.
- **Weak at:** No updates since 2020; GPL; classical local-maxima plus watershed approach.
- **Research note (no link, unverified):** About 210 GitHub stars; used mostly as a baseline.
- **Links:** [Repo](https://github.com/manaakiwhenua/pycrown)
- **Popularity:** 211 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “PyCrown is a Python package for identifying tree top positions in a canopy height model (CHM) and delineating individual tree crowns.” “The tree top mapping and crown delineation method (optimized with Cython and Numba), uses local maxima in the canopy height model (CHM) as initial tree locations and identifies the correct tree top positions even in steep terrain by combining a raster-based tree crown delineation approach with information from the digital surface model (DSM) and terrain model (DTM).” [source](https://github.com/manaakiwhenua/pycrown)
- **Discussions that name it:** [1](https://github.com/manaakiwhenua/pycrown/issues/4) · [2](https://github.com/manaakiwhenua/pycrown/issues/3) · [3](https://github.com/manaakiwhenua/pycrown/issues/2) · [4](https://github.com/manaakiwhenua/pycrown/issues/18) · [5](https://github.com/manaakiwhenua/pycrown/issues/12)

### treeseg

**classical-method** · by Andrew Burt (apburt) · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023 · stale

- **What it does:** Extracts individual trees from terrestrial LiDAR point clouds with a cluster and cylinder-fitting pipeline.
- **Good at:** Established TLS method with no training data needed.
- **Weak at:** Last pushed in 2023; needs tuning per site.
- **Research note (no link, unverified):** About 250 stars on GitHub; superseded in the deep-learning literature by TreeLearn and SegmentAnyTree.
- **Links:** [Repo](https://github.com/apburt/treeseg)
- **Popularity:** 257 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/apburt/treeseg/issues/28) · [2](https://github.com/apburt/treeseg/issues/34) · [3](https://github.com/apburt/treeseg/issues/32) · [4](https://github.com/apburt/treeseg/issues/16) · [5](https://github.com/apburt/treeseg/issues/6)

## Where to watch

- weecology/DeepForest discussions and Hub models
- hugobaudchon/CanopyRS and SelvaBox
- PatBall1/detectree2
- agentmorris/drone-wildlife-datasets (harmonised aerial wildlife sets)
- microsoft/aerial_wildlife_detection
- r-lidar/lidR
- r/drones, r/remotesensing and r/ecology
- SmartForest-no (SegmentAnyTree, ForestFormer3D)
- ecker-lab/TreeLearn
- r-lidar/lasR
