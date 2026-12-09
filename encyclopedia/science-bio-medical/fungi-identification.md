# Fungi identification

*Family: [Science, bio & medical](README.md) · 5 entries · maturity: unsolved · researched 2026-12-02*

Names mushroom and fungus species from photos, with models trained on large expert-labelled sets like Danish Fungi and FungiTastic or on iNaturalist data.

**Uses:** Citizen-science recording and naturalist note-taking; Narrowing down a genus before consulting a field guide or expert; Ecology surveys of fungal diversity

## State of play

Fine-grained fungi recognition is open-ended: thousands of species, a heavy long tail and many look-alikes. The best open data is FungiTastic (about 350K observations over roughly 5K species, expert-labelled, BSD-3 code) with pretrained timm baselines from the BVRA group under a non-commercial licence, and a community DINOv3-small fine-tune that ships as TFLite for Android. Tiny iNaturalist-based models exist for microcontrollers. General taxonomy-aware models (BioCLIP 2 and 2.5) also cover fungi. Every model card and README that was read says not to use it for edibility decisions, and per-species accuracy drops sharply for rare species. Good apps (Atlas of Danish Fungi, iNaturalist) are closed or cloud-based.

## What's still missing

No open model with a calibrated danger-aware output for look-alike toxic species; no open offline field app; accuracy for rare species is weak. Nothing should be used for edibility decisions.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BioCLIP 2 and 2.5 (fungi via taxonomy prompts)](#bioclip-2-and-25-fungi-via-taxonomy-prompts) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [FungiTastic baselines (BVRA timm checkpoints)](#fungitastic-baselines-bvra-timm-checkpoints) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-4.0 (non-commercial) for the Hub checkpoints; benchmark code BSD-3-Clause | maintained |
| [FungiTastic DINOv3 ViT-S/16 (TFLite, Android)](#fungitastic-dinov3-vit-s16-tflite-android) | neural-model | 0.2 GB | ≤16 GB | phone, cpu, nvidia | DINOv3 licence (other) | active |
| [species-classifier-fungi (MobileNetV2, int8)](#species-classifier-fungi-mobilenetv2-int8) | neural-model | 50 MB | ≤16 GB | mcu, phone, cpu, npu | Apache-2.0 | active |
| [dima806 mushroom classifiers](#dima806-mushroom-classifiers) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | not read | stale |

## Entries

### BioCLIP 2 and 2.5 (fungi via taxonomy prompts)

**neural-model** · by Imageomics Institute · ViT-L/14 and ViT-H/14 params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-05 · active

- **What it does:** Taxonomy-aware CLIP models whose Hub tags list fungi among covered groups, usable by listing candidate species names or a regional checklist.
- **Good at:** No retraining: supply a local species list and get ranked matches.
- **Weak at:** Fungi photos are a hard case for any generalist; you must supply a candidate list.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://hf.co/imageomics/bioclip-2)
- **Family** (as declared on Hugging Face): superseded by [BioCLIP 2.5 Huge](../science-bio-medical/species-identification-photos-all-taxa.md#bioclip-25-huge); others here built on it: [BioCLIP 2 ONNX conversion with iNaturalist embeddings](../science-bio-medical/species-identification-photos-all-taxa.md#bioclip-2-onnx-conversion-with-inaturalist-embeddings)

### FungiTastic baselines (BVRA timm checkpoints)

**neural-model** · by Visual Recognition Group, CTU Prague (BVRA) · ResNet50, EfficientNet, ConvNeXt-Base, ViT-Base, BEiT, Swin (about 25M to 90M) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-4.0 (non-commercial) for the Hub checkpoints; benchmark code BSD-3-Clause · released 2024-06 · maintained

- **What it does:** Dozens of timm image classifiers (224 and 384 px, full and mini subsets) fine-tuned on the FungiTastic species benchmark.
- **Good at:** Reference models trained on expert-verified labels with DNA-sequenced test ground truth; many size choices.
- **Weak at:** Non-commercial licence; species-level accuracy is poor for species with few training photos; benchmark covers one region mostly.
- **What people say:** The GitHub tracker holds a single open issue asking for the dataset on Hugging Face; Hub downloads per checkpoint are only in the hundreds.
- **Links:** [Hugging Face](https://hf.co/BVRA/tf_efficientnetv2_b3.in1k_ft_fungitastic_384) · [Repo](https://github.com/BohemianVRA/FungiTastic) · [Paper](https://arxiv.org/abs/2408.13632)
- **Discussion:** [1](https://github.com/BohemianVRA/FungiTastic/issues/6)
- **Popularity:** 23 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/BohemianVRA/FungiTastic/issues/16)

### FungiTastic DINOv3 ViT-S/16 (TFLite, Android)

**neural-model** · by paulbauriegel (community) · 22.7M params · needs about 0.2 GB of memory (estimate) · runs on phone, cpu, nvidia · licence: DINOv3 licence (other) · released 2026-09 · active

- **What it does:** Small DINOv3 ViT fine-tuned on FungiTastic over 2,827 species and exported to TFLite with preprocessing built in so a phone app can feed raw camera frames.
- **Good at:** Mobile-ready (91 MB float32 or 46 MB fp16); honest per-bucket reporting showing accuracy depends on training images per species.
- **Weak at:** Rare species are weak; custom DINOv3 licence; single-image prediction only.
- **Research note (no link, unverified):** The card itself says the main limitation is that accuracy depends strongly on how many training images a species has.
- **Links:** [Hugging Face](https://hf.co/paulbauriegel/fungitastic-dinov3-vits16-384)
- **Family** (as declared on Hugging Face): fine-tuned from [timm/vit_small_patch16_dinov3.lvd1689m](https://huggingface.co/timm/vit_small_patch16_dinov3.lvd1689m)

### species-classifier-fungi (MobileNetV2, int8)

**neural-model** · by mlgraham (community) · MobileNetV2, 3.1 MB params · needs about 50 MB of memory (estimate) · runs on mcu, phone, cpu, npu · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** 341-class fungus and lichen classifier trained on iNaturalist 2021 data, compiled for TFLite Micro, Coral Edge TPU and Ethos-U.
- **Good at:** Tiny, runs on an ESP32-S3 or Coral board; distinctive shapes are named well.
- **Weak at:** Only 341 species; the card warns a wrong top answer is common and says not for edibility decisions; its test set was small.
- **Research note (no link, unverified):** The card is blunt about its own limits.
- **Links:** [Hugging Face](https://hf.co/mlgraham/species-classifier-fungi) · [Repo](https://github.com/mlgraham/species-classifiers)
- **Family** (as declared on Hugging Face): fine-tuned from [timm/mobilenetv2_100.ra_in1k](https://huggingface.co/timm/mobilenetv2_100.ra_in1k)
- **Popularity:** licence on record: Apache-2.0

### dima806 mushroom classifiers

**neural-model** · by dima806 (community) · ViT-class (about 85M) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: not read · released 2024 · stale

- **What it does:** Small fine-tuned image classifiers over a few hundred mushroom types from a Kaggle-style dataset.
- **Good at:** Quick to try.
- **Weak at:** Small coverage; narrow dataset; no safety guidance read.
- **Research note (no link, unverified):** The Hub shows only 75 to 173 downloads.
- **Links:** [Hugging Face](https://hf.co/dima806/mushrooms_image_detection)
- **Family** (as declared on Hugging Face): fine-tuned from [google/vit-base-patch16-224-in21k](https://huggingface.co/google/vit-base-patch16-224-in21k)

## Where to watch

- BohemianVRA on GitHub and Hugging Face (FungiCLEF, DanishFungi)
- Atlas of Danish Fungi and Mushroom Observer for datasets
- iNaturalist forum fungi threads
- r/mycology and r/mycologyresearch
- LifeCLEF and FGVC workshops
