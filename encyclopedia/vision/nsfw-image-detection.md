# NSFW image detection

*Family: [Vision](README.md) · 20 entries · maturity: mature · researched 2026-12-02*

Flags nudity, sexual content or other unsafe imagery in a picture, either as a whole-image label or as boxes around exposed body parts.

**Uses:** Upload moderation for self-hosted apps and forums; Kids' devices and photo-library filters; Gating AI image generators and dataset cleaning; Blurring or censoring detected regions

## State of play

Two families dominate self-hosting: small ViT/EVA/EfficientNet classifiers on the Hub that return a safe/NSFW (or graded) label, and NudeNet, a YOLO detector that returns labelled boxes for exposed body parts and can censor them. Practitioners commonly stack one of each (a classifier as fast gate, the detector for detail), and tune thresholds on their own uploads because every model was trained on a vendor's private dataset. The newest releases are tiny (3 to 28M parameters) multi-class models that also cover drawings, hentai or gore, and general-purpose safety VLMs (ShieldGemma 2, LlavaGuard) that apply a written policy and explain the call. Licence is the main trap: NudeNet and any YOLO-derived detector are AGPL-3.0, one popular classifier is non-commercial no-derivatives, and several cards give no data provenance. Nothing here is a benchmark-grade product; all models make mistakes on art, black-and-white and borderline images, so they suit triage rather than final decisions.

## What's still missing

No maintained, permissively licensed body-part detector exists that is free of the AGPL Ultralytics lineage, no open training data for any of the classifiers, and little open coverage of video (frame-level classifiers only), age estimation or culture-specific policy.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AdamCodd/vit-base-nsfw-detector](#adamcoddvit-base-nsfw-detector) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | maintained |
| [Falconsai/nsfw_image_detection](#falconsainsfw_image_detection) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | maintained |
| [Freepik/nsfw_image_detector](#freepiknsfw_image_detector) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [giacomoarienti/nsfw-classifier](#giacomoarientinsfw-classifier) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-ND-4.0 (non-commercial, no derivatives) | maintained |
| [LlavaGuard v1.2 (0.5B / 7B)](#llavaguard-v12-05b--7b) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | research-use, gated (no SPDX licence on card) | maintained |
| [Marqo/nsfw-image-detection-384](#marqonsfw-image-detection-384) | neural-model | 50 MB | ≤16 GB | cpu, nvidia, phone, browser | Apache-2.0 | maintained |
| [NSFWJS](#nsfwjs) | library | 0.1 GB | ≤16 GB | browser, cpu, phone | MIT | maintained |
| [NudeNet (v3)](#nudenet-v3) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, browser | AGPL-3.0 | maintained |
| [OpenNSFW2](#opennsfw2) | library | 0.2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [OwenElliott image-safety-classifier (xs / s / m / l)](#owenelliott-image-safety-classifier-xs--s--m--l) | neural-model | 50 MB | ≤16 GB | cpu, nvidia, phone, browser | MIT | active |
| [PDQ perceptual hashing](#pdq-perceptual-hashing) | classical-method | 10 MB | ≤16 GB | cpu, phone, browser | BSD-style (see repo LICENSE) | active |
| [ShieldGemma 2 (4B)](#shieldgemma-2-4b) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | Gemma terms (gated, manual approval) | maintained |
| [Stable Diffusion Safety Checker](#stable-diffusion-safety-checker) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple | not stated on the model card | maintained |
| [viddexa nsfw-detection-2 (nano / mini)](#viddexa-nsfw-detection-2-nano--mini) | neural-model | 50 MB | ≤16 GB | cpu, nvidia, phone | Apache-2.0 | active |
| [Bumble Private Detector](#bumble-private-detector) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [EraX-NSFW-V1.0](#erax-nsfw-v10) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 per card (built on Ultralytics YOLO11, which is AGPL-3.0 - check) | stale |
| [GantMan nsfw_model](#gantman-nsfw_model) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, browser | unclear (no standard licence detected in repo) | stale |
| [LAION CLIP-based NSFW Detector](#laion-clip-based-nsfw-detector) | neural-model | 1.7 GB | ≤16 GB | cpu, nvidia | unclear (no standard licence detected in repo) | stale |
| [Skin-colour thresholding with OpenCV](#skin-colour-thresholding-with-opencv) | classical-method | 10 MB | ≤16 GB | cpu, phone, browser, mcu | Apache-2.0 (OpenCV) | superseded |
| [yahoo/open_nsfw](#yahooopen_nsfw) | neural-model | 0.2 GB | ≤16 GB | cpu | BSD-2-Clause | superseded |

## Entries

### AdamCodd/vit-base-nsfw-detector

**neural-model** · by AdamCodd · 86M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2024-01 · maintained

- **What it does:** ViT-base binary NSFW classifier, fine-tuned for better handling of drawn and AI art than the first generation of Hub models; ONNX included.
- **Good at:** Permissive licence and ONNX export; common companion model in stacks.
- **Weak at:** Documented weak spot: a Hub thread reports black-and-white images being labelled SFW. Training/eval data not clearly documented.
- **What people say:** Hub discussions ask what the training set was and report the pipeline and direct-model predictions disagreeing, so treat it as something to validate on your own data.
- **Links:** [Hugging Face](https://huggingface.co/AdamCodd/vit-base-nsfw-detector)
- **Family** (as declared on Hugging Face): quantized from [google/vit-base-patch16-384](https://huggingface.co/google/vit-base-patch16-384)
- **Discussion:** [1](https://huggingface.co/AdamCodd/vit-base-nsfw-detector/discussions/7) · [2](https://huggingface.co/AdamCodd/vit-base-nsfw-detector/discussions/2)
- **Popularity:** 84 Hugging Face likes · 675,215 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “There is no generated image in the dataset used here, and it performs significantly worse on generative images, which will require another ViT model specifically trained on generative images.” [source](https://huggingface.co/AdamCodd/vit-base-nsfw-detector)

### Falconsai/nsfw_image_detection

**neural-model** · by Falconsai · 86M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2023-10 · maintained

- **What it does:** Fine-tuned ViT-base that labels an image 'normal' or 'nsfw'. The most downloaded NSFW model on the Hub; ONNX conversions exist for browser and edge use.
- **Good at:** Dead-simple binary gate through the transformers image-classification pipeline; permissive licence; ONNX builds available.
- **Weak at:** Only two classes, so no graded 'suggestive' level; trained on an undisclosed 80k-image set; accuracy figures on the card are the vendor's own.
- **What people say:** Treated as the default quick option in blog guides, which recommend it when you do not need bounding boxes. Other model authors (Freepik, Marqo, Owen Elliott) use it as the baseline they compare against, and a vendor claims it misses 'low' level suggestive content.
- **Links:** [Hugging Face](https://huggingface.co/Falconsai/nsfw_image_detection) · [Home](https://github.com/Falcons-ai/basic_nsfw_detection_solution)
- **Discussion:** [1](https://mrcloudbook.com/nsfw-detection-in-production-nudenet-fastapi-docker-2026/) · [2](https://huggingface.co/Freepik/nsfw_image_detector)
- **Popularity:** 5 GitHub stars · 1,197 Hugging Face likes · 1,432,794 recent downloads · licence on record: apache-2.0

### Freepik/nsfw_image_detector

**neural-model** · by Freepik · 86M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-04 · maintained

- **What it does:** EVA02-base classifier that scores four levels (neutral, low, medium, high) instead of a yes/no, trained on 100,000 synthetically labelled images including AI-generated content.
- **Good at:** Graded output lets you set different cut-offs per audience; handles AI-generated images explicitly; MIT licence.
- **Weak at:** Larger and slower than the tiny classifiers; labels are synthetic (model-generated) so the 'medium' and 'low' boundaries are fuzzy.
- **What people say:** Adopted quickly (hundreds of thousands of downloads). A Hub discussion titled 'NSFW Levels Clarification \[Potential Bug\]' shows people asking what the middle levels actually mean.
- **Links:** [Hugging Face](https://huggingface.co/Freepik/nsfw_image_detector)
- **Family** (as declared on Hugging Face): fine-tuned from [timm/eva02_base_patch14_448.mim_in22k_ft_in22k_in1k](https://huggingface.co/timm/eva02_base_patch14_448.mim_in22k_ft_in22k_in1k)
- **Discussion:** [1](https://huggingface.co/Freepik/nsfw_image_detector/discussions/3)
- **Popularity:** 71 Hugging Face likes · 829,782 recent downloads · licence on record: mit

### giacomoarienti/nsfw-classifier

**neural-model** · by giacomoarienti · 86M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-ND-4.0 (non-commercial, no derivatives) · released 2023-09 · maintained

- **What it does:** ViT-base five-class classifier (drawings, hentai, neutral, porn, sexy) that remains widely downloaded.
- **Good at:** Five labels (sexy vs porn vs hentai) in one pass.
- **Weak at:** Licence is non-commercial and forbids derivatives, so it cannot be fine-tuned and shipped in a product; easy to miss because it is so popular.
- **Research note (no link, unverified):** Frequently pulled in as a default by tutorials; the licence is the main caution.
- **Links:** [Hugging Face](https://huggingface.co/giacomoarienti/nsfw-classifier)
- **Family** (as declared on Hugging Face): fine-tuned from [google/vit-base-patch16-224-in21k](https://huggingface.co/google/vit-base-patch16-224-in21k)
- **Popularity:** 61 Hugging Face likes · 257,822 recent downloads · licence on record: cc-by-nc-nd-4.0

### LlavaGuard v1.2 (0.5B / 7B)

**neural-model** · by AIML-TUDA (TU Darmstadt) · 0.9B / 8B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: research-use, gated (no SPDX licence on card) · released 2024-11 · maintained

- **What it does:** LLaVA-OneVision-based safety VLM that rates an image against a supplied policy and returns a category, rating and written rationale as JSON.
- **Good at:** Explains why an image was flagged; policy is editable text.
- **Weak at:** Gated and aimed at researchers; legality caveats in the gate form; slower than a classifier.
- **Research note (no link, unverified):** Mainly seen in research and safety-benchmark work; limited practitioner threads.
- **Links:** [Hugging Face](https://huggingface.co/AIML-TUDA/LlavaGuard-v1.2-0.5B-OV-hf)
- **Family** (as declared on Hugging Face): fine-tuned from [lmms-lab/llava-onevision-qwen2-0.5b-ov](https://huggingface.co/lmms-lab/llava-onevision-qwen2-0.5b-ov)
- **Popularity:** 4 Hugging Face likes · 837 recent downloads

### Marqo/nsfw-image-detection-384

**neural-model** · by Marqo · 5.6M params · needs about 50 MB of memory (estimate) · runs on cpu, nvidia, phone, browser · licence: Apache-2.0 · released 2024-11 · maintained

- **What it does:** A very small timm classifier (384 px input) for NSFW vs SFW, billed by its authors as roughly 18 to 20 times smaller than the other open models.
- **Good at:** Tiny footprint, fast on CPU, ONNX versions exist; trained on 220k images covering photos, drawings and AI art.
- **Weak at:** Binary only; proprietary training data; the card warns NSFW is subjective and to use at your own risk.
- **What people say:** Hundreds of thousands of downloads. A Hub discussion asks about licensing and data provenance for commercial use, which the card does not answer.
- **Links:** [Hugging Face](https://huggingface.co/Marqo/nsfw-image-detection-384)
- **Discussion:** [1](https://huggingface.co/Marqo/nsfw-image-detection-384/discussions/6)
- **Popularity:** 60 Hugging Face likes · 715,213 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Marqo/nsfw-image-detection-384 is a lightweight image classification model designed to identify NSFW images.” [source](https://huggingface.co/Marqo/nsfw-image-detection-384)

### NSFWJS

**library** · by Infinite Red · about 2M to 25M depending on model params · needs about 0.1 GB of memory (estimate) · runs on browser, cpu, phone · licence: MIT · released 2019-02 · maintained

- **What it does:** TensorFlow.js library that classifies images client-side in the browser or Node, so images never leave the device.
- **Good at:** Privacy-friendly in-browser moderation; ships several MobileNet/Inception-sized models; MIT.
- **Weak at:** Models are older and coarser than the 2024-2026 Hub classifiers; five-class output tuned to 2019 data.
- **Research note (no link, unverified):** Long-lived and widely embedded (9,000+ GitHub stars, last push October 2026), mostly as a drop-in client-side filter.
- **Links:** [Repo](https://github.com/infinitered/nsfwjs)
- **Popularity:** 9,039 GitHub stars · licence on record: MIT

### NudeNet (v3)

**neural-model** · by notAI-tech · 3M (320n) / 26M (640m) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: AGPL-3.0 · released 2020-08 · maintained

- **What it does:** YOLOv8-based detector that returns labelled boxes for exposed and covered body parts (plus faces, feet, armpits) and can censor the regions it finds. v3 runs on ONNX Runtime, so no TensorFlow is needed.
- **Good at:** Fine-grained, per-region output that lets you write your own policy; runs in about tens of milliseconds on CPU; also runs fully client-side in a browser demo.
- **Weak at:** AGPL-3.0 obliges you to publish source if you serve it over a network; label taxonomy is body-part based, not a single 'is this NSFW' score; maintainer says he is looking for co-maintainers; the current weights date from mid-2024.
- **What people say:** A 2026 production guide calls it the most capable open-source option for granular body-part detection and notes the 320n model is only about 7 MB. An early issue reported the Python path detected less than the in-browser demo until a preprocessing (aspect ratio) bug was fixed. Several self-hosted moderation stacks pair it with a whole-image classifier.
- **Links:** [Repo](https://github.com/notAI-tech/NudeNet) · [Home](https://nudenet.notai.tech/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=24261775) · [2](https://github.com/notAI-tech/NudeNet/issues/117) · [3](https://mrcloudbook.com/nsfw-detection-in-production-nudenet-fastapi-docker-2026/) · [4](https://github.com/arritgashi/nudity-detector)
- **Popularity:** 2,513 GitHub stars · licence on record: AGPL-3.0

### OpenNSFW2

**library** · by bhky (community) · about 25M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021-11 · maintained

- **What it does:** Keras/TensorFlow reimplementation of Yahoo's open_nsfw ResNet-50 model returning a single 0 to 1 NSFW probability, with a video helper.
- **Good at:** Keeps the classic Yahoo model usable on current TensorFlow; includes video frame aggregation.
- **Weak at:** Model dates from 2016 training data; a single score with no body-part detail.
- **Research note (no link, unverified):** Used as a lightweight, no-GPU-needed baseline; the original Yahoo repo is archived.
- **Links:** [Repo](https://github.com/bhky/opennsfw2)
- **Popularity:** 548 GitHub stars · licence on record: MIT

### OwenElliott image-safety-classifier (xs / s / m / l)

**neural-model** · by OwenElliott · 3M to 28M params · needs about 50 MB of memory (estimate) · runs on cpu, nvidia, phone, browser · licence: MIT · released 2026-03 · active

- **What it does:** Four SwiftFormer-based classifiers that label an image NSFW, NSFL (gore) or SFW; the smallest is about 3M parameters. CoreML builds exist.
- **Good at:** One of the few open models with an explicit gore class; very small; MIT.
- **Weak at:** Proprietary scraped training set (about 320k images) and NSFW labels partly bootstrapped from other models; only three classes.
- **Research note (no link, unverified):** Compares itself against Marqo and Falconsai on its own data. A third-party DINOv3-based 'Aegis' classifier and ONNX/CoreML ports already build on it; no deep community threads yet.
- **Links:** [Hugging Face](https://huggingface.co/OwenElliott/image-safety-classifier-s)
- **Family** (as declared on Hugging Face): quantized from [timm/swiftformer_s.dist_in1k](https://huggingface.co/timm/swiftformer_s.dist_in1k)
- **Popularity:** 6 Hugging Face likes · 921 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “OwenElliott/image-safety-classifier-s is a lightweight image classification model designed to categorise images as either NSFW, NSFL, or SFW.” [source](https://huggingface.co/OwenElliott/image-safety-classifier-s)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The small size of this model and the SwiftFormer architecture make this model suitable for edge deployment or latency critical applications.” [source](https://huggingface.co/OwenElliott/image-safety-classifier-s)

### PDQ perceptual hashing

**classical-method** · by Meta (ThreatExchange) · needs about 10 MB of memory (estimate) · runs on cpu, phone, browser · licence: BSD-style (see repo LICENSE) · released 2019-08 · active

- **What it does:** 256-bit perceptual image hash (with a companion video hash, TMK+PDQF) for matching a known list of unwanted images even after resizing or recompression; it does not classify new images.
- **Good at:** Exact-ish matching against hash lists such as the ones trust-and-safety teams share; near-zero compute.
- **Weak at:** Only finds images you already hold hashes for; useless for new content.
- **Research note (no link, unverified):** Standard building block in open trust-and-safety tooling (the ThreatExchange repo was active in December 2026).
- **Links:** [Repo](https://github.com/meta/ThreatExchange)
- **Popularity:** 1,418 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “PDQ is a photo hashing algorithm that can turn photos into 256 bit signatures which can then be used to match other photos.” [source](https://github.com/meta/ThreatExchange)

### ShieldGemma 2 (4B)

**neural-model** · by Google · 4.3B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Gemma terms (gated, manual approval) · released 2025-03 · maintained

- **What it does:** Gemma 3-based image safety model that checks an image against a written policy (sexually explicit, dangerous content, violence) and answers yes or no per policy; also used to check generated images.
- **Good at:** Policy-conditioned: change the policy text without retraining; GGUF community builds exist for llama.cpp.
- **Weak at:** Gated weights and Gemma terms; 4B is far heavier than the tiny classifiers; yes/no output only, no boxes.
- **What people say:** Announced as Google's multimodal responsible-AI tool; community discussion is thin and mostly about conversions.
- **Links:** [Hugging Face](https://huggingface.co/google/shieldgemma-2-4b-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-3-4b-pt](https://huggingface.co/google/gemma-3-4b-pt)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43343147)
- **Popularity:** 198 Hugging Face likes · 12,356 recent downloads · licence on record: gemma

### Stable Diffusion Safety Checker

**neural-model** · by CompVis / Stability · about 0.3B (CLIP ViT-L/14 based) params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: not stated on the model card · released 2022 · maintained

- **What it does:** CLIP-based filter bundled in diffusers Stable Diffusion pipelines that blanks generated images matching a set of unsafe concept embeddings.
- **Good at:** Already wired into the diffusers pipelines.
- **Weak at:** Works against fixed concept embeddings, not general moderation; card says 'more information needed' for licence and training details.
- **What people say:** Forks commonly remove the checker, which one commenter says is trivial to disable because it is a separate step rather than part of the model weights. The pipeline blanks flagged images and sets an nsfw_content_detected flag.
- **Links:** [Hugging Face](https://huggingface.co/CompVis/stable-diffusion-safety-checker)
- **Discussion:** [1](https://news.ycombinator.com/item?id=33658857) · [2](https://news.ycombinator.com/item?id=32710118) · [3](https://news.ycombinator.com/item?id=32554525)
- **Popularity:** 142 Hugging Face likes · 353,820 recent downloads

### viddexa nsfw-detection-2 (nano / mini)

**neural-model** · by viddexa · 4M (nano) / 18M (mini) params · needs about 50 MB of memory (estimate) · runs on cpu, nvidia, phone · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** Mobile-friendly EfficientNet classifiers (from the NSFW video-frame work of Akyon) that separate safe, porn, hentai, drawing and sexy classes, meant for images or sampled video frames.
- **Good at:** Five classes including drawn content; small enough for phones and edge boxes; used through the 'moderators' toolkit.
- **Weak at:** Little community validation so far; downloads are in the hundreds to low thousands.
- **Research note (no link, unverified):** No substantial forum threads found; adoption is still small.
- **Links:** [Hugging Face](https://huggingface.co/viddexa/nsfw-detection-2-mini)
- **Family** (as declared on Hugging Face): fine-tuned from [google/efficientnet-b4](https://huggingface.co/google/efficientnet-b4)
- **Popularity:** 14 Hugging Face likes · 1,022 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is designed to detect explicit nudity alone.” [source](https://huggingface.co/viddexa/nsfw-detection-2-mini)

### Bumble Private Detector

**neural-model** · by Bumble · unknown (EfficientNetV2-class) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022-10 · stale

- **What it does:** TensorFlow SavedModel trained to detect lewd images, released by the dating company that built it for unsolicited-photo blurring.
- **Good at:** Production-origin model with a permissive licence.
- **Weak at:** Repo untouched since late 2023; TensorFlow only; trained for a dating-app context.
- **Research note (no link, unverified):** No recent community threads found.
- **Links:** [Repo](https://github.com/bumble-tech/private-detector)
- **Popularity:** 1,367 GitHub stars · licence on record: Apache-2.0

### EraX-NSFW-V1.0

**neural-model** · by EraX AI · YOLO11-class detector params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 per card (built on Ultralytics YOLO11, which is AGPL-3.0 - check) · released 2024-10 · stale

- **What it does:** YOLO11 detector for NSFW regions with sample code to mask the regions or the whole image, for pre-publication image and video control.
- **Good at:** Box output like NudeNet but on a newer YOLO generation, with masking code.
- **Weak at:** Licence statement conflicts with the AGPL base model; very few downloads and no updates since 2024.
- **Research note (no link, unverified):** No substantial community threads found.
- **Links:** [Hugging Face](https://huggingface.co/erax-ai/EraX-NSFW-V1.0)
- **Family** (as declared on Hugging Face): fine-tuned from [Ultralytics/YOLO11](https://huggingface.co/Ultralytics/YOLO11)
- **Popularity:** 43 Hugging Face likes · 73 recent downloads · licence on record: apache-2.0

### GantMan nsfw_model

**neural-model** · by GantMan · about 3M to 25M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: unclear (no standard licence detected in repo) · released 2019-01 · stale

- **What it does:** Keras MobileNet/Inception classifier with five classes (drawings, hentai, neutral, porn, sexy); the model behind the original NSFWJS.
- **Good at:** Small and simple; five classes.
- **Weak at:** Last pushed early 2024; no explicit licence for the weights.
- **Research note (no link, unverified):** Still cited in tutorials but largely replaced by newer Hub models.
- **Links:** [Repo](https://github.com/GantMan/nsfw_model)
- **Popularity:** 2,113 GitHub stars

### LAION CLIP-based NSFW Detector

**neural-model** · by LAION · tiny MLP head on CLIP ViT-L/14 embeddings params · needs about 1.7 GB of memory (estimate) · runs on cpu, nvidia · licence: unclear (no standard licence detected in repo) · released 2022-03 · stale

- **What it does:** A small classifier head on CLIP image embeddings used to filter the LAION datasets; cheap if you already compute CLIP embeddings.
- **Good at:** Almost free when CLIP embeddings already exist in your pipeline.
- **Weak at:** Needs the large CLIP encoder otherwise; unmaintained since 2023.
- **Research note (no link, unverified):** Mostly cited in dataset-curation work rather than app moderation.
- **Links:** [Repo](https://github.com/LAION-AI/CLIP-based-NSFW-Detector)
- **Popularity:** 474 GitHub stars

### Skin-colour thresholding with OpenCV

**classical-method** · by community · needs about 10 MB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: Apache-2.0 (OpenCV) · released unknown · superseded

- **What it does:** Pre-deep-learning approach: threshold skin-tone pixels in YCbCr/HSV, measure how much of the frame they cover and where, and flag high ratios.
- **Good at:** Runs anywhere in microseconds with no model file; a crude pre-filter before a classifier.
- **Weak at:** Heavy false positives on beaches, faces, wood and sepia; misses many skin tones and everything non-photographic.
- **Research note (no link, unverified):** Considered obsolete for moderation; only used as a cheap first-stage filter.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### yahoo/open_nsfw

**neural-model** · by Yahoo · about 25M params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2016-08 · superseded

- **What it does:** The original Caffe ResNet-50 NSFW scorer that started the open-source wave; archived since 2018.
- **Good at:** Historical baseline and the ancestor of most Keras/TF ports.
- **Weak at:** Caffe-only, unmaintained, trained on pre-2016 imagery.
- **Research note (no link, unverified):** Superseded by ports such as OpenNSFW2 and by the Hub transformer classifiers.
- **Links:** [Repo](https://github.com/yahoo/open_nsfw)
- **Popularity:** 6,020 GitHub stars · licence on record: BSD-2-Clause

## Where to watch

- huggingface.co image-classification search 'nsfw' sorted by recent
- notAI-tech/NudeNet releases
- Marqo, Freepik, viddexa and OwenElliott orgs on the Hub
- Google ShieldGemma and AIML-TUDA LlavaGuard
- GitHub topic nsfw-detection
