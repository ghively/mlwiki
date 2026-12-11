# Meal photo calorie estimation

*Family: [Long-tail domains](README.md) · 12 entries · maturity: early · researched 2026-12-02*

Estimates the foods, portion size and calories or macros of a meal from a photo.

**Uses:** Quick food log from a plate photo; Rough kcal check in a self-hosted tracker; Research on portion estimation with depth

## State of play

Almost all open models train on the Nutrition5k cafeteria dataset (Google, CC-BY, archived April 2026), which is why they work best on single plated dishes shot from above and under-predict big plates over roughly 500 kcal. Compact regressors (CalorieCLIP, CalorieK, calorie-lens) are small enough for a phone or browser; calorie-lens adds per-ingredient grams plus a nutrition lookup. Offline apps (NutriLens PWA, CalBro on iOS) combine a food classifier, a plate or depth cue for portion, and USDA tables. Hidden oils, sauces and mixed dishes cannot be seen, and all authors disclaim medical use. Cloud trackers are excluded here; general small VLMs (Qwen3-VL, Gemma 4) can also be prompted but have no food-specific validation.

## What's still missing

No open model validated on home-cooked, restaurant or non-Western meals; no good open treatment of hidden fat and sauces; no independent benchmark outside Nutrition5k.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CalBro (DPF-Nutrition on Core ML)](#calbro-dpf-nutrition-on-core-ml) | neural-model | ? | ? | apple, phone | MIT | active |
| [calorie-lens](#calorie-lens) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT (DINOv2 backbone Apache-2.0; data CC BY 4.0 and public domain) | active |
| [CalorieCLIP](#calorieclip) | neural-model | 0.4 GB | ≤16 GB | cpu, apple, nvidia | MIT | maintained |
| [CalorieK](#caloriek) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [Food-101 classifiers (Swin, SigLIP2, MobileNet)](#food-101-classifiers-swin-siglip2-mobilenet) | neural-model | 0.4 GB | ≤16 GB | cpu, browser, phone | Apache-2.0 for Food-101-93M (SigLIP2-base) | maintained |
| [NutriLens (browser PWA)](#nutrilens-browser-pwa) | tool-app | 0.5 GB | ≤16 GB | browser, cpu, phone | MIT code; models Apache-2.0, Apple AML, MIT/Apache-2.0; data ODbL and public domain | active |
| [Nutrition5k fine-tunes (RGB and RGB-D)](#nutrition5k-fine-tunes-rgb-and-rgb-d) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | MIT (AIJonas) | maintained |
| [Portion-from-depth and USDA lookup](#portion-from-depth-and-usda-lookup) | classical-method | 0.2 GB | ≤16 GB | cpu, phone | n/a (data USDA FoodData Central is public domain) | maintained |
| [Qwen3-VL-30B-A3B-Instruct (Q4_K_M)](#qwen3-vl-30b-a3b-instruct-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3-VL-32B-Instruct (Q4_K_M)](#qwen3-vl-32b-instruct-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Small VLMs prompted for meals (Qwen3-VL-4B, Gemma 4 E4B)](#small-vlms-prompted-for-meals-qwen3-vl-4b-gemma-4-e4b) | neural-model | 4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [yolo11l-food-segmentation](#yolo11l-food-segmentation) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 on the card (Ultralytics code is AGPL-3.0) | maintained |

## Entries

### CalBro (DPF-Nutrition on Core ML)

**neural-model** · by T0MYYY · Depth Anything V2 plus DPF-Nutrition params · memory need unknown · runs on apple, phone · licence: MIT · released 2026-05 · active

- **What it does:** iPhone app that estimates calories and macros from one overhead photo fully on-device: monocular depth is predicted, then RGB and depth are fused by the DPF-Nutrition regressor.
- **Good at:** Depth-sensor-free portion cue on a phone; reproduces both Nutrition5k and DPF-Nutrition in a companion repo
- **Weak at:** Author calls it an uncalibrated research prototype whose numbers have no reference value; iOS 27 only
- **Research note (no link, unverified):** Three stars; the README itself warns against dietary use.
- **Links:** [Repo](https://github.com/T0MYYY/calbro) · [Paper](https://arxiv.org/abs/2310.11702)
- **Popularity:** 3 GitHub stars · licence on record: MIT

### calorie-lens

**neural-model** · by shalev396 · 94.6M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (DINOv2 backbone Apache-2.0; data CC BY 4.0 and public domain) · released 2026-10 · active

- **What it does:** Two-stage model: a DINOv2-B image backbone with 253 ingredient queries predicts presence and grams per ingredient plus plate totals, then a frozen per-gram table and a small NutriText transformer return kcal and macros for each ingredient. An ONNX build exists.
- **Good at:** Per-ingredient breakdown that sums to the plate total; works for any food name through the lookup
- **Weak at:** Ingredient lists are unreliable on photos unlike Nutrition5k; hidden oils and sauces are guesses; plates over about 600 kcal are underestimated; weight is uncertain unless you pass total grams
- **Research note (no link, unverified):** Very high download count on the Hub; the card is unusually candid about limits.
- **Links:** [Hugging Face](https://huggingface.co/shalev396/calorie-lens) · [Home](https://huggingface.co/addisonbk/calorie-lens-onnx)
- **Popularity:** 2 Hugging Face likes · 350,150 recent downloads · licence on record: mit

### CalorieCLIP

**neural-model** · by jc-builds · ~90M (CLIP ViT-B/32 plus regression head) params · needs about 0.4 GB of memory (estimate) · runs on cpu, apple, nvidia · licence: MIT · released 2026-03 · maintained

- **What it does:** CLIP ViT-B/32 with the last two blocks fine-tuned and a four-layer head that outputs one calorie number from a 224 by 224 photo; ONNX conversions exist.
- **Good at:** Fast (card says under 50 ms on an M1) single-number estimate
- **Weak at:** Trained on cafeteria food plus a Food-101 subset, so home-cooked and restaurant meals are less accurate; single dish only
- **Research note (no link, unverified):** The card compares itself with cloud VLMs on its own test set and claims a lower error.
- **Links:** [Hugging Face](https://huggingface.co/jc-builds/CalorieCLIP)
- **Popularity:** 20 Hugging Face likes · 60 recent downloads · licence on record: mit

### CalorieK

**neural-model** · by Dralkh · 93.7M (SigLIP2-base plus MLP) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2026-07 · maintained

- **What it does:** SigLIP2-based regressor outputting kcal, mass, protein, carbs and fat plus a calibrated 90% interval from one side-angle photo.
- **Good at:** Gives an uncertainty band, and the card publishes an out-of-distribution test showing error grows a lot
- **Weak at:** Trained on side-angle single plates from about 1,250 dishes; under-predicts dishes above roughly 500 kcal; untested on packaged food and drinks
- **Research note (no link, unverified):** The card itself tells users to rely on the interval, not the point estimate.
- **Links:** [Hugging Face](https://huggingface.co/Dralkh/CalorieK)
- **Family** (as declared on Hugging Face): fine-tuned from [SigLIP 2 (as a pet-breed backbone or zero-shot classifier)](../long-tail-domains/pet-breed-and-animal-pose.md#siglip-2-as-a-pet-breed-backbone-or-zero-shot-classifier)
- **Popularity:** 61 recent downloads · licence on record: mit

### Food-101 classifiers (Swin, SigLIP2, MobileNet)

**neural-model** · by various · from MobileNetV2 (small) to Swin/SigLIP2 (~93M) params · needs about 0.4 GB of memory (estimate) · runs on cpu, browser, phone · licence: Apache-2.0 for Food-101-93M (SigLIP2-base) · released 2022 · maintained

- **What it does:** Image classifiers over 101 food classes that name the dish; used as the first stage in calorie pipelines. Food-101-93M (SigLIP2) and an ONNX Swin build are available.
- **Good at:** Cheap dish naming and non-food rejection
- **Weak at:** 101 Western-leaning classes; no portion size
- **Research note (no link, unverified):** Used as the recognition stage in apps such as NutriLens.
- **Links:** [Hugging Face](https://huggingface.co/prithivMLmods/Food-101-93M) · [Home](https://huggingface.co/onnx-community/swin-finetuned-food101-ONNX)
- **Family** (as declared on Hugging Face): fine-tuned from [SigLIP 2 (as a pet-breed backbone or zero-shot classifier)](../long-tail-domains/pet-breed-and-animal-pose.md#siglip-2-as-a-pet-breed-backbone-or-zero-shot-classifier)
- **Popularity:** 16 Hugging Face likes · 186 recent downloads · licence on record: apache-2.0

### NutriLens (browser PWA)

**tool-app** · by thejusdutt · Swin-Base Food-101 plus MobileCLIP-S2 plus SlimSAM params · needs about 0.5 GB of memory (estimate) · runs on browser, cpu, phone · licence: MIT code; models Apache-2.0, Apple AML, MIT/Apache-2.0; data ODbL and public domain · released 2026-09 · active

- **What it does:** Fully offline progressive web app: classifies the main dish, estimates portion from a plate ellipse and typical serving, and looks up USDA values; adds a barcode table of about 134k products.
- **Good at:** Nothing leaves the device; installable on a phone; tests assert no network calls after install
- **Weak at:** About 230 MB model download; multi-dish plates need manual adds; invented dishes appear; US barcode coverage is thin
- **Research note (no link, unverified):** The README publishes an honest small self-benchmark and notes invented dishes and weak multi-item plates.
- **Links:** [Repo](https://github.com/thejusdutt/nutrilens)
- **Popularity:** 1 GitHub stars

### Nutrition5k fine-tunes (RGB and RGB-D)

**neural-model** · by AIJonas and others · DeiT-small, EfficientNetV2-B0, small CNNs params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (AIJonas) · released 2026-03 · maintained

- **What it does:** Small research re-implementations of the Nutrition5k baselines, predicting carbs or other macros from RGB, or RGB plus depth.
- **Good at:** Transparent baselines for experiments
- **Weak at:** Low adoption; research quality
- **Links:** [Hugging Face](https://huggingface.co/AIJonas/nutrition5k-deit-small-rgb-carb-stage2) · [Repo](https://github.com/google-research-datasets/Nutrition5k)
- **Popularity:** 422 GitHub stars · 1 Hugging Face likes · 25 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/google-research-datasets/Nutrition5k/issues/7)

### Portion-from-depth and USDA lookup

**classical-method** · by community · needs about 0.2 GB of memory (estimate) · runs on cpu, phone · licence: n/a (data USDA FoodData Central is public domain) · released unknown · maintained

- **What it does:** Classic pipeline: segment the plate or item, estimate area or depth-based volume, multiply by a density and a per-100 g nutrition table. Used in several student and app projects.
- **Good at:** Transparent and tunable; no end-to-end training needed
- **Weak at:** Needs a scale reference or depth cue; breaks on mixed dishes
- **Research note (no link, unverified):** NutriLens combines it with a plate-ellipse detector; many early GitHub projects (2017-2021) use it.
- **Links:** [Repo](https://github.com/thejusdutt/nutrilens)
- **Popularity:** 1 GitHub stars

### Qwen3-VL-30B-A3B-Instruct (Q4_K_M)

**neural-model** · by Alibaba Qwen · 30B (3B active) params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** MoE vision-language model; 18.6 GB Q4_K_M file.
- **Good at:** Faster image understanding than the dense 32B.
- **Weak at:** Less accurate than the dense 32B on fine detail.
- **What people say:** One commenter reports very accurate bounding-box grounding from this model, noting that its coordinates come back normalised to a 0 to 1000 range rather than pixels. Another says that under llama.cpp, on their machine, it runs about 1.5 times faster than a comparable setup.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-VL-30B-A3B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-VL-30B-A3B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46130801) · [2](https://news.ycombinator.com/item?id=46008969)
- **Popularity:** 123 Hugging Face likes · 37,886 recent downloads · licence on record: apache-2.0

### Qwen3-VL-32B-Instruct (Q4_K_M)

**neural-model** · by Alibaba Qwen · 32B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Dense vision-language model; 19.8 GB Q4_K_M file (vision projector extra).
- **Good at:** Reading photos, labels, tables and documents; structured output.
- **Weak at:** Heavy for 32 GB once image tokens are added.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-VL-32B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-VL-32B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct)
- **Popularity:** 31 Hugging Face likes · 28,606 recent downloads · licence on record: apache-2.0

### Small VLMs prompted for meals (Qwen3-VL-4B, Gemma 4 E4B)

**neural-model** · by Qwen / Google · 4B / E4B params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** General vision-language models that can describe a plate and guess portions when prompted; one hobby fine-tune of Qwen3-VL-4B on Nutrition5k exists.
- **Good at:** Naming mixed dishes and cuisines outside Food-101
- **Weak at:** No food-specific validation; numbers are guesses; hidden ingredients invisible
- **Research note (no link, unverified):** The calorie-lens and CalorieCLIP cards both position task-specific regressors against VLMs.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct) · [Home](https://huggingface.co/google/gemma-4-E4B-it)
- **Family** (as declared on Hugging Face): others here built on it: [LightNav-0](../robotics-games-simulation/robot-vision-language-action-policies.md#lightnav-0), [TimeLens2 (4B)](../vision/video-moment-retrieval-and-highlight-detection.md#timelens2-4b), [Ops-ColQwen3-4B](../retrieval-embeddings/visual-document-retrieval.md#ops-colqwen3-4b), [Tomoro ColQwen3 Embed 4B](../retrieval-embeddings/visual-document-retrieval.md#tomoro-colqwen3-embed-4b)
- **Popularity:** 535 Hugging Face likes · 1,456,342 recent downloads · licence on record: apache-2.0

### yolo11l-food-segmentation

**neural-model** · by arunapb · YOLO11-large segmentation params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 on the card (Ultralytics code is AGPL-3.0) · released 2026-05 · maintained

- **What it does:** Instance segmentation of food items on a plate, a building block for area or volume based portion estimation.
- **Good at:** Gives masks per item instead of one label
- **Weak at:** Licence stack is mixed; little documentation
- **Research note (no link, unverified):** About 450 downloads.
- **Links:** [Hugging Face](https://huggingface.co/arunapb/yolo11l-food-segmentation)
- **Popularity:** 1 Hugging Face likes · 304 recent downloads · licence on record: apache-2.0

## Where to watch

- huggingface.co tag nutrition5k and calorie
- github.com/google-research-datasets/Nutrition5k (archived)
- arxiv DPF-Nutrition and follow-ups
- r/loseit and r/LocalLLaMA (not searched)
