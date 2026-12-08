# Photo culling (bursts, blinks, best shot)

*Family: [Long-tail domains](README.md) · 17 entries · maturity: moving-fast · researched 2026-12-02*

Scores and groups a shoot to reject blurry, mis-focused, closed-eye and duplicate frames and to suggest the best shot from each burst.

**Uses:** Wedding and event photographers sorting thousands of frames; Bird and wildlife shooters picking sharp heads; Family photo libraries; Pre-selecting frames before editing in Lightroom

## State of play

A burst of open apps appeared in 2026, almost all local-first and many writing star ratings into XMP sidecars so Lightroom picks them up. They combine classical signals (variance-of-Laplacian style sharpness, exposure checks, perceptual hashes) with small neural models: face and eye landmarks (MediaPipe), person detectors (YOLOX), CLIP or DINOv2 embeddings to group bursts, and CLIP-MLP or SigLIP aesthetic predictors. Pelli Instant, Facet, PhotoSort, Picturesque, PixCull, SuperPicky (birds) and AfterFrame are the active names. Users and builders report that sharpness alone does not pick the keeper, that aesthetic scores favour generic composition, and that blink detection must distinguish a blink from a squint or smile. Aesthetic predictors trained on web and anime data transfer unevenly to professional photography. Second pass: the GitHub photo-culling topic now lists 172 repos, most from 2026; Facet and SuperPicky are the most-starred, with many small Mac/Flutter/Tauri viewers (Sift, Cullimingo, Selects) that were not individually verified.

## What's still missing

No open model trained to pick the keeper from a burst with photographers' own choices as labels; aesthetic scorers are trained on average taste or illustrations; reliable small-face blink detection in group shots and honest focus-on-subject scoring are still weak.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Aesthetic Predictor V2.5](#aesthetic-predictor-v25) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | AGPL-3.0 | maintained |
| [AfterFrame](#afterframe) | tool-app | ? | ? | apple, cpu | MIT | active |
| [digiKam Image Quality Sorter](#digikam-image-quality-sorter) | tool-app | 1 GB | ≤16 GB | cpu, nvidia | GPL-2.0 or later (digiKam) | active |
| [Facet](#facet) | tool-app | ? | ? | cpu, nvidia | MIT badge in the README (GitHub shows no SPDX id) | active |
| [imagehash and imagededup](#imagehash-and-imagededup) | library | 0.2 GB | ≤16 GB | cpu | BSD-2-Clause (imagehash); Apache-2.0 (imagededup) | maintained |
| [LAION CLIP+MLP aesthetic predictor and ports](#laion-clipmlp-aesthetic-predictor-and-ports) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, phone, browser | Apache-2.0 (repo); MIT for the LiteRT port | maintained |
| [MediaPipe Face Landmarker blendshapes (blink checks)](#mediapipe-face-landmarker-blendshapes-blink-checks) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, browser | Apache-2.0 (MediaPipe code) | active |
| [Pelli Instant](#pelli-instant) | tool-app | 2 GB | ≤16 GB | apple, cpu, nvidia | MIT (app); an optional paid Plus tier adds bigger models | active |
| [PhotoSort](#photosort) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Picturesque](#picturesque) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, apple | GPL-3.0-or-later | active |
| [PixCull](#pixcull) | tool-app | ? | ? | cpu, nvidia, apple | MIT | active |
| [pyiqa (IQA-PyTorch)](#pyiqa-iqa-pytorch) | library | 1 GB | ≤16 GB | cpu, nvidia | no SPDX id detected; weight licences vary by metric | active |
| [Sharpness and eye-aspect-ratio checks (OpenCV)](#sharpness-and-eye-aspect-ratio-checks-opencv) | classical-method | 50 MB | ≤16 GB | cpu, mcu, phone | BSD-style (OpenCV); methods are public | active |
| [ShotSieve](#shotsieve) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | AGPL-3.0-or-later (model weights separate, own terms) | active |
| [SuperPicky](#superpicky) | tool-app | ? | ? | apple, nvidia, cpu | AGPL-3.0 | active |
| [cafe_aesthetic](#cafe_aesthetic) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | AGPL-3.0 | stale |
| [idealo image-quality-assessment (NIMA)](#idealo-image-quality-assessment-nima) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | superseded |

## Entries

### Aesthetic Predictor V2.5

**neural-model** · by community (discus0434) · SigLIP-based predictor params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: AGPL-3.0 · released 2024-05 · maintained

- **What it does:** SigLIP-based aesthetic scorer from 1 to 10 that improves on the CLIP-MLP predictor.
- **Good at:** Better backbone than CLIP B/32 for scoring.
- **Weak at:** AGPL licence; stills trained mostly on illustrations and web images.
- **What people say:** Users report the demo Space broke with a TypeError that a dependency fix resolved, and ask whether it can rate face photos. Others question the head's lack of activation functions and say it tends to predict middling scores.
- **Links:** [Repo](https://github.com/discus0434/aesthetic-predictor-v2-5)
- **Discussion:** [1](https://github.com/discus0434/aesthetic-predictor-v2-5/pull/11) · [2](https://github.com/discus0434/aesthetic-predictor-v2-5/issues/12) · [3](https://github.com/discus0434/aesthetic-predictor-v2-5/issues/3)
- **Popularity:** 444 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Aesthetic Predictor V2.5 is a SigLIP-based predictor that evaluates the aesthetics of an image on a scale from 1 to 10.” [source](https://github.com/discus0434/aesthetic-predictor-v2-5)
- **Discussions that name it:** [1](https://github.com/discus0434/aesthetic-predictor-v2-5/issues/14)

### AfterFrame

**tool-app** · by community (YIWANG3) · on-device search and face models params · memory need unknown · runs on apple, cpu · licence: MIT · released 2026-05 · active

- **What it does:** Local-first photo library for Mac and Windows to browse, cull and search thousands of photos and RAWs, find people and places on-device, and edit with LUTs and text.
- **Good at:** Culling inside a full local library workflow.
- **Weak at:** Culling AI is less central than in the dedicated tools above.
- **Research note (no link, unverified):** No outside forum thread read.
- **Links:** [Repo](https://github.com/YIWANG3/AfterFrame) · [Home](https://yiwang3.github.io/AfterFrame/)
- **Popularity:** 320 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A local-first photo workspace for browsing, editing, and managing large photography libraries.” “The core of AfterFrame — a catalog-based workflow that keeps your originals on disk and everything else indexed and fast.” [source](https://github.com/YIWANG3/AfterFrame)
- **When to use it, from the project's page** (picked by a model, not rewritten): “AfterFrame is built for photographers who work with thousands of exported images and want a fast, visual tool to browse, organize, crop, add text overlays, and experiment with AI-powered style transfer — all without leaving one app.” [source](https://github.com/YIWANG3/AfterFrame)
- **Discussions that name it:** [1](https://github.com/YIWANG3/AfterFrame/issues/417) · [2](https://github.com/YIWANG3/AfterFrame/issues/416) · [3](https://github.com/YIWANG3/AfterFrame/issues/135) · [4](https://github.com/YIWANG3/AfterFrame/issues/127)

### digiKam Image Quality Sorter

**tool-app** · by digiKam (KDE) · classic filters plus a downloaded neural aesthetic model params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-2.0 or later (digiKam) · released 2018 · active

- **What it does:** Maintenance tool inside the digiKam photo manager that rates images as accepted, pending or rejected. The classic method scores blur, noise, exposure and compression; the deep-learning method predicts an aesthetic score and needs no hyper-parameters.
- **Good at:** No-extra-install culling inside a mature photo manager, with colour-coded pick labels.
- **Weak at:** The docs do not mention blink or closed-eye detection; the classic method has no aesthetic judgement.
- **Research note (no link, unverified):** The official documentation describes both modes and notes the neural model is downloaded on first run.
- **Links:** [Home](https://docs.digikam.org/en/maintenance_tools/maintenance_quality.html)

### Facet

**tool-app** · by community (ncoevoet) · several models (scoring, face, optional VLM) params · memory need unknown · runs on cpu, nvidia · licence: MIT badge in the README (GitHub shows no SPDX id) · released 2026-02 · active

- **What it does:** Local photo scoring, culling and gallery: scores each image on 9 dimensions (aesthetic, composition, face quality, eye sharpness, technical sharpness, colour, exposure, saliency, dynamic range), detects bursts, flags blinks per face, groups similar photos and protects exposure brackets and panoramas. Optional VLM captions and critique need 12 to 24 GB VRAM.
- **Good at:** Most complete open culling engine: burst winners chosen by sharpness, quality and blink checks, web gallery, face grouping.
- **Weak at:** Heavier stack; the AI critique tier needs a bigger GPU; licence labelling is inconsistent.
- **Research note (no link, unverified):** No outside forum thread read; the README says it runs CPU-only or with up to 24 GB VRAM and hides blinks and non-lead bursts by default.
- **Links:** [Repo](https://github.com/ncoevoet/facet) · [Home](https://ncoevoet.github.io/facet/)
- **Popularity:** 418 GitHub stars
- **Discussions that name it:** [1](https://github.com/ncoevoet/facet/issues/4) · [2](https://github.com/ncoevoet/facet/pull/2)

### imagehash and imagededup

**library** · by community (Johannes Buchner) / idealo · n/a (hashes) / CNN embeddings params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause (imagehash); Apache-2.0 (imagededup) · released 2013-03 · maintained

- **What it does:** Libraries for finding near-duplicate and burst-adjacent images with perceptual hashes (average, difference, wavelet, colour) or CNN embeddings.
- **Good at:** Instant grouping of near-identical frames before any scoring.
- **Weak at:** Hashes miss bursts where the subject moved; thresholds need tuning.
- **What people say:** Users note that pip still installs the old 2.2 release of imagehash because PyPI had not caught up with v3. Contributors have proposed crop-resistant hashing and ICC colour-profile handling for colorhash.
- **Links:** [Repo](https://github.com/JohannesBuchner/imagehash) · [Home](https://idealo.github.io/imagededup/)
- **Discussion:** [1](https://github.com/JohannesBuchner/imagehash/issues/30) · [2](https://github.com/JohannesBuchner/imagehash/pull/120) · [3](https://github.com/JohannesBuchner/imagehash/pull/110)
- **Popularity:** 3,890 GitHub stars · licence on record: BSD-2-Clause

### LAION CLIP+MLP aesthetic predictor and ports

**neural-model** · by LAION (Christoph Schuhmann) · CLIP image encoder plus a small MLP or linear head params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, phone, browser · licence: Apache-2.0 (repo); MIT for the LiteRT port · released 2022-06 · maintained

- **What it does:** Predicts a 1 to 10 aesthetic score from CLIP embeddings, trained on human ratings such as AVA. A LiteRT port bundles CLIP ViT-B/32 with the LAION linear head in one float16 TFLite file.
- **Good at:** Cheap per-image scoring that many culling apps reuse.
- **Weak at:** Scores average taste, favours generic composition and cannot see blinks or focus errors.
- **What people say:** A culling blogger found that a vision model could not reliably separate a 4-star from a 5-star frame because it judges each image in isolation with generic composition sense.
- **Links:** [Hugging Face](https://huggingface.co/Binjia/clip-aesthetic-litert) · [Repo](https://github.com/christophschuhmann/improved-aesthetic-predictor)
- **Discussion:** [1](https://blog.simbastack.com/culling-raw-photos-locally-into-lightroom/)
- **Popularity:** 1,349 GitHub stars · 53,919 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/christophschuhmann/improved-aesthetic-predictor/issues/15) · [2](https://github.com/christophschuhmann/improved-aesthetic-predictor/issues/13) · [3](https://github.com/christophschuhmann/improved-aesthetic-predictor/issues/9) · [4](https://github.com/christophschuhmann/improved-aesthetic-predictor/issues/5) · [5](https://github.com/christophschuhmann/improved-aesthetic-predictor/issues/1)

### MediaPipe Face Landmarker blendshapes (blink checks)

**neural-model** · by Google · small TFLite bundle params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 (MediaPipe code) · released 2023 · active

- **What it does:** Provides eyeBlinkLeft and eyeBlinkRight blendshape scores and 478 landmarks per face, the usual building block for closed-eye detection in culling apps.
- **Good at:** Per-face open or closed eye reads, runs anywhere.
- **Weak at:** Small faces in group shots and profile views are missed; it can confuse squints and blinks.
- **Research note (no link, unverified):** Facet and PhotoSort both list MediaPipe in their blink and face pipelines.
- **Links:** [Home](https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker)

### Pelli Instant

**tool-app** · by Pelli · ONNX models (CLIP B/32 for grouping at Standard; RetinaFace and DINOv2 in Maximum) params · needs about 2 GB of memory (estimate) · runs on apple, cpu, nvidia · licence: MIT (app); an optional paid Plus tier adds bigger models · released 2026-11 · active

- **What it does:** Free local culling for Mac and Windows: reads the preview embedded in each RAW, measures focus, motion blur and exposure, finds faces and closed eyes (telling a blink from a smile), groups bursts and splits the shoot into Selected, To review and Rejected with a stated reason for each rejection.
- **Good at:** Fast (about a thousand photos in under a minute per the README), explains each rejection, never auto-deletes.
- **Weak at:** Maximum precision models are part of the paid Plus; free version shows small promotional cards.
- **What people say:** A French-speaking user reports the welcome screen reappearing after an update, when it should only show on first launch.
- **Links:** [Repo](https://github.com/Synapsr/Pelli-Instant) · [Home](https://instant.pelli.io)
- **Discussion:** [1](https://github.com/Synapsr/Pelli-Instant/issues/1)
- **Popularity:** 19 GitHub stars · licence on record: MIT

### PhotoSort

**tool-app** · by community (duartebarbosadev) · MediaPipe face models, YOLOX, aesthetic model via ONNX Runtime params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-05 · active

- **What it does:** Desktop app that finds blurry shots and duplicates, groups similar photos, and in Pick Best combines an aesthetic model, sharpness and open eyes to choose a winner; shows an exact list of moves and deletions before touching disk.
- **Good at:** Safe review flow with previews; models download only on request.
- **Weak at:** It moves and deletes files, so back up first (the README says so).
- **What people say:** macOS users report a 'cannot access the library' error until they quit Apple Photos, because Photos locks the database that PhotoSort reads. The developer's fix is to quit Photos before running it.
- **Links:** [Repo](https://github.com/duartebarbosadev/PhotoSort)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44238652) · [2](https://news.ycombinator.com/item?id=44238773)
- **Popularity:** 38 GitHub stars · licence on record: Apache-2.0

### Picturesque

**tool-app** · by community (denyszorinets) · optional local aesthetic, closed-eye and VLM models params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: GPL-3.0-or-later · released 2026-10 · active

- **What it does:** Free open-source culling for Linux, Windows and macOS: groups bursts into series, finds the sharpest frame, scores sharpness, exposure and noise, and suggests keepers; optional local models add aesthetics and closed-eye checks and a local vision-language critic.
- **Good at:** Linux support and library import with duplicate checks.
- **Weak at:** Very new; AI parts are optional extras.
- **What people say:** A Linux user reports that the AppImage exits immediately with 'ERROR: child exited with code 4' on Arch with X11, and that there is no log to debug from.
- **Links:** [Repo](https://github.com/denyszorinets/picturesque) · [Home](https://denyszorinets.github.io/picturesque/)
- **Discussion:** [1](https://github.com/denyszorinets/picturesque/issues/154)
- **Popularity:** 17 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/denyszorinets/picturesque/issues/266)

### PixCull

**tool-app** · by community (ChrisChen667788) · six-axis scoring models params · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2026-05 · active

- **What it does:** Local-first culling for working photographers: sorts a shoot into keep, maybe and cull, scores each frame on six axes and writes a plain-language reason; exports XMP and IPTC for Lightroom and Capture One.
- **Good at:** Explains why a frame was culled, which helps with clients.
- **Weak at:** A changelog note says releases before 3.94.1 silently lost the aesthetic axis on fresh installs with newer setuptools.
- **Research note (no link, unverified):** Its own README documents that scoring bug fix; no outside thread read.
- **Links:** [Repo](https://github.com/ChrisChen667788/pixcull)
- **Popularity:** 143 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ChrisChen667788/pixcull/issues/3) · [2](https://github.com/ChrisChen667788/pixcull/pull/4) · [3](https://github.com/ChrisChen667788/pixcull/issues/5)

### pyiqa (IQA-PyTorch)

**library** · by Chaofeng Chen · many models (MUSIQ, TOPIQ, NIMA, BRISQUE, NIQE and more) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: no SPDX id detected; weight licences vary by metric · released 2021-11 · active

- **What it does:** One PyTorch toolbox for full-reference and no-reference image quality metrics, including learned quality and aesthetic models usable for ranking frames.
- **Good at:** Trying many quality metrics behind one API.
- **Weak at:** Quality is not the same as keeper-worthiness; check each model's licence.
- **What people say:** Users report that loading the NIMA model through pyiqa.create_metric fails with a Hugging Face hub lookup error when the file is not already in the local cache.
- **Links:** [Repo](https://github.com/chaofengc/IQA-PyTorch) · [Home](https://iqa-pytorch.readthedocs.io/)
- **Discussion:** [1](https://github.com/chaofengc/IQA-PyTorch/issues/195)
- **Popularity:** 3,461 GitHub stars
- **Discussions that name it:** [1](https://github.com/chaofengc/IQA-PyTorch/issues/190)

### Sharpness and eye-aspect-ratio checks (OpenCV)

**classical-method** · by classic computer vision · needs about 50 MB of memory (estimate) · runs on cpu, mcu, phone · licence: BSD-style (OpenCV); methods are public · released 2000s · active

- **What it does:** Variance-of-Laplacian style focus measures and landmark-based eye aspect ratio for blinks, still used as the cheap first filters in culling pipelines.
- **Good at:** Microsecond blur flags and no models to download; the blog's local pipeline used a sharpness score to choose one frame per burst for a vision model.
- **Weak at:** Sharpness alone does not pick the keeper: the blogger found the sharpest frame often was not the one the photographer kept.
- **What people say:** In a 3,478-photo RAW cull, the writer concluded that sharpness picks which frame to send to the model but cannot pick the photograph; their chain grouping also merged different moments into one burst.
- **Discussion:** [1](https://blog.simbastack.com/culling-raw-photos-locally-into-lightroom/)

### ShotSieve

**tool-app** · by cfelicio · TOPIQ-NR, CLIP-IQA, Q-ReAlign Mini (learned IQA) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: AGPL-3.0-or-later (model weights separate, own terms) · released 2026 · active

- **What it does:** Local-first culling catalog that scores photos with learned quality models, lets you compare models on the same library, and groups RAW+JPEG pairs; server binds to loopback.
- **Good at:** Model comparison on your own photos; GPU paths for CUDA, ROCm, XPU and MPS.
- **Weak at:** Weights are separate downloads; no hardware figures published; quality scoring is technical, not aesthetic.
- **What people say:** Part of a crowded 2026 topic page (172 repos); Facet, SuperPicky and PixCull lead by stars.
- **Links:** [Repo](https://github.com/cfelicio/ShotSieve)
- **Discussion:** [1](https://github.com/topics/photo-culling)
- **Popularity:** 16 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “ShotSieve is a local-first photo culling app.” “Scans local photo folders and builds a reusable catalog.” [source](https://github.com/cfelicio/ShotSieve)
- **Discussions that name it:** [1](https://github.com/cfelicio/ShotSieve/issues/4) · [2](https://github.com/cfelicio/ShotSieve/issues/3) · [3](https://github.com/cfelicio/ShotSieve/issues/1) · [4](https://github.com/cfelicio/ShotSieve/issues/2)

### SuperPicky

**tool-app** · by community (jamesphotography) · bird detection and species ID models params · memory need unknown · runs on apple, nvidia, cpu · licence: AGPL-3.0 · released 2023-12 · active

- **What it does:** Bird-photo culling for Mac and Windows: finds the bird, checks head sharpness, aesthetics and where the camera focus point landed, identifies the species in batch, groups bursts, tags flight shots and writes 1 to 3 star ratings into the files.
- **Good at:** Specialised for bird shooters; results land in Lightroom through XMP.
- **Weak at:** Birds only.
- **Research note (no link, unverified):** No outside forum thread read; the author reports about a quarter second per photo on an M3 Max.
- **Links:** [Repo](https://github.com/jamesphotography/SuperPicky) · [Home](https://superpicky.app/)
- **Popularity:** 179 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/jamesphotography/SuperPicky/issues/118) · [2](https://github.com/jamesphotography/SuperPicky/issues/9) · [3](https://github.com/jamesphotography/SuperPicky/issues/20) · [4](https://github.com/jamesphotography/SuperPicky/issues/26)

### cafe_aesthetic

**neural-model** · by cafeai · BEiT-base classifier (about 86M) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: AGPL-3.0 · released 2022-11 · stale

- **What it does:** Image classifier fine-tuned from BEiT-base to filter datasets for the Waifu Diffusion project.
- **Good at:** Quick dataset-level filtering of anime or illustration images.
- **Weak at:** Built for dataset conditioning, so it carries that bias; a poor judge of real photos.
- **What people say:** The card itself says the author added information because people were downloading it without knowing why.
- **Links:** [Hugging Face](https://huggingface.co/cafeai/cafe_aesthetic)
- **Discussion:** [1](https://huggingface.co/cafeai/cafe_aesthetic)
- **Popularity:** 56 Hugging Face likes · 1,552 recent downloads · licence on record: agpl-3.0

### idealo image-quality-assessment (NIMA)

**neural-model** · by idealo · MobileNet-based NIMA params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2018-06 · superseded

- **What it does:** Keras implementation of Google's NIMA that predicts aesthetic and technical quality distributions. The repository is archived.
- **Good at:** Historical small baseline.
- **Weak at:** Archived; outclassed by CLIP-based scorers.
- **Research note (no link, unverified):** Appears in older culling tutorials.
- **Links:** [Repo](https://github.com/idealo/image-quality-assessment)
- **Popularity:** 2,240 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “NIMA consists of two models that aim to predict the aesthetic and technical quality of images, respectively.” [source](https://github.com/idealo/image-quality-assessment)

## Where to watch

- github.com topics photo-culling and aesthetic-score
- Lightroom and Capture One plugin communities
- r/photography and r/WildlifePhotography culling threads
- huggingface.co image-quality and aesthetic models
- digiKam release notes
