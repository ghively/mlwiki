# Virtual try-on (CatVTON, IDM-VTON class)

*Family: [Generation: image, 3D & animation](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-02*

Takes a photo of a person and a garment image (or several) and renders the person wearing that garment while keeping face, pose and background.

**Uses:** Online-shop 'see it on me' previews; Outfit mock-ups for fashion designers without a photo shoot; Generating catalogue images from flat-lay product shots; Research baselines on the VITON-HD and DressCode datasets

## State of play

The 2024 wave (OOTDiffusion, IDM-VTON, CatVTON, Leffa, FitDiT) was built on Stable Diffusion inpainting or SD3-style backbones with a mask of the clothing region, and almost all of it ships under CC BY-NC-SA or similar non-commercial terms. Since late 2025 the practical trend is to skip dedicated architectures and train a small LoRA on a general image-edit model (FLUX Kontext, Qwen-Image-Edit, FLUX.2 klein) that accepts several reference images, which removes the mask step. FASHN VTON v1.5 (Apache-2.0, under 1B parameters, maskless) is the notable permissively licensed dedicated model, and Mobile-VTON (CVPR 2026) claims fully offline phone inference. On the issue trackers the same themes recur: non-commercial licences blocking product use, hand and face artefacts, residue of the original garment when swapping long to short, and no released training code for the biggest names. Several very recent papers (OmniTry, Voost, many 2026 entries) list code but no weights, and OmniTry itself asks for at least 28 GB of VRAM, so it falls outside this catalogue.

## What's still missing

Few commercially usable options: most dedicated models are non-commercial, so Apache FASHN VTON v1.5 and the general-edit LoRAs are the open path. No open model with a documented, independently tested phone runtime. Newest 2026 papers mostly list code without weights. Garment-size and fit realism (not just appearance) is still unsolved.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CatVTON (and CatVTON-MaskFree)](#catvton-and-catvton-maskfree) | neural-model | 8 GB | ≤16 GB | nvidia | CC-BY-NC-SA-4.0 (non-commercial) | maintained |
| [FASHN VTON v1.5](#fashn-vton-v15) | neural-model | 8 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [FastFit](#fastfit) | neural-model | 2 GB | ≤16 GB | nvidia | FastFit Non-Commercial License (commercial use needs a request to LavieAI) | maintained |
| [FLUX.2 klein try-on LoRAs (fal 9B, xocialize 4B)](#flux2-klein-try-on-loras-fal-9b-xocialize-4b) | neural-model | ? | ? | nvidia | Apache-2.0 for both LoRAs; the 4B base is Apache-2.0, check the 9B base terms separately | active |
| [Mobile-VTON](#mobile-vton) | neural-model | 4.5 GB | ≤16 GB | phone | CC-BY-NC-SA-4.0 (non-commercial) | active |
| [CatVTON-FLUX](#catvton-flux) | neural-model | 10 GB | ≤16 GB | nvidia, apple | CC-BY-NC-2.0 on the fine-tune plus the FLUX.1-dev non-commercial licence | stale |
| [FitDiT](#fitdit) | neural-model | 10.5 GB | ≤16 GB | nvidia | CC-BY-NC-SA-4.0, gated behind a non-commercial agreement | stale |
| [IDM-VTON](#idm-vton) | neural-model | 8 GB | ≤16 GB | nvidia | CC-BY-NC-SA-4.0 (non-commercial) | stale |
| [Leffa](#leffa) | neural-model | ? | ? | nvidia | MIT (code and weights as labelled; training data terms are asked about in issues) | stale |
| [OOTDiffusion](#ootdiffusion) | neural-model | ? | ? | nvidia | CC-BY-NC-SA-4.0 (non-commercial) | stale |
| [Qwen-Image-Edit try-on LoRA (FoxBaze alpha)](#qwen-image-edit-try-on-lora-foxbaze-alpha) | neural-model | ? | ? | nvidia | Apache-2.0 (LoRA and the Qwen-Image-Edit base) | stale |
| [StableVITON](#stableviton) | neural-model | ? | ? | nvidia | see repository (not shown on the model card) | superseded |

## Entries

### CatVTON (and CatVTON-MaskFree)

**neural-model** · by Zheng Chong et al. (Sun Yat-sen University) · 0.9B total (49.6M trainable) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2024-07 · maintained

- **What it does:** Concatenates person and garment images along the width and runs them through a Stable Diffusion 1.5 inpainting UNet with only attention layers trained, so no separate garment encoder or text branch is needed. A mask-free variant arrived in 2024-10 and a ComfyUI workflow is shipped in the repo releases.
- **Good at:** Light footprint for a try-on model (card says under 8 GB VRAM at 1024x768 in bf16), simple pipeline, easy ComfyUI and Gradio deployment, works for tops, bottoms and dresses.
- **Weak at:** Non-commercial licence; SD1.5 base limits fine texture and text on garments; needs an automatic mask (DensePose plus SCHP) unless the mask-free checkpoint is used; one garment at a time.
- **What people say:** It is the default 'runs on a normal gaming card' try-on model that later papers compare against. The Hugging Face discussions list a 'Blurry Output' thread, and the licence is the usual sticking point for anyone building a product.
- **Links:** [Hugging Face](https://huggingface.co/zhengchong/CatVTON) · [Repo](https://github.com/Zheng-Chong/CatVTON) · [Paper](https://arxiv.org/abs/2407.15886) · [Home](https://zheng-chong.github.io/CatVTON/)
- **Discussion:** [1](https://huggingface.co/zhengchong/CatVTON/discussions)
- **Popularity:** 89 Hugging Face likes · 4,273 recent downloads · licence on record: cc-by-nc-sa-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42225458)

### FASHN VTON v1.5

**neural-model** · by FASHN AI · 972M params · needs about 8 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** An MMDiT trained from scratch directly in pixel space (no VAE), with a maskless default mode; takes a person and a garment photo (model-worn or flat-lay) and a category of tops, bottoms or one-pieces. Weights are about 2 GB and a community ONNX conversion exists.
- **Good at:** Permissive licence, small download, maskless mode that lets garments take a natural shape, keeps tattoos and cultural garments such as hijabs.
- **Weak at:** Output is only 576x864; traces of the old garment can remain on long-to-short swaps; body shape may drift because synthetic triplets were used in training; GPU recommended and the paper was still listed as 'coming soon'.
- **What people say:** Very few discussions yet. GitHub has two open issues, one asking whether accessories like glasses and hats are covered and one asking where the paper is; a Hugging Face thread reports inconsistent body generation on a saree.
- **Links:** [Hugging Face](https://huggingface.co/fashn-ai/fashn-vton-1.5) · [Repo](https://github.com/fashn-AI/fashn-vton-1.5) · [Home](https://fashn.ai/research/vton-1-5)
- **Discussion:** [1](https://github.com/fashn-AI/fashn-vton-1.5/issues) · [2](https://huggingface.co/fashn-ai/fashn-vton-1.5/discussions)
- **Popularity:** 410 GitHub stars · 151 Hugging Face likes · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A virtual try-on model that generates photorealistic images directly in pixel space without requiring segmentation masks.” “Given a person image and a garment image, the model generates a photorealistic image of the person wearing the garment.” [source](https://huggingface.co/fashn-ai/fashn-vton-1.5)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Given a person image and a garment image, the model generates a photorealistic image of the person wearing the garment.” [source](https://huggingface.co/fashn-ai/fashn-vton-1.5)

### FastFit

**neural-model** · by Zheng Chong et al., supported by LavieAI · SD1.5 inpainting based (exact total not stated) params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: FastFit Non-Commercial License (commercial use needs a request to LavieAI) · released 2025-07 · maintained

- **What it does:** Multi-reference try-on: dress one person in several items (tops, bottoms, dresses, shoes, bags) at once, with a reference KV cache so garment features are computed once and reused across denoising steps. Comes with the 28K-sample DressCode-MR dataset and a ComfyUI workflow.
- **Good at:** Several garments and accessories in one pass; the cache makes repeated outfits cheaper.
- **Weak at:** Non-commercial licence; SD1.5 resolution ceiling; no VRAM guidance in the README.
- **Research note (no link, unverified):** The repo lists three open issues and its main audience is people already using CatVTON by the same author.
- **Links:** [Hugging Face](https://huggingface.co/zhengchong/FastFit-MR-1024) · [Repo](https://github.com/Zheng-Chong/FastFit) · [Paper](https://arxiv.org/abs/2508.20586)
- **Family** (as declared on Hugging Face): fine-tuned from [runwayml/stable-diffusion-inpainting](https://huggingface.co/runwayml/stable-diffusion-inpainting)
- **Popularity:** 75 GitHub stars · 4 Hugging Face likes · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “FastFit is a diffusion-based framework optimized for high-speed, multi-reference virtual try-on.” “The framework leverages reference KV caching during inference to significantly accelerate generation.” [source](https://huggingface.co/zhengchong/FastFit-MR-1024)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It enables simultaneous try-on of multiple fashion items—such as tops, bottoms, dresses, shoes, and bags—on a single person.” [source](https://huggingface.co/zhengchong/FastFit-MR-1024)
- **Discussions that name it:** [1](https://github.com/Zheng-Chong/FastFit/issues/2) · [2](https://github.com/Zheng-Chong/FastFit/issues/6) · [3](https://github.com/Zheng-Chong/FastFit/issues/5)

### FLUX.2 klein try-on LoRAs (fal 9B, xocialize 4B)

**neural-model** · by fal (9B) and community (4B) · LoRA on a 9B or 4B base (4B rank-32 LoRA file is about 92 MB) params · memory need unknown · runs on nvidia · licence: Apache-2.0 for both LoRAs; the 4B base is Apache-2.0, check the 9B base terms separately · released 2026-02 · active

- **What it does:** Edit LoRAs that take three ordered reference images (person, top, bottom) and a 'TRYON' prompt and return the person in the outfit. The 4B version expects a clothing-masked person image, so you need to prepare the agnostic input yourself.
- **Good at:** No dedicated try-on architecture to install; two garments at once; works inside diffusers or ComfyUI; Apache licence on the adapter.
- **Weak at:** All-dark outfits and furniture bleeding into the bottom crop (4B v1 notes); fixed three-image input order; memory use depends on the FLUX.2 klein base and text encoder, which no card here states.
- **What people say:** The fal LoRA has 160 likes. Its three discussions ask where the training data came from, whether it only slightly improves colour consistency, and request a re-pose LoRA.
- **Links:** [Hugging Face](https://huggingface.co/fal/flux-klein-9b-virtual-tryon-lora)
- **Discussion:** [1](https://huggingface.co/fal/flux-klein-9b-virtual-tryon-lora/discussions)
- **Popularity:** 161 Hugging Face likes · 3,279 recent downloads · licence on record: apache-2.0

### Mobile-VTON

**neural-model** · by TML Lab authors (tmllab) · n/a (not stated in the abstract or card) params · needs about 4.5 GB of memory (estimate) · runs on phone · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2026-03 · active

- **What it does:** A distilled teacher-student try-on pipeline (TeacherNet, GarmentNet, TryonNet) that the authors say runs fully offline on commodity phones so personal photos never leave the device, at 1024x768.
- **Good at:** The only entry here aimed at on-device use; privacy-preserving by design.
- **Weak at:** Phone memory and speed requirements are not given in the paper abstract or card; non-commercial licence; new, with no independent reproductions found.
- **Research note (no link, unverified):** The Hugging Face card just points to the repo for scripts.
- **Links:** [Hugging Face](https://huggingface.co/AndrewChoyCS/Mobile-VTON) · [Repo](https://github.com/tmllab/2026_CVPR_Mobile-VTON) · [Paper](https://arxiv.org/abs/2603.00947) · [Home](https://zhenchenwan.github.io/Mobile-VTON/)
- **Popularity:** 89 GitHub stars · 7 Hugging Face likes · licence on record: cc-by-nc-sa-4.0
- **Discussions that name it:** [1](https://github.com/tmllab/2026_CVPR_Mobile-VTON/issues/1)

### CatVTON-FLUX

**neural-model** · by community (nftblackmagic / xiaozaa) · fine-tune of the 12B FLUX.1-Fill-dev params · needs about 10 GB of memory (estimate) · runs on nvidia, apple · licence: CC-BY-NC-2.0 on the fine-tune plus the FLUX.1-dev non-commercial licence · released 2024-11 · stale

- **What it does:** Applies the CatVTON concatenation idea to FLUX.1 Fill inpainting, trained on DressCode. A community MFlux build exists for Macs, where the Q4 conversion of the Fill base is listed at 9.6 GB.
- **Good at:** Higher-capacity base than the SD1.5 originals; quantised MFlux builds make it feasible on a Mac.
- **Weak at:** Non-commercial on two levels; needs a person mask; the model card says 'More Information Needed' for evaluation.
- **Research note (no link, unverified):** It appears mainly as the example that a FLUX Fill base can be swapped into the CatVTON recipe.
- **Links:** [Hugging Face](https://huggingface.co/xiaozaa/catvton-flux-beta)
- **Family** (as declared on Hugging Face): fine-tuned from [FLUX.1 Fill dev](../generation-image-3d-animation/image-editing-and-inpainting.md#flux1-fill-dev)
- **Popularity:** 19 Hugging Face likes · 836 recent downloads · licence on record: cc-by-nc-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “CATVTON-Flux is an advanced virtual try-on solution that combines CATVTON (Contrastive Appearance and Topology Virtual Try-On) with Flux fill inpainting model for realistic and accurate clothing transfer.” [source](https://huggingface.co/xiaozaa/catvton-flux-beta)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model is designed for virtual try-on applications, allowing users to visualize how different garments would look on a person.” [source](https://huggingface.co/xiaozaa/catvton-flux-beta)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42225458)

### FitDiT

**neural-model** · by Boyuan Jiang et al. (commercial route via Tencent Cloud) · DiT-based (size not stated on card) params · needs about 10.5 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-SA-4.0, gated behind a non-commercial agreement · released 2024-12 · stale

- **What it does:** Diffusion-Transformer try-on that emphasises garment texture and size-aware fitting; the demo is two-step (generate a mask you can edit, then try on). Offers bf16, fp16, offload and aggressive-offload modes to trade speed against memory.
- **Good at:** Garment texture and pattern fidelity, size-aware fitting, and an editable mask step; a ComfyUI version was announced in 2025-01.
- **Weak at:** Gated weights and non-commercial terms; hand artefacts and blur reported; no training code released; commercial users are pointed to a paid cloud API.
- **What people say:** Open issues are mostly about blurry restored images, hand artefacts, mask generation code and a request for training code. The README offers no VRAM figure, only the offload options.
- **Links:** [Hugging Face](https://huggingface.co/BoyuanJiang/FitDiT) · [Repo](https://github.com/BoyuanJiang/FitDiT) · [Paper](https://arxiv.org/abs/2411.10499) · [Home](https://byjiang.com/FitDiT/)
- **Discussion:** [1](https://github.com/BoyuanJiang/FitDiT/issues) · [2](https://github.com/BoyuanJiang/FitDiT/issues/34)
- **Popularity:** 641 GitHub stars · 41 Hugging Face likes · 237 recent downloads · licence on record: cc-by-nc-sa-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FitDiT is designed for high-fidelity virtual try-on using Diffusion Transformers (DiT).” [source](https://huggingface.co/BoyuanJiang/FitDiT)
- **Discussions that name it:** [1](https://github.com/BoyuanJiang/FitDiT/issues/23) · [2](https://github.com/BoyuanJiang/FitDiT/issues/19) · [3](https://github.com/BoyuanJiang/FitDiT/issues/4) · [4](https://github.com/BoyuanJiang/FitDiT/issues/30) · [5](https://github.com/BoyuanJiang/FitDiT/issues/14)

### IDM-VTON

**neural-model** · by KAIST / OMNIOUS.AI (Yisol Choi et al.) · SDXL inpainting UNet plus garment UNet and IP-Adapter (exact total not stated on card) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2024-03 · stale

- **What it does:** Conditions an SDXL inpainting model on both high-level garment features (IP-Adapter) and low-level detail through a parallel garment UNet, plus a detailed text caption of the garment.
- **Good at:** Strong garment detail and logos for an SD-family model; became the reference 'in the wild' try-on model with a widely used Space and ComfyUI wrappers.
- **Weak at:** Heavy for its output size (SDXL x2); training code was never released; face blurring and skin-tone mismatch are reported; non-commercial licence.
- **What people say:** Hugging Face discussion titles include people asking how to fit it into 8 GB with layer offloading and a community 8 GB Windows install guide, plus repeated 'Commercial License' threads. The GitHub tracker (149 open) shows Colab and low-VRAM problems, the missing DressCode training code, and complaints that VITON-HD results look bad.
- **Links:** [Hugging Face](https://huggingface.co/yisol/IDM-VTON) · [Repo](https://github.com/yisol/IDM-VTON) · [Paper](https://arxiv.org/abs/2403.05139) · [Home](https://idm-vton.github.io/)
- **Discussion:** [1](https://huggingface.co/yisol/IDM-VTON/discussions) · [2](https://github.com/yisol/IDM-VTON/issues) · [3](https://github.com/yisol/IDM-VTON/issues/197)
- **Popularity:** 5,276 GitHub stars · 751 Hugging Face likes · 3,469 recent downloads · licence on record: cc-by-nc-sa-4.0
- **Discussions that name it:** [1](https://github.com/yisol/IDM-VTON/issues/145) · [2](https://github.com/yisol/IDM-VTON/issues/64) · [3](https://github.com/yisol/IDM-VTON/issues/44) · [4](https://github.com/yisol/IDM-VTON/issues/62) · [5](https://github.com/yisol/IDM-VTON/issues/160)

### Leffa

**neural-model** · by Leffa authors (Zijian Zhou et al.) · n/a (diffusion baseline, not stated on card) params · memory need unknown · runs on nvidia · licence: MIT (code and weights as labelled; training data terms are asked about in issues) · released 2024-12 · stale

- **What it does:** Adds an attention-flow regularisation loss so the target query attends to the right place in the reference garment, cutting distortion of fine texture. One framework does both try-on and pose transfer; float16 inference.
- **Good at:** Fine garment texture, plus pose transfer from the same weights; MIT licence is unusually permissive for this class; community ComfyUI wrapper exists.
- **Weak at:** Hand artefacts and low output resolution are common complaints; no training or fine-tune code in the open issues; maintenance looks quiet.
- **What people say:** GitHub issues include a developer asking if the MIT code and weights can be used commercially given non-commercial training datasets, 'Bad hands after a virtual fitting', numbers that do not match the paper, and 'Is this project still being maintained?'.
- **Links:** [Hugging Face](https://huggingface.co/franciszzj/Leffa) · [Repo](https://github.com/franciszzj/Leffa) · [Paper](https://arxiv.org/abs/2412.08486)
- **Discussion:** [1](https://github.com/franciszzj/Leffa/issues) · [2](https://github.com/franciszzj/Leffa/issues/69) · [3](https://github.com/franciszzj/Leffa/issues/63)
- **Popularity:** 1,696 GitHub stars · 343 Hugging Face likes · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “Controllable person image generation aims to generate a person image conditioned on reference images, allowing precise control over the person’s appearance or pose.” [source](https://huggingface.co/franciszzj/Leffa)
- **Discussions that name it:** [1](https://github.com/franciszzj/Leffa/issues/37) · [2](https://github.com/franciszzj/Leffa/issues/2) · [3](https://github.com/franciszzj/Leffa/issues/6) · [4](https://github.com/franciszzj/Leffa/issues/46)

### OOTDiffusion

**neural-model** · by Xiao-i Research (Yuhao Xu et al.) · SD1.5-based (exact total not stated) params · memory need unknown · runs on nvidia · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2024-03 · stale

- **What it does:** Outfitting-fusion latent diffusion: a garment UNet feeds its attention features into the main denoising UNet, with classifier-free guidance on the garment. Separate checkpoints for half-body (VITON-HD) and full-body (DressCode).
- **Good at:** Early open try-on with category-aware checkpoints (upper, lower, dress) and ONNX human parsing so setup is easier than most.
- **Weak at:** Linux-only testing per the card; quality now behind newer models; non-commercial licence; the repo has 86 open issues.
- **What people say:** Issue titles on GitHub cover out-of-memory errors, 'bad inference result', missing config files and commercial-licence enquiries. It is mostly cited today as the origin of the garment-UNet approach that IDM-VTON and others built on.
- **Links:** [Hugging Face](https://huggingface.co/levihsu/OOTDiffusion) · [Repo](https://github.com/levihsu/OOTDiffusion) · [Paper](https://arxiv.org/abs/2403.01779)
- **Discussion:** [1](https://github.com/levihsu/OOTDiffusion/issues) · [2](https://github.com/levihsu/OOTDiffusion/issues/222)
- **Popularity:** 6,623 GitHub stars · 341 Hugging Face likes · licence on record: cc-by-nc-sa-4.0
- **Discussions that name it:** [1](https://github.com/levihsu/OOTDiffusion/issues/135) · [2](https://github.com/levihsu/OOTDiffusion/issues/212) · [3](https://github.com/levihsu/OOTDiffusion/issues/9) · [4](https://github.com/levihsu/OOTDiffusion/issues/88)

### Qwen-Image-Edit try-on LoRA (FoxBaze alpha)

**neural-model** · by community (FoxBaze) · LoRA on the 20B Qwen-Image-Edit params · memory need unknown · runs on nvidia · licence: Apache-2.0 (LoRA and the Qwen-Image-Edit base) · released 2025 · stale

- **What it does:** Multi-reference try-on: one subject image on top and several garment images below, with the prompt 'style the woman in the top of the image with every article of clothing on the bottom'. Runs through a provided ComfyUI workflow at 30 steps.
- **Good at:** Several garments in one pass, no mask, runs from a ComfyUI workflow.
- **Weak at:** The 4-step and 8-step lightning LoRAs did not work with it; struggles with five or more garments; the 20B base means a quantised build is needed to fit 16 GB, and no card here gives a tested footprint.
- **Research note (no link, unverified):** Marked alpha by its author, who is raising funds for a V2.
- **Links:** [Hugging Face](https://huggingface.co/FoxBaze/Try_On_Qwen_Edit_Lora_Alpha)
- **Family** (as declared on Hugging Face): adapter on [Qwen/Qwen-Image-Edit](https://huggingface.co/Qwen/Qwen-Image-Edit)
- **Popularity:** 75 Hugging Face likes · 844 recent downloads · licence on record: apache-2.0

### StableVITON

**neural-model** · by KAIST (Jeongho Kim et al.) · memory need unknown · runs on nvidia · licence: see repository (not shown on the model card) · released 2023-12 · superseded

- **What it does:** CVPR 2024 try-on built on a latent diffusion model with a zero-cross-attention block to learn garment-to-body correspondence; trained on VITON-HD with released training code.
- **Good at:** One of the few older models that ships training code; a useful starting point for research.
- **Weak at:** Pins old library versions (torch 2.0, diffusers 0.20); VITON-HD only; later models beat it on texture.
- **Research note (no link, unverified):** Mentioned mostly as a baseline in later papers.
- **Links:** [Hugging Face](https://huggingface.co/rlawjdghek/StableVITON) · [Paper](https://arxiv.org/abs/2312.01725) · [Home](https://rlawjdghek.github.io/StableVITON/)
- **Popularity:** 14 Hugging Face likes

## Where to watch

- Zheng-Chong/Awesome-Try-On-Models (running list of papers with code and weights flags)
- github.com/Zheng-Chong, fashn-AI, Kunbyte-AI and franciszzj
- Hugging Face tag 'virtual-try-on' and the FLUX.2 klein / Qwen-Image-Edit LoRA listings
- r/StableDiffusion and r/comfyui for workflow threads (not read)
