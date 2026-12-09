# Image and video deepfake detection

*Family: [Security & ops](README.md) · 23 entries · maturity: unsolved · researched 2026-12-02*

Estimates whether an image or video is AI-generated or face-manipulated, or flags tampering, to support media verification.

**Uses:** verifying viral images and listings; journalism and human-rights evidence checks; moderation of uploads; browser extensions that flag synthetic media

## State of play

There is a huge number of small Hugging Face classifiers, but practitioners keep reporting that they work on the generators they were trained on and fail on new ones: users show real photos flagged as AI with high confidence and AI images called real. The better-founded work uses broad generator coverage (Community Forensics, with thousands of generators), CLIP-based universal detectors (UnivFD), and frequency or spectral cues (AIDE, SPAI), and a 2026 wave of larger encoders (Smaug, SigLIP2 plus DINOv2 ensembles) claims much better real-world transfer. Face-swap video detection is mostly research code under non-commercial licences. A pragmatic direction is a stack that combines Content Credentials (C2PA) validation, invisible-watermark readers, metadata checks and a classifier, as Jura Trace and aicheck do. Provenance survives rarely on social platforms, and detectors are brittle to resizing, JPEG compression and cropping.

## What's still missing

No open detector is robust to unseen generators, resizing and recompression, and independent testers repeatedly report false positives on real photos. Open video deepfake detectors are mostly non-commercial research code.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ai-image-detector (lynote-ai)](#ai-image-detector-lynote-ai) | tool-app | 1.7 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [ai-image-detector-deploy (SwinV2)](#ai-image-detector-deploy-swinv2) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 (people asked the author to clarify) | maintained |
| [ai-vs-human-image-detector](#ai-vs-human-image-detector) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [aicheck](#aicheck) | tool-app | 0.1 GB | ≤16 GB | cpu | AGPL-3.0 per its README badge | active |
| [AIDE](#aide) | neural-model | ? | ? | nvidia | MIT | maintained |
| [c2pa-rs (Content Credentials)](#c2pa-rs-content-credentials) | library | 50 MB | ≤16 GB | cpu, apple, browser | Apache-2.0 or MIT (dual per the project; GitHub shows no single SPDX id) | active |
| [Community Forensics DeepfakeDet-ViT](#community-forensics-deepfakedet-vit) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | maintained |
| [Deep-Fake-Detector-v2 and AI-vs-Deepfake-vs-Real](#deep-fake-detector-v2-and-ai-vs-deepfake-vs-real) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | maintained |
| [DeepfakeBench](#deepfakebench) | library | ? | ? | nvidia | CC BY-NC 4.0 (non-commercial) | maintained |
| [Effort](#effort) | neural-model | ? | ? | nvidia | no licence file (GitHub shows none) | maintained |
| [Hikaku](#hikaku) | tool-app | 0.5 GB | ≤16 GB | browser | Apache-2.0 | active |
| [Jura Trace](#jura-trace) | tool-app | ? | ? | cpu, apple | AGPL-3.0 | active |
| [ms-eff-gcvit deepfake video detectors](#ms-eff-gcvit-deepfake-video-detectors) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | MIT (auto-gated access) | active |
| [SigLIP2 plus DINOv2 ensemble (Bombek1)](#siglip2-plus-dinov2-ensemble-bombek1) | neural-model | 2 GB | ≤16 GB | nvidia, apple | MIT | active |
| [Smaug-AI-Image-Detector](#smaug-ai-image-detector) | neural-model | 1 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [SPAI (spectral AI-image detection)](#spai-spectral-ai-image-detection) | neural-model | ? | ? | nvidia | Apache-2.0 | maintained |
| [TruFor](#trufor) | neural-model | ? | ? | nvidia | research licence (non-commercial; see LICENSE.txt) | maintained |
| [UniversalFakeDetect (UnivFD)](#universalfakedetect-univfd) | neural-model | 1.7 GB | ≤16 GB | nvidia, apple, cpu | MIT | maintained |
| [AI-image-detector and sdxl-detector](#ai-image-detector-and-sdxl-detector) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, browser | umm-maybe CC-BY-4.0 (card body says CC BY-ND 4.0); sdxl-detector CC-BY-NC-3.0 (non-commercial) | superseded |
| [deepfake_vs_real_image_detection](#deepfake_vs_real_image_detection) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [DFDC challenge winner (selimsef)](#dfdc-challenge-winner-selimsef) | neural-model | ? | ? | nvidia | MIT | stale |
| [DMimageDetection](#dmimagedetection) | neural-model | ? | ? | nvidia, cpu | Apache-2.0 | stale |
| [MesoNet](#mesonet) | neural-model | 0.1 GB | ≤16 GB | cpu, phone | Apache-2.0 | superseded |

## Entries

### ai-image-detector (lynote-ai)

**tool-app** · by lynote-ai · CLIP ViT-L/14 plus ensembles params · needs about 1.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2026-05 · active

- **What it does:** CLI, API and web UI that gives an AI probability using UnivFD by default, with hybrid, Nonescape and Sentry backends and calibration commands.
- **Good at:** One command to run a documented detector; threshold calibration tooling.
- **Weak at:** Depends on third-party detectors; the README says results are only a signal.
- **Research note (no link, unverified):** Says calibration is one of the most effective cheap improvements.
- **Links:** [Repo](https://github.com/lynote-ai/ai-image-detector)
- **Popularity:** 343 GitHub stars · licence on record: MIT

### ai-image-detector-deploy (SwinV2)

**neural-model** · by haywoodsloan · 195M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 (people asked the author to clarify) · released 2024-11 · maintained

- **What it does:** A SwinV2-base classifier for AI-generated versus real images used by the Hikaku browser extension, with int8 ONNX builds for WebGPU and WASM.
- **Good at:** Browser-capable; an independent tester called it the best public model they tried on newer generators.
- **Weak at:** Misses obvious AI images in some user tests; screenshots and graphics look like AI to it.
- **What people say:** One user reported a DALL-E image read as real with near certainty (another replied the image might be real), while a developer testing 2025 generators called it by far the best public option; several people asked for a clearer licence before redistributing it.
- **Links:** [Hugging Face](https://huggingface.co/haywoodsloan/ai-image-detector-deploy)
- **Discussion:** [1](https://huggingface.co/haywoodsloan/ai-image-detector-deploy/discussions/1) · [2](https://huggingface.co/haywoodsloan/ai-image-detector-deploy/discussions/6)
- **Popularity:** 27 Hugging Face likes · 4,476 recent downloads · licence on record: apache-2.0

### ai-vs-human-image-detector

**neural-model** · by Ateeqq · 93M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** A 93M image classifier for AI versus human images, popular on the Hub (architecture not verified).
- **Good at:** Small and easy to use; likes and downloads are high for the category.
- **Weak at:** Users report many real photos flagged as AI with near-certain scores.
- **What people say:** Several users reported it labelled batches of real images and real receipts as AI with high confidence and wanted a better detector.
- **Links:** [Hugging Face](https://huggingface.co/Ateeqq/ai-vs-human-image-detector)
- **Discussion:** [1](https://huggingface.co/Ateeqq/ai-vs-human-image-detector/discussions/1)
- **Popularity:** 68 Hugging Face likes · 12,054 recent downloads · licence on record: apache-2.0

### aicheck

**tool-app** · by community (MatrixA) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 per its README badge · released 2026-03 · active

- **What it does:** Offline Rust tool that decides whether an image, video or audio file was made by AI by reading metadata and invisible watermarks from dozens of known AI tools, with three confidence levels.
- **Good at:** No network, no model weights; fast and explainable.
- **Weak at:** Only detects content that carries metadata or watermarks.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/MatrixA/aicheck)
- **Popularity:** 246 GitHub stars

### AIDE

**neural-model** · by community (Shilin Yan et al.) · not stated params · memory need unknown · runs on nvidia · licence: MIT · released 2024-06 · maintained

- **What it does:** ICLR 2025 detector that combines CLIP semantics with low-level frequency and noise features and publishes its own benchmark critique of AI-image detection.
- **Good at:** Research baseline that targets generalisation.
- **Weak at:** Research code; weights and setup need work.
- **Research note (no link, unverified):** Named by other tools as a promising future backend rather than yet packaged.
- **Links:** [Repo](https://github.com/shilinyan99/AIDE)
- **Popularity:** 351 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/shilinyan99/AIDE/issues/24) · [2](https://github.com/shilinyan99/AIDE/issues/8) · [3](https://github.com/shilinyan99/AIDE/issues/1)

### c2pa-rs (Content Credentials)

**library** · by Content Authenticity Initiative · needs about 50 MB of memory (estimate) · runs on cpu, apple, browser · licence: Apache-2.0 or MIT (dual per the project; GitHub shows no single SPDX id) · released 2022-05 · active

- **What it does:** Rust SDK that reads, validates and writes C2PA provenance manifests so you can verify who made or edited a file.
- **Good at:** The standards-based way to confirm provenance.
- **Weak at:** Missing or stripped credentials prove nothing; only helps when creators sign.
- **Research note (no link, unverified):** Jura Trace and Hikaku both build on or note it, and Hikaku measured that credentials survived on almost no social images.
- **Links:** [Repo](https://github.com/contentauth/c2pa-rs)
- **Popularity:** 462 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “The c2pa crate implements a subset of the C2PA technical specification and the CAWG identity assertion specification in the Rust programming language.” [source](https://github.com/contentauth/c2pa-rs)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49540160) · [2](https://github.com/contentauth/c2pa-rs/pull/1355)

### Community Forensics DeepfakeDet-ViT

**neural-model** · by community (buildborderless, based on Park and Owens) · 22M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2025-02 · maintained

- **What it does:** A ViT-Small image detector trained on millions of images from thousands of generators (CVPR 2025 recipe) with a single sigmoid output and ONNX builds.
- **Good at:** Small enough for a laptop or browser; broad generator diversity in training; heavily downloaded.
- **Weak at:** Preprocessing is picky (resize and crop at 440/384; needs a recent transformers), and quantized builds can disagree with FP32 on out-of-distribution inputs.
- **What people say:** In July 2026 the maintainers disclosed that earlier downloads had wrong weights and config (a hackathon proof of concept that unexpectedly became popular) and issued breaking-change fixes.
- **Links:** [Hugging Face](https://huggingface.co/buildborderless/CommunityForensics-DeepfakeDet-ViT) · [Paper](https://huggingface.co/papers/2411.04125)
- **Family** (as declared on Hugging Face): quantized from [timm/vit_small_patch16_384.augreg_in21k_ft_in1k](https://huggingface.co/timm/vit_small_patch16_384.augreg_in21k_ft_in1k)
- **Discussion:** [1](https://huggingface.co/buildborderless/CommunityForensics-DeepfakeDet-ViT/discussions/5)
- **Popularity:** 20 Hugging Face likes · 28,929 recent downloads · licence on record: mit

### Deep-Fake-Detector-v2 and AI-vs-Deepfake-vs-Real

**neural-model** · by prithivMLmods · 86M to 93M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2025-02 · maintained

- **What it does:** ViT and SigLIP2 classifiers for face deepfake versus realism and a three-way AI, deepfake or real label, with ONNX versions.
- **Good at:** Convenient face-focused checkpoints with demos.
- **Weak at:** Author notes the earlier checkpoint was weak in real use because its data had limited variety; face-centric.
- **Research note (no link, unverified):** The author's own card says the first version performed averagely in practice until retrained on a larger dataset.
- **Links:** [Hugging Face](https://huggingface.co/prithivMLmods/Deep-Fake-Detector-v2-Model)
- **Family** (as declared on Hugging Face): fine-tuned from [google/vit-base-patch16-224-in21k](https://huggingface.co/google/vit-base-patch16-224-in21k)
- **Popularity:** 41 Hugging Face likes · 4,703 recent downloads · licence on record: apache-2.0

### DeepfakeBench

**library** · by CUHK-Shenzhen · many detectors params · memory need unknown · runs on nvidia · licence: CC BY-NC 4.0 (non-commercial) · released 2023-06 · maintained

- **What it does:** A unified training and evaluation framework implementing many face-forgery video detectors, with benchmark datasets.
- **Good at:** One codebase to try Xception, UCF and other detectors.
- **Weak at:** Non-commercial licence; benchmarks are on curated datasets and not in-the-wild.
- **Links:** [Repo](https://github.com/SCLBD/DeepfakeBench)
- **Popularity:** 1,147 GitHub stars
- **Discussions that name it:** [1](https://github.com/SCLBD/DeepfakeBench/issues/165) · [2](https://github.com/SCLBD/DeepfakeBench/issues/66) · [3](https://github.com/SCLBD/DeepfakeBench/issues/13) · [4](https://github.com/SCLBD/DeepfakeBench/issues/143) · [5](https://github.com/SCLBD/DeepfakeBench/issues/110)

### Effort

**neural-model** · by YZY-stack (research) · not stated params · memory need unknown · runs on nvidia · licence: no licence file (GitHub shows none) · released 2025-05 · maintained

- **What it does:** ICML 2025 oral that fine-tunes a CLIP backbone with orthogonal subspace decomposition for generalisable AI-image detection.
- **Good at:** Strong research interest for transfer.
- **Weak at:** Unlicensed code means you cannot safely reuse it.
- **Links:** [Repo](https://github.com/YZY-stack/Effort-AIGI-Detection)
- **Popularity:** 241 GitHub stars
- **Discussions that name it:** [1](https://github.com/YZY-stack/Effort-AIGI-Detection/issues/14) · [2](https://github.com/YZY-stack/Effort-AIGI-Detection/issues/16)

### Hikaku

**tool-app** · by Hikaku · SwinV2-base int8 or fp16 params · needs about 0.5 GB of memory (estimate) · runs on browser · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Browser extension for Chrome, Edge and Firefox that flags AI-generated images and videos as you browse, running a SwinV2 detector on-device and showing why.
- **Good at:** No uploads; WebGPU speed; shows reasons.
- **Weak at:** Its own docs list screenshots, glossy product shots and face swaps as failure modes; provenance metadata rarely survives on social platforms.
- **Research note (no link, unverified):** Its maintainers' own notes report catching only part of AI images from Reddit and little AI video, and that metadata survived on none of the sampled images.
- **Links:** [Repo](https://github.com/hikaku-io/hikaku-extension)
- **Popularity:** 404 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A browser extension that quietly flags AI-generated images and video, and shows you why.” [source](https://github.com/hikaku-io/hikaku-extension)

### Jura Trace

**tool-app** · by Jura Labs CIC · ONNX classifier plus gradient-boosted forensic model params · memory need unknown · runs on cpu, apple · licence: AGPL-3.0 · released 2026-09 · active

- **What it does:** Free desktop app for journalists and human-rights groups that reads Content Credentials, looks for editing and AI generation, shows the evidence and leaves the decision to a person, without uploading files.
- **Good at:** Local verification workflow; model cards for its two classifiers; listed as a C2PA validator.
- **Weak at:** Evidence is probabilistic and its guide documents limits.
- **Research note (no link, unverified):** Won the OpenUK Security award in 2026 according to its README.
- **Links:** [Repo](https://github.com/Jura-Labs/jura-trace-dev) · [Home](https://juralabs.org/jura-trace)
- **Popularity:** licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/Jura-Labs/jura-trace-dev/pull/10) · [2](https://github.com/Jura-Labs/jura-trace-dev/pull/9) · [3](https://github.com/Jura-Labs/jura-trace-dev/pull/5) · [4](https://github.com/Jura-Labs/jura-trace-dev/pull/4) · [5](https://github.com/Jura-Labs/jura-trace-dev/pull/41)

### ms-eff-gcvit deepfake video detectors

**neural-model** · by KoreaPeter · 8.9M (b0) up to a larger b5 params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (auto-gated access) · released 2026-06 · active

- **What it does:** Video-classification deepfake detectors in b0 and b5 sizes trained on FaceForensics++, Celeb-DF v2 and KoDF, with high download counts and gated access.
- **Good at:** Tiny b0 builds for video face-swap checks.
- **Weak at:** Gated, so the research could not read the card; detail on training and limits was not verified.
- **Research note (no link, unverified):** High downloads.
- **Links:** [Hugging Face](https://huggingface.co/KoreaPeter/ms-eff-gcvit-deepfake-b0-ff-plus-plus)
- **Family** (as declared on Hugging Face): fine-tuned from [timm/tf_efficientnet_b0.ns_jft_in1k](https://huggingface.co/timm/tf_efficientnet_b0.ns_jft_in1k)
- **Popularity:** 2 Hugging Face likes · 79,153 recent downloads · licence on record: mit

### SigLIP2 plus DINOv2 ensemble (Bombek1)

**neural-model** · by Bombek1 · about 740M with LoRA adapters of about 8M params · needs about 2 GB of memory (estimate) · runs on nvidia, apple · licence: MIT · released 2026-01 · active

- **What it does:** Dual-encoder LoRA detector trained on the OpenFake dataset, designed to stay stable on compressed or degraded images.
- **Good at:** Quality-agnostic behaviour is a stated goal; named generators include Flux, SDXL, Midjourney and DALL-E 3.
- **Weak at:** Evaluation is by the author on public sets; needs a custom model class.
- **Research note (no link, unverified):** Another vendor model card compares against it as a baseline.
- **Links:** [Hugging Face](https://huggingface.co/Bombek1/ai-image-detector-siglip-dinov2)
- **Popularity:** 9 Hugging Face likes · 258 recent downloads · licence on record: mit

### Smaug-AI-Image-Detector

**neural-model** · by Abacus.AI · 439M params · needs about 1 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A fine-tune of EmbeddingGemma-2's vision encoder (audio tower removed) that scores an image as the probability of being AI-generated from three native-resolution crops; GGUF build for llama.cpp.
- **Good at:** Claims strong transfer to real-world (Reddit-style) images; about 1 GB on a GPU; permissive licence.
- **Weak at:** Very new, claims are the vendor's own; no independent reports yet.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/abacusai/Smaug-AI-Image-Detector)
- **Family** (as declared on Hugging Face): fine-tuned from [embeddinggemma-2](../ecosystems-hubs-catalogs/ollama-library.md#embeddinggemma-2)
- **Popularity:** 18 Hugging Face likes · 7,010 recent downloads · licence on record: apache-2.0

### SPAI (spectral AI-image detection)

**neural-model** · by MeVer team (CERTH) · not stated params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** CVPR 2025 method that learns spectral cues and handles images at any resolution.
- **Good at:** Works without resizing the image to a fixed size.
- **Weak at:** Research code; heavy for CPU.
- **Links:** [Repo](https://github.com/mever-team/spai)
- **Popularity:** 91 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/mever-team/spai/issues/8) · [2](https://github.com/mever-team/spai/issues/10) · [3](https://github.com/mever-team/spai/issues/15)

### TruFor

**neural-model** · by GRIP-UNINA · not stated params · memory need unknown · runs on nvidia · licence: research licence (non-commercial; see LICENSE.txt) · released 2022-12 · maintained

- **What it does:** Forgery detection and localisation network that produces a pixel-level tamper map and confidence for splicing and edits, not just a fake probability.
- **Good at:** Shows where an image was manipulated.
- **Weak at:** Non-commercial licence; research code.
- **Links:** [Repo](https://github.com/grip-unina/TruFor)
- **Popularity:** 291 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “TruFor is a forensic framework that can be applied to a large variety of image manipulation methods, from classic cheapfakes to more recent manipulations based on deep learning.” [source](https://github.com/grip-unina/TruFor)
- **Discussions that name it:** [1](https://github.com/grip-unina/TruFor/issues/31) · [2](https://github.com/grip-unina/TruFor/issues/11) · [3](https://github.com/grip-unina/TruFor/issues/6) · [4](https://github.com/grip-unina/TruFor/issues/9) · [5](https://github.com/grip-unina/TruFor/issues/2)

### UniversalFakeDetect (UnivFD)

**neural-model** · by University of Wisconsin-Madison · CLIP ViT-L/14 features plus a linear head params · needs about 1.7 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2023-02 · maintained

- **What it does:** Uses frozen CLIP ViT-L/14 image features with a tiny linear fake-or-real head, which transfers across generators better than detectors trained on one GAN.
- **Good at:** Simple, understandable method; tiny task-specific weights.
- **Weak at:** Frozen CLIP features miss low-level artifacts; newer methods report gains on diffusion images.
- **What people say:** Users find the project hard to run: the dataset is not included, requirements are missing, and one run failed with an empty dataset. Others could not find the nearest-neighbour method from the paper in the published code.
- **Links:** [Repo](https://github.com/WisconsinAIVision/UniversalFakeDetect)
- **Discussion:** [1](https://github.com/WisconsinAIVision/UniversalFakeDetect/issues/22) · [2](https://github.com/WisconsinAIVision/UniversalFakeDetect/issues/5) · [3](https://github.com/WisconsinAIVision/UniversalFakeDetect/issues/12) · [4](https://github.com/WisconsinAIVision/UniversalFakeDetect/issues/14)
- **Popularity:** 383 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/WisconsinAIVision/UniversalFakeDetect/issues/13)

### AI-image-detector and sdxl-detector

**neural-model** · by umm-maybe; Organika · 86M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: umm-maybe CC-BY-4.0 (card body says CC BY-ND 4.0); sdxl-detector CC-BY-NC-3.0 (non-commercial) · released 2022-10 · superseded

- **What it does:** ViT classifiers for AI art; the 2022 model was a proof of concept for older generators, and Organika's sdxl-detector is its updated version for SDXL-era images.
- **Good at:** Historic baseline widely copied by tutorials and Spaces.
- **Weak at:** Trained on old generators; the author says it is not a deepfake photo detector and webcam or screenshot images confuse it.
- **What people say:** Users ask for Transformers.js and ONNX ports and about licensing; a thread on sdxl-detector asks about pickle imports in its training files.
- **Links:** [Hugging Face](https://huggingface.co/umm-maybe/AI-image-detector)
- **Discussion:** [1](https://huggingface.co/umm-maybe/AI-image-detector/discussions/3) · [2](https://huggingface.co/Organika/sdxl-detector/discussions/5)
- **Popularity:** 102 Hugging Face likes · 75,461 recent downloads · licence on record: cc-by-4.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Furthermore the intended scope of this tool is artistic images; that is to say, it is not a deepfake photo detector, and general computer imagery (webcams, screenshots, etc.) may throw it off.” [source](https://huggingface.co/umm-maybe/AI-image-detector)

### deepfake_vs_real_image_detection

**neural-model** · by dima806 · 86M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-10 · stale

- **What it does:** A ViT-base face deepfake classifier that was among the first popular Hub checkpoints for this task.
- **Good at:** Light baseline for face fakes from the 2023 era.
- **Weak at:** Dated generator coverage; the discussion says the author later removed or deprecated it.
- **What people say:** A user posted that the model had been removed or deprecated by the author even though they used it in a project.
- **Links:** [Hugging Face](https://huggingface.co/dima806/deepfake_vs_real_image_detection)
- **Family** (as declared on Hugging Face): fine-tuned from [google/vit-base-patch16-224-in21k](https://huggingface.co/google/vit-base-patch16-224-in21k)
- **Discussion:** [1](https://huggingface.co/dima806/deepfake_vs_real_image_detection/discussions/1)
- **Popularity:** 60 Hugging Face likes · 3,977 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Beware that this model is trained on a dataset collected about 3 years ago.” [source](https://huggingface.co/dima806/deepfake_vs_real_image_detection)

### DFDC challenge winner (selimsef)

**neural-model** · by community (Selim Seferbekov) · ensemble of EfficientNets params · memory need unknown · runs on nvidia · licence: MIT · released 2020-06 · stale

- **What it does:** Open solution that won the Facebook Deepfake Detection Challenge using an ensemble of EfficientNet face-crop classifiers.
- **Good at:** Documented training and inference code from a famous competition.
- **Weak at:** 2019-2020 face-swap data; not updated since 2023.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/selimsef/dfdc_deepfake_challenge)
- **Popularity:** 868 GitHub stars · licence on record: MIT

### DMimageDetection

**neural-model** · by GRIP-UNINA · ResNet-50 class params · memory need unknown · runs on nvidia, cpu · licence: Apache-2.0 · released 2022-11 · stale

- **What it does:** Detector for diffusion-model images with a published training and testing pipeline.
- **Good at:** Open weights from a respected media-forensics group.
- **Weak at:** Tuned to 2022-era diffusion models.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/grip-unina/DMimageDetection)
- **Popularity:** 242 GitHub stars · licence on record: Apache-2.0

### MesoNet

**neural-model** · by Afchar and Nozick · tiny (about 28k parameters) params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2018-04 · superseded

- **What it does:** Compact CNNs (Meso-4) that detect face video forgeries by mesoscopic features, a landmark early paper.
- **Good at:** Runs anywhere; instructive baseline.
- **Weak at:** Predates modern generators; trained on 2018 fakes.
- **Research note (no link, unverified):** Still in tutorials.
- **Links:** [Repo](https://github.com/DariusAf/MesoNet)
- **Popularity:** 306 GitHub stars · licence on record: Apache-2.0

## Where to watch

- huggingface.co/buildborderless and the OpenSight project
- github.com/ant-research/Awesome-AIGC-Image-Video-Detection
- github.com/Daisy-Zhang/Awesome-Deepfakes-Detection
- r/MachineLearning, r/computervision, r/OSINT
