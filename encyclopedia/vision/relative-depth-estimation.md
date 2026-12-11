# Relative depth estimation

*Family: [Vision](README.md) · 20 entries · maturity: moving-fast · researched 2026-12-02*

Predicts how far each pixel is from the camera in relative terms (near versus far) from a single image or video, without real-world units.

**Uses:** 3D photo and parallax effects; Depth-of-field and bokeh editing; ControlNet depth conditioning; Video-to-stereo conversion

## State of play

Depth Anything V2 Small (25M, Apache-2.0) is by far the most downloaded depth model and the standard on-device choice, with ports to Core ML, ONNX, Qualcomm AI Hub, LiteRT and ggml. Depth Anything 3 (Nov 2025) unified depth, camera pose and Gaussians; its Small and Base are Apache-2.0 and Large/Giant are non-commercial. Diffusion-based estimators (Marigold, Lotus, GenPercept, Pixel-Perfect Depth) give sharper edges at higher compute; Marigold V2 (Sep 2026) rebuilt the idea on a Qwen-Image-Edit LoRA and needs about 17 GB at 1024 square, just over the 16 GB line. Video depth has its own track (Video Depth Anything, DepthCrafter). Open problems: temporal flicker, transparent and reflective surfaces, and sky or far-field handling. MiDaS and DPT are archived but remain widely embedded.

## What's still missing

Open diffusion-based depth models are heading above 16 GB (Marigold V2, Lotus-2, iris-z on FLUX.2 are all too large or borderline); no small distilled version of them exists yet. Temporal consistency for small ViT models is still weak.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Depth Anything 3 Large / Giant / Nested](#depth-anything-3-large--giant--nested) | neural-model | 8 GB | ≤16 GB | nvidia, apple | CC-BY-NC-4.0 (the -1.1 Large card on Hugging Face lists Apache-2.0 while the README table says CC-BY-NC; verify) | active |
| [Depth Anything 3 Mono-Large](#depth-anything-3-mono-large) | neural-model | 1.5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [Depth Anything 3 Small and Base](#depth-anything-3-small-and-base) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone, npu | Apache-2.0 | active |
| [Depth Anything V2 Base / Large / Giant](#depth-anything-v2-base--large--giant) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-4.0 | maintained |
| [Depth Anything V2 Small](#depth-anything-v2-small) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser, npu | Apache-2.0 | maintained |
| [depth-anything.cpp](#depth-anythingcpp) | library | 0.3 GB | ≤16 GB | cpu, nvidia, apple, amd | MIT (model licences follow the originals) | active |
| [DepthCrafter](#depthcrafter) | neural-model | 9 GB | ≤16 GB | nvidia | Tencent custom licence ('other'; commercial enquiries via the authors) | maintained |
| [Distill-Any-Depth](#distill-any-depth) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Lotus (v1)](#lotus-v1) | neural-model | ? | ? | nvidia | Apache-2.0 | maintained |
| [Marigold depth v1.1](#marigold-depth-v11) | neural-model | 6 GB | ≤16 GB | nvidia, apple, amd | OpenRAIL++ (LCM v1.0 variant is Apache-2.0) | maintained |
| [Marigold V2](#marigold-v2) | neural-model | 17 GB | 32 GB class | nvidia | Apache-2.0 (adapters; base model has its own licence) | active |
| [On-device Depth Anything ports (Core ML, Qualcomm AI Hub, LiteRT, ONNX)](#on-device-depth-anything-ports-core-ml-qualcomm-ai-hub-litert-onnx) | neural-model | 0.3 GB | ≤16 GB | apple, phone, npu, browser, cpu | Apache-2.0 / MIT (per port) | active |
| [Pixel-Perfect Depth](#pixel-perfect-depth) | neural-model | 2.4 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [TIPSv2 DPT heads](#tipsv2-dpt-heads) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [Video Depth Anything](#video-depth-anything) | neural-model | 3 GB | ≤16 GB | nvidia, apple | Apache-2.0 (Small), CC-BY-NC-4.0 (Large) | maintained |
| [Depth Anything V1](#depth-anything-v1) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 (small), CC-BY-NC (large) | superseded |
| [DPT (Dense Prediction Transformer)](#dpt-dense-prediction-transformer) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 / MIT | superseded |
| [GenPercept](#genpercept) | neural-model | ? | ? | nvidia | BSD-2-Clause | stale |
| [MiDaS](#midas) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, phone, browser | MIT | superseded |
| [Monodepth2](#monodepth2) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, phone | Niantic non-commercial licence | stale |

## Entries

### Depth Anything 3 Large / Giant / Nested

**neural-model** · by ByteDance Seed · 0.41B (Large), 1.15B (Giant), 1.7B total (Nested) params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: CC-BY-NC-4.0 (the -1.1 Large card on Hugging Face lists Apache-2.0 while the README table says CC-BY-NC; verify) · released 2025-11 · active

- **What it does:** Flagship any-view models producing depth, pose, Gaussian splats and, for the nested version, metric scale; includes a streaming mode for long videos under 12 GB.
- **Good at:** Multi-view geometry quality comparable to VGGT-class models; streaming for ultra-long videos.
- **Weak at:** Non-commercial; the first-release checkpoints are deprecated in favour of -1.1 builds retrained after a bug fix.
- **What people say:** The project's tracker has questions about merging separately reconstructed scenes and exporting 3D Gaussians; the README itself says to prefer -1.1 checkpoints.
- **Links:** [Hugging Face](https://huggingface.co/depth-anything/DA3NESTED-GIANT-LARGE-1.1) · [Repo](https://github.com/ByteDance-Seed/Depth-Anything-3)
- **Discussion:** [1](https://github.com/ByteDance-Seed/Depth-Anything-3/issues/159)
- **Popularity:** 6,771 GitHub stars · 37 Hugging Face likes · 130,620 recent downloads · licence on record: cc-by-nc-4.0

### Depth Anything 3 Mono-Large

**neural-model** · by ByteDance Seed · 334M params · needs about 1.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** Dedicated monocular relative-depth model of the DA3 family, with sky segmentation.
- **Good at:** Highest-quality Apache-licensed monocular relative depth in the family.
- **Weak at:** Single-image only; no pose output.
- **What people say:** Reported problems with the Depth Anything 3 family include depth-map artifacts, Gaussian splatting that fails or misaligns when fed its outputs or extrinsics, and duplicate point clouds across cameras.
- **Links:** [Hugging Face](https://huggingface.co/depth-anything/DA3MONO-LARGE) · [Repo](https://github.com/ByteDance-Seed/Depth-Anything-3)
- **Discussion:** [1](https://github.com/ByteDance-Seed/Depth-Anything-3/issues/22) · [2](https://github.com/ByteDance-Seed/Depth-Anything-3/issues/125) · [3](https://github.com/ByteDance-Seed/Depth-Anything-3/issues/117) · [4](https://github.com/ByteDance-Seed/Depth-Anything-3/issues/136) · [5](https://github.com/ByteDance-Seed/Depth-Anything-3/issues/46) · [6](https://github.com/ByteDance-Seed/Depth-Anything-3/issues/14)
- **Popularity:** 6,771 GitHub stars · 18 Hugging Face likes · 156,895 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “DA3 Monocular Large model for high-quality relative monocular depth estimation.” [source](https://huggingface.co/depth-anything/DA3MONO-LARGE)

### Depth Anything 3 Small and Base

**neural-model** · by ByteDance Seed · 34M (Small), 135M (Base) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, npu · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** Any-view geometry model that also does single-image depth plus camera pose using a depth-ray representation; the smallest variants run on CPU and phones (LiteRT, ggml GGUF ports).
- **Good at:** Relative depth that predicts depth directly rather than disparity; outputs pose and confidence; Apache-2.0 at the small sizes.
- **Weak at:** Not designed for temporal consistency on video; Large and Giant are non-commercial; one report says the 1.1 refresh is needed for street scenes.
- **What people say:** An independent write-up calls the small checkpoints the only commercially licensable option in its comparison; a user on the project tracker found DA3 metric outputs only matched real scale after applying the focal-length scaling step.
- **Links:** [Hugging Face](https://huggingface.co/depth-anything/DA3-SMALL) · [Repo](https://github.com/ByteDance-Seed/Depth-Anything-3) · [Paper](https://arxiv.org/abs/2511.10647)
- **Discussion:** [1](https://www.orcarouter.ai/blog/depth-pro-2-vs-depth-anything-3) · [2](https://github.com/ByteDance-Seed/Depth-Anything-3/issues/244)
- **Popularity:** 6,771 GitHub stars · 23 Hugging Face likes · 59,210 recent downloads · licence on record: apache-2.0

### Depth Anything V2 Base / Large / Giant

**neural-model** · by HKU / TikTok (Yang et al.) · 97M / 335M / 1.3B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-4.0 · released 2024-06 · maintained

- **What it does:** Larger V2 checkpoints with more detail than Small.
- **Good at:** Strong general relative depth, widely used in ControlNet and 3D photo tools.
- **Weak at:** Non-commercial licence; Giant weights are not freely downloadable.
- **What people say:** Users ask how to fine-tune it on their own data and how to get real distances from its output. Reported problems include distorted point clouds when depth is converted, poor metric fine-tuning with sparse labels even at very low learning rates, and output that is always saved as 8-bit.
- **Links:** [Hugging Face](https://huggingface.co/depth-anything/Depth-Anything-V2-Large) · [Repo](https://github.com/DepthAnything/Depth-Anything-V2)
- **Discussion:** [1](https://github.com/DepthAnything/Depth-Anything-V2/issues/128) · [2](https://github.com/DepthAnything/Depth-Anything-V2/issues/99) · [3](https://github.com/DepthAnything/Depth-Anything-V2/issues/93) · [4](https://github.com/DepthAnything/Depth-Anything-V2/issues/8) · [5](https://github.com/DepthAnything/Depth-Anything-V2/issues/5)
- **Popularity:** 9,259 GitHub stars · 191 Hugging Face likes · 120,108 recent downloads · licence on record: cc-by-nc-4.0

### Depth Anything V2 Small

**neural-model** · by HKU / TikTok (Yang et al.) · 24.8M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser, npu · licence: Apache-2.0 · released 2024-06 · maintained

- **What it does:** Distilled relative-depth ViT-S that is the default light model; outputs inverse-depth-like maps.
- **Good at:** Fast on CPU and phone, sharp for its size, huge port ecosystem (Core ML, Qualcomm AI Hub, ONNX/Transformers.js, TensorRT, ggml).
- **Weak at:** Relative only (affine-invariant disparity); can flicker on video; Base and Large are non-commercial.
- **What people say:** Praised as real-time on consumer hardware, and one HN user says its depth maps beat iPhone LiDAR and TrueDepth on reflective or transparent surfaces. Users report distortion when converting its output to point clouds, that the output is not metric distance without extra work, and that fine-tuning for metric depth on sparse labels disappointed.
- **Links:** [Hugging Face](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf) · [Repo](https://github.com/DepthAnything/Depth-Anything-V2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41131973) · [2](https://news.ycombinator.com/item?id=43051712) · [3](https://github.com/DepthAnything/Depth-Anything-V2/issues/128) · [4](https://github.com/DepthAnything/Depth-Anything-V2/issues/93) · [5](https://github.com/DepthAnything/Depth-Anything-V2/issues/99)
- **Popularity:** 9,259 GitHub stars · 65 Hugging Face likes · 1,178,356 recent downloads · licence on record: apache-2.0

### depth-anything.cpp

**library** · by community (mudler) · ports DA V2 and DA3 (S/B/L/G, metric, nested); q4_k build of the small model is 99 MB params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: MIT (model licences follow the originals) · released 2026-06 · active

- **What it does:** From-scratch C++17/ggml port with single-file GGUF models, quantisation down to q4_k, and CUDA, Metal and Vulkan backends and no Python.
- **Good at:** Dependency-free deployment and low memory; CPU speed said to beat PyTorch on the author's machine.
- **Weak at:** One-maintainer project; benchmark claims are the author's own.
- **Research note (no link, unverified):** Mentioned by the author as faster than PyTorch on CPU.
- **Links:** [Hugging Face](https://huggingface.co/mudler/depth-anything.cpp-gguf) · [Repo](https://github.com/mudler/depth-anything.cpp)
- **Family** (as declared on Hugging Face): quantized from [Depth Anything 3](../classic-cv-audio-signal-search-engines-pre-deep-learning/photogrammetry-photos-to-3d.md#depth-anything-3)
- **Popularity:** 1,361 GitHub stars · 14 Hugging Face likes · 8,196 recent downloads · licence on record: apache-2.0

### DepthCrafter

**neural-model** · by Tencent · about 1.5B (Stable Video Diffusion based) params · needs about 9 GB of memory (estimate) · runs on nvidia · licence: Tencent custom licence ('other'; commercial enquiries via the authors) · released 2024-09 · maintained

- **What it does:** Video diffusion model that produces temporally consistent depth sequences for open-world videos.
- **Good at:** Smooth depth over long clips; about 9 GB at 512x256 resolution.
- **Weak at:** About 26 GB at 1024x576 so only low resolution fits; slower than Depth Anything video models.
- **What people say:** Users report that background depth drifts over time on long videos of 300 to 800 frames, and that their reproduction of the paper's benchmark results came out different. Others ask how to batch single-frame grayscale depth PNG export and how fast it runs on a consumer GPU.
- **Links:** [Hugging Face](https://huggingface.co/tencent/DepthCrafter) · [Repo](https://github.com/Tencent/DepthCrafter)
- **Discussion:** [1](https://github.com/Tencent/DepthCrafter/issues/26) · [2](https://github.com/Tencent/DepthCrafter/issues/30) · [3](https://github.com/Tencent/DepthCrafter/issues/34) · [4](https://github.com/Tencent/DepthCrafter/issues/4)
- **Popularity:** 1,601 GitHub stars · 124 Hugging Face likes · 5,305 recent downloads · licence on record: other

### Distill-Any-Depth

**neural-model** · by Westlake University / collaborators · small, base and large variants params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-02 · maintained

- **What it does:** Monocular depth model trained by distilling several teacher depth models; same DPT/DINOv2 shape as Depth Anything, in several sizes.
- **Good at:** Permissive licence and multiple sizes; good fine-detail relative depth.
- **Weak at:** Less ecosystem tooling than Depth Anything (no first-party transformers or Core ML builds read).
- **Research note (no link, unverified):** The Hub card has a few dozen likes and the model is an occasional ComfyUI alternative to Depth Anything V2.
- **Links:** [Hugging Face](https://huggingface.co/xingyang1/Distill-Any-Depth) · [Paper](https://arxiv.org/abs/2502.19204)
- **Popularity:** 36 Hugging Face likes · licence on record: apache-2.0

### Lotus (v1)

**neural-model** · by HKUST / EnVision-Research · Stable Diffusion sized (about 0.9B) params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024-09 · maintained

- **What it does:** Diffusion-based dense predictor for depth and normals trained to predict annotations directly in one or few steps.
- **Good at:** One-step inference faster than Marigold; detailed outputs.
- **Weak at:** Lotus-2 needs a GPU with at least 40 GB and the FLUX.1-dev weights, so it is out of scope here.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/EnVision-Research/Lotus)
- **Popularity:** 840 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We present Lotus, a diffusion-based visual foundation model for dense geometry prediction.” [source](https://github.com/EnVision-Research/Lotus)

### Marigold depth v1.1

**neural-model** · by ETH Zurich (PRS-ETH) · 866M (Stable Diffusion 2 based) params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, amd · licence: OpenRAIL++ (LCM v1.0 variant is Apache-2.0) · released 2023-12 · maintained

- **What it does:** Repurposes a text-to-image diffusion model to produce sharp affine-invariant depth; companion models give surface normals and intrinsic image decomposition.
- **Good at:** Fine edge detail and strong zero-shot generalisation; diffusers integration; companion normals/albedo models.
- **Weak at:** Slow (multi-step diffusion, ensembling) compared with ViT models; fp16 can lower quality.
- **What people say:** Users ask for the training code and report running out of memory on an RTX 4090 at the paper's batch size, very slow training iterations, and training runs that stall. One user compared its depth against ZoeDepth and other models as a colored point cloud.
- **Links:** [Hugging Face](https://huggingface.co/prs-eth/marigold-depth-v1-1) · [Repo](https://github.com/prs-eth/Marigold)
- **Discussion:** [1](https://github.com/prs-eth/Marigold/issues/1) · [2](https://github.com/prs-eth/Marigold/issues/26) · [3](https://github.com/prs-eth/Marigold/issues/94) · [4](https://github.com/prs-eth/Marigold/issues/95) · [5](https://github.com/prs-eth/Marigold/issues/6) · [6](https://github.com/prs-eth/Marigold/issues/151)
- **Popularity:** 3,268 GitHub stars · 34 Hugging Face likes · 5,872 recent downloads · licence on record: openrail++
- **When to use it, from the project's page** (picked by a model, not rewritten): “Model Description: This model can be used to generate an estimated depth map of an input image.” [source](https://huggingface.co/prs-eth/marigold-depth-v1-1)

### Marigold V2

**neural-model** · by HUAWEI Bayer Lab / EPFL / University of Bologna · LoRA adapters on frozen Qwen-Image-Edit-2509 (about 20B base, quantised to 4-bit on load) params · needs about 17 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (adapters; base model has its own licence) · released 2026-09 · active

- **What it does:** Depth, normals and albedo estimation from a diffusion transformer built on Qwen-Image-Edit, presented at SIGGRAPH Asia 2026.
- **Good at:** State-of-the-art sharpness among open diffusion-based estimators according to its authors; one framework for depth, normals and albedo.
- **Weak at:** Borderline for the 16 GB limit: about 17 GB at 1024x1024 and 29 GB at 2048x2048 (lower resolution fits); several minutes of quantisation on first load; Linux and CUDA only.
- **Research note (no link, unverified):** Many community Spaces (CPU, 4K, depth-studio variants) appeared within weeks of release.
- **Links:** [Hugging Face](https://huggingface.co/huawei-bayerlab/marigold-v2-0) · [Repo](https://github.com/huawei-bayerlab/marigold-v2) · [Paper](https://arxiv.org/abs/2609.08084)
- **Family** (as declared on Hugging Face): adapter on [Qwen-Image-Edit-2509 (Q8_0 GGUF)](../generation-image-3d-animation/image-editing-and-inpainting.md#qwen-image-edit-2509-q8_0-gguf)
- **Popularity:** 988 GitHub stars · 133 Hugging Face likes · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/huawei-bayerlab/marigold-v2/issues/11) · [2](https://github.com/huawei-bayerlab/marigold-v2/issues/9)

### On-device Depth Anything ports (Core ML, Qualcomm AI Hub, LiteRT, ONNX)

**neural-model** · by Apple, Qualcomm, Google AI Edge community, ONNX community · 25M (Small) params · needs about 0.3 GB of memory (estimate) · runs on apple, phone, npu, browser, cpu · licence: Apache-2.0 / MIT (per port) · released 2024-2026 · active

- **What it does:** Ready-converted Depth Anything V2 and DA3 Small builds for Neural Engine, Snapdragon NPUs, LiteRT/TFLite and browser ONNX.
- **Good at:** No conversion work; vendor-optimised for each NPU.
- **Weak at:** Only the small models; per-port licences.
- **Research note (no link, unverified):** Apple's Core ML build is among the most liked depth repos on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/apple/coreml-depth-anything-v2-small)
- **Popularity:** 106 Hugging Face likes · 29,662 recent downloads · licence on record: apache-2.0

### Pixel-Perfect Depth

**neural-model** · by academic (Xu et al.) · 500M params · needs about 2.4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-09 · maintained

- **What it does:** Pixel-space diffusion transformer that avoids VAE artefacts and produces flying-pixel-free depth, with metric point clouds produced via MoGe.
- **Good at:** Clean object boundaries and point clouds without edge smear.
- **Weak at:** Relative depth only on its own; memory not documented.
- **Research note (no link, unverified):** Authors claim more detail than Depth Anything V2 and MoGe-2 and more robustness than Depth Pro.
- **Links:** [Hugging Face](https://huggingface.co/gangweix/Pixel-Perfect-Depth) · [Repo](https://github.com/gangweiX/Pixel-Perfect-Depth)
- **Popularity:** 1,078 GitHub stars · 10 Hugging Face likes · licence on record: apache-2.0

### TIPSv2 DPT heads

**neural-model** · by Google DeepMind · 406M (L/14 with heads); B/14 86M vision tower params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Depth, surface-normal and ADE20K segmentation heads on a frozen vision-language encoder (TIPSv2), showing a single patch-text backbone can serve dense tasks.
- **Good at:** One backbone for depth, normals and semantic segmentation; permissive licence; B/L/SO400m/g sizes.
- **Weak at:** Heads trained on NYU only (indoor); not a general depth model.
- **What people say:** One user found its features less detailed and noisier than DINO's.
- **Links:** [Hugging Face](https://huggingface.co/google/tipsv2-l14-dpt) · [Repo](https://github.com/google-deepmind/tips) · [Paper](https://arxiv.org/abs/2604.12012)
- **Discussion:** [1](https://github.com/google-deepmind/tips/issues/29)
- **Popularity:** 649 GitHub stars · 7 Hugging Face likes · 17,099 recent downloads · licence on record: apache-2.0

### Video Depth Anything

**neural-model** · by ByteDance · 28M (Small), 382M (Large) params · needs about 3 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 (Small), CC-BY-NC-4.0 (Large) · released 2025-01 · maintained

- **What it does:** Extends Depth Anything with a temporal head so long videos get consistent depth; metric and streaming variants were added later.
- **Good at:** Super-long video consistency at small sizes; MLX conversions exist.
- **Weak at:** Large is non-commercial; last repo update October 2025.
- **What people say:** One user asked whether it can handle live video streams or only pre-recorded clips.
- **Links:** [Hugging Face](https://huggingface.co/depth-anything/Video-Depth-Anything-Small) · [Repo](https://github.com/DepthAnything/Video-Depth-Anything)
- **Discussion:** [1](https://github.com/DepthAnything/Video-Depth-Anything/issues/3)
- **Popularity:** 2,374 GitHub stars · 12 Hugging Face likes · licence on record: apache-2.0

### Depth Anything V1

**neural-model** · by HKU / TikTok · 25M-335M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 (small), CC-BY-NC (large) · released 2024-01 · superseded

- **What it does:** First Depth Anything model trained on a large pseudo-labelled corpus.
- **Good at:** Still embedded in many tools and Xenova browser builds.
- **Weak at:** Superseded by V2 and DA3.
- **What people say:** Users report that the depth output looks inverted, with close objects having higher values, and ask how to scale it to metric depth. Another reports that Transformers did not recognise the depth_anything architecture until a source install was used.
- **Links:** [Hugging Face](https://huggingface.co/LiheYoung/depth-anything-small-hf) · [Repo](https://github.com/LiheYoung/Depth-Anything)
- **Discussion:** [1](https://huggingface.co/LiheYoung/depth-anything-small-hf/discussions/2) · [2](https://huggingface.co/LiheYoung/depth-anything-small-hf/discussions/3)
- **Popularity:** 8,262 GitHub stars · 36 Hugging Face likes · 14,597 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use the raw model for tasks like zero-shot depth estimation.” [source](https://huggingface.co/LiheYoung/depth-anything-small-hf)

### DPT (Dense Prediction Transformer)

**neural-model** · by Intel ISL · 343M (large) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 / MIT · released 2021-03 · superseded

- **What it does:** ViT-based dense prediction architecture that also underlies many later depth heads.
- **Good at:** Reference implementation in transformers; still the head design in many modern models.
- **Weak at:** Superseded for depth quality.
- **What people say:** Users report a ValueError when passing grayscale images to the feature extractor, with one workaround that stacks the channel three times. Others ask whether the model predicts absolute depth, and one reports a pipeline loading error and a warning about uninitialised weights.
- **Links:** [Hugging Face](https://huggingface.co/Intel/dpt-large) · [Repo](https://github.com/isl-org/DPT)
- **Discussion:** [1](https://huggingface.co/Intel/dpt-large/discussions/1) · [2](https://huggingface.co/Intel/dpt-large/discussions/5) · [3](https://huggingface.co/Intel/dpt-large/discussions/12) · [4](https://huggingface.co/Intel/dpt-large/discussions/9)
- **Popularity:** 2,325 GitHub stars · 208 Hugging Face likes · 26,012 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “DPT uses the Vision Transformer (ViT) as backbone and adds a neck + head on top for monocular depth estimation.” [source](https://huggingface.co/Intel/dpt-large)

### GenPercept

**neural-model** · by Zhejiang University (aim-uofa) · Stable Diffusion sized params · memory need unknown · runs on nvidia · licence: BSD-2-Clause · released 2024-03 · stale

- **What it does:** One-step diffusion-based perception model for depth, normals and segmentation.
- **Good at:** Single-step speed.
- **Weak at:** Last update January 2025; overtaken by newer estimators.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/aim-uofa/GenPercept)
- **Popularity:** 234 GitHub stars · licence on record: BSD-2-Clause

### MiDaS

**neural-model** · by Intel ISL · from about 21M (small) to 345M (BEiT-L) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, phone, browser · licence: MIT · released 2019-07 · superseded

- **What it does:** The classic zero-shot relative depth family (v3.1 includes BEiT, Swin, LeViT and small variants).
- **Good at:** Mature, tiny mobile variants, supported by almost every tool.
- **Weak at:** Repo archived in 2024; softer than Depth Anything V2.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/isl-org/MiDaS)
- **Popularity:** 5,410 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This repository contains code to compute depth from a single image.” [source](https://github.com/isl-org/MiDaS)

### Monodepth2

**neural-model** · by Niantic · about 14M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: Niantic non-commercial licence · released 2019-02 · stale

- **What it does:** Self-supervised monocular depth trained from video with no depth labels.
- **Good at:** Tiny; can be trained on your own unlabeled video.
- **Weak at:** Quality far behind foundation depth models; non-commercial.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/nianticlabs/monodepth2)
- **Popularity:** 4,513 GitHub stars

## Where to watch

- depth-anything org on Hugging Face
- ByteDance-Seed/Depth-Anything-3
- prs-eth (Marigold)
- huawei-bayerlab
- r/computervision
- r/StableDiffusion (ControlNet depth)
