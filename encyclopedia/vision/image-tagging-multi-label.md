# Image tagging (multi-label)

*Family: [Vision](README.md) · 11 entries · maturity: moving-fast · researched 2026-12-02*

Predicts many tags at once for an image, such as objects, scenes, attributes or booru-style labels.

**Uses:** Photo library search; Anime and illustration dataset tagging for training; Stock and asset libraries; Content filtering inputs

## State of play

General-photo tagging has one clear open lineage, Recognize Anything (RAM, RAM++, Tag2Text; Apache-2.0), plus CLIP-style zero-shot labelling. Anime and illustration tagging is a thriving community niche led by SmilingWolf's WD v3 taggers (Apache-2.0), with newer challengers PixAI Tagger v1.0 (30,877 tags on a SAM3 backbone), Camie Tagger v2 (70,527 tags, GPL-3.0) and CL tagger, and a 2026 community WD-EVA02 extension. Practitioners say WD EVA02 is the most accurate but about 4x slower than WD ViT, and that thresholds must be retuned per model. Vocabulary and training cutoff are the main differentiators, not architecture. Quality is hard to compare because most evaluations are self-reported.

## What's still missing

No well-documented small open photo tagger (about 100M) that matches RAM++ on general scenes; many anime taggers are large and rarely benchmarked independently.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Camie Tagger v2](#camie-tagger-v2) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | GPL-3.0 | maintained |
| [CL tagger](#cl-tagger) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | unknown (see HF card) | maintained |
| [CLIP / SigLIP zero-shot tagging](#clip--siglip-zero-shot-tagging) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 (SigLIP 2) or MIT (CLIP) | active |
| [ComfyUI-Booru-Tagger](#comfyui-booru-tagger) | library | 0.5 GB | ≤16 GB | nvidia, cpu | check repo | active |
| [JoyTag](#joytag) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [PixAI Tagger v1.0](#pixai-tagger-v10) | neural-model | 2.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [RAM++ (Recognize Anything Plus)](#ram-recognize-anything-plus) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu, phone, npu | Apache-2.0 | maintained |
| [WD EVA02 Tagger 2026 Canary](#wd-eva02-tagger-2026-canary) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [WD taggers v3 (SwinV2 / ViT / ConvNeXt / EVA02-Large)](#wd-taggers-v3-swinv2--vit--convnext--eva02-large) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [DeepDanbooru](#deepdanbooru) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | MIT | superseded |
| [RAM and Tag2Text](#ram-and-tag2text) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | superseded |

## Entries

### Camie Tagger v2

**neural-model** · by Camais03 · 143M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: GPL-3.0 · released 2026-01 · maintained

- **What it does:** ViT-based anime tagger with 70,527 tags covering artists, characters, copyrights, general, meta, rating and year; Streamlit app and ONNX exports.
- **Good at:** Largest vocabulary including artist tags.
- **Weak at:** GPL; more false positives on general tags per the author; long-tailed data.
- **What people say:** The author claims large improvements over v1; independent comparisons remain scarce.
- **Links:** [Hugging Face](https://huggingface.co/Camais03/camie-tagger-v2)
- **Discussion:** [1](https://gitdab.com/luna/tagger-showdown)
- **Popularity:** 86 Hugging Face likes · 459 recent downloads · licence on record: gpl-3.0

### CL tagger

**neural-model** · by cella110n · unknown params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: unknown (see HF card) · released 2025-09 · maintained

- **What it does:** Booru-style tagger supported in ComfyUI-Booru-Tagger.
- **Good at:** Another option for hybrid tag stacks.
- **Weak at:** Thin public documentation.
- **What people say:** Supported next to WD, PixAI and Camie in ComfyUI extensions.
- **Links:** [Hugging Face](https://huggingface.co/cella110n/cl_tagger)
- **Discussion:** [1](https://github.com/nestflow/ComfyUI-Booru-Tagger)
- **Popularity:** 45 Hugging Face likes · licence on record: apache-2.0

### CLIP / SigLIP zero-shot tagging

**neural-model** · by OpenAI / Google / community · 150M to 1B params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 (SigLIP 2) or MIT (CLIP) · released 2021 · active

- **What it does:** Score an image against a list of text tags and keep those above a threshold, so you control the vocabulary.
- **Good at:** Custom vocabularies without training; powers semantic search in self-hosted photo apps.
- **Weak at:** Calibration across tags is poor; multi-label thresholds are fiddly.
- **What people say:** HN commenters use CLIP embeddings for photo search, and one said the recommended Immich embedding model gave poor results on their library.
- **Links:** [Hugging Face](https://huggingface.co/google/siglip2-base-patch16-224)
- **Family** (as declared on Hugging Face): others here built on it: [CalorieK](../long-tail-domains/meal-photo-calorie-estimation.md#caloriek), [Alphabet-Sign-Language-Detection](../long-tail-domains/sign-language-recognition-and-translation.md#alphabet-sign-language-detection), [Dog-Breed-120](../long-tail-domains/pet-breed-and-animal-pose.md#dog-breed-120), [Fire-Detection-Siglip2 and vit-fire-detection](../vision/fire-and-smoke-detection.md#fire-detection-siglip2-and-vit-fire-detection), [Food-101 classifiers (Swin, SigLIP2, MobileNet)](../long-tail-domains/meal-photo-calorie-estimation.md#food-101-classifiers-swin-siglip2-mobilenet), [Community GeoGuessr classifiers on the Hub](../geospatial-earth-observation/photo-geolocation-geoclip-streetclip.md#community-geoguessr-classifiers-on-the-hub)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44426233)
- **Popularity:** 163 Hugging Face likes · 1,273,962 recent downloads · licence on record: apache-2.0

### ComfyUI-Booru-Tagger

**library** · by community (nestflow) · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: check repo · released 2025 · active

- **What it does:** ComfyUI extension that interrogates images with WD, PixAI v0.9, Camie v2 and CL taggers through ONNX.
- **Good at:** One place to try several taggers in a workflow.
- **Weak at:** Tied to ComfyUI.
- **Research note (no link, unverified):** Referenced as the multi-tagger option in community listings.
- **Links:** [Repo](https://github.com/nestflow/ComfyUI-Booru-Tagger)
- **Popularity:** 30 GitHub stars · licence on record: MIT

### JoyTag

**neural-model** · by fancyfeast · 91.5M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-03 · maintained

- **What it does:** Booru-style tagger in Transformers, ONNX and safetensors formats.
- **Good at:** Small and permissively licensed.
- **Weak at:** README on the Hub is empty so documentation is thin.
- **What people say:** Named alongside WD and Camie in tagger-comparison tooling.
- **Links:** [Hugging Face](https://huggingface.co/fancyfeast/joytag)
- **Discussion:** [1](https://gitdab.com/luna/tagger-showdown)
- **Popularity:** 126 Hugging Face likes · 1,598 recent downloads · licence on record: apache-2.0

### PixAI Tagger v1.0

**neural-model** · by PixAI Labs · 486.3M params · needs about 2.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** Fine-tuned SAM3 backbone at 1008x1008 resolution outputting 30,877 tags across six categories (general, character, style, copyright, meta, rating) with per-category thresholds; ONNX and timm conversions.
- **Good at:** Largest recent character and style coverage with May 2026 cutoff.
- **Weak at:** Heavy input resolution; trust_remote_code loading.
- **What people say:** ComfyUI Booru tagger extensions list the PixAI line alongside WD and Camie; v0.9 was gated, v1.0 shows Apache-2.0.
- **Links:** [Hugging Face](https://huggingface.co/pixai-labs/pixai-tagger-v1.0)
- **Discussion:** [1](https://gitdab.com/luna/tagger-showdown)
- **Popularity:** 186 Hugging Face likes · 15,448 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Use the tags to organize your collection, prepare a dataset, or help write captions.” [source](https://huggingface.co/pixai-labs/pixai-tagger-v1.0)

### RAM++ (Recognize Anything Plus)

**neural-model** · by OPPO / Xinyu Huang et al. · Swin-Large backbone (about 400M+) params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu, phone, npu · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** Image tagging with 4,585 fixed tags plus open-set recognition of arbitrary categories through text; English and Chinese outputs.
- **Good at:** Best open general-photo tagger; LiteRT and ONNX int8 ports exist.
- **Weak at:** Old transformers pins; fixed vocabulary unless you add open-set packs; quality varies on illustration.
- **What people say:** A Raspberry Pi 5 and phone NPU benchmark in the LiteRT card shows it can run on-device; issue threads ask for a tiny tagger and for custom vocabularies.
- **Links:** [Hugging Face](https://huggingface.co/xinyu1205/recognize-anything-plus-model) · [Repo](https://github.com/xinyu1205/recognize-anything) · [Paper](https://arxiv.org/abs/2306.03514)
- **Discussion:** [1](https://github.com/xinyu1205/recognize-anything/issues/148) · [2](https://github.com/smk762/argus-lens/issues/62)
- **Popularity:** 3,747 GitHub stars · 54 Hugging Face likes · licence on record: apache-2.0

### WD EVA02 Tagger 2026 Canary

**neural-model** · by community (ashen-sensored) · EVA02-Large (~300M) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** Continues WD EVA02 v3 with Danbooru data to May 2026, adding about 6,000 tags for a 16,473-tag vocabulary.
- **Good at:** Up-to-date characters and concepts for WD-compatible pipelines.
- **Weak at:** Community, not the original author; experimental canary.
- **Research note (no link, unverified):** Likes suggest interest among diffusion trainers needing fresher tags.
- **Links:** [Hugging Face](https://huggingface.co/ashen-sensored/wd-eva02-tagger-2026-canary)
- **Popularity:** 27 Hugging Face likes · 2,277 recent downloads · licence on record: apache-2.0

### WD taggers v3 (SwinV2 / ViT / ConvNeXt / EVA02-Large)

**neural-model** · by SmilingWolf · ViT/SwinV2 ~100M; EVA02-Large ~300M+ params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-03 · maintained

- **What it does:** Danbooru multi-label taggers returning ratings, characters and general tags, in timm, ONNX and JAX forms with batch inference.
- **Good at:** Widest tool support (ComfyUI, A1111 wd14, Hydrus, OneTrainer).
- **Weak at:** Danbooru vocabulary; cutoff Feb 2024; EVA02 is over-confident per OneTrainer devs.
- **What people say:** Tool docs say EVA02 is the most accurate and ViT is the balanced fast choice; a OneTrainer maintainer settled on different thresholds for EVA02 and SwinV2.
- **Links:** [Hugging Face](https://huggingface.co/SmilingWolf/wd-eva02-large-tagger-v3)
- **Discussion:** [1](https://github.com/Nerogar/OneTrainer/pull/701) · [2](https://gitdab.com/luna/tagger-showdown)
- **Popularity:** 227 Hugging Face likes · 60,362 recent downloads · licence on record: apache-2.0

### DeepDanbooru

**neural-model** · by KichangKim · ResNet-based params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019 · superseded

- **What it does:** Original TensorFlow Danbooru multi-label tagger with training tools.
- **Good at:** Historic baseline; many ONNX conversions.
- **Weak at:** Outclassed by WD v3, PixAI and Camie.
- **Research note (no link, unverified):** Still shipped in older Stable Diffusion extensions.
- **Links:** [Repo](https://github.com/KichangKim/DeepDanbooru)
- **Popularity:** 2,948 GitHub stars · licence on record: MIT

### RAM and Tag2Text

**neural-model** · by OPPO / Xinyu Huang et al. · Swin-L (RAM) / Swin-B (Tag2Text) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023 · superseded

- **What it does:** RAM covers about 6,400 tags; Tag2Text pairs about 3,400 tags with captions that tags can steer.
- **Good at:** Joint tags and captions (Tag2Text).
- **Weak at:** Superseded by RAM++ for tagging.
- **Research note (no link, unverified):** Accepted at ICLR 2024 / CVPR workshop; most new users start at RAM++.
- **Links:** [Repo](https://github.com/xinyu1205/recognize-anything)
- **Popularity:** 3,747 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/xinyu1205/recognize-anything/issues/11) · [2](https://github.com/xinyu1205/recognize-anything/issues/8) · [3](https://github.com/xinyu1205/recognize-anything/issues/143) · [4](https://github.com/xinyu1205/recognize-anything/issues/211) · [5](https://github.com/xinyu1205/recognize-anything/issues/173)

## Where to watch

- SmilingWolf on Hugging Face
- pixai-labs
- Camais03
- xinyu1205/recognize-anything
- ComfyUI custom node lists
- r/StableDiffusion and r/comfyui (not read)
