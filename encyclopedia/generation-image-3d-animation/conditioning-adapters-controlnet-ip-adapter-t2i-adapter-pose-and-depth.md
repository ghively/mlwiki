# Conditioning adapters (ControlNet, IP-Adapter, T2I-Adapter, pose and depth control)

*Family: [Generation: image, 3D & animation](README.md) · 17 entries · maturity: mature · researched 2026-12-10*

Small add-on networks that steer a frozen text-to-image model with an extra input such as edges, depth, pose, a reference image or a face, without retraining the base model.

**Uses:** Keep a pose or composition from a sketch or photo; Copy the style or look of a reference image; Lay out a scene from a depth map or line art; Upscale or add detail with a tile controlnet; Keep a face recognisable across generations

## State of play

ControlNet (SD1.5 and SDXL) and IP-Adapter are the long-standing defaults and are supported by every UI (ComfyUI, Forge, Krita, diffusers). The SDXL community moved to xinsir's Apache-2.0 controlnets and the single 'union' model that handles many control types in one file. Each new base model family (FLUX.1, Qwen-Image, Z-Image) now gets its own union controlnet, mostly from third parties (InstantX, Shakker-Labs, Alibaba PAI) rather than the base-model lab. Newer instruction-editing models (Kontext, Qwen-Image-Edit, FLUX.2 klein) take over some jobs that used to need a controlnet, but controlnets still win when you need exact pose or depth. Open problems: control quality differs a lot between releases, licences are inherited from the base model (FLUX.1 dev ones are non-commercial), and face adapters depend on InsightFace models that are research-only.

## What's still missing

No official controlnet from the base-model labs for the newest families (Qwen-Image-2.1, FLUX.2 klein); control now comes mostly from third parties or instruction-edit models.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ControlNet Union SDXL 1.0 (ProMax)](#controlnet-union-sdxl-10-promax) | neural-model | 9 GB | ≤16 GB | nvidia, amd, apple | Apache-2.0 | maintained |
| [controlnet_aux preprocessors (comfyui_controlnet_aux, huggingface/controlnet_aux)](#controlnet_aux-preprocessors-comfyui_controlnet_aux-huggingfacecontrolnet_aux) | library | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Depth Anything V2](#depth-anything-v2) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, amd, apple, browser | Apache-2.0 for the Small model; larger models carry a non-commercial licence (check the repo) | maintained |
| [FLUX.1 ControlNet Union Pro 2.0 (and InstantX Union)](#flux1-controlnet-union-pro-20-and-instantx-union) | neural-model | 14 GB | ≤16 GB | nvidia | FLUX.1-dev non-commercial licence | maintained |
| [Krea 2 Depth ControlNet-LoRA](#krea-2-depth-controlnet-lora) | neural-model | 10 GB | ≤16 GB | nvidia | Krea 2 Community License (adapter card lists licence type other) | active |
| [Krea 2 Turbo OpenPose ControlNet LoRA](#krea-2-turbo-openpose-controlnet-lora) | neural-model | 10 GB | ≤16 GB | nvidia | Apache-2.0 for the adapter; the Krea 2 base model has its own Krea 2 Community License | active |
| [xinsir SDXL controlnets (openpose, canny, depth, tile)](#xinsir-sdxl-controlnets-openpose-canny-depth-tile) | neural-model | 9 GB | ≤16 GB | nvidia, amd, apple | Apache-2.0 | maintained |
| [Z-Image-Turbo Fun Controlnet Union 2.1](#z-image-turbo-fun-controlnet-union-21) | neural-model | 10 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [ControlNet 1.0 / 1.1 (SD1.5)](#controlnet-10--11-sd15) | neural-model | 4 GB | ≤16 GB | nvidia, amd, apple, cpu | CreativeML OpenRAIL-M weights; Apache-2.0 reference code | stale |
| [ControlNet++](#controlnet) | neural-model | 4 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [ControlNeXt](#controlnext) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [DWPose](#dwpose) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | stale |
| [FLUX.1 Canny / Depth dev LoRA](#flux1-canny--depth-dev-lora) | neural-model | 12 GB | ≤16 GB | nvidia, apple | FLUX.1-dev non-commercial licence, gated | superseded |
| [FLUX.1 IP-Adapters (InstantX, XLabs)](#flux1-ip-adapters-instantx-xlabs) | neural-model | 12 GB | ≤16 GB | nvidia, apple | FLUX.1-dev non-commercial licence (InstantX) | stale |
| [IP-Adapter](#ip-adapter) | neural-model | 4 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | stale |
| [IP-Adapter-FaceID (and Plus / PlusV2)](#ip-adapter-faceid-and-plus--plusv2) | neural-model | 9 GB | ≤16 GB | nvidia, amd, apple | not stated on the card; relies on InsightFace models that are non-commercial research only | stale |
| [T2I-Adapter](#t2i-adapter) | neural-model | 4 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 (SDXL adapters) | stale |

## Entries

### ControlNet Union SDXL 1.0 (ProMax)

**neural-model** · by xinsir · 1.26B params · needs about 9 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Apache-2.0 · released 2024-07 · maintained

- **What it does:** A single SDXL controlnet that handles openpose, depth, canny, lineart, anime lineart, mlsd, scribble, softedge, segmentation, normal and tile (ProMax adds inpaint/outpaint) from one file.
- **Good at:** Replacing a folder of separate SDXL controlnets with one model; very widely downloaded and liked.
- **Weak at:** Adds more than a gigabyte of weights on top of an already heavy SDXL pipeline; users report inconsistent results when channel order or the control-type input is set wrong.
- **What people say:** Threads on the model page include a user who pruned it into a ControlLoRA to save VRAM, questions about RGB/BGR channel order, the ProMax variant erroring, and requests for a lighter version.
- **Links:** [Hugging Face](https://huggingface.co/xinsir/controlnet-union-sdxl-1.0)
- **Discussion:** [1](https://huggingface.co/xinsir/controlnet-union-sdxl-1.0/discussions) · [2](https://huggingface.co/xinsir/controlnet-union-sdxl-1.0/discussions/53) · [3](https://huggingface.co/xinsir/controlnet-union-sdxl-1.0/discussions/50)
- **Popularity:** 1,873 Hugging Face likes · 236,722 recent downloads · licence on record: apache-2.0

### controlnet_aux preprocessors (comfyui_controlnet_aux, huggingface/controlnet_aux)

**library** · by community / Hugging Face · n/a (bundles many small models plus classical filters) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2023-03 · active

- **What it does:** Collections of preprocessors that turn a photo into a control image: classical filters (canny edges, lineart, MLSD lines, HED/softedge) and small neural models (depth, normals, pose, segmentation).
- **Good at:** Gives every controlnet its input; the ComfyUI node pack is updated frequently.
- **Weak at:** Preprocessor choice and resolution change results; some bundled models carry their own, stricter licences.
- **What people say:** Users mostly report errors after install, such as missing modules, a BertConfig import failure in the MeshGraphormer depth preprocessor, and onnxruntime warnings. One request asks for Metric3D to be added as a depth and normal preprocessor.
- **Links:** [Repo](https://github.com/Fannovel16/comfyui_controlnet_aux) · [Home](https://github.com/huggingface/controlnet_aux)
- **Discussion:** [1](https://github.com/Fannovel16/comfyui_controlnet_aux/issues/502) · [2](https://github.com/Fannovel16/comfyui_controlnet_aux/issues/3) · [3](https://github.com/Fannovel16/comfyui_controlnet_aux/issues/75) · [4](https://github.com/Fannovel16/comfyui_controlnet_aux/issues/343)
- **Popularity:** 4,307 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/Fannovel16/comfyui_controlnet_aux/issues/2)

### Depth Anything V2

**neural-model** · by HKU / TikTok · 25M (Small) up to 1.3B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser · licence: Apache-2.0 for the Small model; larger models carry a non-commercial licence (check the repo) · released 2024-06 · maintained

- **What it does:** Monocular depth estimation widely used to make the depth map for depth controlnets.
- **Good at:** Sharp, stable relative depth maps; the Small model is light enough for CPU.
- **Weak at:** Relative rather than metric depth unless you use the metric variants; large-model licence is non-commercial.
- **What people say:** Users use it to make depth maps but ask how to get metric distances from the output, and several have struggled to fine-tune it on their own sparse-label data. One user hit distortion when converting the depth output to a point cloud, and another found saves are always 8-bit.
- **Links:** [Repo](https://github.com/DepthAnything/Depth-Anything-V2)
- **Discussion:** [1](https://github.com/DepthAnything/Depth-Anything-V2/issues/93) · [2](https://github.com/DepthAnything/Depth-Anything-V2/issues/99) · [3](https://github.com/DepthAnything/Depth-Anything-V2/issues/128) · [4](https://github.com/DepthAnything/Depth-Anything-V2/issues/5)
- **Popularity:** 9,259 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43051712)

### FLUX.1 ControlNet Union Pro 2.0 (and InstantX Union)

**neural-model** · by Shakker-Labs / InstantX · 2.14B (Pro 2.0), 3.3B (InstantX Union) params · needs about 14 GB of memory (estimate) · runs on nvidia · licence: FLUX.1-dev non-commercial licence · released 2025-04 · maintained

- **What it does:** One controlnet for FLUX.1 dev covering canny, soft edge, depth, pose and grayscale; Pro 2.0 dropped the mode input of the earlier union model.
- **Good at:** Structure control on FLUX.1 dev with a single file.
- **Weak at:** Big add-on for a 12B base; only fits 16 GB with a GGUF/fp8 FLUX and offload; non-commercial.
- **Research note (no link, unverified):** The most downloaded FLUX.1 union controlnet on the Hub; the HF listing shows tens of thousands of downloads.
- **Links:** [Hugging Face](https://huggingface.co/Shakker-Labs/FLUX.1-dev-ControlNet-Union-Pro-2.0)
- **Family** (as declared on Hugging Face): fine-tuned from [FLUX.1-dev (bf16 transformer)](../generation-image-3d-animation/text-to-image-general.md#flux1-dev-bf16-transformer)
- **Popularity:** 471 Hugging Face likes · 30,162 recent downloads · licence on record: other

### Krea 2 Depth ControlNet-LoRA

**neural-model** · by Patil · LoRA (862 MB file) on Krea-2-Raw, also works on Krea-2-Turbo params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: Krea 2 Community License (adapter card lists licence type other) · released 2026-07 · active

- **What it does:** Extracts a depth image from an input image and generates a new image with the same 3D structure and composition, with new content and style set by the prompt.
- **Good at:** Keeping the layout and depth structure of a source image while changing its content and style.
- **Weak at:** Inherits the base model licence terms. The card's setup route goes through a third-party ComfyUI node guide.
- **What people say:** Users ask for training details and the training code. The author says the training script has issues that are being fixed, and that a LoRA ControlNet will not match a full ControlNet. One user on NVFP4 models reports that the output follows the depth map but not the pose.
- **Links:** [Hugging Face](https://huggingface.co/Patil/Krea-2-depth-controlnet)
- **Discussion:** [1](https://huggingface.co/Patil/Krea-2-depth-controlnet/discussions/3) · [2](https://huggingface.co/Patil/Krea-2-depth-controlnet/discussions/4) · [3](https://huggingface.co/Patil/Krea-2-depth-controlnet/discussions/2)

### Krea 2 Turbo OpenPose ControlNet LoRA

**neural-model** · by thedeoxen · LoRA file on a Krea 2 Turbo base params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 for the adapter; the Krea 2 base model has its own Krea 2 Community License · released 2026-08 · active

- **What it does:** A LoRA that makes Krea 2 Turbo follow an OpenPose or DWPose skeleton image. The body pose comes from the control image and the appearance, outfit and style come from the prompt.
- **Good at:** Keeping a body pose from a skeleton image while the prompt sets appearance and scene.
- **Weak at:** The card says it was trained mainly on humans. It is a plain pose control LoRA, not a reference plus pose model.
- **What people say:** One user reports that the LoRA did not change the pose when used with ComfyUI's native nodes, and a reply suggests the workflow file the author posted.
- **Links:** [Hugging Face](https://huggingface.co/thedeoxen/Krea-2-pose-controlnet)
- **Discussion:** [1](https://huggingface.co/thedeoxen/Krea-2-pose-controlnet/discussions/2)

### xinsir SDXL controlnets (openpose, canny, depth, tile)

**neural-model** · by xinsir · ~1.26B each params · needs about 9 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Apache-2.0 · released 2024-05 · maintained

- **What it does:** Single-purpose SDXL controlnets; the openpose one is the most downloaded controlnet on the Hub.
- **Good at:** Strong, predictable pose, edge, depth and tile control on SDXL; permissive licence.
- **Weak at:** SDXL only; one model per condition.
- **Research note (no link, unverified):** Download counts show these replaced the older thibaud and diffusers SDXL controlnets in most workflows.
- **Links:** [Hugging Face](https://huggingface.co/xinsir/controlnet-openpose-sdxl-1.0)
- **Popularity:** 341 Hugging Face likes · 252,718 recent downloads · licence on record: apache-2.0

### Z-Image-Turbo Fun Controlnet Union 2.1

**neural-model** · by Alibaba PAI · unknown (adapter for a 6.15B base) params · needs about 10 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** A union controlnet (canny, depth, pose and others) for Z-Image-Turbo, the 6B few-step model; Alibaba PAI also ships a Qwen-Image-2512 Fun Controlnet Union (20B base, borderline for 16 GB).
- **Good at:** Control on a fast, permissively licensed base that fits consumer GPUs.
- **Weak at:** Young ecosystem; the model card and workflows are mostly in ComfyUI-style examples; version churn (v1 to 2.1).
- **Research note (no link, unverified):** Over a hundred thousand downloads for 2.1 in about a year, so it is the de facto control option for Z-Image.
- **Links:** [Hugging Face](https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1) · [Repo](https://github.com/aigc-apps/VideoX-Fun)
- **Popularity:** 2,351 GitHub stars · 478 Hugging Face likes · 130,297 recent downloads · licence on record: apache-2.0

### ControlNet 1.0 / 1.1 (SD1.5)

**neural-model** · by Lvmin Zhang (lllyasviel) · ~0.36B per control model params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: CreativeML OpenRAIL-M weights; Apache-2.0 reference code · released 2023-02 · stale

- **What it does:** The original conditional-control network: a trainable copy of the UNet encoder that takes canny, depth, openpose, scribble, segmentation, lineart, softedge, tile and inpaint inputs. Each condition is a separate model file.
- **Good at:** Precise structure control on SD1.5 checkpoints; huge ecosystem of preprocessors, UI integrations and community-trained variants.
- **Weak at:** One file per condition; SD1.5 only; the reference repo is no longer updated; results depend on the preprocessor you pick.
- **What people say:** Still the baseline everyone compares against. The oldest issues were about getting it to run in 8 GB of VRAM, and later ones about 'half-render' output after updates, which shows how much of the experience depends on the host UI version.
- **Links:** [Hugging Face](https://huggingface.co/lllyasviel/ControlNet-v1-1) · [Repo](https://github.com/lllyasviel/ControlNet)
- **Discussion:** [1](https://github.com/lllyasviel/ControlNet/issues/3) · [2](https://github.com/lllyasviel/ControlNet/issues/255)
- **Popularity:** 34,160 GitHub stars · 4,093 Hugging Face likes · licence on record: openrail
- **Discussions that name it:** [1](https://github.com/lllyasviel/ControlNet/issues/93) · [2](https://github.com/lllyasviel/ControlNet/issues/184) · [3](https://github.com/lllyasviel/ControlNet/issues/416)

### ControlNet++

**neural-model** · by Liming Jiang et al. (liming-ai) · ~0.36B per control (SD1.5) params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-04 · stale

- **What it does:** ControlNets fine-tuned with a pixel-level consistency reward so generated images match the control input more closely.
- **Good at:** Tighter adherence to edges, depth and segmentation than the original on SD1.5.
- **Weak at:** Research code; not widely packaged in UIs; no new releases since early 2025.
- **Research note (no link, unverified):** Mentioned in research roundups but rarely in practical user threads.
- **Links:** [Repo](https://github.com/liming-ai/ControlNet_Plus_Plus)
- **Popularity:** 547 GitHub stars · licence on record: Apache-2.0

### ControlNeXt

**neural-model** · by CUHK / JIA-Lab · lightweight control branch params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-06 · stale

- **What it does:** A much lighter control branch for SD1.5, SDXL and video models that trains faster and uses far fewer extra parameters than ControlNet.
- **Good at:** Lower VRAM and training cost for control.
- **Weak at:** Little UI support; development slowed after 2024.
- **Research note (no link, unverified):** Seen mainly in research and video-animation pipelines, not in everyday image UIs.
- **Links:** [Repo](https://github.com/dvlab-research/ControlNeXt)
- **Popularity:** 1,646 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/JIA-Lab-research/ControlNeXt/issues/12) · [2](https://github.com/JIA-Lab-research/ControlNeXt/issues/56) · [3](https://github.com/JIA-Lab-research/ControlNeXt/issues/61) · [4](https://github.com/JIA-Lab-research/ControlNeXt/issues/45)

### DWPose

**neural-model** · by IDEA Research · small (distilled whole-body pose) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2023-07 · stale

- **What it does:** Whole-body pose estimation (body, hands, face keypoints) distilled for speed; the default pose preprocessor feeding openpose controlnets.
- **Good at:** Reliable hands and face keypoints compared with the original OpenPose preprocessor.
- **Weak at:** Repo untouched since 2023; weak on unusual poses and crowded scenes.
- **Research note (no link, unverified):** Became the default pose preprocessor in ComfyUI node packs.
- **Links:** [Repo](https://github.com/IDEA-Research/DWPose)
- **Popularity:** 2,875 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/IDEA-Research/DWPose/issues/16) · [2](https://github.com/IDEA-Research/DWPose/issues/2) · [3](https://github.com/IDEA-Research/DWPose/issues/39)

### FLUX.1 Canny / Depth dev LoRA

**neural-model** · by Black Forest Labs · LoRA rank on FLUX.1 dev params · needs about 12 GB of memory (estimate) · runs on nvidia, apple · licence: FLUX.1-dev non-commercial licence, gated · released 2024-11 · superseded

- **What it does:** Official LoRA versions of the FLUX.1 Tools canny and depth control, applied to FLUX.1 dev instead of a separate controlnet.
- **Good at:** Light-weight structure control from the base-model maker.
- **Weak at:** Gated, non-commercial, and overtaken by Kontext and community controlnets.
- **Research note (no link, unverified):** Low download counts on the Hub suggest most people use the Union controlnets or Kontext.
- **Links:** [Hugging Face](https://huggingface.co/black-forest-labs/FLUX.1-Depth-dev-lora)
- **Popularity:** 275 Hugging Face likes · 1,110 recent downloads · licence on record: other

### FLUX.1 IP-Adapters (InstantX, XLabs)

**neural-model** · by InstantX / XLabs-AI · unknown (adapter) params · needs about 12 GB of memory (estimate) · runs on nvidia, apple · licence: FLUX.1-dev non-commercial licence (InstantX) · released 2024-08 · stale

- **What it does:** Image-prompt adapters for FLUX.1 dev so a reference image influences the result; InstantX also made one for SD3.5 Large.
- **Good at:** Reference-style guidance on FLUX without a full editing model.
- **Weak at:** Needs a quantized FLUX.1 dev to fit in 16 GB; weaker than newer reference-image models like Kontext or FLUX.2 klein; non-commercial.
- **Research note (no link, unverified):** Download counts are modest (tens of thousands) compared with the SDXL adapters; most people now reach for Kontext-style editors instead.
- **Links:** [Hugging Face](https://huggingface.co/InstantX/FLUX.1-dev-IP-Adapter)
- **Family** (as declared on Hugging Face): fine-tuned from [FLUX.1-dev (bf16 transformer)](../generation-image-3d-animation/text-to-image-general.md#flux1-dev-bf16-transformer)
- **Popularity:** 338 Hugging Face likes · 60,419 recent downloads · licence on record: other

### IP-Adapter

**neural-model** · by Tencent AI Lab · ~22M for the base adapter params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2023-08 · stale

- **What it does:** Feeds a CLIP image embedding into the diffusion model through decoupled cross-attention, so a reference image acts like an image prompt for style, content or face (several variants: plus, light, full-face).
- **Good at:** Style or subject transfer with no training; combines with ControlNet and text.
- **Weak at:** Colour and detail drift, weak identity on its own, and variants confuse newcomers.
- **What people say:** Issues show users fighting colour shifts (a red hoodie turning grey in an inpainting run) and asking what each variant is for; the maintainer opened an 'open discussion' thread to collect feedback.
- **Links:** [Hugging Face](https://huggingface.co/h94/IP-Adapter) · [Repo](https://github.com/tencent-ailab/IP-Adapter)
- **Discussion:** [1](https://github.com/tencent-ailab/IP-Adapter/issues/187) · [2](https://github.com/tencent-ailab/IP-Adapter/issues/175) · [3](https://github.com/tencent-ailab/IP-Adapter/issues/140)
- **Popularity:** 6,722 GitHub stars · 1,463 Hugging Face likes · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/tencent-ailab/IP-Adapter/issues/255)

### IP-Adapter-FaceID (and Plus / PlusV2)

**neural-model** · by h94 (Hu Ye) / Tencent AI Lab · small adapter plus InsightFace encoder params · needs about 9 GB of memory (estimate) · runs on nvidia, amd, apple · licence: not stated on the card; relies on InsightFace models that are non-commercial research only · released 2023-12 · stale

- **What it does:** An IP-Adapter variant conditioned on a face-recognition embedding (from InsightFace) rather than a CLIP image embedding, for identity-preserving generation on SD1.5 and SDXL.
- **Good at:** Keeping a person recognisable across scenes without per-person training.
- **Weak at:** Faces only (bodies cropped out), grainy or odd eyes in some outputs, install errors with onnxruntime and InsightFace versions, and a licence problem for commercial use.
- **What people say:** Model-page threads include commercial-use and authorisation requests for the InsightFace models, grainy results, a user saying the older SDXL LoRA beat the newer one, and many ComfyUI/Forge loading errors.
- **Links:** [Hugging Face](https://huggingface.co/h94/IP-Adapter-FaceID)
- **Discussion:** [1](https://huggingface.co/h94/IP-Adapter-FaceID/discussions) · [2](https://huggingface.co/h94/IP-Adapter-FaceID/discussions/77) · [3](https://huggingface.co/h94/IP-Adapter-FaceID/discussions/53)
- **Popularity:** 1,909 Hugging Face likes · 254,107 recent downloads

### T2I-Adapter

**neural-model** · by TencentARC · ~79M (SDXL canny adapter) params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 (SDXL adapters) · released 2023-02 · stale

- **What it does:** A very small side network that injects a condition (canny, depth, sketch, lineart, openpose, colour) into the base UNet once, so it adds little compute per step.
- **Good at:** Tiny files and almost no speed cost; handy on low-VRAM machines and with few-step samplers.
- **Weak at:** Weaker, less precise control than ControlNet; few new releases since 2023.
- **Research note (no link, unverified):** Mostly treated as the lightweight alternative; the HF listing shows only a few thousand downloads against hundreds of thousands for the SDXL ControlNets.
- **Links:** [Hugging Face](https://huggingface.co/TencentARC/t2i-adapter-canny-sdxl-1.0) · [Repo](https://github.com/TencentARC/T2I-Adapter)
- **Family** (as declared on Hugging Face): fine-tuned from [Stable Diffusion XL 1.0 + Illustrious / NoobAI-XL](../generation-image-3d-animation/text-to-image-general.md#stable-diffusion-xl-10--illustrious--noobai-xl)
- **Popularity:** 3,794 GitHub stars · 54 Hugging Face likes · 2,383 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=36994332) · [2](https://news.ycombinator.com/item?id=36992454) · [3](https://news.ycombinator.com/item?id=36793467) · [4](https://github.com/TencentARC/T2I-Adapter/issues/62) · [5](https://github.com/TencentARC/T2I-Adapter/issues/2)

## Where to watch

- huggingface.co/xinsir
- huggingface.co/InstantX
- huggingface.co/Shakker-Labs
- huggingface.co/alibaba-pai
- github.com/Fannovel16/comfyui_controlnet_aux
- r/StableDiffusion
- r/comfyui
