# Face swap and live face replacement (Deep-Live-Cam, FaceFusion, ReActor; consent and licence notes)

*Family: [Generation: image, 3D & animation](README.md) · 11 entries · maturity: moving-fast · researched 2026-12-02*

Tools and models that replace one person's face (or head) with another's in images, video or a live webcam feed.

**Uses:** Face replacement in video for film and parody with consent; Virtual avatars and privacy masking; Creative live streaming; Restoring or standing in a person in photos with their permission

## State of play

Most open tools still use the InsightFace inswapper_128 model (128px) with a face enhancer: Deep-Live-Cam (real-time, 99k stars), FaceFusion (many swappers including newer ones) and ReActor for ComfyUI and WebUI. The inswapper weights are non-commercial research only and InsightFace asks for contact for licensing. Cleaner, higher-resolution options are emerging as LoRAs for editing models (BFS for Qwen-Image-Edit, Qwen Image 2.1, FLUX.2 klein). Tools are split on safeguards: Deep-Live-Cam ships a built-in content check, a consent and deepfake-labelling reminder, and warns it may add watermarks if required; ReActor ships an NSFW filter to respect GitHub rules; GitHub has blocked at least one fork (roop-unleashed). Consent is both an ethical and a legal matter: non-consensual intimate deepfakes are illegal in many places (for example the US TAKE IT DOWN Act of 2025), and EU rules require labelling deepfakes. Check local law before any use of a real person's face.

## What's still missing

No open face-swap model with a commercial-friendly licence at usable quality; inswapper is research-only, and LoRA-based editors inherit base-model licences.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BFS: Best Face Swap (face, head and body LoRAs)](#bfs-best-face-swap-face-head-and-body-loras) | neural-model | 9 GB | ≤16 GB | nvidia | MIT (LoRAs); each base model's licence still applies | active |
| [Deep-Live-Cam](#deep-live-cam) | tool-app | 4 GB | ≤16 GB | cpu, nvidia, amd, apple | AGPL-3.0 (code); the inswapper weights are non-commercial research only | active |
| [FaceFusion](#facefusion) | tool-app | 4 GB | ≤16 GB | cpu, nvidia, amd, apple | OpenRAIL-AS (use-restricted licence) | active |
| [faceswap (deepfakes/faceswap)](#faceswap-deepfakesfaceswap) | tool-app | 6 GB | ≤16 GB | nvidia, amd, cpu | GPL-3.0 | maintained |
| [InsightFace inswapper_128](#insightface-inswapper_128) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | non-commercial research only; InsightFace asks for contact for licensing | maintained |
| [ReActor (ComfyUI-ReActor, sd-webui-reactor)](#reactor-comfyui-reactor-sd-webui-reactor) | tool-app | 4 GB | ≤16 GB | nvidia, amd, cpu | GPL-3.0 | active |
| [Rope](#rope) | tool-app | 4 GB | ≤16 GB | nvidia | no licence file on the repo | maintained |
| [DeepFaceLab](#deepfacelab) | tool-app | 8 GB | ≤16 GB | nvidia, amd | GPL-3.0 | superseded |
| [GHOST](#ghost) | neural-model | 6 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [roop](#roop) | tool-app | 4 GB | ≤16 GB | cpu, nvidia | AGPL-3.0 | superseded |
| [SimSwap](#simswap) | neural-model | 4 GB | ≤16 GB | nvidia | not clearly stated (GitHub reports non-standard licence) | stale |

## Entries

### BFS: Best Face Swap (face, head and body LoRAs)

**neural-model** · by Alissonerdx (community) · LoRAs on Qwen Image 2.1, Qwen-Image-Edit 2509/2511, FLUX.2 klein, Krea 2 params · needs about 9 GB of memory (estimate) · runs on nvidia · licence: MIT (LoRAs); each base model's licence still applies · released 2025-11 · active

- **What it does:** LoRAs that make editing models replace a face, a whole head or a selected person's body from a reference, including a magenta-mask version for group photos.
- **Good at:** Higher resolution and better blending than inswapper-based tools; head swaps keep hair and head shape.
- **Weak at:** Needs the matching base model and workflow for each version; people report oily skin and oversized heads.
- **What people say:** Over 240k downloads. Threads ask for GPU requirements, multi-head swaps, selective swaps on a masked person, ports to other bases and complain about oily or greasy skin and bigger heads.
- **Links:** [Hugging Face](https://huggingface.co/Alissonerdx/BFS-Best-Face-Swap)
- **Family** (as declared on Hugging Face): adapter on [Qwen-Image 2.1](../generation-image-3d-animation/text-to-image-general.md#qwen-image-21)
- **Discussion:** [1](https://huggingface.co/Alissonerdx/BFS-Best-Face-Swap/discussions) · [2](https://huggingface.co/Alissonerdx/BFS-Best-Face-Swap/discussions/26) · [3](https://huggingface.co/Alissonerdx/BFS-Best-Face-Swap/discussions/34)
- **Popularity:** 1,572 Hugging Face likes · 246,887 recent downloads · licence on record: mit

### Deep-Live-Cam

**tool-app** · by hacksider (community) · uses inswapper_128 (about 0.5 GB ONNX) plus GFPGAN-style enhancer params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: AGPL-3.0 (code); the inswapper weights are non-commercial research only · released 2023-09 · active

- **What it does:** Real-time face swap on a webcam or one-click video swap from a single source image, with CUDA, CoreML, DirectML and OpenVINO execution providers and an OBS virtual camera route.
- **Good at:** Easiest real-time swap with one photo; runs on CPU, NVIDIA, AMD, Apple silicon and Intel.
- **Weak at:** Low-resolution swap (128px) so close-ups look soft; low frame rates on CPU or Apple silicon; install and Tkinter UI errors.
- **What people say:** The most commented issues are run-time errors with OBS virtual camera, the app starting transparent, a 'face enhancer not found' error on a no-GPU server and under 10 fps on an M1 Pro. The README asks users to get consent and label output as a deepfake, and says it may shut down or add watermarks if legally required.
- **Links:** [Repo](https://github.com/hacksider/Deep-Live-Cam)
- **Discussion:** [1](https://github.com/hacksider/Deep-Live-Cam/issues/527) · [2](https://github.com/hacksider/Deep-Live-Cam/issues/120) · [3](https://github.com/hacksider/Deep-Live-Cam/issues/266)
- **Popularity:** 99,222 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46946460) · [2](https://news.ycombinator.com/item?id=43723346) · [3](https://github.com/hacksider/Deep-Live-Cam/issues/597)

### FaceFusion

**tool-app** · by Henry Ruhs · bundles several swapper, enhancer and detector models (inswapper and newer swappers) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: OpenRAIL-AS (use-restricted licence) · released 2023-08 · active

- **What it does:** An all-in-one face manipulation platform with face swap, lip sync, age and expression editors and enhancers, with a GUI and CLI.
- **Good at:** Wide model choice and polished UI; actively updated (last commit December 2026).
- **Weak at:** Licence is use-restricted and model weights carry their own terms; heavy GPU use for the best swappers.
- **What people say:** People describe it as the continuation of the roop project and say it produces some of the most convincing face swaps they have seen, including real-time webcam swapping. One user says it is by far the best option.
- **Links:** [Repo](https://github.com/facefusion/facefusion)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41210407) · [2](https://news.ycombinator.com/item?id=39395518) · [3](https://news.ycombinator.com/item?id=37274608)
- **Popularity:** 30,927 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39094755)

### faceswap (deepfakes/faceswap)

**tool-app** · by community · trains autoencoder models per identity pair params · needs about 6 GB of memory (estimate) · runs on nvidia, amd, cpu · licence: GPL-3.0 · released 2017-12 · maintained

- **What it does:** The classic train-your-own face-swap software with extract, train and convert stages; produces higher quality than one-shot tools when trained for hours on a specific pair.
- **Good at:** Best quality for long, controlled projects; GUI and CLI.
- **Weak at:** Slow, needs many images and training time.
- **What people say:** A contributor reworked the GAN64 model to v2 because the earlier mask results were unusable, building on a fork's GAN128 draft.
- **Links:** [Repo](https://github.com/deepfakes/faceswap)
- **Discussion:** [1](https://github.com/deepfakes/faceswap/pull/217)
- **Popularity:** 57,643 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9975577) · [2](https://github.com/deepfakes/faceswap/pull/271) · [3](https://github.com/deepfakes/faceswap/issues/385) · [4](https://github.com/deepfakes/faceswap/pull/60) · [5](https://github.com/deepfakes/faceswap/issues/187)

### InsightFace inswapper_128

**neural-model** · by InsightFace · about 0.5 GB ONNX (size from common downloads) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: non-commercial research only; InsightFace asks for contact for licensing · released 2023-06 · maintained

- **What it does:** The one-shot face-swap model behind roop, Rope, Deep-Live-Cam, FaceFusion and ReActor; the project also lists a newer inswapper-512-live.
- **Good at:** Fast, one source photo, runs almost anywhere through ONNX Runtime.
- **Weak at:** 128px output; licence blocks commercial use; the official release is not open source.
- **What people say:** The InsightFace README states plainly that the inswapper series needs a licence for non-commercial-only models; every downstream tool inherits that.
- **Links:** [Repo](https://github.com/deepinsight/insightface)
- **Discussion:** [1](https://huggingface.co/h94/IP-Adapter-FaceID/discussions/77)
- **Popularity:** 30,351 GitHub stars

### ReActor (ComfyUI-ReActor, sd-webui-reactor)

**tool-app** · by Gourieff · inswapper_128 or new core without InsightFace params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, cpu · licence: GPL-3.0 · released 2025-01 · active

- **What it does:** Face-swap nodes for ComfyUI (and an A1111/Forge extension) that swap faces inside a diffusion workflow, with face restoration, masks and an NSFW detector.
- **Good at:** Integrates swap into generation pipelines; the new core removes the InsightFace and C++ build-tool dependency.
- **Weak at:** Install and import failures are frequent; a recent update broke Hyperswap for some users; some updates change results slightly.
- **What people say:** Top issues are node failing to import, 'impossible to install', Hyperswap broken and swaps that run without changing the image.
- **Links:** [Repo](https://github.com/Gourieff/ComfyUI-ReActor)
- **Discussion:** [1](https://github.com/Gourieff/ComfyUI-ReActor/issues/183) · [2](https://github.com/Gourieff/ComfyUI-ReActor/issues/133) · [3](https://github.com/Gourieff/ComfyUI-ReActor/issues/216)
- **Popularity:** 1,422 GitHub stars · licence on record: GPL-3.0

### Rope

**tool-app** · by Hillobar · inswapper_128 plus enhancers params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: no licence file on the repo · released 2023-07 · maintained

- **What it does:** A GUI-focused roop descendant with a timeline editor for face swapping in video.
- **Good at:** Good manual control over which faces are swapped and when.
- **Weak at:** Windows and NVIDIA oriented; no licence file.
- **What people say:** Little is said about it. One contributor fixed a Tkinter mousewheel scrolling bug on Linux.
- **Links:** [Repo](https://github.com/Hillobar/Rope)
- **Discussion:** [1](https://github.com/Hillobar/Rope/pull/25)
- **Popularity:** 5,421 GitHub stars
- **Discussions that name it:** [1](https://github.com/Hillobar/Rope/pull/37)

### DeepFaceLab

**tool-app** · by iperov · trains autoencoder models params · needs about 8 GB of memory (estimate) · runs on nvidia, amd · licence: GPL-3.0 · released 2018-06 · superseded

- **What it does:** A once-leading deepfake pipeline with trainable high-resolution models; archived.
- **Good at:** High-quality results when trained for a specific pair.
- **Weak at:** Archived since 2024, complex workflow.
- **Research note (no link, unverified):** 19k stars; the repo is archived.
- **Links:** [Repo](https://github.com/iperov/DeepFaceLab)
- **Popularity:** 19,260 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/iperov/DeepFaceLab/issues/906) · [2](https://github.com/iperov/DeepFaceLab/issues/82) · [3](https://news.ycombinator.com/item?id=27973232) · [4](https://news.ycombinator.com/item?id=30698228)

### GHOST

**neural-model** · by ai-forever (Sber AI) · one-shot face-swap model params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2021-12 · stale

- **What it does:** A one-shot face swap pipeline for images and video with an Apache-licensed code base.
- **Good at:** Permissive licence on the code.
- **Weak at:** Dated; weights may carry other terms.
- **Research note (no link, unverified):** About 1.6k stars; few current user threads.
- **Links:** [Repo](https://github.com/ai-forever/ghost)
- **Popularity:** 1,606 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/ai-forever/ghost/issues/11) · [2](https://github.com/ai-forever/ghost/issues/51)

### roop

**tool-app** · by s0md3v · uses inswapper_128 params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: AGPL-3.0 · released 2023-06 · superseded

- **What it does:** The original one-click face-swap tool that popularised the inswapper workflow; the repo has been archived.
- **Good at:** Historical reference point.
- **Weak at:** Archived and replaced by newer tools.
- **Research note (no link, unverified):** Its forks (Rope, roop-unleashed, Deep-Live-Cam) now carry the work; the roop-unleashed repo shows 'repository access blocked' on GitHub for terms-of-service reasons.
- **Links:** [Repo](https://github.com/s0md3v/roop)
- **Popularity:** 3,548 GitHub stars · licence on record: AGPL-3.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It will help artists with tasks such as animating a custom character or using the character as a model for clothing etc.” [source](https://github.com/s0md3v/roop)

### SimSwap

**neural-model** · by NeuralChen (neuralchen) · arbitrary-identity swapper params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: not clearly stated (GitHub reports non-standard licence) · released 2021-06 · stale

- **What it does:** An arbitrary identity face-swap framework that preserves attributes like expression and pose.
- **Good at:** Open research baseline with video support.
- **Weak at:** Dated results; unclear licence for use.
- **Research note (no link, unverified):** Still around 5k stars; superseded in practice by inswapper-based tools.
- **Links:** [Repo](https://github.com/neuralchen/SimSwap)
- **Popularity:** 5,192 GitHub stars
- **Discussions that name it:** [1](https://github.com/neuralchen/SimSwap/issues/14) · [2](https://github.com/neuralchen/SimSwap/issues/252) · [3](https://github.com/neuralchen/SimSwap/issues/32) · [4](https://github.com/neuralchen/SimSwap/issues/104) · [5](https://github.com/neuralchen/SimSwap/issues/255)

## Where to watch

- github.com/hacksider/Deep-Live-Cam
- github.com/facefusion/facefusion
- github.com/Gourieff
- huggingface.co/Alissonerdx
- r/StableDiffusion
- r/comfyui
