# 2D-to-stereo 3D video

*Family: [Generation: video, music & sound](README.md) · 11 entries · maturity: early · researched 2026-12-02*

Converts a flat video into a stereoscopic pair (side-by-side, over-under, anaglyph) for VR or 3D displays by estimating depth and synthesising the second eye.

**Uses:** watching movies in VR headsets; 3D previews for AI video; legacy media conversion; spatial video prep

## State of play

The mainstream open path is depth + warp: nagadomi's iw3 (nunif) pairs Depth Anything V2, Video Depth Anything or Depth Pro with a lightweight learned warp and runs on 4-8 GB cards, even streaming your desktop in 3D. Generative approaches fill occlusions with video diffusion (StereoCrafter, StereoPilot, StereoSpace) but are heavy, flickery and licence-restricted; StereoCrafter2 is 17B and does not fit. Depth Anything 3 and Video Depth Anything provide stable depth, while Apple SHARP gives single-image splat views. Open problems are disocclusion quality at 16 GB, temporal flicker, VR180 and panoramas, and non-commercial depth models.

## What's still missing

No open feed-forward converter that runs in real time at 16 GB with clean disocclusions; paid local apps (e.g. Owl3D) and cloud tools lead on polish but were not verified here; VR180/360 conversion remains weak; StereoCrafter2 (17B) is out of range.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Apple SHARP](#apple-sharp) | neural-model | 3.4 GB | ≤16 GB | nvidia, apple | Apple AMLR research licence (non-commercial) | active |
| [Depth Anything 3](#depth-anything-3) | neural-model | 2 GB | ≤16 GB | nvidia, apple | Apache-2.0 (Small, Base); other sizes see card | active |
| [Depth Anything V2](#depth-anything-v2) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu, browser, phone | Apache-2.0 (Small); CC-BY-NC-4.0 (Base, Large, Giant) | maintained |
| [Depth-image-based rendering (DIBR) with disparity warp and hole filling](#depth-image-based-rendering-dibr-with-disparity-warp-and-hole-filling) | classical-method | 1 GB | ≤16 GB | cpu, nvidia, apple, phone | n/a (technique; OpenCV is Apache-2.0) | maintained |
| [DepthCrafter](#depthcrafter) | neural-model | 12 GB | ≤16 GB | nvidia | Tencent custom licence ('other' on the Hub) | maintained |
| [FFmpeg stereo3d / v360 filters](#ffmpeg-stereo3d--v360-filters) | classical-method | 0.5 GB | ≤16 GB | cpu | LGPL/GPL | maintained |
| [iw3 (nunif)](#iw3-nunif) | tool-app | 4 GB | ≤16 GB | nvidia, apple, cpu, amd | MIT (PyAV wheels may make binaries GPL) | active |
| [StereoCrafter](#stereocrafter) | neural-model | 3.7 GB | ≤16 GB | nvidia | Tencent ARC custom licence ('other' on the Hub) | maintained |
| [StereoPilot](#stereopilot) | neural-model | 3.4 GB | ≤16 GB | nvidia | MIT | active |
| [StereoSpace](#stereospace) | neural-model | 8 GB | ≤16 GB | nvidia | CreativeML OpenRAIL-M | active |
| [Video Depth Anything](#video-depth-anything) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 (Small); CC-BY-NC-4.0 (Base, Large) | maintained |

## Entries

### Apple SHARP

**neural-model** · by Apple ML Research · single-image Gaussian splat predictor params · needs about 3.4 GB of memory (estimate) · runs on nvidia, apple · licence: Apple AMLR research licence (non-commercial) · released 2025-12 · active

- **What it does:** Predicts a 3D Gaussian splat from one photograph in a single pass so small head-movement stereo views can be rendered; ComfyUI nodes add a stereo viewer.
- **Good at:** Fast monocular 3D view synthesis with a stereo preview in ComfyUI, FP16 default.
- **Weak at:** Only small viewpoint changes, single frames not video, research-only licence.
- **Research note (no link, unverified):** ComfyUI-SHARP-Gaussian-Stereo packages it with a Parallel/Toe-in stereo viewer.
- **Links:** [Hugging Face](https://huggingface.co/apple/Sharp) · [Repo](https://github.com/Well-Made/ComfyUI-SHARP-Gaussian-Stereo)
- **Popularity:** 22 GitHub stars · 434 Hugging Face likes · 20,312 recent downloads · licence on record: apple-amlr
- **How it works, from the project's page** (picked by a model, not rewritten): “We present SHARP, an approach to photorealistic view synthesis from a single image.” “Given a single photograph, SHARP regresses the parameters of a 3D Gaussian representation of the depicted scene.” [source](https://huggingface.co/apple/Sharp)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48193789) · [2](https://news.ycombinator.com/item?id=47999648) · [3](https://news.ycombinator.com/item?id=48193967)

### Depth Anything 3

**neural-model** · by ByteDance Seed (Depth Anything team) · about 34M (small), 135M (base), giant larger params · needs about 2 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 (Small, Base); other sizes see card · released 2025-11 · active

- **What it does:** A successor family that predicts depth and camera geometry from any number of views (single image to video), with ComfyUI repackaging by Comfy-Org.
- **Good at:** Consistent multi-view depth and pose, Apache-licensed small/base models, ComfyUI support.
- **Weak at:** Giant sizes are not for 16 GB; ecosystem integration for stereo is still catching up.
- **What people say:** Commenters say little about Depth Anything 3 itself. One asks how it performs in streaming mode, and another notes it is far too heavy for microcontrollers, where small CNNs still dominate because of tight memory limits.
- **Links:** [Hugging Face](https://huggingface.co/depth-anything/DA3-SMALL) · [Home](https://huggingface.co/Comfy-Org/Depth-Anything-3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47931280) · [2](https://news.ycombinator.com/item?id=48389885)
- **Popularity:** 23 Hugging Face likes · 59,210 recent downloads · licence on record: apache-2.0

### Depth Anything V2

**neural-model** · by HKU / TikTok (Lihe Yang et al.) · 25M (Small) to 1.3B (Giant) params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu, browser, phone · licence: Apache-2.0 (Small); CC-BY-NC-4.0 (Base, Large, Giant) · released 2024-06 · maintained

- **What it does:** A monocular relative-depth model whose small and base sizes run in real time; it is the depth backbone for most 2D-to-3D tools, ComfyUI nodes and the starting point of Video Depth Anything.
- **Good at:** Sharp edges and good generalisation; tiny Small model with Apache licence; ONNX, CoreML and web runtimes.
- **Weak at:** Per-frame use flickers on video; the bigger models are non-commercial.
- **What people say:** Practitioners describe it as a go-to depth backbone that beats MiDaS, and it's used for real-time webcam demos via transformers.js, segmentation annotation tools, and 2D-to-stereoscopic VR conversion (Nunif reportedly hits around 10 FPS on full HD on consumer hardware). Criticisms include foreground pixels bleeding into the background in novel-view synthesis (compared with Depth Pro), distorted point clouds versus ZoeDepth, and relative depth output that is confusing to convert to metric distance. Users also report trouble fine-tuning for metric depth.
- **Links:** [Repo](https://github.com/DepthAnything/Depth-Anything-V2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41178732) · [2](https://news.ycombinator.com/item?id=43051712) · [3](https://news.ycombinator.com/item?id=43817046) · [4](https://news.ycombinator.com/item?id=44073666) · [5](https://news.ycombinator.com/item?id=41744246) · [6](https://github.com/DepthAnything/Depth-Anything-V2/issues/128)
- **Popularity:** 9,259 GitHub stars · licence on record: Apache-2.0

### Depth-image-based rendering (DIBR) with disparity warp and hole filling

**classical-method** · by Classical computer vision · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: n/a (technique; OpenCV is Apache-2.0) · released 2004 · maintained

- **What it does:** The classic 2D-to-3D recipe: estimate or supply a depth map, convert it to per-pixel disparity, shift pixels for each eye (forward warp or grid-sample), then fill the disoccluded holes by inpainting or edge-aware smoothing.
- **Good at:** Predictable, real-time on a GPU or CPU, easy to tune convergence and depth strength, the base of iw3's lightweight model and many VR video tools.
- **Weak at:** Stretching and ghost edges at foreground boundaries, hole-filling blur, no handling of transparency or reflections.
- **What people say:** iw3's README describes its pipeline as depth estimation plus a lightweight grid_sample-based warp, and the StereoPilot README names the depth-warp-inpaint chain as the limitation it wants to remove.
- **Discussion:** [1](https://github.com/nagadomi/nunif/issues/333)

### DepthCrafter

**neural-model** · by Tencent AI Lab · SVD-based video diffusion (about 1.5B) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Tencent custom licence ('other' on the Hub) · released 2024-09 · maintained

- **What it does:** A video-diffusion model that generates temporally consistent depth sequences for open-world video; the depth step in StereoCrafter.
- **Good at:** Very consistent long-video depth, good for conversion pipelines.
- **Weak at:** Heavier and slower than Video Depth Anything, custom licence, fewer ports.
- **What people say:** Used by StereoCrafter users who ask for ways to reuse pre-computed DepthCrafter or Depth Anything maps.
- **Links:** [Hugging Face](https://huggingface.co/tencent/DepthCrafter)
- **Discussion:** [1](https://github.com/TencentARC/StereoCrafter/issues/2)
- **Popularity:** 124 Hugging Face likes · 5,305 recent downloads · licence on record: other

### FFmpeg stereo3d / v360 filters

**classical-method** · by FFmpeg project · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: LGPL/GPL · released 2013 · maintained

- **What it does:** Format conversion filters that pack and unpack stereo video (side-by-side, over-under, anaglyph, frame-sequential) and reproject 180/360 video; the glue used after any neural stereo converter.
- **Good at:** Handles every container layout and VR projection, scriptable, CPU only.
- **Weak at:** Does not create depth or a second view; only repackages existing stereo content.
- **Research note (no link, unverified):** Standard tooling for repackaging stereo files after conversion.
- **Links:** [Home](https://ffmpeg.org/ffmpeg-filters.html)

### iw3 (nunif)

**tool-app** · by nagadomi · depth model plus a small grid-sample view-synthesis net params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu, amd · licence: MIT (PyAV wheels may make binaries GPL) · released 2023 · active

- **What it does:** A GUI/CLI/desktop tool that converts any 2D image or video to side-by-side (or VR180/anaglyph) stereo 3D by estimating depth with Depth Anything V1/V2, Distill-Any-Depth, Video Depth Anything, ZoeDepth, Depth Pro or MoGe and warping with a lightweight learned view-synthesis network; iw3-desktop streams your PC screen as 3D in real time.
- **Good at:** Best-supported open path for watching 2D video in VR, runs on 4-8 GB cards (tested on a GTX 1050 Ti), many depth-model choices, batch and player tools, active development.
- **Weak at:** Pre-rendered formats are fixed (VR180 is discouraged by the author), panorama inputs unsupported, depth artefacts on thin objects, one-person project with limited support for 'personal' requests.
- **What people say:** A 100+ comment GitHub thread asks for a real-time mode (the author later shipped iw3-desktop); in another thread the author declines private requests and says panorama input is not supported and pre-rendered VR180 is not recommended unless needed for posting.
- **Links:** [Repo](https://github.com/nagadomi/nunif) · [Home](https://github.com/nagadomi/nunif/tree/master/iw3)
- **Discussion:** [1](https://github.com/nagadomi/nunif/issues/333)
- **Popularity:** 3,623 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/nagadomi/nunif/issues/319) · [2](https://github.com/nagadomi/nunif/issues/372) · [3](https://github.com/nagadomi/nunif/issues/59) · [4](https://github.com/nagadomi/nunif/issues/613)

### StereoCrafter

**neural-model** · by Tencent ARC · SVD-based inpainting (about 1.5B) plus DepthCrafter params · needs about 3.7 GB of memory (estimate) · runs on nvidia · licence: Tencent ARC custom licence ('other' on the Hub) · released 2024-09 · maintained

- **What it does:** A two-step pipeline: DepthCrafter depth, forward-splat to the second eye, then a video-diffusion inpainting model fills disoccluded regions; a v2 (17B, 17 GB at fp8) exists but does not fit 16 GB.
- **Good at:** Cleaner disocclusion inpainting than classical warping, designed for full-length movie conversion, community GUIs and ComfyUI nodes.
- **Weak at:** Memory heavy (users hit out-of-memory on 4090 and H100 runs), colour/brightness flicker in the inpainted eye, slow, custom licence.
- **What people say:** A GitHub user reports brightness flashing and red dominance every second in the inpainted right eye while the splatted clip is fine; other issues cover shape errors and 'outputs corrupted'.
- **Links:** [Hugging Face](https://huggingface.co/TencentARC/StereoCrafter) · [Repo](https://github.com/TencentARC/StereoCrafter)
- **Discussion:** [1](https://github.com/TencentARC/StereoCrafter/issues/17)
- **Popularity:** 540 GitHub stars · 29 Hugging Face likes · 3,878 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “We propose a novel framework to convert any 2D videos to immersive stereoscopic 3D ones that can be viewed on different display devices, like 3D Glasses, Apple Vision Pro and 3D Display.” [source](https://huggingface.co/TencentARC/StereoCrafter)
- **When to use it, from the project's page** (picked by a model, not rewritten): “We propose a novel framework to convert any 2D videos to immersive stereoscopic 3D ones that can be viewed on different display devices, like 3D Glasses, Apple Vision Pro and 3D Display.” “It can be applied to various video sources, such as movies, vlogs, 3D cartoons, and AIGC videos.” [source](https://huggingface.co/TencentARC/StereoCrafter)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46402191) · [2](https://github.com/TencentARC/StereoCrafter/issues/8) · [3](https://github.com/TencentARC/StereoCrafter/issues/11) · [4](https://github.com/TencentARC/StereoCrafter/issues/6) · [5](https://github.com/TencentARC/StereoCrafter/issues/16)

### StereoPilot

**neural-model** · by Kling Team / HKUST · Wan2.1-1.3B base plus 2.8 GB adapter params · needs about 3.4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-12 · active

- **What it does:** A feed-forward stereo conversion model that uses a pretrained video DiT to synthesise the second view directly (no depth-warp-inpaint chain), with a domain switcher for parallel and converged formats and the UniStereo dataset.
- **Good at:** Avoids depth-warp-inpaint artefacts; MIT licence; small base model.
- **Weak at:** README tests ran on an A800 at roughly 23 GB, so 16 GB fit is unproven; 480p/16 fps, 81-frame clips.
- **Research note (no link, unverified):** Included because it is the first small feed-forward video stereo converter.
- **Links:** [Hugging Face](https://huggingface.co/KlingTeam/StereoPilot) · [Repo](https://github.com/KlingTeam/StereoPilot)
- **Family** (as declared on Hugging Face): fine-tuned from [Wan2.1 T2V-1.3B](../generation-video-music-sound/text-to-video.md#wan21-t2v-13b)
- **Popularity:** 119 GitHub stars · 20 Hugging Face likes · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “TL;DR: We propose StereoPilot, an efficient feed-forward architecture that leverages pretrained video diffusion transformers to directly synthesize novel views, overcoming the limitations of *Depth-Warp-Inpaint* methods without iterative denoising.” “With a domain switcher and cycle consistency loss, it enables robust multi-format stereo conversion.” [source](https://huggingface.co/KlingTeam/StereoPilot)

### StereoSpace

**neural-model** · by ETH Zurich (prs-eth) · SD2-based latent diffusion (about 1B) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: CreativeML OpenRAIL-M · released 2025-11 · active

- **What it does:** Depth-free single-image stereo view generation from a canonical space with a controllable baseline, by fine-tuning Stable Diffusion 2.
- **Good at:** Avoids explicit depth estimation and handles transparency or reflections better than depth-warp approaches in the authors' framing.
- **Weak at:** Single images only (not video), research code, SD2-class memory.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/prs-eth/stereospace-v1-0)
- **Family** (as declared on Hugging Face): fine-tuned from [stabilityai/stable-diffusion-2](https://huggingface.co/stabilityai/stable-diffusion-2)
- **Popularity:** 13 Hugging Face likes · licence on record: creativeml-openrail-m

### Video Depth Anything

**neural-model** · by ByteDance (Depth Anything team) · 28M (Small), Base, Large params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 (Small); CC-BY-NC-4.0 (Base, Large) · released 2025-01 · maintained

- **What it does:** Adds a temporal head to Depth Anything V2 so depth maps for long videos stay consistent between frames, with metric-depth variants and community TensorRT/ONNX/MLX ports.
- **Good at:** Temporally stable depth for stereo conversion and VFX, small model is Apache licensed.
- **Weak at:** Larger models carry the non-commercial licence; high resolution costs memory.
- **What people say:** Users on GitHub mostly ask for extensions: real-time streaming support, metric-depth models, point-cloud export code, and a way to turn 2D video into stereo 3D side-by-side output. One person reported odd-looking point clouds from the bundled depth-to-pointcloud script, and another wanted CPU offloading so it could run on low-VRAM cards like an RTX 2060, noting that offloading helped them run DepthCrafter. It also gets a passing mention on Hacker News as part of the recent progress in vision models.
- **Links:** [Hugging Face](https://huggingface.co/depth-anything/Video-Depth-Anything-Small) · [Repo](https://github.com/DepthAnything/Video-Depth-Anything)
- **Discussion:** [1](https://github.com/DepthAnything/Video-Depth-Anything/issues/3) · [2](https://github.com/DepthAnything/Video-Depth-Anything/issues/12) · [3](https://github.com/DepthAnything/Video-Depth-Anything/issues/40) · [4](https://github.com/DepthAnything/Video-Depth-Anything/issues/1) · [5](https://github.com/DepthAnything/Video-Depth-Anything/issues/56) · [6](https://github.com/DepthAnything/Video-Depth-Anything/issues/16)
- **Popularity:** 2,374 GitHub stars · 12 Hugging Face likes · licence on record: apache-2.0

## Where to watch

- github.com/nagadomi/nunif (iw3)
- github.com/TencentARC/StereoCrafter
- github.com/KlingTeam/StereoPilot
- r/3DvisionPC and r/virtualreality
- r/StableDiffusion
- huggingface.co/depth-anything
