# Image upscaling (super-resolution)

*Family: [Vision](README.md) · 26 entries · maturity: moving-fast · researched 2026-12-02*

Enlarges a low-resolution image 2x to 8x and fills in plausible fine detail, either with a fast feed-forward network or with a one-step diffusion model.

**Uses:** Old and family photos for print; Game textures and pixel/anime art; Cleaning AI-generated images before delivery; Video frames and anime episodes; Phone and web apps that upscale on-device

## State of play

The workhorse is still the ESRGAN family: Real-ESRGAN, plus community-trained SwinIR, HAT, DAT, SPAN and RealPLKSR weights shared on OpenModelDB and loaded through chaiNNer, Upscayl or Spandrel. These are small (1 to 30M parameters), fast and faithful; their weakness is that they sharpen but cannot recover large lost structure. In 2025-26 one-step diffusion upscalers took the quality end: SeedVR2 (3B and 7B, Apache-2.0, ComfyUI nodes with GGUF and block-swap so it fits 8 to 16 GB) and, newest, Kandinsky ImageSR 2.0 (MIT, November 2026, quantised and pruned variants within days). Diffusion models invent detail, so they can change content; practitioners keep a GAN upscaler as the safe option and use a diffusion one when the source is badly degraded. Real-ESRGAN's own repo has seen no commits since mid-2024, and the paid Topaz tools are still what many people say is ahead for video, which is the main open gap.

## What's still missing

No open video upscaler that matches paid tools on temporal consistency; no standard way to judge hallucination in diffusion upscalers; most pretrained weights have unclear per-model licences.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Anime4K](#anime4k) | neural-model | 0.1 GB | ≤16 GB | nvidia, amd, apple, browser, phone | MIT | maintained |
| [APISR](#apisr) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | GPL-3.0 | maintained |
| [Bicubic / Lanczos resampling (Pillow, ImageMagick, OpenCV)](#bicubic--lanczos-resampling-pillow-imagemagick-opencv) | classical-method | 10 MB | ≤16 GB | cpu, phone, browser, mcu | various permissive (Pillow HPND, OpenCV Apache-2.0) | maintained |
| [chaiNNer](#chainner) | tool-app | 2 GB | ≤16 GB | nvidia, amd, apple, cpu | GPL-3.0 | active |
| [DAT (Dual Aggregation Transformer)](#dat-dual-aggregation-transformer) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Kandinsky ImageSR 2.0](#kandinsky-imagesr-20) | neural-model | 8 GB | ≤16 GB | nvidia, apple | MIT | active |
| [Kandinsky-ImageSR-2.0-Prune-2.7B](#kandinsky-imagesr-20-prune-27b) | neural-model | 2.17 GB | ≤16 GB | nvidia, apple, cpu | MIT | active |
| [OpenCV dnn_superres (EDSR / ESPCN / FSRCNN / LapSRN)](#opencv-dnn_superres-edsr--espcn--fsrcnn--lapsrn) | library | 0.2 GB | ≤16 GB | cpu, phone, browser | Apache-2.0 | maintained |
| [Phhofm community models (Nomos, RealPLKSR, etc.)](#phhofm-community-models-nomos-realplksr-etc) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | per model (repo declares none; check each OpenModelDB listing) | active |
| [Real-ESRGAN](#real-esrgan) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | BSD-3-Clause | maintained |
| [SeedVR2 (3B / 7B)](#seedvr2-3b--7b) | neural-model | 8 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [SeedVR2-7B (fp16)](#seedvr2-7b-fp16) | neural-model | 20 GB | 32 GB class | nvidia | see model card | active |
| [SPAN (Swift Parameter-free Attention Network)](#span-swift-parameter-free-attention-network) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple, npu | Apache-2.0 | maintained |
| [Spandrel](#spandrel) | library | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [Swin2SR](#swin2sr) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | maintained |
| [Topaz Gigapixel / Photo / Video](#topaz-gigapixel--photo--video) | tool-app | 4 GB | ≤16 GB | nvidia, amd, apple | proprietary, paid (runs locally) | active |
| [Upscayl](#upscayl) | tool-app | 2 GB | ≤16 GB | nvidia, amd, apple | AGPL-3.0 | active |
| [Video2X](#video2x) | tool-app | 2 GB | ≤16 GB | nvidia, amd, apple, cpu | AGPL-3.0 | maintained |
| [waifu2x / nunif](#waifu2x--nunif) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [AMD FidelityFX Super Resolution 1.0](#amd-fidelityfx-super-resolution-10) | classical-method | 50 MB | ≤16 GB | nvidia, amd, apple, phone | MIT | stale |
| [AuraSR v2](#aurasr-v2) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | Apache-2.0 on the Hub card (GitHub repo states CC-BY-SA-4.0 - check) | stale |
| [HAT (Hybrid Attention Transformer)](#hat-hybrid-attention-transformer) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [Real-CUGAN](#real-cugan) | neural-model | 0.5 GB | ≤16 GB | nvidia, amd, cpu | see repo (no machine-readable licence) | stale |
| [Stable Diffusion x4 Upscaler](#stable-diffusion-x4-upscaler) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu | CreativeML OpenRAIL++-M | superseded |
| [SUPIR](#supir) | neural-model | 12 GB | ≤16 GB | nvidia | custom repo licence (check; research/non-commercial terms) | stale |
| [SwinIR](#swinir) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd | Apache-2.0 | stale |

## Entries

### Anime4K

**neural-model** · by bloc97 · tiny (GLSL shader nets) params · needs about 0.1 GB of memory (estimate) · runs on nvidia, amd, apple, browser, phone · licence: MIT · released 2019-08 · maintained

- **What it does:** Real-time anime upscaling as GLSL shaders for mpv and other players; no separate model runtime.
- **Good at:** Runs live on integrated GPUs during playback with no preprocessing.
- **Weak at:** Anime only; less detailed than offline neural upscalers.
- **What people say:** Users praise Anime4K as a real-time upscaler that runs as a GLSL shader in mpv, with one saying it gives good results and adds decent denoise and deblur to compressed streaming video. One reports it helps bitrate-starved streams look nicer, and another says it looks close to Blu-ray when given a Blu-ray source. A macOS player author found the shaders drew heavy power on a laptop and built a distilled version to reduce that.
- **Links:** [Repo](https://github.com/bloc97/Anime4K)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50676568) · [2](https://news.ycombinator.com/item?id=40038535) · [3](https://news.ycombinator.com/item?id=37120801) · [4](https://news.ycombinator.com/item?id=39124268)
- **Popularity:** 21,714 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Anime4K is a set of open-source, high-quality real-time anime upscaling/denoising algorithms that can be implemented in any programming language.” “Anime4K is optimized for native 1080p anime encoded with h.264, h.265 or VC-1.” [source](https://github.com/bloc97/Anime4K)

### APISR

**neural-model** · by Kiteretsu77 · about 1M to 5M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: GPL-3.0 · released 2024-03 · maintained

- **What it does:** CVPR 2024 anime super-resolution trained on frames that mimic how real anime production compresses video.
- **Good at:** Cleans compression artefacts on anime frames.
- **Weak at:** GPL-3.0; anime only.
- **What people say:** A GitHub user reported an AssertionError when running train.py because the tmp folder held multiple input and output folders, which the script expected to be only one.
- **Links:** [Repo](https://github.com/Kiteretsu77/APISR)
- **Discussion:** [1](https://github.com/Kiteretsu77/APISR/issues/12)
- **Popularity:** 1,148 GitHub stars · licence on record: GPL-3.0

### Bicubic / Lanczos resampling (Pillow, ImageMagick, OpenCV)

**classical-method** · by community · needs about 10 MB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: various permissive (Pillow HPND, OpenCV Apache-2.0) · released unknown · maintained

- **What it does:** Mathematical interpolation that enlarges an image without adding detail; the baseline everything else is compared with.
- **Good at:** Deterministic, instant, never hallucinates; fine for modest scale factors.
- **Weak at:** Soft and blurry beyond 2x; cannot recover texture.
- **What people say:** A Hacker News commenter reminds that 'you cannot recover signal that is already lost' and that every learned upscaler is hallucinating to some degree.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39887931)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43225542)

### chaiNNer

**tool-app** · by chaiNNer-org · needs about 2 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: GPL-3.0 · released 2021-09 · active

- **What it does:** Node-based GUI for chaining image-processing steps, built around loading any ESRGAN-style model (PyTorch, ONNX, NCNN) and tiling large images.
- **Good at:** Lets you load community models from OpenModelDB, chain denoise, upscale, face-fix and colour steps, and batch the lot.
- **Weak at:** Steeper learning curve than Upscayl; Windows is the best-supported platform.
- **Research note (no link, unverified):** The usual front end for people who collect OpenModelDB weights; its model-loading code was split out as the Spandrel library.
- **Links:** [Repo](https://github.com/chaiNNer-org/chaiNNer)
- **Popularity:** 6,214 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46140330) · [2](https://news.ycombinator.com/item?id=42099693) · [3](https://news.ycombinator.com/item?id=36794014)

### DAT (Dual Aggregation Transformer)

**neural-model** · by zhengchen1999 · about 15M params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2022-11 · maintained

- **What it does:** ICCV 2023 SR transformer that aggregates spatial and channel information; DAT2-class community models are common on OpenModelDB.
- **Good at:** Strong detail on photos at moderate size.
- **Weak at:** Slower than SPAN/ESRGAN; few ready-made one-click apps.
- **What people say:** One user asked about DAT's inference speed and whether it could be deployed on an embedded board.
- **Links:** [Repo](https://github.com/zhengchen1999/DAT)
- **Discussion:** [1](https://github.com/zhengchen1999/DAT/issues/14)
- **Popularity:** 546 GitHub stars · licence on record: Apache-2.0

### Kandinsky ImageSR 2.0

**neural-model** · by KandinskyLab · 4B (pruned 2.7B community variant) params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: MIT · released 2026-11 · active

- **What it does:** One-step diffusion upscaler for x1 enhancement and x2/x4 upscaling with a 'creativity' dial; official GGUF Q8_0, INT8 and W4A8 builds plus ComfyUI node.
- **Good at:** Very new, MIT-licensed, with quantised official builds; a community pruned version cuts weights from 8.0 to 4.5 GB (2.2 GB int8) for 8 to 12 GB GPUs and Apple MLX.
- **Weak at:** Under a week old at the time of research, so real-world failure modes are not yet documented; diffusion can alter content.
- **What people say:** Hub likes are already in the hundreds and a community author calls it 'an outstanding image upscaler' and published a pruned, healed variant within days.
- **Links:** [Hugging Face](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0) · [Repo](https://github.com/kandinskylab/kandinsky-image-sr)
- **Family** (as declared on Hugging Face): others here built on it: [Kandinsky-ImageSR-2.0-Prune-2.7B](../vision/image-upscaling-super-resolution.md#kandinsky-imagesr-20-prune-27b)
- **Discussion:** [1](https://huggingface.co/lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B)
- **Popularity:** 270 GitHub stars · 652 Hugging Face likes · 7,870 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/kandinskylab/kandinsky-image-sr/issues/4) · [2](https://github.com/kandinskylab/kandinsky-image-sr/issues/1)

### Kandinsky-ImageSR-2.0-Prune-2.7B

**neural-model** · by lvladikov (pruned from kandinskylab's Kandinsky ImageSR 2.0) · 2.7B as first release stores it, 2.1B as latest does params · needs about 2.17 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2026-11-29 · active

- **What it does:** One-step diffusion upscaler that enhances an image at its own size or upscales it x2 and x4, redrawing lost detail such as skin, hair, fur, foliage and fabric. A pruned and distilled version of kandinskylab's model, with 12 of 20 attention heads and half the feed-forward width kept in every block, plus an int8 build.
- **Good at:** Uses less GPU memory and runs faster than the official model while keeping similar fidelity and fine detail at x1, x2 and x4. Int8 build fits GPUs with 8 to 12 GB VRAM. Comes with ComfyUI nodes for PyTorch and Apple MLX.
- **Weak at:** Pruned blocks do not load in standard ComfyUI loaders, so it needs the custom nodes provided. Fidelity is within 0.3 dB of the official model rather than identical.
- **What people say:** Users find it slower than expected at larger output sizes and hope for a native ComfyUI implementation for speed. Others mention a Rust inference engine that supports the model, and a community video-upscaling node built on it.
- **Links:** [Hugging Face](https://huggingface.co/lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B)
- **Family** (as declared on Hugging Face): fine-tuned from [Kandinsky ImageSR 2.0 (and Prune-2.7B)](../generation-image-3d-animation/image-editing-and-inpainting.md#kandinsky-imagesr-20-and-prune-27b)
- **Discussion:** [1](https://huggingface.co/lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B/discussions/2) · [2](https://huggingface.co/lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B/discussions/4) · [3](https://huggingface.co/lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B/discussions/5)
- **Popularity:** 40 Hugging Face likes · 8,091 recent downloads · licence on record: mit

### OpenCV dnn_superres (EDSR / ESPCN / FSRCNN / LapSRN)

**library** · by OpenCV · 0.02M to 40M params · needs about 0.2 GB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 · released 2018 · maintained

- **What it does:** OpenCV contrib module that runs small pretrained SR networks on CPU with no deep-learning framework.
- **Good at:** Dependency-light upscaling inside existing C++/Python OpenCV pipelines; ESPCN/FSRCNN are real-time on CPU.
- **Weak at:** Weaker than Real-ESRGAN on real-world degradation.
- **Research note (no link, unverified):** A practical fallback when you cannot install PyTorch.
- **Links:** [Repo](https://github.com/opencv/opencv_contrib)
- **Popularity:** 10,247 GitHub stars · licence on record: Apache-2.0

### Phhofm community models (Nomos, RealPLKSR, etc.)

**neural-model** · by Philip Hofmann (community) · 0.5M to 30M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: per model (repo declares none; check each OpenModelDB listing) · released 2023-04 · active

- **What it does:** Hundreds of self-trained upscalers for photos, anime, JPEG repair and web images across SPAN, DAT, RealPLKSR and ESRGAN architectures, listed on OpenModelDB.
- **Good at:** Task-specific weights (photo, screenshots, compressed web images) with documented training sets.
- **Weak at:** Licences differ per model; names are cryptic; you must test a few per source type.
- **What people say:** The repo opens by saying the author tried over 600 models before training his own; OpenModelDB is where users go to compare and download them.
- **Links:** [Repo](https://github.com/Phhofm/models) · [Home](https://github.com/OpenModelDB/open-model-database)
- **Discussion:** [1](https://localaimaster.com/blog/ai-image-upscaling-local)
- **Popularity:** 667 GitHub stars · licence on record: GPL-3.0

### Real-ESRGAN

**neural-model** · by xinntao (Tencent ARC) · 17M (x4plus); 1.2M (general-x4v3) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: BSD-3-Clause · released 2021-07 · maintained

- **What it does:** GAN-trained 2x/4x upscaler designed for real-world blur, noise and JPEG damage; ships x4plus (photos), an anime variant, anime-video and a tiny 'general' model.
- **Good at:** Reliable general photo and illustration upscaling that does not invent new objects; runs on almost anything (ncnn-vulkan, ONNX, CoreML, LiteRT and GGUF ports exist, plus an in-browser WebGPU demo).
- **Weak at:** Cannot restore large lost structure or faces; plasticky textures on some photos; upstream repo has had no commit since August 2024.
- **What people say:** A Hacker News commenter says they have used it for years to enlarge family-album prints and that 'Real-ESRGAN is still the best algorithm' short of paid Topaz; others note it behaves like 'an AI-flavoured sharpen' rather than a CSI-style enhance. A thread notes the ncnn fork is not being actively maintained upstream.
- **Links:** [Hugging Face](https://huggingface.co/Comfy-Org/Real-ESRGAN) · [Repo](https://github.com/xinntao/Real-ESRGAN)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39887931)
- **Popularity:** 37,881 GitHub stars · 34 Hugging Face likes · 66,216 recent downloads · licence on record: bsd-3-clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44987329) · [2](https://news.ycombinator.com/item?id=44759340) · [3](https://news.ycombinator.com/item?id=47335064) · [4](https://github.com/xinntao/Real-ESRGAN/issues/233) · [5](https://github.com/xinntao/Real-ESRGAN/issues/275) · [6](https://github.com/xinntao/Real-ESRGAN/pull/650)

### SeedVR2 (3B / 7B)

**neural-model** · by ByteDance Seed · 3B / 7B params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** One-step diffusion-transformer restorer for images and video, trained with adversarial post-training; community ComfyUI nodes add GGUF, FP8 and block-swap so the 7B model is reported to run on 8 GB cards.
- **Good at:** Restores badly degraded or AI-generated sources with sharp, coherent detail in a single step; Apache-2.0.
- **Weak at:** Diffusion invents detail; reported sharpening artefacts at video transitions with the 7B; long videos exhaust CPU RAM; Apple MPS VAE decoding can use a lot of memory.
- **What people say:** GitHub issues on the main ComfyUI node report 7B artefacts in v2.5 (#249), out-of-memory on long video (#130) and heavy MPS VRAM use on VAE decode (#363); maintainers keep shipping VRAM fixes. The Hub mirrors have close to a million downloads.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance-Seed/SeedVR2-3B) · [Repo](https://github.com/ByteDance-Seed/SeedVR) · [Paper](http://arxiv.org/abs/2506.05301)
- **Family** (as declared on Hugging Face): others here built on it: [SeedVR2-7B (fp16)](../vision/photo-and-footage-restoration-and-colourisation.md#seedvr2-7b-fp16)
- **Discussion:** [1](https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler/issues/249) · [2](https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler/issues/130) · [3](https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler/issues/363)
- **Popularity:** 1,478 GitHub stars · 153 Hugging Face likes · 55,948 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Our methods are sometimes not robust to heavy degradations and very large motions, and shares some failure cases with existing methods, e.g., fail to fully remove the degradation or simply generate unpleasing details.” “Moreover, due to the strong generation ability, Our methods tend to overly generate details on inputs with very light degradations, e.g., 720p AIGC videos, leading to oversharpened results occasionally.” [source](https://huggingface.co/ByteDance-Seed/SeedVR2-3B)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50707596) · [2](https://news.ycombinator.com/item?id=50712239) · [3](https://news.ycombinator.com/item?id=50711027)

### SeedVR2-7B (fp16)

**neural-model** · by ByteDance Seed · 7B params · needs about 20 GB of memory (estimate) · runs on nvidia · licence: see model card · released 2025-07 · active

- **What it does:** Diffusion super-resolution; 16.5 GB fp16 transformer (measured).
- **Good at:** Photo and video upscaling.
- **Weak at:** Slow; invents detail.
- **What people say:** Users report that the ComfyUI SeedVR2 nodes stopped working after a ComfyUI update, and a maintainer points to the native ComfyUI implementation. One thread reports the DiT loader re-downloads a model file that is already present, and another reports misaligned enlargements on certain images.
- **Links:** [Hugging Face](https://huggingface.co/numz/SeedVR2_comfyUI)
- **Family** (as declared on Hugging Face): fine-tuned from [SeedVR2 (3B and 7B)](../generation-video-music-sound/video-to-video-and-video-upscaling.md#seedvr2-3b-and-7b)
- **Discussion:** [1](https://huggingface.co/numz/SeedVR2_comfyUI/discussions/6) · [2](https://huggingface.co/numz/SeedVR2_comfyUI/discussions/3) · [3](https://huggingface.co/numz/SeedVR2_comfyUI/discussions/2)
- **Popularity:** 340 Hugging Face likes · 700,313 recent downloads · licence on record: apache-2.0

### SPAN (Swift Parameter-free Attention Network)

**neural-model** · by hongyuanyu · about 0.5M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, npu · licence: Apache-2.0 · released 2023-11 · maintained

- **What it does:** Tiny attention network built for efficient super-resolution; community 2x/4x 'Nomos' SPAN weights make it a fast, real-time-capable option, including CoreML conversions.
- **Good at:** Very fast, tiny weights, good for video and batch work.
- **Weak at:** Less detail than the transformer models; quality depends on which community checkpoint you pick.
- **What people say:** A GitHub user says the SPAN implementation performs impressively at its fast speed and low memory use. Another reports that the img_range default of 255 is wrong for the BasicSR version, which normalises inputs to 0-1 and should use 1.
- **Links:** [Hugging Face](https://huggingface.co/Phips/4xNomosUni_span_multijpg) · [Repo](https://github.com/hongyuanyu/SPAN)
- **Discussion:** [1](https://github.com/hongyuanyu/SPAN/issues/6)
- **Popularity:** 287 GitHub stars · licence on record: cc-by-4.0

### Spandrel

**library** · by chaiNNer-org · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-11 · active

- **What it does:** Python library that detects the architecture of a PyTorch super-resolution, restoration or inpainting checkpoint and loads it with one call.
- **Good at:** Single loader for ESRGAN, SwinIR, HAT, DAT, SPAN and dozens of others; used by chaiNNer and ComfyUI.
- **Weak at:** Inference only; you still supply tiling and pre/post-processing.
- **Research note (no link, unverified):** Quiet infrastructure: referenced by downstream tools rather than discussed.
- **Links:** [Repo](https://github.com/chaiNNer-org/spandrel)
- **Popularity:** 319 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Spandrel is a library for loading and running pre-trained PyTorch models.” “It automatically detects the model architecture and hyperparameters from model files, and provides a unified interface for running models.” [source](https://github.com/chaiNNer-org/spandrel)

### Swin2SR

**neural-model** · by mv-lab / caidas · 1M (lightweight) to about 12M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2022-12 · maintained

- **What it does:** SwinV2 upscaler built into Hugging Face transformers (classical, lightweight and real-world x4 variants), with transformers.js builds for browsers.
- **Good at:** Easiest upscaler to call from transformers; browser-capable via Xenova ports.
- **Weak at:** Not as sharp as Real-ESRGAN on real-world photos; limited community attention.
- **What people say:** A contributor removed unnecessary input padding from the Swin2SR code for images whose sides already match the window size.
- **Links:** [Hugging Face](https://huggingface.co/caidas/swin2SR-realworld-sr-x4-64-bsrgan-psnr) · [Repo](https://github.com/mv-lab/swin2sr)
- **Discussion:** [1](https://github.com/mv-lab/swin2sr/pull/19)
- **Popularity:** 698 GitHub stars · 23 Hugging Face likes · 17,023 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is intended for real-world image super resolution.” [source](https://huggingface.co/caidas/swin2SR-realworld-sr-x4-64-bsrgan-psnr)

### Topaz Gigapixel / Photo / Video

**tool-app** · by Topaz Labs · n/a (proprietary) params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple · licence: proprietary, paid (runs locally) · released 2019-02 · active

- **What it does:** Commercial local desktop upscaling and restoration suite; included because open-source users compare everything against it.
- **Good at:** Polished UI and, per users, the best consistency on video.
- **Weak at:** Paid and closed; not part of the open catalogue beyond reference.
- **What people say:** Repeatedly named on Hacker News as the quality bar open tools are measured against, particularly for video.
- **Links:** [Home](https://www.topazlabs.com/gigapixel-ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39887931)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=36424013)

### Upscayl

**tool-app** · by Upscayl · n/a (runs Real-ESRGAN-class ncnn models) params · needs about 2 GB of memory (estimate) · runs on nvidia, amd, apple · licence: AGPL-3.0 · released 2022-07 · active

- **What it does:** Free desktop app for Linux, macOS and Windows that batch-upscales images using Vulkan-accelerated ncnn models, with a custom-models folder and about six bundled models.
- **Good at:** Point-and-click workflow, custom model loading, image-format control; actively maintained (last push December 2026).
- **Weak at:** Quality is bounded by the Real-ESRGAN-class models it runs; no diffusion upscaling; needs a Vulkan GPU.
- **What people say:** On Hacker News users call it 'bloody useful' for portraits, illustrations and old scans, while others say its quality is behind the cutting edge and the paid Topaz. The maintainer says it relies on community models and a custom-models repo.
- **Links:** [Repo](https://github.com/upscayl/upscayl) · [Home](https://www.upscayl.org/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39887931) · [2](https://news.ycombinator.com/item?id=32628761)
- **Popularity:** 53,627 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Upscayl lets you enlarge and enhance low-resolution images using advanced AI algorithms.” [source](https://github.com/upscayl/upscayl)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Upscayl can enhance low resolution images and images that are pixelated but it cannot de-blur or do focus adjustment on your image.” “If your image is out-of-focus or totally blurred, Upscayl is not the right tool for it.” [source](https://github.com/upscayl/upscayl)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45719093) · [2](https://news.ycombinator.com/item?id=41915929)

### Video2X

**tool-app** · by k4yt3x · n/a (wraps Real-ESRGAN, Real-CUGAN, Anime4K, RIFE) params · needs about 2 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: AGPL-3.0 · released 2018-02 · maintained

- **What it does:** Framework that upscales video frame by frame and can interpolate frames, using ncnn/Vulkan back ends.
- **Good at:** Open, scriptable video workflow with no per-frame licence cost.
- **Weak at:** Per-frame GAN upscaling can flicker; AGPL.
- **What people say:** A Hacker News commenter says that for video nothing open has matched the clarity and consistency of paid Topaz.
- **Links:** [Repo](https://github.com/k4yt3x/video2x)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39887931)
- **Popularity:** 22,979 GitHub stars · licence on record: AGPL-3.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The precompiled binaries require CPUs with AVX2 support.” [source](https://github.com/k4yt3x/video2x)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44988392) · [2](https://news.ycombinator.com/item?id=39893877)

### waifu2x / nunif

**neural-model** · by nagadomi · 0.3M to 5M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2015-05 · maintained

- **What it does:** The original small-CNN upscaler and denoiser for anime-style art; nunif is the author's current PyTorch successor and waifu2x-ncnn-vulkan is the portable GPU build.
- **Good at:** Fast, clean line art, JPEG-noise removal; runs on tiny hardware.
- **Weak at:** Poor on real photographs compared with Real-ESRGAN-class models.
- **What people say:** A Hacker News commenter says the Video2X/waifu2x GUI stack ships models tuned towards anime.
- **Links:** [Repo](https://github.com/nagadomi/nunif) · [Home](https://github.com/nihui/waifu2x-ncnn-vulkan)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39887931)
- **Popularity:** 3,623 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9580242)

### AMD FidelityFX Super Resolution 1.0

**classical-method** · by AMD · needs about 50 MB of memory (estimate) · runs on nvidia, amd, apple, phone · licence: MIT · released 2021-07 · stale

- **What it does:** Hand-written spatial upscaler (edge-adaptive upsampling plus sharpening) used in games and players; no neural network.
- **Good at:** Millisecond-cost real-time upscaling on any GPU.
- **Weak at:** Cannot add real detail; source repo last updated in 2022 (FSR 2/3 are temporal and separate).
- **Research note (no link, unverified):** Mentioned mainly as the cheap real-time alternative to learned upscalers.
- **Links:** [Repo](https://github.com/GPUOpen-Effects/FidelityFX-FSR)
- **Popularity:** 2,198 GitHub stars · licence on record: MIT

### AuraSR v2

**neural-model** · by fal · 0.6B params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 on the Hub card (GitHub repo states CC-BY-SA-4.0 - check) · released 2024-07 · stale

- **What it does:** GAN-based 4x upscaler (GigaGAN-style) aimed at AI-generated images.
- **Good at:** Quick upscaling of generated art.
- **Weak at:** Conflicting licence statements; no updates since 2024; tiles at seams in some tools.
- **Research note (no link, unverified):** Hub likes in the hundreds but low recent downloads; largely overtaken by SeedVR2 and Kandinsky.
- **Links:** [Hugging Face](https://huggingface.co/fal/AuraSR-v2) · [Repo](https://github.com/fal-ai/aura-sr)
- **Popularity:** 524 GitHub stars · 350 Hugging Face likes · 1,507 recent downloads · licence on record: apache-2.0

### HAT (Hybrid Attention Transformer)

**neural-model** · by XPixelGroup · about 21M params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2022-04 · stale

- **What it does:** Transformer SR network that activates more pixels via channel and window attention; community 'RealHAT-GAN' weights are popular sharper variants.
- **Good at:** High-fidelity results on clean-ish sources; strong community-trained weights on OpenModelDB.
- **Weak at:** Heavy and slow versus CNNs; research repo has been quiet since 2024.
- **What people say:** A Hugging Face demo of favourite non-diffusion upscalers lists a RealHAT-GAN variant among its picks.
- **Links:** [Repo](https://github.com/XPixelGroup/HAT)
- **Discussion:** [1](https://huggingface.co/spaces/luca115/best_upscaling_models/blob/main/app.py)
- **Popularity:** 1,611 GitHub stars · licence on record: Apache-2.0

### Real-CUGAN

**neural-model** · by bilibili · about 1M to 4M params · needs about 0.5 GB of memory (estimate) · runs on nvidia, amd, cpu · licence: see repo (no machine-readable licence) · released 2021-05 · stale

- **What it does:** Anime upscaler from bilibili's AI lab with selectable denoise levels, widely bundled in video tools.
- **Good at:** Clean anime and cartoon upscaling with adjustable denoise.
- **Weak at:** Anime-focused; the repo has not been updated since August 2023.
- **What people say:** One commenter, who used the anime upscalers in a video tool, says realcugan-ncnn-vulkan has given them pretty great results.
- **Links:** [Repo](https://github.com/bilibili/ailab)
- **Discussion:** [1](https://news.ycombinator.com/item?id=32633251)
- **Popularity:** 5,881 GitHub stars

### Stable Diffusion x4 Upscaler

**neural-model** · by Stability AI · 0.47B params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: CreativeML OpenRAIL++-M · released 2022-11 · superseded

- **What it does:** Latent-diffusion 4x upscaler that accepts a text prompt; the first widely used diffusion upscaler.
- **Good at:** Prompt-guided upscaling in diffusers.
- **Weak at:** Slow multi-step sampling, memory hungry at higher resolution, replaced by one-step models.
- **Research note (no link, unverified):** Still referenced in tutorials but rarely recommended now.
- **Links:** [Hugging Face](https://huggingface.co/stabilityai/stable-diffusion-x4-upscaler)
- **Popularity:** 731 Hugging Face likes · 6,003 recent downloads · licence on record: openrail++

### SUPIR

**neural-model** · by Fanghua Yu et al. · SDXL-sized (about 2.6B UNet plus adapter) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: custom repo licence (check; research/non-commercial terms) · released 2023-12 · stale

- **What it does:** Diffusion-based photo-realistic restoration and upscaler built on SDXL that can follow a text prompt describing the image.
- **Good at:** Dramatic recovery from very low-quality photos when given a prompt.
- **Weak at:** Heavy and slow (community fp8 / pruned checkpoints and tiling are needed to fit 12 to 16 GB); hallucinates details; superseded by one-step models.
- **Research note (no link, unverified):** Community pruned checkpoints (e.g. Kijai's on the Hub) exist because the original is too large for most cards.
- **Links:** [Hugging Face](https://huggingface.co/Kijai/SUPIR_pruned) · [Repo](https://github.com/Fanghua-Yu/SUPIR)
- **Popularity:** 5,710 GitHub stars · 152 Hugging Face likes

### SwinIR

**neural-model** · by Jingyun Liang et al. · 12M to 28M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: Apache-2.0 · released 2021-08 · stale

- **What it does:** Swin-Transformer image restoration network covering classical SR, real-world SR (GAN), denoising and JPEG artifact removal.
- **Good at:** Clean, natural-looking real-world results; one codebase for several restoration tasks; widely available in WebUIs.
- **Weak at:** Slower than ESRGAN-class nets and memory hungry at large tile sizes; no upstream updates since 2024.
- **What people say:** An itch.io user calls it very high quality and guides list SwinIR then CodeFormer as a standard photo-restoration chain.
- **Links:** [Repo](https://github.com/JingyunLiang/SwinIR)
- **Discussion:** [1](https://localaimaster.com/blog/ai-image-upscaling-local)
- **Popularity:** 5,643 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “In this paper, we propose a strong baseline model SwinIR for image restoration based on the Swin Transformer.” “SwinIR consists of three parts: shallow feature extraction, deep feature extraction and high-quality image reconstruction.” [source](https://github.com/JingyunLiang/SwinIR)
- **When to use it, from the project's page** (picked by a model, not rewritten): “We conduct experiments on three representative tasks: image super-resolution (including classical, lightweight and real-world image super-resolution), image denoising (including grayscale and color image denoising) and JPEG compression artifact reduction.” [source](https://github.com/JingyunLiang/SwinIR)

## Where to watch

- OpenModelDB (openmodeldb.info) new uploads
- kandinskylab and ByteDance-Seed on Hugging Face
- numz/ComfyUI-SeedVR2_VideoUpscaler releases
- chaiNNer-org/spandrel for newly supported architectures
- Phhofm/models and Upscayl releases
- r/StableDiffusion, r/comfyui and r/upscaling (not readable from this research tool)
