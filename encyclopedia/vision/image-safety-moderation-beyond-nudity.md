# Image safety moderation beyond nudity

*Family: [Vision](README.md) · 11 entries · maturity: moving-fast · researched 2026-12-02*

Classifies an image against a safety policy (violence, gore, weapons, self-harm, hate, dangerous content, not just nudity) so that it can be blocked, flagged or sent to review.

**Uses:** upload filtering for community platforms; guardrails on image-generation outputs; input filters for vision-language assistants; dataset curation; parental-control and school filtering

## State of play

Open nudity detectors are plentiful and cheap (Falconsai, Marqo, Freepik). Policy-following multimodal guards are the new layer: Google's ShieldGemma 2 (4B, Gemma-based, checks sexually explicit, dangerous and violence/gore policies), AIML-TUDA's LlavaGuard (0.5B and 7B, with a nine-category taxonomy including self-harm, weapons and animal cruelty plus a written rationale), and Meta's Llama Guard 3 Vision and Llama Guard 4 (text plus images). Small image-only classifiers that add a gore class (OwenElliott's image-safety-classifier family at 3.5-28M parameters) fill the cheap tier. Binary violence and weapon detectors on the Hub are community fine-tunes of unknown robustness. Open guard models are sensitive to the policy text and to image-model quirks, and self-harm imagery has almost no open dedicated detector.

## What's still missing

No open dedicated model for self-harm imagery and few for weapons beyond small community YOLO fine-tunes; open guards are all general VLMs or small classifiers with policy sensitivity. No independent, shared evaluation set that open guard builders agree on.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Community weapon detectors (YOLO and DETR fine-tunes)](#community-weapon-detectors-yolo-and-detr-fine-tunes) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia | varies (often MIT or AGPL via Ultralytics) | active |
| [General local VLM as a policy judge (Gemma 3, Qwen-VL, etc.)](#general-local-vlm-as-a-policy-judge-gemma-3-qwen-vl-etc) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu | varies by model (Gemma terms, Apache-2.0 for Qwen) | active |
| [image-safety-classifier xs / s / m / l](#image-safety-classifier-xs--s--m--l) | neural-model | 50 MB | ≤16 GB | cpu, apple, nvidia, phone | MIT | active |
| [Intel fight-and-violence-detection and fire-and-smoke-detection (Qwen3.5-2B VLM recipes)](#intel-fight-and-violence-detection-and-fire-and-smoke-detection-qwen35-2b-vlm-recipes) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, npu | MIT (base model Apache-2.0) | active |
| [Llama Guard 4 12B](#llama-guard-4-12b) | neural-model | 9 GB | ≤16 GB | nvidia, apple | Llama community licence (gated, custom) | active |
| [LlavaGuard v1.2 0.5B](#llavaguard-v12-05b) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | not stated on the model card (repository Apache-2.0) | maintained |
| [LlavaGuard v1.2 7B (OV)](#llavaguard-v12-7b-ov) | neural-model | 6 GB | ≤16 GB | nvidia, apple | not stated on the model card (repository Apache-2.0) | maintained |
| [NSFW image classifiers (Falconsai, Marqo, Freepik)](#nsfw-image-classifiers-falconsai-marqo-freepik) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 (Falconsai, Marqo); MIT (Freepik) | maintained |
| [ShieldGemma 2](#shieldgemma-2) | neural-model | 9 GB | ≤16 GB | nvidia, apple, cpu | Gemma terms of use (gated, manual approval) | maintained |
| [vit-base-violence-detection](#vit-base-violence-detection) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | maintained |
| [Llama Guard 3 11B Vision](#llama-guard-3-11b-vision) | neural-model | 8 GB | ≤16 GB | nvidia, apple | Llama 3.2 community licence (gated) | superseded |

## Entries

### Community weapon detectors (YOLO and DETR fine-tunes)

**neural-model** · by community · 1M to 40M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: varies (often MIT or AGPL via Ultralytics) · released 2026 · active

- **What it does:** Object detectors for guns and knives published by individuals on the Hub, such as Weapon_Detection.
- **Good at:** Object-level localisation of firearms in CCTV-style images.
- **Weak at:** Trained on small datasets with high false-alarm risk; no benchmarking; AGPL when based on Ultralytics.
- **Research note (no link, unverified):** Low downloads; most practitioners fine-tune their own on local data.
- **Links:** [Hugging Face](https://huggingface.co/akhil0238/Weapon_Detection)
- **Family** (as declared on Hugging Face): fine-tuned from [Ultralytics YOLO11 / YOLOv8 nano](../tiny-tinyml-on-device/tiny-object-detection-cpu-npu.md#ultralytics-yolo11--yolov8-nano)
- **Popularity:** 1 Hugging Face likes · 188 recent downloads · licence on record: mit
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It should not be used for deployment in real-world security applications without further extensive validation.” [source](https://huggingface.co/akhil0238/Weapon_Detection)

### General local VLM as a policy judge (Gemma 3, Qwen-VL, etc.)

**neural-model** · by community · 2B to 12B params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: varies by model (Gemma terms, Apache-2.0 for Qwen) · released 2025 · active

- **What it does:** Prompting an ordinary open vision-language model with a written policy and asking it to rate an image, as a flexible alternative to a purpose-trained guard.
- **Good at:** Custom policies with no training; can explain the decision.
- **Weak at:** Less calibrated than purpose-built guards; vulnerable to prompt wording and jailbreaking; heavier at inference.
- **Research note (no link, unverified):** Practitioners often start here, then move to ShieldGemma 2 or LlavaGuard for consistency.
- **Links:** [Home](https://huggingface.co/google/shieldgemma-2-4b-it)
- **Popularity:** 198 Hugging Face likes · 12,356 recent downloads · licence on record: gemma

### image-safety-classifier xs / s / m / l

**neural-model** · by Owen Elliott (community) · 3.5M, 6.1M, 12.1M, 28.5M (SwiftFormer) params · needs about 50 MB of memory (estimate) · runs on cpu, apple, nvidia, phone · licence: MIT · released 2025 · active

- **What it does:** Four sizes of SwiftFormer image classifier with three labels: NSFW, NSFL (gore) and SFW, trained on about 320k web images including drawings, AI images and memes; CoreML and ONNX builds exist.
- **Good at:** Extremely cheap first-pass filter that includes a gore class, which most NSFW detectors lack.
- **Weak at:** Trained on a proprietary dataset; no weapon, self-harm or hate categories; author warns NSFW content is subjective.
- **What people say:** Small but growing use (hundreds of downloads each); a user asked for clarification of MIT licence terms for commercial redistribution.
- **Links:** [Hugging Face](https://huggingface.co/OwenElliott/image-safety-classifier-s)
- **Family** (as declared on Hugging Face): quantized from [timm/swiftformer_s.dist_in1k](https://huggingface.co/timm/swiftformer_s.dist_in1k)
- **Discussion:** [1](https://huggingface.co/OwenElliott/image-safety-classifier-s/discussions/1)
- **Popularity:** 6 Hugging Face likes · 921 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “OwenElliott/image-safety-classifier-s is a lightweight image classification model designed to categorise images as either NSFW, NSFL, or SFW.” [source](https://huggingface.co/OwenElliott/image-safety-classifier-s)

### Intel fight-and-violence-detection and fire-and-smoke-detection (Qwen3.5-2B VLM recipes)

**neural-model** · by Intel · 2B (INT4) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: MIT (base model Apache-2.0) · released 2026-08 · active

- **What it does:** OpenVINO INT4 builds of Qwen3.5-2B packaged as natural-language alert detectors for violence and fighting (and a sibling for fire and smoke), run through DL Streamer on CPU or Intel GPU.
- **Good at:** Prompt-defined classes on Intel hardware without training a detector.
- **Weak at:** General VLM rather than a tuned safety model; Intel hardware oriented; no documented accuracy for policy edge cases.
- **Research note (no link, unverified):** Too new for community feedback.
- **Links:** [Hugging Face](https://huggingface.co/Intel/fight-and-violence-detection)
- **Popularity:** 1 Hugging Face likes · 121 recent downloads · licence on record: mit

### Llama Guard 4 12B

**neural-model** · by Meta · 12B params · needs about 9 GB of memory (estimate) · runs on nvidia, apple · licence: Llama community licence (gated, custom) · released 2025-04 · active

- **What it does:** Multimodal safety classifier for prompts and responses containing text and multiple images, using the MLCommons hazard taxonomy.
- **Good at:** Broad hazard taxonomy and text plus image moderation in one model; quantized w4a16 builds exist.
- **Weak at:** 12B, so fits 16 GB only quantized; gated custom licence; general hazard policy rather than image-only classes.
- **Research note (no link, unverified):** Large download count (about 168k) suggests wide use as a default guard model; community GGUF and w4a16 builds are used to fit smaller GPUs.
- **Links:** [Hugging Face](https://huggingface.co/meta-llama/Llama-Guard-4-12B)
- **Popularity:** 141 Hugging Face likes · 169,163 recent downloads · licence on record: other

### LlavaGuard v1.2 0.5B

**neural-model** · by AIML-TUDA (TU Darmstadt) · 0.9B (0.5B LLaVA-OneVision) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: not stated on the model card (repository Apache-2.0) · released 2024-11 · maintained

- **What it does:** Tiny vision-language safety model that rates an image Safe or Unsafe against a nine-category taxonomy (hate, violence, sexual content, nudity, criminal planning, weapons and substance abuse, self-harm, animal cruelty, disasters) and writes a JSON rationale.
- **Good at:** Smallest open guard with rationale output and customizable policy; a 1.8 GB download.
- **Weak at:** Smaller models are less reliable on subtle cases; only inference through Hugging Face transformers is supported; no tuning support.
- **What people say:** Little forum discussion; the 7B sibling has more traction.
- **Links:** [Hugging Face](https://huggingface.co/AIML-TUDA/LlavaGuard-v1.2-0.5B-OV-hf) · [Repo](https://github.com/ml-research/LlavaGuard)
- **Family** (as declared on Hugging Face): fine-tuned from [lmms-lab/llava-onevision-qwen2-0.5b-ov](https://huggingface.co/lmms-lab/llava-onevision-qwen2-0.5b-ov)
- **Discussion:** [1](https://github.com/ml-research/LlavaGuard/issues/9)
- **Popularity:** 74 GitHub stars · 4 Hugging Face likes · 837 recent downloads · licence on record: Apache-2.0

### LlavaGuard v1.2 7B (OV)

**neural-model** · by AIML-TUDA (TU Darmstadt) · 8B (llava-onevision-qwen2-7b) params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: not stated on the model card (repository Apache-2.0) · released 2024-11 · maintained

- **What it does:** Image safety classifier built on LLaVA-OneVision 7B with the same nine-category taxonomy and JSON output.
- **Good at:** Richer judgement and rationales than the 0.5B model; handles custom policies in the prompt.
- **Weak at:** fp16 weights are 16 GB so a 16 GB GPU needs quantization (footprint is an estimate for 4-bit); 7B-OV is distributed only as Hugging Face transformers.
- **What people say:** Around seventeen thousand downloads; a licence question on the repository was answered by adding a LICENSE file.
- **Links:** [Hugging Face](https://huggingface.co/AIML-TUDA/LlavaGuard-v1.2-7B-OV-hf) · [Repo](https://github.com/ml-research/LlavaGuard)
- **Family** (as declared on Hugging Face): fine-tuned from [lmms-lab/llava-onevision-qwen2-7b-ov](https://huggingface.co/lmms-lab/llava-onevision-qwen2-7b-ov)
- **Discussion:** [1](https://github.com/ml-research/LlavaGuard/issues/9)
- **Popularity:** 74 GitHub stars · 6 Hugging Face likes · 17,254 recent downloads · licence on record: Apache-2.0

### NSFW image classifiers (Falconsai, Marqo, Freepik)

**neural-model** · by Falconsai / Marqo / Freepik · 5.6M (Marqo, 384 px) to 86M (ViT-B, EVA) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 (Falconsai, Marqo); MIT (Freepik) · released 2023 · maintained

- **What it does:** Nudity and sexually explicit content classifiers, listed here as the baseline tier that safety models extend beyond.
- **Good at:** Fast single-label NSFW filtering; Falconsai has well over a million downloads.
- **Weak at:** Nudity only; no violence, gore, weapons or self-harm.
- **What people say:** One commenter who tried every NSFW image classifier on Hugging Face or GitHub found high false positives on benign close-ups of hands with painted nails and high false negatives on artistic nude photos, and combining several with gradient boosting barely helped. Another notes that a crude image classifier used for Tumblr enforcement removed a lot of non-pornographic content.
- **Links:** [Hugging Face](https://huggingface.co/Falconsai/nsfw_image_detection)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43346424) · [2](https://news.ycombinator.com/item?id=40385934)
- **Popularity:** 1,197 Hugging Face likes · 1,432,794 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46668475)

### ShieldGemma 2

**neural-model** · by Google DeepMind · 4B params · needs about 9 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Gemma terms of use (gated, manual approval) · released 2025-03 · maintained

- **What it does:** Gemma 3 4B based image safety classifier that outputs Yes/No token probabilities for three policies: sexually explicit, dangerous content, and violence/gore. Works on user images and on generated images.
- **Good at:** A policy-following guard small enough for a single consumer GPU; usable on both input and output images.
- **Weak at:** Very sensitive to the policy wording; limited benchmarks; the bf16 checkpoint is 8.6 GB; community GGUF conversions exist but are unofficial; reports of non-reproducible outputs from missing tied weights in transformers.
- **What people say:** Hub discussions report non-deterministic outputs traced to untied lm_head weights in the transformers wrapper (a fix PR was opened) and low accuracy on a custom dataset; a Google reply says the lm_head warning is expected when loading into the classification head. Users also ask how to add context via the prompt and how to fine-tune.
- **Links:** [Hugging Face](https://huggingface.co/google/shieldgemma-2-4b-it) · [Home](https://gemma.ai/models/shieldgemma/model-card-v2/)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-3-4b-pt](https://huggingface.co/google/gemma-3-4b-pt)
- **Discussion:** [1](https://huggingface.co/google/shieldgemma-2-4b-it/discussions/8) · [2](https://huggingface.co/google/shieldgemma-2-4b-it/discussions/10)
- **Popularity:** 198 Hugging Face likes · 12,356 recent downloads · licence on record: gemma

### vit-base-violence-detection

**neural-model** · by jaranohaal (community) · 86M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2024 · maintained

- **What it does:** ViT-Base image classifier fine-tuned for violent versus non-violent scenes, with an ONNX build.
- **Good at:** Simple binary violence flag that runs on CPU.
- **Weak at:** Binary only; unknown training data and real-world robustness; no gore or weapon classes.
- **Research note (no link, unverified):** Under a thousand downloads; reflects how few dedicated violence image classifiers exist.
- **Links:** [Hugging Face](https://huggingface.co/jaranohaal/vit-base-violence-detection)
- **Popularity:** 10 Hugging Face likes · 895 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This is a Vision Transformer (ViT) model fine-tuned for violence detection.” “The model is based on google/vit-base-patch16-224-in21k and has been trained on the Real Life Violence Situations dataset from Kaggle to classify images into violent or non-violent categories.” [source](https://huggingface.co/jaranohaal/vit-base-violence-detection)

### Llama Guard 3 11B Vision

**neural-model** · by Meta · 10.7B params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: Llama 3.2 community licence (gated) · released 2024-09 · superseded

- **What it does:** Earlier Meta multimodal guard (text with one image) built on Llama 3.2 Vision.
- **Good at:** Moderate hazard classification for image-plus-prompt pairs; GGUF community builds exist.
- **Weak at:** Superseded by Llama Guard 4; supports one image only.
- **Research note (no link, unverified):** Low recent downloads show migration to Llama Guard 4.
- **Links:** [Hugging Face](https://huggingface.co/meta-llama/Llama-Guard-3-11B-Vision)
- **Popularity:** 77 Hugging Face likes · 1,319 recent downloads · licence on record: llama3.2

## Where to watch

- google on Hugging Face (shieldgemma-2)
- AIML-TUDA and ml-research/LlavaGuard
- meta-llama Llama Guard releases
- MLCommons AILuminate hazard taxonomy
- r/LocalLLaMA for GGUF guard-model threads
- Trust and Safety professional forums (TSPA)
