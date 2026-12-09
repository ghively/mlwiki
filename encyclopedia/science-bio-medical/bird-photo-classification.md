# Bird photo classification

*Family: [Science, bio & medical](README.md) · 8 entries · maturity: mature · researched 2026-12-02*

Names a bird species from a photograph, using small fine-tuned classifiers, a camera-feed model like Frigate's bird sub-labels, or a taxonomy-aware CLIP model.

**Uses:** Feeder and backyard camera sub-labels in a home NVR; Birdwatching photo logs; Zero-shot checks against a local checklist; Edge identification on small boards

## State of play

Photo-based bird ID is a mature fine-grained task: small CNNs fine-tuned on the Birds 525 or NABirds sets run on a CPU, and BioCLIP 2 handles global species zero-shot. Frigate NVR ships a MobileNet iNat bird model as an opt-in enrichment that works offline after the first download. Google's older AIY birds model survives in community microcontroller builds. Merlin and the iNaturalist server model are not open. Audio-based identification (BirdNET) is a separate task. Open problems are looking past partial views and feeder-camera angles, region filtering and honest confidence.

## What's still missing

No open, maintained, all-species photo model with per-region species lists and feeder-camera robustness; Merlin Photo ID and iNaturalist weights are not released.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AXERA bird classifier (NPU build)](#axera-bird-classifier-npu-build) | neural-model | 0.1 GB | ≤16 GB | npu | not read | active |
| [BioCLIP 2 for birds (checklist zero-shot)](#bioclip-2-for-birds-checklist-zero-shot) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [bird-species-classifier (EfficientNet, Birds 525)](#bird-species-classifier-efficientnet-birds-525) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, browser, nvidia | MIT | active |
| [DeepForest bird detector](#deepforest-bird-detector) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [Frigate bird classification (MobileNet iNat)](#frigate-bird-classification-mobilenet-inat) | neural-model | 0.1 GB | ≤16 GB | cpu | follows the Frigate project and the model source; check docs | active |
| [Qwen3-VL-2B NABirds LoRA (vision-language fine-tune)](#qwen3-vl-2b-nabirds-lora-vision-language-fine-tune) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | not read | active |
| [AIY birds_V1 (rescued TFLite)](#aiy-birds_v1-rescued-tflite) | neural-model | 50 MB | ≤16 GB | mcu, phone, cpu, npu | Apache-2.0 | stale |
| [PDiscoFormer (NABirds part-discovery models)](#pdiscoformer-nabirds-part-discovery-models) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | not read | stale |

## Entries

### AXERA bird classifier (NPU build)

**neural-model** · by AXERA-TECH · small CNN (not stated) params · needs about 0.1 GB of memory (estimate) · runs on npu · licence: not read · released 2026-06 · active

- **What it does:** Bird species classifier compiled for AXERA edge NPU boards.
- **Good at:** Runs on cheap camera SoCs.
- **Weak at:** Vendor-specific NPU format; the research read only the listing.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://hf.co/AXERA-TECH/Bird-Species-Classification)

### BioCLIP 2 for birds (checklist zero-shot)

**neural-model** · by Imageomics Institute · ViT-L/14 params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-05 · active

- **What it does:** Zero-shot bird naming by scoring a photo against a regional checklist of scientific or common names.
- **Good at:** No retraining; supply the local bird list and get a ranked answer.
- **Weak at:** Slower than a MobileNet; needs a candidate list.
- **What people say:** Users find zero-shot scoring slow with thousands of category names, since every label gets scored even when only the top match is needed. Reproducing the Tree of Life 10M dataset is reported as hard because several download links are broken.
- **Links:** [Hugging Face](https://hf.co/imageomics/bioclip-2) · [Repo](https://github.com/Imageomics/bioclip)
- **Family** (as declared on Hugging Face): superseded by [BioCLIP 2.5 Huge](../science-bio-medical/species-identification-photos-all-taxa.md#bioclip-25-huge); others here built on it: [BioCLIP 2 ONNX conversion with iNaturalist embeddings](../science-bio-medical/species-identification-photos-all-taxa.md#bioclip-2-onnx-conversion-with-inaturalist-embeddings)
- **Discussion:** [1](https://github.com/Imageomics/bioclip/issues/20) · [2](https://github.com/Imageomics/bioclip/issues/13)
- **Popularity:** 287 GitHub stars
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Therefore, the predictions of BioCLIP 2 might be biased toward well-represented species.” [source](https://github.com/Imageomics/bioclip)

### bird-species-classifier (EfficientNet, Birds 525)

**neural-model** · by chriamue (community) · 8.5M params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, nvidia · licence: MIT · released 2023 · active

- **What it does:** EfficientNet fine-tuned on a 500-plus species bird photo dataset, available as ONNX and safetensors.
- **Good at:** Tiny, CPU-friendly and easy to deploy; heavily used in demos.
- **Weak at:** Closed species list; photos on clean datasets look easier than feeder-cam frames.
- **Research note (no link, unverified):** It has over half a million downloads and many demo spaces.
- **Links:** [Hugging Face](https://hf.co/chriamue/bird-species-classifier)

### DeepForest bird detector

**neural-model** · by Weecology · small detector params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2018-03 · active

- **What it does:** Detects birds and tree crowns in aerial RGB imagery, with a pretrained bird model on the Hub.
- **Good at:** Counting birds from drones.
- **Weak at:** Aerial only, not a species identifier.
- **What people say:** A recent pull request confirms that every model in the Weecology repository can be read and loaded, fixing a crop model that was missing load behaviour. Other recent work reworks the dataset classes and augmentations for multi-GPU and multi-sensor use.
- **Links:** [Hugging Face](https://huggingface.co/weecology/deepforest-bird) · [Repo](https://github.com/weecology/DeepForest)
- **Discussion:** [1](https://github.com/weecology/DeepForest/pull/1125) · [2](https://github.com/weecology/DeepForest/pull/1057)
- **Popularity:** 797 GitHub stars · 4 Hugging Face likes · 1,701 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/weecology/DeepForest/pull/1089) · [2](https://github.com/weecology/DeepForest/pull/1210) · [3](https://github.com/weecology/DeepForest/pull/768)

### Frigate bird classification (MobileNet iNat)

**neural-model** · by Frigate project · quantised MobileNet params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: follows the Frigate project and the model source; check docs · released 2025 · active

- **What it does:** Optional Frigate enrichment that labels detected birds with a common name as a sub-label, using a quantized TensorFlow model on CPU.
- **Good at:** Free addition to a home NVR; fully offline after one download; confidence threshold defaults to 0.9.
- **Weak at:** Only labels species on its supported list; camera field of view and feeder-box angles hurt results.
- **What people say:** Discussion titles show users asking for geolocation filtering using the BirdNET geomodel, struggling with a birdbox camera's field of view, and building wildlife observatories on Frigate. The research read titles only.
- **Links:** [Home](https://docs.frigate.video/configuration/bird_classification)
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/discussions/24985) · [2](https://github.com/blakeblackshear/frigate/discussions/24609) · [3](https://github.com/blakeblackshear/frigate/discussions/23858)

### Qwen3-VL-2B NABirds LoRA (vision-language fine-tune)

**neural-model** · by Yalexk (community) · 2B base plus LoRA params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: not read · released 2026-11 · active

- **What it does:** LoRA adapters that teach a small vision-language model to name NABirds species.
- **Good at:** Lets a small VLM answer bird questions in text.
- **Weak at:** Experimental; the research only saw the listing.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://hf.co/Yalexk/qwen3-vl-2b-nabirds-lora-lm)
- **Family** (as declared on Hugging Face): adapter on [Qwen3-VL-2B-Instruct](../documents-text/document-question-answering-legacy.md#qwen3-vl-2b-instruct)

### AIY birds_V1 (rescued TFLite)

**neural-model** · by Google (rescued by mlgraham) · MobileNet-class, 4.0 MB int8 params · needs about 50 MB of memory (estimate) · runs on mcu, phone, cpu, npu · licence: Apache-2.0 · released 2017 · stale

- **What it does:** 964-class bird classifier from Google's AIY Vision Kit, repackaged for TFLite Micro and Edge TPU.
- **Good at:** Smallest bird model found; microcontroller-ready.
- **Weak at:** Trained on 2017 data; the repo says results are only roughly comparable and quality is moderate.
- **Research note (no link, unverified):** The repo author notes the older models do worse than newer ones and that calibration images matter.
- **Links:** [Repo](https://github.com/mlgraham/species-classifiers)
- **Popularity:** licence on record: Apache-2.0

### PDiscoFormer (NABirds part-discovery models)

**neural-model** · by ananthu-aniraj (research) · ViT-class params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: not read · released 2024-09 · stale

- **What it does:** Fine-grained classifiers that learn object parts on NABirds, aimed at interpretability.
- **Good at:** Shows which bird parts drive a prediction.
- **Weak at:** Research code; tiny usage.
- **Research note (no link, unverified):** A couple of dozen downloads.
- **Links:** [Hugging Face](https://hf.co/ananthu-aniraj/pdiscoformer_nabirds_k_11)
- **Family** (as declared on Hugging Face): fine-tuned from [timm/vit_base_patch14_reg4_dinov2.lvd142m](https://huggingface.co/timm/vit_base_patch14_reg4_dinov2.lvd142m)

## Where to watch

- Frigate GitHub discussions
- Imageomics BioCLIP releases
- Cornell Lab and eBird for data (not open weights)
- r/birdwatching and r/selfhosted for Frigate threads
- BirdNET (audio, separate category)
