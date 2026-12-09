# Species identification (photos, all taxa)

*Family: [Science, bio & medical](README.md) · 10 entries · maturity: moving-fast · researched 2026-12-02*

Names an organism from a photo across animals, plants and fungi, either with a taxonomy-aware CLIP model that matches photos against species names or with a species classifier trained on iNaturalist-style data.

**Uses:** Zero-shot species labelling of field photos; Taxonomic rank fallback when species is uncertain; Embedding search over a personal observation library; Offline identification on phones and microcontrollers

## State of play

The Imageomics BioCLIP line is the open standard: BioCLIP (ViT-B/16), BioCLIP 2 (ViT-L/14) and BioCLIP 2.5 Huge (ViT-H/14) are all MIT-licensed, use open_clip and cover animals, plants and fungi through taxonomy-aware text prompts. The pybioclip package gives a command line and Python API. Narrower tools beat generalists for a single group (Pl@ntNet models for plants, SpeciesNet for camera-trap animals). Community conversions to ONNX and TFLite make local and mobile runs possible. The big consumer identifiers (iNaturalist's server model, Seek, Merlin) are not open, so a gap remains for a fully open, offline, all-taxa identifier with a calibrated rank fallback. BioCLIP 2.5 appeared on the Hub in February 2026 and the group also released BioCAP and hyperbolic BioCLIP variants.

## What's still missing

No fully open all-taxa identifier ships a calibrated confidence with automatic rank fallback and an offline phone build comparable to iNaturalist's server model, whose weights are not released.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BioCLIP](#bioclip) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [BioCLIP 2](#bioclip-2) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [BioCLIP 2 ONNX conversion with iNaturalist embeddings](#bioclip-2-onnx-conversion-with-inaturalist-embeddings) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | unknown; inherits MIT from BioCLIP 2 but check the repo | active |
| [BioCLIP 2.5 Huge](#bioclip-25-huge) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [Pl@ntNet MobileNetV4 PlantCLEF 2024 models](#plntnet-mobilenetv4-plantclef-2024-models) | neural-model | 0.2 GB | ≤16 GB | cpu, phone, nvidia | not stated in search listing | maintained |
| [Pl@ntNet-300K v2 baselines](#plntnet-300k-v2-baselines) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple | BSD-2-Clause code; each image keeps its own licence; the DINOv3 starting weights are gated | active |
| [pybioclip](#pybioclip) | library | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [species-classifiers (fungi, insects, plants, birds for microcontrollers)](#species-classifiers-fungi-insects-plants-birds-for-microcontrollers) | neural-model | 50 MB | ≤16 GB | mcu, phone, cpu, npu | Apache-2.0 | active |
| [SpeciesNet (as a general animal classifier)](#speciesnet-as-a-general-animal-classifier) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [BioTrove-CLIP](#biotrove-clip) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple | MIT | stale |

## Entries

### BioCLIP

**neural-model** · by Imageomics Institute (Ohio State) · about 150M (ViT-B/16 plus small text encoder) params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-12 · maintained

- **What it does:** CLIP trained on TreeOfLife-10M with full taxonomic name strings so it can name a photo at any rank from kingdom to species.
- **Good at:** Zero-shot and few-shot species recognition across the tree of life; tiny; open_clip loading.
- **Weak at:** Superseded by BioCLIP 2 and 2.5 for most uses; the training data cannot be fully redistributed.
- **What people say:** The GitHub issue tracker held three open issues when read (access to the few-shot rare-species data, a training question and dependency pinning).
- **Links:** [Hugging Face](https://hf.co/imageomics/bioclip) · [Repo](https://github.com/Imageomics/bioclip)
- **Discussion:** [1](https://github.com/Imageomics/bioclip/issues/34) · [2](https://github.com/Imageomics/bioclip/issues/9)
- **Popularity:** 287 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “BioCLIP is a foundation model for the tree of life, built using CLIP architecture as a vision model for general organismal biology.” “BioCLIP is trained with the standard CLIP objective to imbue the model with an understanding, not just of different species, but of the hierarchical structure that relates species across the tree of life.” [source](https://github.com/Imageomics/bioclip)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41849942) · [2](https://github.com/Imageomics/bioclip/issues/20) · [3](https://github.com/Imageomics/bioclip/issues/13)

### BioCLIP 2

**neural-model** · by Imageomics Institute · about 430M image tower (ViT-L/14) plus text tower params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-05 · active

- **What it does:** ViT-L/14 CLIP trained on TreeOfLife-200M covering animals, plants and fungi; default model in pybioclip.
- **Good at:** Best-known open all-taxa zero-shot identifier at a size a consumer GPU handles; community ONNX and TFLite conversions exist.
- **Weak at:** Rare species and hard fine-grained groups remain error-prone; no calibrated confidence by default.
- **What people say:** One wildlife monitoring user who sorts about 200 camera videos a month said BioCLIP is worth knowing about and would like to automate that sorting. Another asked how it compares with SpeciesNet and iNaturalist's model.
- **Links:** [Hugging Face](https://hf.co/imageomics/bioclip-2) · [Paper](https://arxiv.org/abs/2505.23883)
- **Family** (as declared on Hugging Face): superseded by [BioCLIP 2.5 Huge](../science-bio-medical/species-identification-photos-all-taxa.md#bioclip-25-huge); others here built on it: [BioCLIP 2 ONNX conversion with iNaturalist embeddings](../science-bio-medical/species-identification-photos-all-taxa.md#bioclip-2-onnx-conversion-with-inaturalist-embeddings)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41849942) · [2](https://news.ycombinator.com/item?id=47635829)

### BioCLIP 2 ONNX conversion with iNaturalist embeddings

**neural-model** · by LocalNaturalist (community) · BioCLIP 2 scale params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: unknown; inherits MIT from BioCLIP 2 but check the repo · released 2026-11 · active

- **What it does:** Community ONNX build of BioCLIP 2 that ships precomputed species embeddings so local apps can match photos without the PyTorch stack.
- **Good at:** Easier deployment in non-Python apps.
- **Weak at:** The research only saw it in a Hub search listing, not its card; very new.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://hf.co/LocalNaturalist/bioclip2-onnx-fp32-with-inat-embeddings)
- **Family** (as declared on Hugging Face): quantized from [BioCLIP 2](../long-tail-domains/pet-breed-and-animal-pose.md#bioclip-2)

### BioCLIP 2.5 Huge

**neural-model** · by Imageomics Institute · ViT-H/14 backbone (roughly one billion with text tower) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2026-02 · active

- **What it does:** Larger BioCLIP trained on an updated TreeOfLife-200M with 19M extra images; the makers report better species and broader biological-task results.
- **Good at:** Newest open model for species and broader biology visual tasks.
- **Weak at:** Roughly double the memory of BioCLIP 2; few community reports yet; the Hub dataset card is marked as still to be updated.
- **Research note (no link, unverified):** About 20K downloads and community TFLite conversions already exist.
- **Links:** [Hugging Face](https://hf.co/imageomics/bioclip-2.5-vith14)

### Pl@ntNet MobileNetV4 PlantCLEF 2024 models

**neural-model** · by Pl@ntNet · MobileNetV4 conv-small and hybrid-medium params · needs about 0.2 GB of memory (estimate) · runs on cpu, phone, nvidia · licence: not stated in search listing · released 2024 · maintained

- **What it does:** Small plant classifiers trained for the PlantCLEF 2024 challenge.
- **Good at:** Mobile-sized plant identification.
- **Weak at:** Plants only; the research did not read the card so licence and species count are unverified.
- **Research note (no link, unverified):** A few hundred downloads.
- **Links:** [Hugging Face](https://hf.co/PlantNet/mobilenetv4-conv-s-plantclef2024)
- **Family** (as declared on Hugging Face): quantized from [PlantNet/vit_base_patch14_reg4_dinov2_lvd142m.pc24_all](https://huggingface.co/PlantNet/vit_base_patch14_reg4_dinov2_lvd142m.pc24_all)

### Pl@ntNet-300K v2 baselines

**neural-model** · by Pl@ntNet (INRIA / CIRAD) · ConvNeXt-Tiny/Small/Base and ViT-S/S+/B params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: BSD-2-Clause code; each image keeps its own licence; the DINOv3 starting weights are gated · released 2025 · active

- **What it does:** Plant species classifiers over 1,000 species trained on a long-tailed 306K-image set, with training and inference code.
- **Good at:** Open plant identification at small sizes with documented data licences.
- **Weak at:** Plants only and 1,000 species; DINOv3 initialisation weights require licence acceptance.
- **What people say:** Users report confusion over the label files: the mapping from numeric IDs to species names was hard to find, and some species appear under more than one label. Others hit errors when training the baseline on Windows with CUDA.
- **Links:** [Repo](https://github.com/plantnet/PlantNet-300K)
- **Discussion:** [1](https://github.com/plantnet/PlantNet-300K/issues/11) · [2](https://github.com/plantnet/PlantNet-300K/issues/6) · [3](https://github.com/plantnet/PlantNet-300K/issues/16) · [4](https://github.com/plantnet/PlantNet-300K/issues/3)
- **Popularity:** 271 GitHub stars · licence on record: BSD-2-Clause
- **Discussions that name it:** [1](https://github.com/plantnet/PlantNet-300K/issues/4)

### pybioclip

**library** · by Imageomics Institute · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024 · active

- **What it does:** Python package and CLI that predicts taxonomic labels, makes embeddings and batch-processes images with BioCLIP and BioCLIP 2.
- **Good at:** Fastest way to try BioCLIP on a folder of photos; Docker and Apptainer files provided.
- **Weak at:** Hardware requirements are only in external docs.
- **Links:** [Repo](https://github.com/Imageomics/pybioclip)
- **Popularity:** 68 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Imageomics/pybioclip/pull/63) · [2](https://github.com/Imageomics/pybioclip/issues/111)

### species-classifiers (fungi, insects, plants, birds for microcontrollers)

**neural-model** · by mlgraham (community) · MobileNet-class, 3 to 5 MB int8 params · needs about 50 MB of memory (estimate) · runs on mcu, phone, cpu, npu · licence: Apache-2.0 · released 2026 · active

- **What it does:** Rescues Google's older AIY Vision Kit insect, plant and bird models and adds a new fungi model, all compiled to int8 TFLite and Edge TPU for ESP32 and Coral boards.
- **Good at:** Runs on a few megabytes; Edge TPU and Ethos-U builds provided.
- **Weak at:** The AIY models are trained on 2017 data and the repo states results are rough; a fungus guess is wrong often enough that it warns never to use it for edibility.
- **Research note (no link, unverified):** The author is explicit that the comparisons are not like-for-like and calibration images matter.
- **Links:** [Hugging Face](https://hf.co/mlgraham/species-classifier-fungi) · [Repo](https://github.com/mlgraham/species-classifiers)
- **Family** (as declared on Hugging Face): fine-tuned from [timm/mobilenetv2_100.ra_in1k](https://huggingface.co/timm/mobilenetv2_100.ra_in1k)
- **Popularity:** licence on record: Apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Never eat a mushroom on the strength of a classifier's output.” [source](https://github.com/mlgraham/species-classifiers)

### SpeciesNet (as a general animal classifier)

**neural-model** · by Google · EfficientNetV2-M classifier plus MegaDetector params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025 · active

- **What it does:** Classifies motion-triggered wildlife photos into more than 2,000 labels with country-level geofencing; see the camera-trap category for details.
- **Good at:** Best open animal classifier for trail-camera style images.
- **Weak at:** Not meant for plants or fungi.
- **What people say:** Users say SpeciesNet works straight out of the box, but they hit GPU memory limits when running the classifier on many crops. Other reports include only the top species being returned for images with several animals, a read-only filesystem error on Kaggle, and a dingo label that did not sit under carnivora like other canids.
- **Links:** [Repo](https://github.com/google/cameratrapai)
- **Discussion:** [1](https://github.com/google/cameratrapai/issues/17) · [2](https://github.com/google/cameratrapai/issues/8) · [3](https://github.com/google/cameratrapai/issues/46) · [4](https://github.com/google/cameratrapai/issues/37)
- **Popularity:** 595 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47630392) · [2](https://news.ycombinator.com/item?id=43251218)

### BioTrove-CLIP

**neural-model** · by BGLab (Washington State University) · about 150M (CLIP ViT-B/16) params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-06 · stale

- **What it does:** CLIP fine-tuned on the BioTrove biodiversity image set for zero-shot species classification.
- **Good at:** Alternative open all-taxa embedder with a different training set.
- **Weak at:** Little uptake; low downloads.
- **Research note (no link, unverified):** About 1.5K downloads.
- **Links:** [Hugging Face](https://hf.co/BGLab/BioTrove-CLIP) · [Paper](https://arxiv.org/abs/2406.17720)
- **Family** (as declared on Hugging Face): fine-tuned from [openai/clip-vit-base-patch16](https://huggingface.co/openai/clip-vit-base-patch16)

## Where to watch

- Imageomics on Hugging Face and GitHub
- plantnet on GitHub
- iNaturalist forum (forum.inaturalist.org)
- FathomNet and BIOSCAN-5M for marine and insect data
- r/inaturalist and r/biodiversity
- CVPR FGVC and LifeCLEF workshops
