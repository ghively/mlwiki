# Vehicle make, model, colour and vehicle re-identification

*Family: [Vision](README.md) · 11 entries · maturity: mature · researched 2026-12-02*

Classifies a vehicle's colour, type, make and model, or matches the same vehicle across different camera views using appearance embeddings.

**Uses:** traffic and parking analytics; multi-camera vehicle tracking; fleet and gate logging; dataset curation for driving data; smart-city analytics

## State of play

Vehicle re-identification is dominated by academic baselines (FastReID, TransReID, CLIP-ReID, AI City Challenge winners) trained on VeRi-776, VehicleID and similar datasets; most were last updated 2021-2024 and need retraining on your cameras. Make and model recognition on the Hub is mostly small fine-tunes of ViT or ConvNeXt on Stanford Cars (US/EU models from about 2012) or a Kaggle car-models set. Colour and type are better served by tiny classifiers such as Intel's Open Model Zoo attribute models. Plate reading is a separate adjacent task with good open MIT-licensed tools.

## What's still missing

No maintained open model for modern make, model and year recognition across regions; the usable open data is Stanford Cars (2012) and small Kaggle sets. Vehicle ReID weights trained on fixed academic cameras do not transfer well without retraining.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BoxMOT (OSNet and CLIP-ReID tracker weights)](#boxmot-osnet-and-clip-reid-tracker-weights) | library | 1 GB | ≤16 GB | cpu, nvidia, apple | AGPL-3.0 | active |
| [CLIP zero-shot vehicle attributes](#clip-zero-shot-vehicle-attributes) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT (OpenAI CLIP code and weights) | maintained |
| [dima806 car models / car brands ViT classifiers](#dima806-car-models--car-brands-vit-classifiers) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [fast-alpr and fast-plate-ocr (adjacent: plate reading)](#fast-alpr-and-fast-plate-ocr-adjacent-plate-reading) | library | 0.2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [Open Model Zoo vehicle-attributes-recognition-barrier-0039 / 0042](#open-model-zoo-vehicle-attributes-recognition-barrier-0039--0042) | neural-model | 50 MB | ≤16 GB | cpu, npu, nvidia | Apache-2.0 (Open Model Zoo) | maintained |
| [SigLIP2 vehicle ReID community fine-tunes](#siglip2-vehicle-reid-community-fine-tunes) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (per Hub card) | active |
| [Stanford Cars fine-tunes (ConvNeXt / CLIP)](#stanford-cars-fine-tunes-convnext--clip) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | mixed or unstated; dataset is research-oriented | maintained |
| [AI City Challenge vehicle ReID solutions (DMT and Baidu entries)](#ai-city-challenge-vehicle-reid-solutions-dmt-and-baidu-entries) | neural-model | 2 GB | ≤16 GB | nvidia | MIT | stale |
| [CLIP-ReID](#clip-reid) | neural-model | 1 GB | ≤16 GB | nvidia | MIT | stale |
| [FastReID](#fastreid) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [TransReID](#transreid) | neural-model | 1 GB | ≤16 GB | nvidia | MIT | stale |

## Entries

### BoxMOT (OSNet and CLIP-ReID tracker weights)

**library** · by Mikel Brostrom · OSNet 2M to CLIP-ReID params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: AGPL-3.0 · released 2020 · active

- **What it does:** Pluggable multi-object tracking library whose appearance-based trackers (BoT-SORT, StrongSORT, DeepOCSORT) use ReID weights, so vehicles can be re-matched across frames or cameras.
- **Good at:** Easiest way to get appearance-aware tracking on top of YOLO detections.
- **Weak at:** ReID weights are person-oriented by default; cross-camera vehicle matching still needs vehicle-trained weights.
- **Research note (no link, unverified):** Used widely with Ultralytics YOLO detectors; the repository has thousands of stars and active pushes through late 2026.
- **Links:** [Repo](https://github.com/mikel-brostrom/boxmot)
- **Popularity:** 8,333 GitHub stars

### CLIP zero-shot vehicle attributes

**neural-model** · by OpenAI / OpenCLIP community · 150M-430M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (OpenAI CLIP code and weights) · released 2021 · maintained

- **What it does:** Scores crops of vehicles against text prompts such as a red pickup truck to give colour, type or approximate make without training.
- **Good at:** No labelling needed; flexible label sets; good for colours and body types.
- **Weak at:** Weak at exact model and year; sensitive to prompt wording.
- **Research note (no link, unverified):** Common practitioner shortcut when no vehicle dataset is available.
- **Links:** [Repo](https://github.com/openai/CLIP)
- **Popularity:** 34,690 GitHub stars · licence on record: MIT

### dima806 car models / car brands ViT classifiers

**neural-model** · by dima806 (community) · 86M (ViT-Base) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-11 · maintained

- **What it does:** ViT-Base fine-tunes that label an image with a car brand and model name (for example Acura ILX), trained on a Kaggle car-models dataset.
- **Good at:** A ready-made Hub model for quick make and model guessing.
- **Weak at:** Limited label set, mostly US-market models, no year, struggles with new or rare cars.
- **Research note (no link, unverified):** Low download counts; people usually fine-tune their own on a local fleet.
- **Links:** [Hugging Face](https://huggingface.co/dima806/car_models_image_detection)
- **Family** (as declared on Hugging Face): fine-tuned from [google/vit-base-patch16-224-in21k](https://huggingface.co/google/vit-base-patch16-224-in21k)
- **Popularity:** 3 Hugging Face likes · 339 recent downloads · licence on record: apache-2.0

### fast-alpr and fast-plate-ocr (adjacent: plate reading)

**library** · by ankandrew · small ONNX detector and OCR params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024 · active

- **What it does:** Fast ONNX license-plate detection plus OCR; often the cheapest way to identify the same vehicle when plates are visible.
- **Good at:** CPU-friendly plate reading with MIT licence.
- **Weak at:** Plate-format coverage depends on training data; privacy and legal limits on plate processing apply.
- **Research note (no link, unverified):** Active MIT-licensed project with frequent pushes; OpenALPR (AGPL-3.0) has had no push since 2024-01.
- **Links:** [Repo](https://github.com/ankandrew/fast-alpr)
- **Popularity:** 877 GitHub stars · licence on record: MIT

### Open Model Zoo vehicle-attributes-recognition-barrier-0039 / 0042

**neural-model** · by Intel · 0.63M params · needs about 50 MB of memory (estimate) · runs on cpu, npu, nvidia · licence: Apache-2.0 (Open Model Zoo) · released unknown · maintained

- **What it does:** Tiny classifier for the colour (white, gray, yellow, red, green, blue, black) and type (car, bus, truck, van) of a front-facing vehicle crop of at least 72 px wide.
- **Good at:** Extremely cheap colour and type tagging on CPU for gate and traffic cameras.
- **Weak at:** Front-facing only, seven colours, no make or model; yellow and gray are the weakest colours.
- **Research note (no link, unverified):** Still the standard small attribute model in OpenVINO-based traffic demos.
- **Links:** [Repo](https://github.com/openvinotoolkit/open_model_zoo)
- **Popularity:** 4,446 GitHub stars · licence on record: Apache-2.0

### SigLIP2 vehicle ReID community fine-tunes

**neural-model** · by occurra / apatc (community) · unknown (ONNX, 512-d embedding) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (per Hub card) · released 2026-08 · active

- **What it does:** ONNX vehicle re-identification embeddings built on SigLIP2 (and a CLIP-ReID ViT export) published by individual developers.
- **Good at:** Drop-in ONNX embeddings without the academic training stack.
- **Weak at:** Unknown training data, no documented evaluation, zero download history.
- **Research note (no link, unverified):** Too new for community feedback; shown to illustrate the shift from CNN ReID to foundation-model embeddings.
- **Links:** [Hugging Face](https://huggingface.co/occurra/vehicle_reid_siglip2_naflex_512d)
- **Popularity:** licence on record: apache-2.0

### Stanford Cars fine-tunes (ConvNeXt / CLIP)

**neural-model** · by community (anonauthors, tanganke) · ConvNeXt-Base 89M; CLIP ViT-B/32 88M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: mixed or unstated; dataset is research-oriented · released 2024 · maintained

- **What it does:** Checkpoints fine-tuned on the 196-class Stanford Cars dataset, mainly published as benchmarks for model merging and transfer.
- **Good at:** Fine-grained make-model-year classification for 2012-era vehicles.
- **Weak at:** Dated label set, dataset terms, not production grade.
- **Research note (no link, unverified):** Downloaded mostly by researchers; practical users report needing retraining on current cars.
- **Links:** [Hugging Face](https://huggingface.co/anonauthors/stanford_cars-ConvNeXt-base)
- **Popularity:** 22,153 recent downloads

### AI City Challenge vehicle ReID solutions (DMT and Baidu entries)

**neural-model** · by NVIDIA AI City Challenge winners (michuanhaohao, layumi) · ensemble of ResNet/ResNeXt/DenseNet params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2020 · stale

- **What it does:** First-place code for the 2020 and 2021 AI City Challenge vehicle ReID tracks with training tricks such as camera-aware losses and synthetic data.
- **Good at:** Reference for what works on cross-camera city vehicle matching.
- **Weak at:** Research competition code, old dependencies, no updates since 2021 and 2024.
- **Research note (no link, unverified):** Used as recipes more than as installed tools.
- **Links:** [Repo](https://github.com/michuanhaohao/AICITY2021_Track2_DMT)
- **Popularity:** 132 GitHub stars · licence on record: MIT

### CLIP-ReID

**neural-model** · by Li et al. (Syliz517) · CLIP ViT-B/16 or ResNet-50 params · needs about 1 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2022 · stale

- **What it does:** AAAI 2023 method that adapts CLIP for re-identification by learning text prompt tokens per identity, covering vehicle datasets.
- **Good at:** Uses language-image pretraining to do better with limited labels.
- **Weak at:** Research code unchanged since 2023-11.
- **Research note (no link, unverified):** Referenced as a CLIP-based baseline when comparing with TransReID.
- **Links:** [Repo](https://github.com/Syliz517/CLIP-ReID)
- **Popularity:** 535 GitHub stars · licence on record: MIT

### FastReID

**library** · by JD AI Research · ResNet/ResNeSt/ViT backbones params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2020 · stale

- **What it does:** Toolbox of re-identification methods covering person and vehicle (VeRi, VehicleID), with model zoo, training recipes and deployment export.
- **Good at:** Complete training and evaluation framework with ONNX, TensorRT and ncnn deployment support.
- **Weak at:** Last push 2024-07; configs are heavy; custom data needs training; many issues in Chinese.
- **What people say:** Issues are about memory growth in large training runs and bad distance separation after custom training, a sign that people use it as a trainer rather than a drop-in model.
- **Links:** [Repo](https://github.com/JDAI-CV/fast-reid)
- **Discussion:** [1](https://github.com/JDAI-CV/fast-reid/issues/217) · [2](https://github.com/JDAI-CV/fast-reid/issues/182)
- **Popularity:** 4,017 GitHub stars · licence on record: Apache-2.0

### TransReID

**neural-model** · by Alibaba DAMO / Zhejiang University · ViT-B scale (~86M) params · needs about 1 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2021 · stale

- **What it does:** ICCV 2021 ViT-based re-identification with jigsaw patch and side-information embeddings, with checkpoints for VeRi-776 and VehicleID.
- **Good at:** Strong transformer baseline for vehicle and person ReID.
- **Weak at:** Resolution and positional-embedding mismatches when changing input size; last push 2024-06.
- **What people say:** Issues are positional-embedding size errors and difficulty reproducing the VehicleID numbers.
- **Links:** [Repo](https://github.com/damo-cv/TransReID)
- **Discussion:** [1](https://github.com/damo-cv/TransReID/issues/29) · [2](https://github.com/damo-cv/TransReID/issues/57)
- **Popularity:** 1,072 GitHub stars · licence on record: MIT

## Where to watch

- JDAI-CV/fast-reid and damo-cv/TransReID
- AI City Challenge (NVIDIA) workshop
- openvinotoolkit/open_model_zoo
- mikel-brostrom/boxmot
- r/computervision
- Frigate and Home Assistant communities for local plate and vehicle detection
