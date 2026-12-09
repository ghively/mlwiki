# Aesthetic scoring and photo culling

*Family: [Vision](README.md) · 16 entries · maturity: moving-fast · researched 2026-12-02*

Predicts how good a photo looks and finds blurry, blinking or duplicate shots so you can keep the best.

**Uses:** Culling wedding, sports or wildlife shoots; Filtering image datasets before training; Choosing the best frame in a burst; Ranking generated images

## State of play

Open aesthetic scoring still leans on the LAION CLIP+MLP predictors, trained to predict average human liking and criticised for taste bias; a 2026 audit paper found the LAION predictor rates artists' and photographers' images highly and skews by subject descriptions. For serious culling, projects combine learned scores (TOPIQ, CLIP heads, VLM critique) with classical signals (sharpness, exposure, eye state, perceptual-hash duplicates). Licences are a trap: pyiqa and TOPIQ are non-commercial, aesthetic-predictor-v2.5 is AGPL, and Facet exposes a commercial mode with permissive replacements. New VLM-based scorers (Q-Align lineage, Q-ReAlign) appeared in 2026. Culling apps like Facet and SuperPicky are single-developer projects, so treat their claims as unverified. Older Google-era models (MUSIQ, NIMA) and classical BRISQUE/NIQE are still the cheap CPU baseline, mostly reached through pyiqa, whose non-commercial licence matters.

## What's still missing

A permissively licensed, photography-trained (not AVA or stock-art) aesthetic and technical-quality model that runs under 4 GB; today's strong scorers are non-commercial or VLM-scale.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Aesthetic Predictor V2.5](#aesthetic-predictor-v25) | neural-model | 2 GB | ≤16 GB | nvidia | AGPL-3.0 | maintained |
| [BRISQUE and NIQE (classical no-reference quality)](#brisque-and-niqe-classical-no-reference-quality) | classical-method | 10 MB | ≤16 GB | cpu, browser | methods; implementations in pyiqa (non-commercial) and OpenCV contrib (Apache-2.0) | maintained |
| [Classic sharpness and exposure metrics (Laplacian variance, Tenengrad, histograms)](#classic-sharpness-and-exposure-metrics-laplacian-variance-tenengrad-histograms) | classical-method | 10 MB | ≤16 GB | cpu, phone, browser, mcu | n/a (OpenCV Apache-2.0) | maintained |
| [CLIP ViT-B/32 aesthetic predictor (LiteRT)](#clip-vit-b32-aesthetic-predictor-litert) | neural-model | 0.2 GB | ≤16 GB | phone, cpu, browser | MIT | active |
| [Facet](#facet) | tool-app | 4 GB | ≤16 GB | nvidia, apple, cpu | MIT code; some default models non-commercial (commercial mode swaps them) | active |
| [imagededup](#imagededup) | library | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [ImageReward](#imagereward) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [LAION aesthetic predictor (v1 linear and improved MLP v2)](#laion-aesthetic-predictor-v1-linear-and-improved-mlp-v2) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | Apache-2.0 (improved predictor); MIT (v1 repo) | maintained |
| [PhotoCull (browser, classical)](#photocull-browser-classical) | tool-app | 0.1 GB | ≤16 GB | browser, cpu | MIT (per project page) | active |
| [PixCull](#pixcull) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT (per PyPI listing; not independently checked) | active |
| [pyiqa (IQA-PyTorch) metrics, including TOPIQ](#pyiqa-iqa-pytorch-metrics-including-topiq) | library | 1 GB | ≤16 GB | nvidia, cpu, apple | PolyForm Noncommercial 1.0.0 plus NTU S-Lab licence for some components (README); weights CC BY-NC-SA 4.0 per Facet | active |
| [Q-ReAlign](#q-realign) | neural-model | 2 GB | ≤16 GB | nvidia, apple | MIT code and Apache-2.0 weights per Facet licence table | active |
| [SuperPicky](#superpicky) | tool-app | 2 GB | ≤16 GB | apple, nvidia, cpu | GPL-3.0 or AGPL-3.0 (page says both); BirdTrace weights CC BY-NC 4.0 | active |
| [cafe_aesthetic](#cafe_aesthetic) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | AGPL-3.0 | stale |
| [MUSIQ](#musiq) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | not shown on the directory page; google-research repo, verify before commercial use | stale |
| [Q-Align / OneAlign](#q-align--onealign) | neural-model | 8 GB | ≤16 GB | nvidia, apple | S-Lab licence (see repo; treat as non-commercial) | superseded |

## Entries

### Aesthetic Predictor V2.5

**neural-model** · by discus0434 · SigLIP-based head params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: AGPL-3.0 · released 2024 · maintained

- **What it does:** SigLIP-based predictor scoring 1 to 10, extended to illustrations; ComfyUI node and an ONNX port exist.
- **Good at:** Covers anime/illustration better than v1; ONNX variant.
- **Weak at:** AGPL; the example assumes CUDA; Facet deprecates it.
- **What people say:** Facet lists it as deprecated and off by default, noting AGPL code and unstated weight terms.
- **Links:** [Hugging Face](https://huggingface.co/fsw/aesthetic-predictor-v2-5_onnx) · [Repo](https://github.com/discus0434/aesthetic-predictor-v2-5)
- **Discussion:** [1](https://github.com/ncoevoet/facet/blob/master/docs/THIRD_PARTY_MODELS.md)
- **Popularity:** 444 GitHub stars · 1 Hugging Face likes · licence on record: AGPL-3.0

### BRISQUE and NIQE (classical no-reference quality)

**classical-method** · by UT Austin LIVE lab (methods) · needs about 10 MB of memory (estimate) · runs on cpu, browser · licence: methods; implementations in pyiqa (non-commercial) and OpenCV contrib (Apache-2.0) · released 2012 · maintained

- **What it does:** Hand-built natural-scene-statistics scores that rate how far an image drifts from normal photo statistics, with no trained neural net.
- **Good at:** Tiny, fast, no GPU, flags blur, noise and compression artefacts.
- **Weak at:** Says nothing about composition or subject; unreliable on stylised, night or macro shots.
- **Research note (no link, unverified):** Seen as a cheap first filter before running a neural aesthetic scorer.

### Classic sharpness and exposure metrics (Laplacian variance, Tenengrad, histograms)

**classical-method** · by community (OpenCV) · needs about 10 MB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: n/a (OpenCV Apache-2.0) · released 1990s · maintained

- **What it does:** Closed-form sharpness, noise and exposure scores that flag blur, clipped highlights and underexposure without any model.
- **Good at:** Instant, interpretable and reliable for technical flaws.
- **Weak at:** Cannot judge composition or emotion; thresholds depend on image size and subject.
- **Research note (no link, unverified):** Culling tools combine these with learned scores, since neural aesthetic heads often miss simple blur.
- **Links:** [Home](https://joneilcaoile.github.io/case-photocull.html)

### CLIP ViT-B/32 aesthetic predictor (LiteRT)

**neural-model** · by community (Binjia) · CLIP image tower + linear head params · needs about 0.2 GB of memory (estimate) · runs on phone, cpu, browser · licence: MIT · released 2026-11 · active

- **What it does:** One FP16 TFLite file combining OpenAI CLIP ViT-B/32 with the LAION v1 head for on-device scoring.
- **Good at:** Single-file phone-ready aesthetic score.
- **Weak at:** Inherits LAION v1 limits.
- **Research note (no link, unverified):** Heavily downloaded for a small repo, suggesting use in mobile culling prototypes.
- **Links:** [Hugging Face](https://huggingface.co/Binjia/clip-aesthetic-litert)
- **Popularity:** 53,919 recent downloads · licence on record: mit

### Facet

**tool-app** · by Nicolas Coevoet (ncoevoet) · pyiqa/TOPIQ + SigLIP 2 + InsightFace + optional VLM params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT code; some default models non-commercial (commercial mode swaps them) · released 2026 · active

- **What it does:** Self-hosted photo manager that scores nine dimensions, groups bursts, flags blinks, finds near-duplicates, clusters faces and offers genre profiles and optional VLM tags, captions and critiques.
- **Good at:** Most complete open culling workflow with dry-run auto-cull and keeper budget.
- **Weak at:** Aesthetic score is approximate; strongest models need an NVIDIA GPU; no RAW editing; single-developer project.
- **What people say:** Third-party reviews describe it as the closest match for local photo culling; scores need tuning to your taste.
- **Links:** [Repo](https://github.com/ncoevoet/facet) · [Home](https://www.promptquorum.com/power-local-llm/facet-review)
- **Discussion:** [1](https://github.com/ncoevoet/facet/blob/master/docs/THIRD_PARTY_MODELS.md)
- **Popularity:** 418 GitHub stars

### imagededup

**library** · by idealo · hashes or CNN features params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2019 · maintained

- **What it does:** Finds exact and near-duplicate images with PHash, DHash, WHash, AHash or a CNN method and includes an evaluation framework.
- **Good at:** Reliable dedupe step before culling.
- **Weak at:** Benchmarks in the README are valid only up to v0.2.2.
- **Research note (no link, unverified):** Popular repo with several thousand stars; used as a building block in culling scripts.
- **Links:** [Repo](https://github.com/idealo/imagededup)
- **Popularity:** 5,689 GitHub stars · licence on record: Apache-2.0

### ImageReward

**neural-model** · by Tsinghua / THUDM (zai-org) · not stated (BLIP-based) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023-04 · maintained

- **What it does:** Human-preference reward model for text-to-image outputs, scoring how well an image matches a prompt and people's taste.
- **Good at:** Ranking generated candidates; used for RL-style fine-tuning (ReFL).
- **Weak at:** Needs a prompt; not made for real photographs.
- **What people say:** Users integrating ImageReward into Stable Diffusion web UI forks hit load errors, including an AttributeError and failures loading image_reward.py. Others asked how to fine-tune it on their own preference rankings and how to load the ImageRewardDB dataset.
- **Links:** [Repo](https://github.com/zai-org/ImageReward) · [Paper](https://arxiv.org/abs/2304.05977)
- **Discussion:** [1](https://github.com/zai-org/ImageReward/issues/21) · [2](https://github.com/zai-org/ImageReward/issues/18) · [3](https://github.com/zai-org/ImageReward/issues/56) · [4](https://github.com/zai-org/ImageReward/issues/45) · [5](https://github.com/zai-org/ImageReward/issues/26)
- **Popularity:** 1,712 GitHub stars · licence on record: Apache-2.0

### LAION aesthetic predictor (v1 linear and improved MLP v2)

**neural-model** · by LAION / Christoph Schuhmann · tiny head on CLIP ViT-B/32 or ViT-L/14 params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: Apache-2.0 (improved predictor); MIT (v1 repo) · released 2022 · maintained

- **What it does:** Small linear or MLP heads that map CLIP embeddings to a 1-10 aesthetic score trained on AVA, SAC and logos data; used to filter LAION-5B.
- **Good at:** Cheap and fast; head is a few KB on top of a CLIP embed.
- **Weak at:** Tied to the exact CLIP tower; biased toward artistic/stock looks; weak at technical flaws like blur.
- **What people say:** Projects calibrate it with a sigmoid shift and note the head only works on OpenAI CLIP vectors; a 2026 audit paper documents its bias.
- **Links:** [Hugging Face](https://huggingface.co/shunk031/aesthetics-predictor-v2-sac-logos-ava1-l14-linearMSE) · [Repo](https://github.com/christophschuhmann/improved-aesthetic-predictor) · [Paper](https://arxiv.org/abs/2601.09896)
- **Discussion:** [1](https://github.com/MusikPolice/photo-triage/issues/171) · [2](https://arxiv.org/abs/2601.09896)
- **Popularity:** 1,349 GitHub stars · 11 Hugging Face likes · 8,617 recent downloads · licence on record: Apache-2.0

### PhotoCull (browser, classical)

**tool-app** · by community (joneilcaoile) · BlazeFace + Tenengrad + dHash params · needs about 0.1 GB of memory (estimate) · runs on browser, cpu · licence: MIT (per project page) · released 2026 · active

- **What it does:** In-browser culling using Tenengrad sharpness, BlazeFace face and eye detection, a luminance blink check and dHash duplicates.
- **Good at:** No install, fully local, no aesthetic model needed for basic culls.
- **Weak at:** No aesthetic scoring; simple blink heuristic.
- **Research note (no link, unverified):** A case-study page describes it as MIT-licensed and fully client-side; unverified marketing-style source.
- **Links:** [Home](https://joneilcaoile.github.io/case-photocull.html)

### PixCull

**tool-app** · by community (ChrisChen667788) · multi-axis scorers params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (per PyPI listing; not independently checked) · released 2026 · active

- **What it does:** Local-first culling app with six scoring axes, plain-language reasons, XMP/IPTC export and Lightroom/Capture One round trip.
- **Good at:** Explains keep and cull decisions; metadata round-trip.
- **Weak at:** Page reads like project marketing; the research did not verify accuracy.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ChrisChen667788/pixcull) · [Home](https://pypi.org/project/pixcull/)
- **Popularity:** 143 GitHub stars · licence on record: MIT

### pyiqa (IQA-PyTorch) metrics, including TOPIQ

**library** · by Chaofeng Chen et al. (NTU S-Lab) · varies (TOPIQ, MUSIQ, NIMA, NIQE, BRISQUE...) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: PolyForm Noncommercial 1.0.0 plus NTU S-Lab licence for some components (README); weights CC BY-NC-SA 4.0 per Facet · released 2022 · active

- **What it does:** One library of no-reference and full-reference quality and aesthetic metrics; TOPIQ is the one Facet and SuperPicky use for aesthetic scores; newer Q-ReAlign models up to 9B.
- **Good at:** Broad menu in one API (NIQE, BRISQUE, NIMA, MUSIQ, TOPIQ, DBCNN and newer additions); classical NIQE and BRISQUE need no trained weights.
- **Weak at:** Non-commercial; per-model weight licences are not listed on the page.
- **What people say:** The README itself says the datasets are collected for academic, research and educational use and points users to each licence file; Facet flags every pyiqa scorer as non-commercial and ships a commercial mode.
- **Links:** [Repo](https://github.com/chaofengc/IQA-PyTorch)
- **Discussion:** [1](https://github.com/ncoevoet/facet/blob/master/docs/THIRD_PARTY_MODELS.md)
- **Popularity:** 3,461 GitHub stars

### Q-ReAlign

**neural-model** · by Q-Future · 0.8B (mini) / 4B (lite) / 9B (pro) params · needs about 2 GB of memory (estimate) · runs on nvidia, apple · licence: MIT code and Apache-2.0 weights per Facet licence table · released 2026 · active

- **What it does:** Vision-language quality and aesthetic scorer from the Q-Align lineage that reads scores from language-model probabilities; Facet uses it as the commercial replacement for pyiqa scorers.
- **Good at:** Language-grounded scores with permissive licence in some sizes.
- **Weak at:** New; requires transformers 5; VLM weight.
- **What people say:** Facet's docs promote it as the commercial-safe scorer, listed ahead of non-commercial TOPIQ.
- **Links:** [Repo](https://github.com/chaofengc/IQA-PyTorch)
- **Discussion:** [1](https://github.com/ncoevoet/facet/blob/master/docs/THIRD_PARTY_MODELS.md)
- **Popularity:** 3,461 GitHub stars

### SuperPicky

**tool-app** · by James Yu (jamesphotography) · YOLO11 + TOPIQ + bird ID models params · needs about 2 GB of memory (estimate) · runs on apple, nvidia, cpu · licence: GPL-3.0 or AGPL-3.0 (page says both); BirdTrace weights CC BY-NC 4.0 · released 2025 · active

- **What it does:** Desktop culling for bird photographers: finds the bird, checks head sharpness, aesthetics and focus, identifies species by region and writes ratings to metadata.
- **Good at:** Wildlife and bird bursts; Mac and Windows builds.
- **Weak at:** Tuned for birds; mixed licence statements; speed claim is the author's own.
- **Research note (no link, unverified):** Marketing says about 0.25 s per photo on an M3 Max; the research did not find independent tests.
- **Links:** [Repo](https://github.com/jamesphotography/SuperPicky)
- **Popularity:** 179 GitHub stars · licence on record: AGPL-3.0

### cafe_aesthetic

**neural-model** · by cafeai · BEiT-base fine-tune params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: AGPL-3.0 · released 2022-11 · stale

- **What it does:** Binary-style classifier trained on about 3.5k real and anime images to drop aesthetically worthless images from a dataset.
- **Good at:** Simple dataset filter that errs toward keeping images.
- **Weak at:** Small training set; AGPL; very opinionated about manga and sketches.
- **What people say:** Author said people download it without knowing why and gave a purpose note: Waifu Diffusion dataset conditioning.
- **Links:** [Hugging Face](https://huggingface.co/cafeai/cafe_aesthetic)
- **Discussion:** [1](https://huggingface.co/cafeai/cafe_aesthetic)
- **Popularity:** 56 Hugging Face likes · 1,552 recent downloads · licence on record: agpl-3.0

### MUSIQ

**neural-model** · by Google Research · multi-scale transformer, tens of M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: not shown on the directory page; google-research repo, verify before commercial use · released 2021 · stale

- **What it does:** No-reference image quality model that takes the image at native resolution and several scales, with checkpoints trained on KonIQ, SPAQ, PaQ2PiQ and AVA.
- **Good at:** Technical quality (blur, noise, exposure) on full-size images without resizing.
- **Weak at:** Different checkpoints measure different things (quality vs aesthetics); original code is TensorFlow with .npz weights, so most people use the pyiqa port.
- **Research note (no link, unverified):** Mentioned in culling write-ups next to NIMA and BRISQUE; developers building cullers combine several scorers rather than rely on one.
- **Links:** [Repo](https://github.com/google-research/google-research/tree/master/musiq) · [Home](https://research.google/blog/musiq-assessing-image-aesthetic-and-technical-quality-with-multi-scale-transformers/)
- **Popularity:** 39,634 GitHub stars · licence on record: Apache-2.0

### Q-Align / OneAlign

**neural-model** · by Q-Future · VLM 7B class params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: S-Lab licence (see repo; treat as non-commercial) · released 2023-12 · superseded

- **What it does:** All-in-one visual scoring (IQA, IAA, VQA) that predicts text levels like good or poor and converts them to a 1-5 score.
- **Good at:** One model for quality and aesthetics of images and video.
- **Weak at:** Large; LoRA fine-tuning needs 2 RTX 3090s; superseded by Q-ReAlign.
- **Research note (no link, unverified):** ICML 2024 paper; the repo itself now points to the Q-ReAlign successor.
- **Links:** [Repo](https://github.com/Q-Future/Q-Align) · [Paper](https://arxiv.org/abs/2312.17090)
- **Popularity:** 638 GitHub stars

## Where to watch

- ncoevoet/facet and its THIRD_PARTY_MODELS doc
- chaofengc/IQA-PyTorch changelog
- LAION-AI/aesthetic-predictor issues
- Q-Future repos
- r/photography culling threads (not read)
