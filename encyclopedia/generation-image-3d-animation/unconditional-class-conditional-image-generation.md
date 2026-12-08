# Unconditional / class-conditional image generation

*Family: [Generation: image, 3D & animation](README.md) · 12 entries · maturity: mature · researched 2026-12-02*

Generates images from noise alone or from a class label (such as an ImageNet class) with no text prompt.

**Uses:** Teaching and benchmarking generative models; Synthetic training data and augmentation; Domain-specific generators (medical, textures) trained on one dataset; Research baselines

## State of play

This is the textbook tier: DDPM on CIFAR-10 (35.7M parameters, Apache) is still the most-downloaded unconditional pipeline on the Hub, and class-conditional ImageNet research continues through DiT, SiT, VAR, LlamaGen and MAR rather than through products. Almost all useful generation moved to text conditioning, so the Hub's 'unconditional-image-generation' tag is now mostly course exercises (butterflies, handwritten digits), mislabeled repos and a few domain models such as NVIDIA's synthetic brain-MRI generator. GANs (StyleGAN2/3, StyleGAN-XL) remain the fastest one-pass option for narrow domains like faces. The licence trap is NVIDIA's StyleGAN code licence and DiT's CC-BY-NC weights.

## What's still missing

Nothing new and useful is happening here for products; the open gap is a permissively licensed, current-generation class-conditional or domain model (textures, sprites) trained recently and under 1B parameters.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [diffusers training examples / sd-class](#diffusers-training-examples--sd-class) | library | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [NV-Generate-MR-Brain](#nv-generate-mr-brain) | neural-model | 12 GB | ≤16 GB | nvidia | NVIDIA Open Model License (listed as commercial-ready) | active |
| [SiT (Scalable Interpolant Transformers)](#sit-scalable-interpolant-transformers) | neural-model | 4 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [VAR (Visual AutoRegressive modeling)](#var-visual-autoregressive-modeling) | neural-model | 5 GB | ≤16 GB | nvidia | MIT | maintained |
| [DDPM CIFAR-10 / CelebA-HQ / LSUN (google)](#ddpm-cifar-10--celeba-hq--lsun-google) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | stale |
| [DiT-XL/2 (256 and 512)](#dit-xl2-256-and-512) | neural-model | 4 GB | ≤16 GB | cpu, nvidia, amd, apple | CC-BY-NC-4.0 | superseded |
| [LDM CelebA-HQ 256](#ldm-celeba-hq-256) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, amd, apple | see model card | stale |
| [LlamaGen](#llamagen) | neural-model | 5 GB | ≤16 GB | nvidia | MIT | stale |
| [MAR (autoregressive without vector quantisation)](#mar-autoregressive-without-vector-quantisation) | neural-model | 4 GB | ≤16 GB | nvidia | MIT | stale |
| [NCSN++ / ScoreSDE (google)](#ncsn--scoresde-google) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, amd, apple | see model card | stale |
| [StyleGAN-XL](#stylegan-xl) | neural-model | 6 GB | ≤16 GB | nvidia | MIT | stale |
| [StyleGAN2-ADA / StyleGAN3](#stylegan2-ada--stylegan3) | neural-model | 3 GB | ≤16 GB | nvidia | NVIDIA Source Code License (non-commercial) | stale |

## Entries

### diffusers training examples / sd-class

**library** · by Hugging Face · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2022 · active

- **What it does:** The Diffusion Models Class and diffusers unconditional examples that produce the butterflies, digits and sprite models filling the Hub tag; 'pokemon-diffusion' is a common example (CC-BY-NC).
- **Good at:** Learning to train a small model in a notebook.
- **Weak at:** Toy-scale results.
- **Research note (no link, unverified):** Dozens of identical sd-class-butterflies-32 uploads appear each week.
- **Links:** [Repo](https://github.com/huggingface/diffusers)
- **Popularity:** 35,002 GitHub stars · licence on record: Apache-2.0

### NV-Generate-MR-Brain

**neural-model** · by NVIDIA · ~240M params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: NVIDIA Open Model License (listed as commercial-ready) · released 2026-08 · active

- **What it does:** Latent diffusion model that generates synthetic 3D brain MRI volumes in T1, FLAIR, T2 or SWI by modality label for data augmentation; not a clinical device.
- **Good at:** Privacy-friendly synthetic medical training data.
- **Weak at:** Linux and Ampere+ NVIDIA only; v0.1; cross-modality synthesis not yet.
- **Research note (no link, unverified):** Early release with ~37 likes; no discussion.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/NV-Generate-MR-Brain)
- **Popularity:** 37 Hugging Face likes · 209 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “This model is specialized for brain MRI with support for multiple modalities: T1, Fluid Attenuated Inversion Recovery (FLAIR), T2, and Susceptibility Weighted Imaging (SWI).” [source](https://huggingface.co/nvidia/NV-Generate-MR-Brain)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It is not a clinically validated medical device and should not be used for clinical diagnostic purposes.” [source](https://huggingface.co/nvidia/NV-Generate-MR-Brain)

### SiT (Scalable Interpolant Transformers)

**neural-model** · by NYU (Ma et al.) · up to 675M (XL/2) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-01 · maintained

- **What it does:** DiT-architecture with flow/interpolant training; MIT code and class-conditional ImageNet weights.
- **Good at:** Clean MIT-licensed class-conditional baseline.
- **Weak at:** Research code.
- **What people say:** Users of the SiT repo report trouble reproducing the paper's numbers: one found that the released SiT-XL/2 checkpoint scored worse without guidance than the paper states, and another could not match the headline results while experimenting with the SDE sampler's diffusion term. Other issues describe an out-of-memory error during XL/2 training on 8 A100s, NaN outputs when sampling with the SDE (the ODE worked), and confusion that the sampling-steps argument does not actually set the number of function evaluations in ODE mode. People still praise the paper and the stochastic interpolant idea.
- **Links:** [Repo](https://github.com/willisma/SiT)
- **Discussion:** [1](https://github.com/willisma/SiT/issues/31) · [2](https://github.com/willisma/SiT/issues/14) · [3](https://github.com/willisma/SiT/issues/11) · [4](https://github.com/willisma/SiT/issues/22) · [5](https://github.com/willisma/SiT/issues/21) · [6](https://github.com/willisma/SiT/issues/24)
- **Popularity:** 1,234 GitHub stars · licence on record: MIT

### VAR (Visual AutoRegressive modeling)

**neural-model** · by FoundationVision (ByteDance) · 310M-2.3B params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-04 · maintained

- **What it does:** Next-scale prediction transformer for class-conditional ImageNet at 256 and 512 px (d16 310M to d36 2.3B).
- **Good at:** Fast AR class-conditional generation, MIT, NeurIPS 2024 best paper.
- **Weak at:** ImageNet classes only; tokenizer training code requests.
- **What people say:** The most-commented issues ask about parallel token generation and VAE training code.
- **Links:** [Repo](https://github.com/FoundationVision/VAR)
- **Discussion:** [1](https://github.com/FoundationVision/VAR/issues/28)
- **Popularity:** 8,779 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Visual Autoregressive Modeling (VAR) redefines the autoregressive learning on images as coarse-to-fine "next-scale prediction" or "next-resolution prediction", diverging from the standard raster-scan "next-token prediction".” [source](https://github.com/FoundationVision/VAR)
- **Discussions that name it:** [1](https://github.com/FoundationVision/VAR/issues/1) · [2](https://github.com/FoundationVision/VAR/issues/69)

### DDPM CIFAR-10 / CelebA-HQ / LSUN (google)

**neural-model** · by Google · 35.7M (CIFAR-10) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2022 · stale

- **What it does:** The original denoising-diffusion pipelines in diffusers for 32x32 CIFAR-10 and 256x256 faces, bedrooms, churches and cats.
- **Good at:** Learning how diffusion works, tiny and fast to sample with DDIM.
- **Weak at:** Low resolution, no control.
- **Research note (no link, unverified):** The CIFAR-10 repo has ~26k monthly downloads, far above the others; used for teaching.
- **Links:** [Hugging Face](https://huggingface.co/google/ddpm-cifar10-32)
- **Popularity:** 97 Hugging Face likes · 26,313 recent downloads · licence on record: apache-2.0

### DiT-XL/2 (256 and 512)

**neural-model** · by Meta (Peebles and Xie) · 675M params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: CC-BY-NC-4.0 · released 2022-12 · superseded

- **What it does:** The diffusion transformer that started the DiT line; class-conditional ImageNet at 256 and 512 px; the GitHub repo is now archived.
- **Good at:** Canonical class-conditional baseline.
- **Weak at:** Non-commercial; archived code.
- **Research note (no link, unverified):** About 10k monthly downloads for the 256 model.
- **Links:** [Hugging Face](https://huggingface.co/facebook/DiT-XL-2-256) · [Repo](https://github.com/facebookresearch/DiT)
- **Popularity:** 8,665 GitHub stars · 34 Hugging Face likes · 10,097 recent downloads · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44416381) · [2](https://github.com/facebookresearch/DiT/issues/84) · [3](https://github.com/facebookresearch/DiT/issues/21) · [4](https://github.com/facebookresearch/DiT/issues/44)

### LDM CelebA-HQ 256

**neural-model** · by CompVis · unknown (not on card) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: see model card · released 2022 · stale

- **What it does:** Latent diffusion model (the architecture behind Stable Diffusion) trained unconditionally on faces.
- **Good at:** Reference for latent diffusion.
- **Weak at:** Old.
- **Research note (no link, unverified):** Occasional teaching use.
- **Links:** [Hugging Face](https://huggingface.co/CompVis/ldm-celebahq-256)
- **Popularity:** 50 Hugging Face likes · 3,150 recent downloads · licence on record: apache-2.0

### LlamaGen

**neural-model** · by FoundationVision (HKU/ByteDance) · 111M-3.1B params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-06 · stale

- **What it does:** Llama-architecture autoregressive image generator with class-conditional ImageNet models from 111M to 3.1B and text-conditional variants; vLLM-compatible.
- **Good at:** Uses LLM serving stacks, wide size range.
- **Weak at:** Last push 2024; ImageNet only for class-conditional.
- **Research note (no link, unverified):** Cited as proof that vanilla LLM architectures can generate images.
- **Links:** [Repo](https://github.com/FoundationVision/LlamaGen)
- **Popularity:** 1,973 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce LlamaGen, a new family of image generation models that apply original next-token prediction paradigm of large language models to visual generation domain.” [source](https://github.com/FoundationVision/LlamaGen)
- **Discussions that name it:** [1](https://github.com/FoundationVision/LlamaGen/issues/21) · [2](https://github.com/FoundationVision/LlamaGen/issues/31) · [3](https://github.com/FoundationVision/LlamaGen/issues/49) · [4](https://github.com/FoundationVision/LlamaGen/pull/13) · [5](https://github.com/FoundationVision/LlamaGen/issues/54)

### MAR (autoregressive without vector quantisation)

**neural-model** · by MIT / Google (Li et al.) · 0.2B and up (base/large/huge) params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-06 · stale

- **What it does:** Masked autoregressive model with a per-token diffusion head; class-conditional ImageNet base/large/huge; Diffusers custom pipeline.
- **Good at:** Continuous tokens, no VQ.
- **Weak at:** Class conditional only.
- **Research note (no link, unverified):** Small Hub following (<2k monthly downloads).
- **Links:** [Hugging Face](https://huggingface.co/jadechoghari/mar) · [Repo](https://github.com/LTH14/mar)
- **Popularity:** 1,957 GitHub stars · 18 Hugging Face likes · 1,706 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “This model (MAR) introduces a novel approach to autoregressive image generation by eliminating the need for vector quantization.” [source](https://huggingface.co/jadechoghari/mar)
- **Discussions that name it:** [1](https://github.com/LTH14/mar/issues/36) · [2](https://github.com/LTH14/mar/issues/48)

### NCSN++ / ScoreSDE (google)

**neural-model** · by Google Research · unknown (not on card) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: see model card · released 2022 · stale

- **What it does:** Score-based SDE models for CelebA-HQ, FFHQ (up to 1024), church and bedroom.
- **Good at:** Historic high-res unconditional faces.
- **Weak at:** Slow samplers; superseded.
- **Research note (no link, unverified):** A few thousand downloads each.
- **Links:** [Hugging Face](https://huggingface.co/google/ncsnpp-celebahq-256)
- **Popularity:** 1 Hugging Face likes · 8,379 recent downloads · licence on record: apache-2.0

### StyleGAN-XL

**neural-model** · by Sauer et al. · unknown params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2022-02 · stale

- **What it does:** Scales StyleGAN to class-conditional ImageNet up to 1024 px.
- **Good at:** MIT-licensed class-conditional GAN.
- **Weak at:** Heavy training, aging.
- **Research note (no link, unverified):** Little modern discussion.
- **Links:** [Repo](https://github.com/autonomousvision/stylegan-xl)
- **Popularity:** 993 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/autonomousvision/stylegan-xl/issues/23) · [2](https://github.com/autonomousvision/stylegan-xl/issues/55) · [3](https://github.com/autonomousvision/stylegan-xl/issues/19) · [4](https://github.com/autonomousvision/stylegan-xl/issues/66) · [5](https://github.com/autonomousvision/stylegan-xl/issues/20)

### StyleGAN2-ADA / StyleGAN3

**neural-model** · by NVIDIA · tens of millions (not on repo page) params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: NVIDIA Source Code License (non-commercial) · released 2021 · stale

- **What it does:** One-pass GANs for narrow domains (faces, animals, art) that you train on your own dataset; ADA works with a few thousand images.
- **Good at:** Real-time sampling, latent editing, tiny datasets.
- **Weak at:** CUDA build issues dominate issue threads; licence prohibits commercial use.
- **What people say:** StyleGAN3's most-commented issues are about the custom CUDA plugin failing to compile and utf-8 decoding errors.
- **Links:** [Repo](https://github.com/NVlabs/stylegan3)
- **Discussion:** [1](https://github.com/NVlabs/stylegan3/issues/124)
- **Popularity:** 6,942 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=30540246) · [2](https://news.ycombinator.com/item?id=28656020) · [3](https://news.ycombinator.com/item?id=25838298) · [4](https://github.com/NVlabs/stylegan3/issues/638) · [5](https://github.com/NVlabs/stylegan3/issues/2)

## Where to watch

- Hugging Face unconditional-image-generation tag
- FoundationVision
- NVIDIA domain models (NV-Generate)
- arXiv cs.CV class-conditional ImageNet
