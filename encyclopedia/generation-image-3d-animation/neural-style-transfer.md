# Neural style transfer

*Family: [Generation: image, 3D & animation](README.md) · 13 entries · maturity: mature · researched 2026-12-02*

Re-renders a content image in the look of a style image or style prompt (painting, anime, sketch) while keeping the content's structure.

**Uses:** Photo filters and art effects in apps, including on phones; Turning photos into anime or painted looks; Style-consistent asset generation for games and design; Teaching and experimentation with CNN feature statistics

## State of play

Classic optimisation-based style transfer (Gatys) and the feed-forward successors (per-style fast networks, AdaIN, Magenta's arbitrary-style model) are solved, tiny and run on CPUs and phones, but the reference implementations are old or archived (the AdaIN PyTorch port was archived in 2024-02 and Magenta in 2026-01). Quality-focused work moved to diffusion: IP-Adapter-style image prompting, InstantStyle and StyleShot style encoders, and training-free attention injection such as StyleID. The newest approach is a style-reference LoRA on an image-edit model (Qwen-Image-Edit, FLUX Kontext), which takes a content and a style image and needs only an edit-model base. The split is now clear: tiny CNN models for real-time or on-device use, diffusion adapters for quality on a 8-16 GB GPU. StyleID's README asks for more than 20 GB of GPU memory, so it is outside this catalogue's footprint limit.

## What's still missing

No actively maintained, permissively licensed tiny arbitrary-style model for phones (Magenta and pytorch-AdaIN are both archived). Video style transfer with temporal consistency has no small open model found. Best-quality diffusion methods need an 8 to 16 GB GPU or more; StyleID needs over 20 GB.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CycleGAN and pix2pix](#cyclegan-and-pix2pix) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | see repository LICENSE (not shown on the page) | maintained |
| [Fast Neural Style (PyTorch example, ExecuTorch exports)](#fast-neural-style-pytorch-example-executorch-exports) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone | BSD-3-Clause (ExecuTorch exports); example repo licence not shown on the page | maintained |
| [img2img-turbo (pix2pix-turbo, CycleGAN-Turbo)](#img2img-turbo-pix2pix-turbo-cyclegan-turbo) | neural-model | ? | ? | nvidia | MIT | maintained |
| [IP-Adapter (style and image-prompt adapters)](#ip-adapter-style-and-image-prompt-adapters) | neural-model | 4 GB | ≤16 GB | nvidia, amd, apple | Apache-2.0 | maintained |
| [neural-style-pt](#neural-style-pt) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, amd | MIT | maintained |
| [Style-transfer LoRA for Qwen-Image-Edit-2511 (zooeyy)](#style-transfer-lora-for-qwen-image-edit-2511-zooeyy) | neural-model | ? | ? | nvidia | Apache-2.0 (the base is also Apache-2.0) | active |
| [AdaIN (pytorch-AdaIN)](#adain-pytorch-adain) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [AnimeGANv2 (PyTorch port)](#animeganv2-pytorch-port) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, browser | MIT | stale |
| [CSGO (content-style composition)](#csgo-content-style-composition) | neural-model | ? | ? | nvidia | Apache-2.0 | stale |
| [InstantStyle](#instantstyle) | neural-model | 8 GB | ≤16 GB | nvidia | not stated for code; checkpoints follow the IP-Adapter licence (Apache-2.0) | stale |
| [Magenta arbitrary-image-stylization](#magenta-arbitrary-image-stylization) | neural-model | 0.5 GB | ≤16 GB | cpu, phone, browser, nvidia | not stated on the page; check the repo LICENSE | stale |
| [StyleShot](#styleshot) | neural-model | 4 GB | ≤16 GB | nvidia | MIT on the card, with a stated research, personal and non-commercial disclaimer | stale |
| [StyTR-2](#stytr-2) | neural-model | ? | ? | nvidia, cpu | not stated on the repository page | stale |

## Entries

### CycleGAN and pix2pix

**neural-model** · by Berkeley AI Research (Jun-Yan Zhu, Phillip Isola) · small ResNet generator (tens of millions) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: see repository LICENSE (not shown on the page) · released 2017 · maintained

- **What it does:** Unpaired (CycleGAN) and paired (pix2pix) image-to-image translation. For style work you train it on a folder of photos and a folder of paintings; it learns a whole domain rather than one style image.
- **Good at:** Learns a domain look from unpaired data, tiny, reliable training recipe, 25k stars; got Python 3.11 and PyTorch 2.4 support in 2025.
- **Weak at:** Needs training per domain; the README does not target artistic transfer; 567 open issues.
- **What people say:** Users training on their own photos report white-spot artifacts and drifting results over epochs, and some hit state_dict loading errors when testing trained models. Others asked for pretrained PyTorch weights and a Wasserstein loss option.
- **Links:** [Repo](https://github.com/junyanz/pytorch-CycleGAN-and-pix2pix) · [Paper](https://arxiv.org/abs/1703.10593)
- **Discussion:** [1](https://github.com/junyanz/pytorch-CycleGAN-and-pix2pix/issues/411) · [2](https://github.com/junyanz/pytorch-CycleGAN-and-pix2pix/issues/336) · [3](https://github.com/junyanz/pytorch-CycleGAN-and-pix2pix/issues/296) · [4](https://github.com/junyanz/pytorch-CycleGAN-and-pix2pix/issues/10)
- **Popularity:** 25,284 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=25583671) · [2](https://news.ycombinator.com/item?id=25606485) · [3](https://github.com/junyanz/pytorch-CycleGAN-and-pix2pix/issues/39) · [4](https://github.com/junyanz/pytorch-CycleGAN-and-pix2pix/issues/439)

### Fast Neural Style (PyTorch example, ExecuTorch exports)

**neural-model** · by PyTorch examples / Software Mansion (ExecuTorch builds) · about 1.7M (6.5 MB fp32 file, 1.8 MB int8) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: BSD-3-Clause (ExecuTorch exports); example repo licence not shown on the page · released 2016 · maintained

- **What it does:** Johnson et al. perceptual-loss feed-forward network with instance normalisation: one network per style, trained on COCO, stylises an image in one pass. Software Mansion publishes ready .pte files (candy, mosaic, rain princess, udnie) for Core ML and XNNPACK on phones.
- **Good at:** Real-time on laptops and phones, tiny files, easy to train a new style on your own painting.
- **Weak at:** One network per style; limited style fidelity compared to diffusion methods.
- **Research note (no link, unverified):** The PyTorch README itself notes that stylising with saved models works fine on a laptop or desktop. The ExecuTorch repos were published in 2026-09 and carry only a few hundred downloads each.
- **Links:** [Hugging Face](https://huggingface.co/software-mansion/Fast-Neural-Style-Transfer-Candy-ExecuTorch) · [Repo](https://github.com/pytorch/examples/tree/main/fast_neural_style) · [Paper](https://arxiv.org/abs/1603.08155)
- **Popularity:** 24,113 GitHub stars · 593 recent downloads · licence on record: bsd-3-clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=15392499) · [2](https://news.ycombinator.com/item?id=15391943)

### img2img-turbo (pix2pix-turbo, CycleGAN-Turbo)

**neural-model** · by CMU and Adobe (Gaurav Parmar et al.) · SD-Turbo with LoRA adapters params · memory need unknown · runs on nvidia · licence: MIT · released 2024-03 · maintained

- **What it does:** One-step diffusion image translation on SD-Turbo for paired tasks (edges or sketch to image) and unpaired ones (day to night, clear to rainy). You can train your own domain translator.
- **Good at:** One-step speed (about 0.1 to 0.3 seconds per 512 px image on data-centre GPUs per the README) and quality beyond older GAN translators.
- **Weak at:** Only a handful of released tasks; no published memory figure; 112 open issues.
- **Research note (no link, unverified):** Referred to by the CycleGAN repo as the better route.
- **Links:** [Repo](https://github.com/GaParmar/img2img-turbo) · [Paper](https://arxiv.org/abs/2403.12036)
- **Popularity:** 2,503 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “Our one-step conditional models CycleGAN-Turbo and pix2pix-turbo can perform various image-to-image translation tasks for both unpaired and paired settings.” [source](https://github.com/GaParmar/img2img-turbo)
- **Discussions that name it:** [1](https://github.com/GaParmar/img2img-turbo/issues/53) · [2](https://github.com/GaParmar/img2img-turbo/issues/87)

### IP-Adapter (style and image-prompt adapters)

**neural-model** · by Tencent AI Lab · 22M adapter (plus a 632M or 1.8B CLIP image encoder) params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Apache-2.0 · released 2023-08 · maintained

- **What it does:** A lightweight adapter that feeds CLIP image features into a Stable Diffusion model's cross-attention so a reference image acts as a prompt; used for style, face and composition conditioning. Checkpoints for SD1.5 and SDXL.
- **Good at:** The base layer for most diffusion style transfer; works across custom models of the same family and with ControlNet; supported in diffusers and ComfyUI.
- **Weak at:** Content leaks from the reference image into the result unless you restrict which attention layers it touches; that is what InstantStyle was made to fix.
- **What people say:** Users fine-tuning IP-Adapter FaceID report training curves going wrong around step 7000 and ask for the training code and the JSON format for image prompts. Some inpainting users see colors shift, such as a red hoodie coming out gray.
- **Links:** [Hugging Face](https://huggingface.co/h94/IP-Adapter) · [Repo](https://github.com/tencent-ailab/IP-Adapter) · [Paper](https://arxiv.org/abs/2308.06721) · [Home](https://ip-adapter.github.io)
- **Discussion:** [1](https://github.com/tencent-ailab/IP-Adapter/issues/255) · [2](https://github.com/tencent-ailab/IP-Adapter/issues/187) · [3](https://github.com/tencent-ailab/IP-Adapter/issues/140) · [4](https://github.com/tencent-ailab/IP-Adapter/issues/4) · [5](https://github.com/tencent-ailab/IP-Adapter/issues/162)
- **Popularity:** 6,722 GitHub stars · 1,463 Hugging Face likes · licence on record: apache-2.0

### neural-style-pt

**neural-model** · by ProGamerGov (community) · VGG-19 (about 140M) used as a fixed feature extractor; image is the thing optimised params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: MIT · released 2017 · maintained

- **What it does:** PyTorch port of Gatys-style optimisation and Justin Johnson's original neural-style: it iteratively adjusts an image until its CNN feature statistics match a style image. Supports multi-scale generation, VGG-16 and NIN models, and CPU, cuDNN, OpenMP and MKL backends.
- **Good at:** No training needed for new styles, tunable per image, works on CPU, author reports about 1 GB GPU memory with the cuDNN and Adam options.
- **Weak at:** Slow (every image is an optimisation run), default 512 px side, big images need lots of VRAM or multi-GPU, flicker on video.
- **What people say:** The issue tracker is full of 'how do I fit a larger image in VRAM', Apple MPS and half-precision requests, and 'artifacts compared to Lua version'; users also ask for video-frame support. It is the standard answer when someone wants the original look.
- **Links:** [Repo](https://github.com/ProGamerGov/neural-style-pt)
- **Discussion:** [1](https://github.com/ProGamerGov/neural-style-pt/issues) · [2](https://github.com/ProGamerGov/neural-style-pt/issues/54)
- **Popularity:** 855 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ProGamerGov/neural-style-pt/issues/46) · [2](https://github.com/ProGamerGov/neural-style-pt/issues/71) · [3](https://github.com/ProGamerGov/neural-style-pt/issues/44) · [4](https://github.com/ProGamerGov/neural-style-pt/issues/2) · [5](https://github.com/ProGamerGov/neural-style-pt/issues/26)

### Style-transfer LoRA for Qwen-Image-Edit-2511 (zooeyy)

**neural-model** · by community (zooeyy) · rank-32 LoRA on the 20B Qwen-Image-Edit-2511 params · memory need unknown · runs on nvidia · licence: Apache-2.0 (the base is also Apache-2.0) · released 2026-02 · active

- **What it does:** Takes a source image and a reference style image (cartoon, line art, illustration) and re-renders the source in that style while keeping structure, using the prompt 'turn image 1 into the style of image 2'. Trained on about 400 pairs at 1024 px.
- **Good at:** True reference-image style transfer from an instruction-edit model, no separate encoder; the LoRA strength can be set between 0.6 and 1.0.
- **Weak at:** Labelled alpha, works well only on some styles; the 20B base needs quantisation for 16 GB (no tested figure on the card).
- **Research note (no link, unverified):** Fairly popular for a community LoRA (about 5.7k downloads).
- **Links:** [Hugging Face](https://huggingface.co/zooeyy/Style-Transfer)
- **Family** (as declared on Hugging Face): adapter on [Qwen-Image-Edit-2511](../generation-image-3d-animation/image-editing-and-inpainting.md#qwen-image-edit-2511)
- **Popularity:** 24 Hugging Face likes · 5,794 recent downloads · licence on record: apache-2.0

### AdaIN (pytorch-AdaIN)

**neural-model** · by community port of Huang and Belongie (naoto0804) · VGG-19 encoder to relu4_1 plus a trained decoder (size not stated) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2017 · stale

- **What it does:** Arbitrary style transfer in one feed-forward pass: aligns the mean and variance of content features to those of any style image, then decodes. Includes test, video and training scripts.
- **Good at:** Any style at inference with no retraining, with a style-strength knob; small enough for a laptop.
- **Weak at:** Repo archived on 2024-02-14, pinned to Python 3.5 and PyTorch 0.4 era; weaker structure preservation than later transformer methods.
- **Research note (no link, unverified):** Still the first 'arbitrary style' model people reach for in tutorials; the archived repo has three open issues.
- **Links:** [Repo](https://github.com/naoto0804/pytorch-AdaIN) · [Paper](https://arxiv.org/abs/1703.06868)
- **Popularity:** 1,177 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/naoto0804/pytorch-AdaIN/issues/16) · [2](https://github.com/naoto0804/pytorch-AdaIN/issues/21) · [3](https://github.com/naoto0804/pytorch-AdaIN/issues/10)

### AnimeGANv2 (PyTorch port)

**neural-model** · by community (bryandlee), after Asher Chan · small generator (size not stated) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: MIT · released 2021 · stale

- **What it does:** GAN-based photo-to-anime stylisation with weights for Hayao, Paprika, face-paint 512 v1 and v2 and a distilled celeba variant. ONNX conversions and a Hugging Face web demo exist.
- **Good at:** Fast on CPU, good for face portraits and landscapes into a Ghibli-like look, easy to embed.
- **Weak at:** Fixed set of styles; last dated update in the README is 2021; 34 open issues.
- **Research note (no link, unverified):** Many Space and app clones exist; the repo's open issues are mostly requests for new styles and training help.
- **Links:** [Hugging Face](https://huggingface.co/akhaliq/AnimeGANv2-ONNX) · [Repo](https://github.com/bryandlee/animegan2-pytorch)
- **Popularity:** 4,452 GitHub stars · 15 Hugging Face likes · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=29181459) · [2](https://news.ycombinator.com/item?id=29163437) · [3](https://github.com/bryandlee/animegan2-pytorch/issues/25) · [4](https://github.com/bryandlee/animegan2-pytorch/issues/17) · [5](https://github.com/bryandlee/animegan2-pytorch/issues/3) · [6](https://github.com/bryandlee/animegan2-pytorch/issues/5)

### CSGO (content-style composition)

**neural-model** · by InstantX Team · SDXL-based adapter (size not stated on card) params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024-08 · stale

- **What it does:** Trained on a purpose-built 210k-triplet content-style-stylized dataset so one model handles image-driven style transfer, text-driven style synthesis and text-editing-driven style synthesis.
- **Good at:** Apache licence and one model for several style tasks, from the team behind InstantStyle.
- **Weak at:** SDXL-class memory with no published figure; model card still says 'actively updating'.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/InstantX/CSGO) · [Paper](https://arxiv.org/abs/2408.16766) · [Home](https://csgo-gen.github.io/)
- **Popularity:** 38 Hugging Face likes · 2,730 recent downloads · licence on record: apache-2.0

### InstantStyle

**neural-model** · by InstantX Team · reuses IP-Adapter weights (no new base) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: not stated for code; checkpoints follow the IP-Adapter licence (Apache-2.0) · released 2024-04 · stale

- **What it does:** Training-free layer selection on IP-Adapter: injects image features only into the style attention block and the layout block, and subtracts content text features from the CLIP image embedding, which cuts content leakage. Works with SDXL (main), SD1.5 (experimental), SDXL-Lightning and Hyper-SDXL.
- **Good at:** Style-only transfer without per-style training, compatible with existing IP-Adapter checkpoints, VAE tiling option for lower memory.
- **Weak at:** Style fidelity is weaker on SD1.5; the README gives no VRAM figure (footprint here is the usual SDXL fp16 class, not a stated number); the repo's last dated note is from 2024-07.
- **What people say:** Open issues include questions about the results, where the style images came from, how to use it in sd-webui, and requests for dataset and metric details; none are about memory.
- **Links:** [Repo](https://github.com/instantX-research/InstantStyle) · [Paper](https://arxiv.org/abs/2404.02733) · [Home](https://instantstyle.github.io/)
- **Discussion:** [1](https://github.com/instantX-research/InstantStyle/issues) · [2](https://github.com/instantX-research/InstantStyle/issues/33)
- **Popularity:** 2,023 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “InstantStyle is a general framework that employs two straightforward yet potent techniques for achieving an effective disentanglement of style and content from reference images.” [source](https://github.com/instantX-research/InstantStyle)
- **Discussions that name it:** [1](https://github.com/instantX-research/InstantStyle/issues/15) · [2](https://github.com/instantX-research/InstantStyle/issues/18) · [3](https://github.com/instantX-research/InstantStyle/issues/49)

### Magenta arbitrary-image-stylization

**neural-model** · by Google Magenta · n/a (not stated on the page) params · needs about 0.5 GB of memory (estimate) · runs on cpu, phone, browser, nvidia · licence: not stated on the page; check the repo LICENSE · released 2017 · stale

- **What it does:** Ghiasi et al. fast arbitrary style transfer: a style-prediction network feeds a style-transform network. Ships TensorFlow Hub models and TFLite builds (float32 and int8) with an Android sample app; supports style interpolation.
- **Good at:** Phone-friendly TFLite models with int8 variants; style-strength blending.
- **Weak at:** Repository archived 2026-01-06 and read-only; TensorFlow-era tooling.
- **Research note (no link, unverified):** The archive notice is the main fact: do not expect updates.
- **Links:** [Repo](https://github.com/tensorflow/magenta/tree/main/magenta/models/arbitrary_image_stylization) · [Paper](https://arxiv.org/abs/1705.06830)
- **Popularity:** 19,775 GitHub stars · licence on record: Apache-2.0

### StyleShot

**neural-model** · by OpenMMLab / Junyao Gao et al. · adapter plus style-aware encoder on SD1.5 params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT on the card, with a stated research, personal and non-commercial disclaimer · released 2024-07 · stale

- **What it does:** A style-aware encoder (multi-scale patch embeddings) and a content-fusion encoder on Stable Diffusion 1.5, giving text-driven and image-driven style transfer with no test-time tuning.
- **Good at:** Handles abstract styles such as 3D, flat illustration and sketch from a single reference.
- **Weak at:** SD1.5 only; non-commercial disclaimer conflicts with the MIT label.
- **Links:** [Hugging Face](https://huggingface.co/Gaojunyao/StyleShot) · [Repo](https://github.com/open-mmlab/StyleShot) · [Paper](https://arxiv.org/abs/2407.01414) · [Home](https://styleshot.github.io)
- **Popularity:** 477 GitHub stars · 16 Hugging Face likes · licence on record: mit
- **Discussions that name it:** [1](https://github.com/open-mmlab/StyleShot/issues/54) · [2](https://github.com/open-mmlab/StyleShot/issues/18) · [3](https://github.com/open-mmlab/StyleShot/issues/50) · [4](https://github.com/open-mmlab/StyleShot/issues/17) · [5](https://github.com/open-mmlab/StyleShot/issues/31)

### StyTR-2

**neural-model** · by CASIA and collaborators (Yingying Deng et al.) · memory need unknown · runs on nvidia, cpu · licence: not stated on the repository page · released 2022 · stale

- **What it does:** CVPR 2022 transformer style transfer with separate content and style encoders and a transformer decoder, aimed at keeping content structure and avoiding the content leak seen in CNN methods.
- **Good at:** Better content preservation than AdaIN-style methods in the authors' comparisons.
- **Weak at:** Weights hosted on Google Drive, pinned to Python 3.6 and PyTorch 1.4, no stated licence, 21 open issues.
- **Research note (no link, unverified):** Used as a comparison baseline in later papers; the repo has 444 stars and no recent changes visible.
- **Links:** [Repo](https://github.com/diyiiyiii/StyTR-2) · [Paper](https://arxiv.org/abs/2105.14576)
- **Popularity:** 444 GitHub stars

## Where to watch

- Hugging Face tags 'style-transfer' and edit-model LoRAs (Qwen-Image-Edit, FLUX Kontext, FLUX.2 klein)
- github.com/instantX-research, tencent-ailab and open-mmlab for adapter-style methods
- software-mansion and ExecuTorch for phone-ready tiny style networks
- r/StableDiffusion and r/comfyui for workflow-level reports (not read)
