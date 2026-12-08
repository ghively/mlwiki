# Photo quality metrics

*Family: [Long-tail domains](README.md) · 21 entries · maturity: moving-fast · researched 2026-12-02*

Scores how sharp, clean, well exposed or pleasing a photo is without needing a reference image, so a library can be sorted, culled or filtered automatically.

**Uses:** Photo culling and keeper picking; Filtering training data for image generators; Rejecting blurry or badly exposed uploads; Ranking outputs of upscalers and denoisers; Choosing crops and thumbnails

## State of play

The field has three layers. Classic statistics (Laplacian-variance blur checks, NIQE, BRISQUE) are tiny, run anywhere and still do the first-pass blur and noise rejection. Small learned scorers (NIMA, MUSIQ, MANIQA, TOPIQ, CLIP-IQA, the LAION CLIP+MLP aesthetic head and its SigLIP successor) run on a CPU or a small GPU and are the workhorses behind culling tools. Since 2024 the active work is vision-language scorers (Q-Align, DeQA-Score, VisualQuality-R1) and in June 2026 Q-ReAlign rebuilt the Q-Align idea on a Qwen3.5 backbone in 0.8B, 4B and 9B sizes, with the 0.8B model small enough for a CPU. Most practitioner tooling is gathered in pyiqa, but its licence moved to non-commercial (PolyForm Noncommercial plus an NTU S-Lab licence, and CC BY-NC-SA weights), which matters for any product use. Open problems: aesthetics is subjective and scores do not transfer well between portraits, landscapes and illustrations, and most scorers were trained on web JPEGs rather than RAW files.

## What's still missing

No actively maintained, permissively licensed general-purpose IQA toolbox with commercial-friendly weights; no good open scorer specialised for portraits and face photos; almost nothing trained on RAW sensor data rather than web JPEGs.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Aesthetic Predictor V2.5 (SigLIP)](#aesthetic-predictor-v25-siglip) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | AGPL-3.0 | maintained |
| [BRISQUE and NIQE (opinion-unaware classics)](#brisque-and-niqe-opinion-unaware-classics) | classical-method | 0.1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (opencv_contrib and piq); pyiqa port non-commercial | maintained |
| [CLIP-IQA and CLIP-IQA+](#clip-iqa-and-clip-iqa) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | repo licence not stated (NOASSERTION); pyiqa port is non-commercial | maintained |
| [DeQA-Score](#deqa-score) | neural-model | 9 GB | ≤16 GB | nvidia | MIT | maintained |
| [Facet](#facet) | tool-app | ? | ? | cpu, nvidia, apple | MIT for the app; some default models (pyiqa TOPIQ and LIQE, InsightFace weights) are non-commercial, with a commercial mode that swaps in permissive ones | active |
| [imagededup](#imagededup) | library | 0.2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [imagehash](#imagehash) | library | 50 MB | ≤16 GB | cpu, browser | BSD-2-Clause | active |
| [Kawai aesthetic scorer (ConvNeXt V2)](#kawai-aesthetic-scorer-convnext-v2) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Laplacian-variance blur check (OpenCV)](#laplacian-variance-blur-check-opencv) | classical-method | 50 MB | ≤16 GB | cpu, phone, browser, mcu | Apache-2.0 (OpenCV) | maintained |
| [PixCull](#pixcull) | tool-app | ? | ? | cpu, apple | MIT | active |
| [pyiqa (IQA-PyTorch)](#pyiqa-iqa-pytorch) | library | 1 GB | ≤16 GB | cpu, nvidia, apple | PolyForm-Noncommercial-1.0.0 plus NTU S-Lab licence for some components; weights repo is CC-BY-NC-SA-4.0 | active |
| [Q-ReAlign (Mini 0.8B, Lite 4B, Pro 9B)](#q-realign-mini-08b-lite-4b-pro-9b) | neural-model | 2.5 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 on the Hugging Face weights; GitHub repo has no licence file | active |
| [TOPIQ (top-down image quality transformer)](#topiq-top-down-image-quality-transformer) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | non-commercial (ships through pyiqa) | maintained |
| [VisualQuality-R1-7B](#visualquality-r1-7b) | neural-model | 6 GB | ≤16 GB | nvidia, apple | MIT on Hugging Face; Apache-2.0 on GitHub | maintained |
| [cafe_aesthetic (cafeai)](#cafe_aesthetic-cafeai) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | AGPL-3.0 | stale |
| [LAION aesthetic predictor (improved-aesthetic-predictor, CLIP ViT-L/14 plus MLP)](#laion-aesthetic-predictor-improved-aesthetic-predictor-clip-vit-l14-plus-mlp) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | stale |
| [MANIQA](#maniqa) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [MUSIQ](#musiq) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 for the google-research code; the pyiqa PyTorch port is non-commercial | stale |
| [NIMA (idealo Keras version and LiteRT port)](#nima-idealo-keras-version-and-litert-port) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, phone, browser | Apache-2.0 | superseded |
| [PickScore and ImageReward](#pickscore-and-imagereward) | neural-model | 2.5 GB | ≤16 GB | nvidia, cpu | MIT (PickScore); Apache-2.0 (ImageReward) | stale |
| [Q-Align / OneAlign](#q-align--onealign) | neural-model | 5 GB | ≤16 GB | nvidia | MIT on the Hugging Face weights; GitHub licence not declared | superseded |

## Entries

### Aesthetic Predictor V2.5 (SigLIP)

**neural-model** · by community (discus0434) · ~400M SigLIP so400m backbone plus small head params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: AGPL-3.0 · released 2024-05 · maintained

- **What it does:** Rates image aesthetics from 1 to 10 using a SigLIP so400m backbone, extending the LAION-style predictor to illustrations and anime as well as photos; a ComfyUI node exists.
- **Good at:** More robust than the CLIP-based predecessor across styles including illustrations.
- **Weak at:** AGPL licence is awkward for products; not meant for face photos; last pushed December 2024.
- **What people say:** In an issue someone asked whether it can rate face photos and the author replied it is not suitable for that. A second issue notes the head has no activation functions between layers.
- **Links:** [Repo](https://github.com/discus0434/aesthetic-predictor-v2-5) · [Home](https://pypi.org/project/aesthetic-predictor-v2-5/2024.5.28)
- **Discussion:** [1](https://github.com/discus0434/aesthetic-predictor-v2-5/issues/14)
- **Popularity:** 444 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/discus0434/aesthetic-predictor-v2-5/issues/3) · [2](https://github.com/discus0434/aesthetic-predictor-v2-5/issues/12)

### BRISQUE and NIQE (opinion-unaware classics)

**classical-method** · by community (UT Austin methods; OpenCV contrib, piq and pyiqa implementations) · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (opencv_contrib and piq); pyiqa port non-commercial · released 2012 · maintained

- **What it does:** Statistical models of natural image statistics that flag noise, compression and blur without any deep network; BRISQUE uses a trained regressor on those statistics and NIQE needs no human ratings at all.
- **Good at:** Training-free, CPU-only quality signal for technical defects.
- **Weak at:** Does not understand content or aesthetics and can be fooled by stylised or heavily processed images.
- **What people say:** Users run into implementation differences between libraries (pyiqa has separate Matlab-matching variants) and occasional errors when scoring folders of images.
- **Links:** [Repo](https://github.com/opencv/opencv_contrib)
- **Discussion:** [1](https://github.com/chaofengc/IQA-PyTorch/issues/237)
- **Popularity:** 10,247 GitHub stars · licence on record: Apache-2.0

### CLIP-IQA and CLIP-IQA+

**neural-model** · by community (Jianyi Wang et al., NTU) · unknown params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: repo licence not stated (NOASSERTION); pyiqa port is non-commercial · released 2022-12 · maintained

- **What it does:** Uses a CLIP model and antonym prompts such as 'good photo' versus 'bad photo' to rate the look and feel of an image with little or no training; the plus version adds a small learned prompt.
- **Good at:** Cheap zero-shot-style scoring; can be pointed at other attributes with different prompts.
- **Weak at:** Less precise on subtle technical defects; the original repo has not been updated since 2023.
- **What people say:** Mentioned in practitioner shortlists as the CLIP-based entry next to MUSIQ and MANIQA. No substantial fresh community discussion found.
- **Links:** [Repo](https://github.com/IceClear/CLIP-IQA)
- **Discussion:** [1](https://github.com/chaofengc/IQA-PyTorch/issues/247)
- **Popularity:** 503 GitHub stars
- **Discussions that name it:** [1](https://github.com/IceClear/CLIP-IQA/issues/5) · [2](https://github.com/IceClear/CLIP-IQA/issues/1) · [3](https://github.com/IceClear/CLIP-IQA/issues/3) · [4](https://github.com/IceClear/CLIP-IQA/issues/16) · [5](https://github.com/IceClear/CLIP-IQA/issues/17)

### DeQA-Score

**neural-model** · by community (Zhiyuan You et al.) · 8.2B params · needs about 9 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-01 · maintained

- **What it does:** A multimodal LLM that regresses image quality scores by learning the whole distribution of human ratings rather than a single number, published at CVPR 2025.
- **Good at:** Fine-tuning a quality scorer on your own rated images; MIT licence.
- **Weak at:** 8B in bf16 does not fit 16 GB, so it needs 8-bit or 4-bit; most issues are about training and LoRA rather than easy inference.
- **What people say:** The issue tracker is dominated by training questions (label distribution generation, LoRA fine-tuning, training on new datasets), so it behaves more like a research recipe than a drop-in scorer.
- **Links:** [Hugging Face](https://huggingface.co/zhiyuanyou/DeQA-Score-Mix3) · [Repo](https://github.com/zhiyuanyou/DeQA-Score)
- **Family** (as declared on Hugging Face): fine-tuned from [MAGAer13/mplug-owl2-llama2-7b](https://huggingface.co/MAGAer13/mplug-owl2-llama2-7b)
- **Discussion:** [1](https://github.com/zhiyuanyou/DeQA-Score/issues/2) · [2](https://github.com/zhiyuanyou/DeQA-Score/issues/9)
- **Popularity:** 258 GitHub stars · 8 Hugging Face likes · 5,174 recent downloads · licence on record: mit

### Facet

**tool-app** · by community (ncoevoet) · multiple models params · memory need unknown · runs on cpu, nvidia, apple · licence: MIT for the app; some default models (pyiqa TOPIQ and LIQE, InsightFace weights) are non-commercial, with a commercial mode that swaps in permissive ones · released 2026 · active

- **What it does:** A local photo culling and library app that scores each image on nine dimensions (aesthetics, composition, face quality, eye sharpness, technical sharpness, colour, exposure, saliency, dynamic range), finds bursts and blinks, and offers a web gallery with semantic search and an MCP endpoint.
- **Good at:** Turns the scorer zoo into a finished culling workflow with burst grouping, blink detection, RAW support and Lightroom or darktable sidecar export; CPU-only works, GPU optional.
- **Weak at:** Needs Python and the best models want a GPU; README itself says the aesthetic score is approximate and you should tune weights to your taste.
- **What people say:** A new project with a steady stream of releases; early issues are about GPU detection and Mac support. Its README is candid that non-commercial model licences are mixed in by default.
- **Links:** [Repo](https://github.com/ncoevoet/facet)
- **Discussion:** [1](https://github.com/ncoevoet/facet/issues/4) · [2](https://github.com/ncoevoet/facet/pull/2)
- **Popularity:** 418 GitHub stars

### imagededup

**library** · by idealo · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2019 · maintained

- **What it does:** Finds exact and near-duplicate images using perceptual hashes (PHash, DHash, WHash, AHash) or a CNN embedding, with evaluation helpers.
- **Good at:** Collapsing burst shots and re-exports before any quality scoring; no GPU needed.
- **Weak at:** Hash methods miss crops and heavy edits; CNN mode needs a model download; last release is not recent.
- **What people say:** A Kaggle user reused imagededup to find duplicate images with PHash and shared the notebook so others could fork it on their own data. Another user found its pinned Pillow version too strict for a library that other applications depend on.
- **Links:** [Repo](https://github.com/idealo/imagededup)
- **Discussion:** [1](https://news.ycombinator.com/item?id=21178069) · [2](https://news.ycombinator.com/item?id=21179015) · [3](https://news.ycombinator.com/item?id=21460253)
- **Popularity:** 5,689 GitHub stars · licence on record: Apache-2.0

### imagehash

**library** · by community (Johannes Buchner) · needs about 50 MB of memory (estimate) · runs on cpu, browser · licence: BSD-2-Clause · released 2013 · active

- **What it does:** Tiny Python library of perceptual hashes (average, perceptual, difference, wavelet, colour) for comparing images by hash distance.
- **Good at:** Fast burst and near-duplicate grouping with no model at all.
- **Weak at:** Hashes compare whole-image structure, so they say nothing about which duplicate is the better shot.
- **What people say:** One developer built a lookup over millions of images from booru sites on top of imagehash, calling it not too hard to build yourself. Perceptual hashing with this library is used for near-duplicate matching at that scale.
- **Links:** [Repo](https://github.com/JohannesBuchner/imagehash)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9868607)
- **Popularity:** 3,890 GitHub stars · licence on record: BSD-2-Clause
- **Discussions that name it:** [1](https://github.com/JohannesBuchner/imagehash/pull/120) · [2](https://github.com/JohannesBuchner/imagehash/pull/14)

### Kawai aesthetic scorer (ConvNeXt V2)

**neural-model** · by community (kawaimasa) · ~0.2B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** A ConvNeXt V2 regression model that outputs a single aesthetic score, with an ONNX export published by another user for CPU use.
- **Good at:** Permissively licensed scoring that runs without CLIP or a vision-language model.
- **Weak at:** Card is thin and the scoring scale is the author's own, so scores should be calibrated on your own images before use.
- **Research note (no link, unverified):** Very new with under a hundred monthly downloads; no discussion found, listed because it is one of few Apache-2.0 aesthetic scorers.
- **Links:** [Hugging Face](https://huggingface.co/kawaimasa/kawai-aesthetic-scorer-convnextv2)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/convnextv2-large-22k-384](https://huggingface.co/facebook/convnextv2-large-22k-384)
- **Popularity:** 5 Hugging Face likes · 74 recent downloads · licence on record: apache-2.0

### Laplacian-variance blur check (OpenCV)

**classical-method** · by community (OpenCV) · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: Apache-2.0 (OpenCV) · released 2015 · maintained

- **What it does:** Computes the variance of the Laplacian of a grayscale image; low variance means few edges and therefore probable blur. A tiled variant takes the best tile so a sharp subject on a soft background is not rejected.
- **Good at:** Instant, dependency-light blur rejection on any device; the right first filter before any neural scorer.
- **Weak at:** Cannot tell deliberate shallow depth of field from missed focus, and the threshold depends on resolution and content.
- **What people say:** A long-running Hacker News staple (2015 OpenCV post, a 2019 mobile JavaScript port, a 2026 browser frame extractor); culling tool write-ups still recommend the tiled variant.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Discussion:** [1](https://news.ycombinator.com/item?id=10185707) · [2](https://news.ycombinator.com/item?id=19939421)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### PixCull

**tool-app** · by community (ChrisChen667788) · unknown params · memory need unknown · runs on cpu, apple · licence: MIT · released 2025 · active

- **What it does:** A local-first culling tool with a six-axis rubric (blur, eye state, exposure, composition and others) that writes XMP and IPTC ratings for Lightroom and Capture One.
- **Good at:** Local-only operation and sidecar export into photographer workflows.
- **Weak at:** Short track record; one user reports that model loading still needs the network even when the cache is warm.
- **What people say:** Issues report offline model loading failing with HTTP 425 and a Unicode decode bug, typical of a young project.
- **Links:** [Repo](https://github.com/ChrisChen667788/pixcull)
- **Discussion:** [1](https://github.com/ChrisChen667788/pixcull/issues/3)
- **Popularity:** 143 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ChrisChen667788/pixcull/pull/4) · [2](https://github.com/ChrisChen667788/pixcull/issues/5)

### pyiqa (IQA-PyTorch)

**library** · by community (Chaofeng Chen) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: PolyForm-Noncommercial-1.0.0 plus NTU S-Lab licence for some components; weights repo is CC-BY-NC-SA-4.0 · released 2022 · active

- **What it does:** One PyTorch toolbox that wraps dozens of full-reference and no-reference quality and aesthetic metrics (NIQE, BRISQUE, NIMA, MUSIQ, TOPIQ, CLIP-IQA, MANIQA, LIQE, ARNIQA, Q-Align and, since mid-2026, Q-ReAlign) behind a single create_metric call and a CLI.
- **Good at:** Trying many metrics side by side with one API, batch scoring a folder, using metrics as losses; very actively maintained with new metrics added every few months.
- **Weak at:** Licence is now non-commercial, so it cannot simply be dropped into a commercial product; some metrics fail on batches or odd inputs.
- **What people say:** Users in the issue tracker ask how to choose a small, trustworthy subset of metrics and the maintainer's answer is that the IQA field is more complicated than expected, so combine rather than trust one. Apple Silicon users report it runs on MPS, though the maintainer had not tested it there.
- **Links:** [Repo](https://github.com/chaofengc/IQA-PyTorch) · [Home](https://pypi.org/project/pyiqa)
- **Discussion:** [1](https://github.com/chaofengc/IQA-PyTorch/issues/247) · [2](https://github.com/chaofengc/IQA-PyTorch/issues/190)
- **Popularity:** 3,461 GitHub stars
- **Discussions that name it:** [1](https://github.com/chaofengc/IQA-PyTorch/issues/195)

### Q-ReAlign (Mini 0.8B, Lite 4B, Pro 9B)

**neural-model** · by Q-Future · 0.8B / 4B / 9B params · needs about 2.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 on the Hugging Face weights; GitHub repo has no licence file · released 2026-06 · active

- **What it does:** A Q-Align-style judge on a Qwen3.5 vision-language backbone that rates image quality, image aesthetics or video quality by reading the probability of the words excellent, good, fair, poor and bad and turning them into one score.
- **Good at:** Small enough for consumer GPUs and the card says the 0.8B model needs under 4 GB and can run on CPU; one model covers quality, aesthetics and video; available inside pyiqa.
- **Weak at:** Very new with little independent testing; needs recent transformers (5.x); 9B model needs quantisation to fit 16 GB comfortably.
- **What people say:** Early issues ask about vLLM serving of the 0.8B model and how to restrict it to the aesthetic task. Facet's August 2026 release notes mention adding Q-ReAlign as a scorer.
- **Links:** [Hugging Face](https://huggingface.co/q-future/Q-ReAlign-Mini-0.8B) · [Repo](https://github.com/Q-Future/Q-ReAlign)
- **Discussion:** [1](https://github.com/Q-Future/Q-ReAlign/issues/3) · [2](https://github.com/ncoevoet/facet/pull/103)
- **Popularity:** 475 GitHub stars · 7 Hugging Face likes · 33,020 recent downloads · licence on record: apache-2.0

### TOPIQ (top-down image quality transformer)

**neural-model** · by community (Chaofeng Chen et al.) · unknown params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: non-commercial (ships through pyiqa) · released 2023 · maintained

- **What it does:** A no-reference and full-reference quality network that uses a coarse-to-fine attention design on a CNN backbone; pyiqa offers variants trained on KonIQ, FLIVE and SPAQ plus a face-quality variant and an aesthetic variant.
- **Good at:** Good general photo quality score at modest cost; has a face-quality model; used as a default scorer in the Facet culling app.
- **Weak at:** Only obtainable through the non-commercial pyiqa weights; scores from different training sets are not interchangeable.
- **What people say:** Appears in practitioner shortlists for super-resolution evaluation next to Q-Align, CLIP-IQA+, MUSIQ and MANIQA. Facet's own docs flag TOPIQ as a non-commercial default model.
- **Links:** [Repo](https://github.com/chaofengc/IQA-PyTorch) · [Paper](https://arxiv.org/abs/2308.03060)
- **Discussion:** [1](https://github.com/chaofengc/IQA-PyTorch/issues/247)
- **Popularity:** 3,461 GitHub stars

### VisualQuality-R1-7B

**neural-model** · by community (Tianhe Wu et al.) · 8.3B (Qwen2.5-VL 7B) params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: MIT on Hugging Face; Apache-2.0 on GitHub · released 2025-05 · maintained

- **What it does:** A reinforcement-learning trained vision-language model that both describes image quality in words and gives a rating, a reasoning-style alternative to Q-Align; MLX 4-bit and GGUF builds exist.
- **Good at:** Gives a written explanation of what is wrong with an image, useful when you need to know why a photo was rejected.
- **Weak at:** Slow compared with a 0.8B scorer; training needs large GPUs and users report out-of-memory trouble even on 80 GB cards.
- **What people say:** Issues are about training memory and reproducing paper tables rather than inference. Users have asked why some scores come out below 1.0.
- **Links:** [Hugging Face](https://huggingface.co/TianheWu/VisualQuality-R1-7B) · [Repo](https://github.com/TianheWu/VisualQuality-R1)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-VL 3B / 7B](../vision/small-vision-language-models-image-chat.md#qwen25-vl-3b--7b)
- **Discussion:** [1](https://github.com/TianheWu/VisualQuality-R1/issues/7) · [2](https://github.com/TianheWu/VisualQuality-R1/issues/11)
- **Popularity:** 203 GitHub stars · 17 Hugging Face likes · 842 recent downloads · licence on record: mit

### cafe_aesthetic (cafeai)

**neural-model** · by community (cafeai) · ViT-class (size not on card) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: AGPL-3.0 · released 2022-11 · stale

- **What it does:** A small image classifier from the cafeai community that labels an image as aesthetic or not and was widely used to filter image-generation training sets.
- **Good at:** Cheap first-pass filtering of large image folders on CPU or a small GPU.
- **Weak at:** AGPL licence is awkward for products; trained on web and generated art rather than camera photographs; no updates since 2022.
- **Research note (no link, unverified):** Mostly met as a pipeline stage in dataset-filtering scripts rather than discussed on its own; its download count (about 1.5k in the last month) is small next to the LAION predictor.
- **Links:** [Hugging Face](https://huggingface.co/cafeai/cafe_aesthetic)
- **Popularity:** 56 Hugging Face likes · 1,552 recent downloads · licence on record: agpl-3.0

### LAION aesthetic predictor (improved-aesthetic-predictor, CLIP ViT-L/14 plus MLP)

**neural-model** · by LAION (Christoph Schuhmann) · ~300M with CLIP backbone (head is tiny) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2022-09 · stale

- **What it does:** A small MLP on frozen CLIP ViT-L/14 embeddings that rates how much people would like an image on a 1 to 10 scale; it was used to filter LAION-5B and many diffusion training sets.
- **Good at:** Cheap bulk scoring of web-style photos and art; a one-file model that is easy to re-implement; many Hugging Face ports.
- **Weak at:** Trained on a narrow notion of appeal, so it favours certain art looks and is not a technical sharpness or noise detector.
- **What people say:** Users keep asking basic questions about its score range (1 to 10 per the LAION write-up) and how it differs from the LAION blog post, showing it is widely copied but thinly documented. Repo has had no real updates since mid-2024.
- **Links:** [Hugging Face](https://huggingface.co/shunk031/aesthetics-predictor-v2-sac-logos-ava1-l14-linearMSE) · [Repo](https://github.com/christophschuhmann/improved-aesthetic-predictor)
- **Discussion:** [1](https://github.com/christophschuhmann/improved-aesthetic-predictor/issues/15)
- **Popularity:** 1,349 GitHub stars · 11 Hugging Face likes · 8,617 recent downloads · licence on record: Apache-2.0

### MANIQA

**neural-model** · by IIGROUP (Sidi Yang et al.) · unknown params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022 · stale

- **What it does:** A multi-dimension attention network built on a ViT backbone that won the no-reference track of a 2022 perceptual quality challenge, aimed at artefacts from GAN-based restoration.
- **Good at:** Judging outputs of restoration and upscaling models; permissive code licence.
- **Weak at:** Heavier than the MobileNet-class scorers and not updated since 2023.
- **What people say:** Listed in user shortlists for scoring super-resolution output. Third-party weight copies on Hugging Face have no cards, so weights are best taken from the original repo.
- **Links:** [Repo](https://github.com/IIGROUP/MANIQA)
- **Discussion:** [1](https://github.com/chaofengc/IQA-PyTorch/issues/247)
- **Popularity:** 431 GitHub stars · licence on record: Apache-2.0

### MUSIQ

**neural-model** · by Google Research · unknown params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 for the google-research code; the pyiqa PyTorch port is non-commercial · released 2021 · stale

- **What it does:** A multi-scale vision transformer that scores an image at its native resolution instead of resizing it, so it does not hide blur or compression artefacts.
- **Good at:** Quality scoring on full-size or odd-aspect photos; variants for KonIQ, SPAQ, PaQ-2-PiQ and AVA aesthetic.
- **Weak at:** Original release is TensorFlow and no longer actively developed; most people use the pyiqa port.
- **What people say:** Still one of the metrics people pick for a short list of no-reference metrics, usually alongside MANIQA and TOPIQ. No substantial fresh community discussion found.
- **Links:** [Repo](https://github.com/google-research/google-research) · [Home](https://github.com/chaofengc/IQA-PyTorch)
- **Discussion:** [1](https://github.com/chaofengc/IQA-PyTorch/issues/247)
- **Popularity:** 39,634 GitHub stars · licence on record: Apache-2.0

### NIMA (idealo Keras version and LiteRT port)

**neural-model** · by idealo (Google paper); LiteRT port by community · ~3.5M each (MobileNet) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, phone, browser · licence: Apache-2.0 · released 2018 · superseded

- **What it does:** Two MobileNet models, one for aesthetic appeal (trained on AVA) and one for technical quality (trained on TID2013), each predicting a 1 to 10 score distribution; a 2026 LiteRT port runs both on a phone GPU at about 6 MB each.
- **Good at:** Tiny and fast; good fit for on-device or in-browser rough ranking.
- **Weak at:** The technical model generalises poorly because the training set is small and synthetic; the idealo repository is archived.
- **What people say:** The idealo maintainer said in the issue tracker that the technical model was not good enough for their own production use, and a user found its predictions bunched in a narrow range that tracked only heavy distortion.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/NIMA-LiteRT) · [Repo](https://github.com/idealo/image-quality-assessment)
- **Discussion:** [1](https://github.com/idealo/image-quality-assessment/issues/19)
- **Popularity:** 2,240 GitHub stars · 3 Hugging Face likes · 542 recent downloads · licence on record: apache-2.0

### PickScore and ImageReward

**neural-model** · by Stability and Tel Aviv (PickScore); Tsinghua and Zhipu (ImageReward) · ~1B (PickScore, CLIP-H); ImageReward similar scale params · needs about 2.5 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT (PickScore); Apache-2.0 (ImageReward) · released 2023-04 · stale

- **What it does:** Preference scorers trained on human choices between AI-generated images for the same prompt, used to rank or filter text-to-image outputs.
- **Good at:** Picking the best of several generations for a prompt; widely used as a reward signal.
- **Weak at:** Only meaningful for generated images against a prompt; not a general photo quality score.
- **Research note (no link, unverified):** Very high download counts on Hugging Face (PickScore is in the hundreds of thousands) show wide use as a ranking tool; no maintained discussion found.
- **Links:** [Hugging Face](https://huggingface.co/yuvalkirstain/PickScore_v1) · [Repo](https://github.com/zai-org/ImageReward)
- **Popularity:** 1,712 GitHub stars · 53 Hugging Face likes · 311,628 recent downloads · licence on record: Apache-2.0

### Q-Align / OneAlign

**neural-model** · by Q-Future (NTU) · 7B (mPLUG-Owl2) params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: MIT on the Hugging Face weights; GitHub licence not declared · released 2023-12 · superseded

- **What it does:** The original vision-language quality scorer that turns rating words into a score for image quality, image aesthetics and video quality in one model; pyiqa offers a 4-bit build.
- **Good at:** Ranked highly in practitioner metric shortlists for judging restoration and generation outputs.
- **Weak at:** Tied to an old mPLUG-Owl2 code path that breaks with newer transformers versions; superseded by Q-ReAlign.
- **What people say:** Issues show recurring breakage such as KeyError MPLUGOwl2Config and missing mlp_bias attributes after library updates. A user shortlist for metric selection put qalign 4-bit at the top of the no-reference list.
- **Links:** [Hugging Face](https://huggingface.co/q-future/one-align) · [Repo](https://github.com/Q-Future/Q-Align)
- **Discussion:** [1](https://github.com/Q-Future/Q-Align/issues/42) · [2](https://github.com/chaofengc/IQA-PyTorch/issues/247)
- **Popularity:** 638 GitHub stars · 46 Hugging Face likes · 18,241 recent downloads · licence on record: mit

## Where to watch

- github.com/chaofengc/IQA-PyTorch
- github.com/chaofengc/Awesome-Image-Quality-Assessment
- huggingface.co/q-future
- github.com/ncoevoet/facet
- r/photography and r/AskPhotography on culling workflows
