# Character and pose-driven animation

*Family: [Generation: video, music & sound](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-02*

Animates a still character image by transferring the motion (and optionally the expression) of a driving video, or swaps a character into an existing video.

**Uses:** Make a drawn or photographed character dance or act from a reference clip; Replace the person in a video with a different character while keeping the scene; Pose-controlled image-to-video for avatars and VTuber-style content

## State of play

Wan-Animate (animation and replacement modes) became the practical open default after September 2025, and a second version appeared in mid-2026. Competitors take different bets: SCAIL-2 drops the intermediate skeleton and mask, SteadyDancer and One-to-All focus on keeping the first frame and on references that are not aligned with the pose. Most of these are 14B Wan-based models that fit 16 GB only as 4-bit GGUF with offloading; the older SVD-based tools (MimicMotion, StableAnimator) are lighter but now look dated. Users complain about identity drift, deformation in long videos and tricky preprocessing, and workflow quality varies by wrapper.

## What's still missing

No small (under 5B) open animation model with Wan-Animate-level quality; all good options are 14B-class and need 4-bit plus offloading on 16 GB. Long-video drift is unsolved.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ComfyUI-WanVideoWrapper](#comfyui-wanvideowrapper) | library | ? | ? | nvidia | Apache-2.0 | active |
| [One-to-All Animation](#one-to-all-animation) | neural-model | ? | ? | nvidia | Apache-2.0 | maintained |
| [SCAIL-2](#scail-2) | neural-model | 11 GB | ≤16 GB | nvidia | MIT (model card); Apache-2.0 (repo) | active |
| [SnapRef Moss PRE1](#snapref-moss-pre1) | neural-model | 16 GB | ≤16 GB |  | apache-2.0 | active |
| [SteadyDancer](#steadydancer) | neural-model | 10 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Wan 2.2 Animate 14B (int8/fp8)](#wan-22-animate-14b-int8fp8) | neural-model | 24 GB | 32 GB class | nvidia, apple, amd | Apache-2.0 | active |
| [Wan 2.2 Fun Control/Camera 14B (fp8)](#wan-22-fun-controlcamera-14b-fp8) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd | Apache-2.0 | active |
| [Wan-Animate-2](#wan-animate-2) | neural-model | ? | ? | nvidia | Apache-2.0 | active |
| [Wan2.2-Animate-14B](#wan22-animate-14b) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Wan2.2-Fun Control (5B and A14B)](#wan22-fun-control-5b-and-a14b) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [MimicMotion](#mimicmotion) | neural-model | ? | ? | nvidia | other (see model card) | superseded |
| [StableAnimator](#stableanimator) | neural-model | ? | ? | nvidia | Apache-2.0 | superseded |
| [UniAnimate-DiT](#unianimate-dit) | neural-model | 14 GB | ≤16 GB | nvidia | not stated in the README (check repo) | stale |

## Entries

### ComfyUI-WanVideoWrapper

**library** · by community (Kijai) · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025 · active

- **What it does:** The community ComfyUI wrapper that most people use to run Wan-based animation, avatar and identity models (Animate, InfiniteTalk, Stand-In, ConsisID and more) with fp8, GGUF and block-swap memory tricks.
- **Good at:** Gets new Wan-based releases running on consumer cards quickly.
- **Weak at:** Behaviour can differ from the official code; one thread blames its face-capture node for identity drift.
- **What people say:** Referenced by model authors as the community route for ComfyUI support (Stand-In, InfiniteTalk, LongCat).
- **Links:** [Repo](https://github.com/kijai/ComfyUI-WanVideoWrapper)
- **Discussion:** [1](https://github.com/Wan-Video/Wan2.2/issues/161)
- **Popularity:** 6,847 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/kijai/ComfyUI-WanVideoWrapper/issues/635) · [2](https://github.com/kijai/ComfyUI-WanVideoWrapper/issues/1822)

### One-to-All Animation

**neural-model** · by academic (ssj9596 et al.) · 1.3B and 14B variants params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-11 · maintained

- **What it does:** Character animation and image pose transfer where the reference image and the pose do not need to be aligned. Both a small 1.3B and a 14B checkpoint are released, with 14B GGUF builds.
- **Good at:** References with odd layouts (half-body to full-body, cartoons); a 1.3B option for low-end cards.
- **Weak at:** Little independent testing.
- **Research note (no link, unverified):** Small but active download numbers.
- **Links:** [Hugging Face](https://huggingface.co/MochunniaN1/One-to-All-14b) · [Repo](https://github.com/ssj9596/One-to-All-Animation) · [Paper](https://huggingface.co/papers/2511.22940)
- **Popularity:** 518 GitHub stars · 24 Hugging Face likes · 3,462 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/ssj9596/One-to-All-Animation/issues/19) · [2](https://github.com/ssj9596/One-to-All-Animation/issues/11) · [3](https://github.com/ssj9596/One-to-All-Animation/issues/24) · [4](https://github.com/ssj9596/One-to-All-Animation/issues/12) · [5](https://github.com/ssj9596/One-to-All-Animation/issues/8)

### SCAIL-2

**neural-model** · by Zhipu / Tsinghua (zai-org) · 14B-class (Wan-based) params · needs about 11 GB of memory (estimate) · runs on nvidia · licence: MIT (model card); Apache-2.0 (repo) · released 2026-06 · active

- **What it does:** End-to-end character animation without an intermediate skeleton or mask: it animates a reference character from a driving video and also handles replacement, multiple characters and animal drivers. Q4_K_M GGUF is about 10.9 GB, Q3 about 8 GB.
- **Good at:** Cross-identity replacement and driving sources that are not standard human skeletons.
- **Weak at:** New, little documented; 704p quality needs more memory; training code questions are still open.
- **What people say:** Fast uptake in ComfyUI with a GGUF workflow; only a feature-request issue read.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/SCAIL-2) · [Repo](https://github.com/zai-org/SCAIL-2) · [Paper](https://arxiv.org/abs/2606.10804) · [Home](https://teal024.github.io/SCAIL-2)
- **Discussion:** [1](https://github.com/zai-org/SCAIL-2/issues/28)
- **Popularity:** 1,343 GitHub stars · 362 Hugging Face likes · 11,795 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “SCAIL-2 is an open-source model for end-to-end controlled character animation.” “It animates a reference character with a driving video, and also supports character replacement and multi-character scenarios without relying on intermediate pose representations.” [source](https://huggingface.co/zai-org/SCAIL-2)
- **Discussions that name it:** [1](https://github.com/zai-org/SCAIL-2/issues/25) · [2](https://github.com/zai-org/SCAIL-2/issues/17) · [3](https://github.com/zai-org/SCAIL-2/issues/27)

### SnapRef Moss PRE1

**neural-model** · by 0ppxnhximxr (SnapRef project, ArcAnima) · unknown params · needs about 16 GB of memory (estimate) · licence: apache-2.0 · released 2026-12 · active

- **What it does:** Reference-image adapter for MOSS-Image: give one to four pictures of a character and write only the scene, and the character appears in a new pose or place while keeping the look of its reference pictures. Works as a ComfyUI custom node; no LoRA training or captions needed.
- **Good at:** Keeping a character's identity and drawing style consistent across new scenes from a single reference picture, and combining several views of one character.
- **Weak at:** Small details such as hats or outfit pieces can drift between scenes, and a new outfit may need lowered fidelity to take hold. It is a preview with a single mode.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/0ppxnhximxr/SnapRef-Moss-PRE1)
- **Family** (as declared on Hugging Face): adapter on [MOSS-Image (text placement via JSON)](../generation-image-3d-animation/typography-and-visual-text-rendering-in-images-anytext-glyph-byt5.md#moss-image-text-placement-via-json)
- **Popularity:** 46 Hugging Face likes · 280 recent downloads · licence on record: apache-2.0

### SteadyDancer

**neural-model** · by Nanjing University and Tencent · 14B (Wan2.1-I2V-14B-480P base) params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-11 · maintained

- **What it does:** Human image animation built on an image-to-video model, designed to keep the first frame exactly and avoid the identity drift of reference-to-video approaches. Q4_K_S GGUF is about 10 GB.
- **Good at:** First-frame fidelity and steady dance-type motion.
- **Weak at:** Mostly human subjects; modest community coverage.
- **What people say:** Users praise its consistency and background stability and ask for ComfyUI support and facial tracking like Wan Animate. Reported problems include the face not following the driven video, motion degrading when hands are near the chest, and output resolution not matching the requested size.
- **Links:** [Hugging Face](https://huggingface.co/MCG-NJU/SteadyDancer-14B) · [Repo](https://github.com/MCG-NJU/SteadyDancer) · [Paper](https://arxiv.org/abs/2511.19320)
- **Family** (as declared on Hugging Face): fine-tuned from [Wan 2.1 I2V 14B 480P/720P (fp8)](../generation-video-music-sound/image-to-video.md#wan-21-i2v-14b-480p720p-fp8)
- **Discussion:** [1](https://github.com/MCG-NJU/SteadyDancer/issues/1) · [2](https://github.com/MCG-NJU/SteadyDancer/issues/8) · [3](https://github.com/MCG-NJU/SteadyDancer/issues/10) · [4](https://github.com/MCG-NJU/SteadyDancer/issues/32)
- **Popularity:** 654 GitHub stars · 69 Hugging Face likes · 10,721 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SteadyDancer is a strong animation framework based on Image-to-Video paradigm, ensuring robust first-frame preservation.” [source](https://huggingface.co/MCG-NJU/SteadyDancer-14B)
- **Discussions that name it:** [1](https://github.com/MCG-NJU/SteadyDancer/issues/2)

### Wan 2.2 Animate 14B (int8/fp8)

**neural-model** · by Alibaba Wan-AI · 14B params · needs about 24 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** Character animation and replacement from a driving video; bf16 34.5 GB, int8 18.4 GB.
- **Good at:** Motion transfer with identity hold.
- **Weak at:** bf16 out of band.
- **What people say:** Users ask whether the repository covers only video-to-video, since they could not find text-to-video or image-to-video files. Another asks which VAE it expects, and a reply says the Wan 2.1 VAE is used. One comment says the setups never worked for them.
- **Links:** [Hugging Face](https://huggingface.co/Wan-AI/Wan2.2-Animate-14B)
- **Family** (as declared on Hugging Face): quantized from [Wan-AI/Wan2.2-I2V-A14B](https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B); others here built on it: [ChronoEdit 14B (fp8)](../generation-video-music-sound/video-editing-inpainting-and-camera-re-direction.md#chronoedit-14b-fp8)
- **Discussion:** [1](https://huggingface.co/Wan-AI/Wan2.2-Animate-14B/discussions/35) · [2](https://huggingface.co/Wan-AI/Wan2.2-Animate-14B/discussions/28)
- **Popularity:** 1,314 Hugging Face likes · 229,121 recent downloads · licence on record: apache-2.0

### Wan 2.2 Fun Control/Camera 14B (fp8)

**neural-model** · by Alibaba PAI · 14B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** Pose, depth and camera-trajectory control; fp8 about 14-15 GB per expert.
- **Good at:** Controlled motion.
- **Weak at:** Two experts to swap.
- **What people say:** Users report that image-to-video runs fail with a channel-count mismatch in the default ComfyUI workflow, and the thread with several reports shows no confirmed fix. A 404 error occurs when cloning the repackaged files because an audio encoder filename differs from the one the workflow requests. One user reports a multi-part video hanging on rented GPUs after the first part.
- **Links:** [Hugging Face](https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged)
- **Family** (as declared on Hugging Face): fine-tuned from [Wan2.2-Animate 14B](../generation-video-music-sound/image-to-video.md#wan22-animate-14b)
- **Discussion:** [1](https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/discussions/3) · [2](https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/discussions/11) · [3](https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/discussions/19)
- **Popularity:** 1,053 Hugging Face likes · 11,337,672 recent downloads · licence on record: apache-2.0

### Wan-Animate-2

**neural-model** · by Alibaba (Wan-AI) · 14B (metadata lists 16B) params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** Second-generation Wan Animate. The Hub card is thin, but ComfyUI repackages it in bf16, int8 and distilled (few-step) variants with a motion-transfer workflow template. GGUF versions exist from community uploaders.
- **Good at:** Same motion-transfer jobs as the first version, with faster distilled options.
- **Weak at:** Little documentation of what changed from version 1; memory needs unstated.
- **Research note (no link, unverified):** Its ComfyUI repack is by far the most downloaded Animate file on the Hub, so adoption is large.
- **Links:** [Hugging Face](https://huggingface.co/Wan-AI/Wan2.2-Animate-2-14B-Diffusers) · [Home](https://huggingface.co/Comfy-Org/Wan-Animate-2)
- **Popularity:** 19 Hugging Face likes · 32,764 recent downloads · licence on record: apache-2.0

### Wan2.2-Animate-14B

**neural-model** · by Alibaba (Wan-AI, Tongyi) · 14B (metadata lists 17B) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-09 · maintained

- **What it does:** Two modes: animation (a character image performs the motion of a driving video) and replacement (the person in the video is swapped for the character). Q4 GGUF builds are 10-12 GB.
- **Good at:** Whole-body motion plus facial expression transfer and character replacement in one model.
- **Weak at:** Inputs need mode-specific preprocessing; Wan2.2 LoRAs are advised against; long videos can deform; official ComfyUI workflow consistency was criticised.
- **What people say:** A best-practice thread asks for official guidance because identity consistency is hit-or-miss with the community face-capture node. Another reports serious deformation and colour washout after about 25 seconds of a long run.
- **Links:** [Hugging Face](https://huggingface.co/Wan-AI/Wan2.2-Animate-14B) · [Repo](https://github.com/Wan-Video/Wan2.2) · [Home](https://humanaigc.github.io/wan-animate)
- **Family** (as declared on Hugging Face): quantized from [Wan-AI/Wan2.2-I2V-A14B](https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B); others here built on it: [ChronoEdit 14B (fp8)](../generation-video-music-sound/video-editing-inpainting-and-camera-re-direction.md#chronoedit-14b-fp8)
- **Discussion:** [1](https://github.com/Wan-Video/Wan2.2/issues/161) · [2](https://github.com/Wan-Video/Wan2.2/issues/206)
- **Popularity:** 19,133 GitHub stars · 1,314 Hugging Face likes · 229,121 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/Wan-Video/Wan2.2/issues/111)

### Wan2.2-Fun Control (5B and A14B)

**neural-model** · by Alibaba PAI · 5B and 14B params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** Control models for Wan 2.2 that follow pose, depth or edge videos (and a camera-control variant), a general way to drive character motion without a dedicated animation model. The A14B Control has GGUF builds.
- **Good at:** Flexible conditioning with several control types.
- **Weak at:** Less specialised for faces and replacement than Wan-Animate.
- **Research note (no link, unverified):** Widely downloaded through ComfyUI.
- **Links:** [Hugging Face](https://huggingface.co/alibaba-pai/Wan2.2-Fun-5B-Control)
- **Family** (as declared on Hugging Face): fine-tuned from [Wan2.2 TI2V-5B](../generation-video-music-sound/text-to-video.md#wan22-ti2v-5b); others here built on it: [Matrix-Game 4.0](../robotics-games-simulation/world-models-and-interactive-video.md#matrix-game-40)
- **Popularity:** 22 Hugging Face likes · 26,722 recent downloads · licence on record: apache-2.0

### MimicMotion

**neural-model** · by Tencent · Stable Video Diffusion based params · memory need unknown · runs on nvidia · licence: other (see model card) · released 2024-06 · superseded

- **What it does:** Pose-guided human video generation with confidence-aware pose guidance, popular in ComfyUI in 2024.
- **Good at:** Light enough for mid-range GPUs.
- **Weak at:** Hand and face artefacts and limited clip length compared with newer models.
- **Research note (no link, unverified):** Still downloaded in pruned ComfyUI form but largely replaced by Wan-Animate.
- **Links:** [Hugging Face](https://huggingface.co/tencent/MimicMotion)
- **Popularity:** 80 Hugging Face likes · licence on record: other

### StableAnimator

**neural-model** · by academic (Francis-Rings) · Stable Video Diffusion based params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024-11 · superseded

- **What it does:** Identity-preserving human image animation on a Stable Video Diffusion base, a lighter pre-Wan approach.
- **Good at:** Smaller base model than Wan-era methods.
- **Weak at:** Short clips and weaker motion fidelity than the 2025-2026 DiT models.
- **Research note (no link, unverified):** Has about 70 likes on the Hub but is rarely recommended over Wan-based tools.
- **Links:** [Hugging Face](https://huggingface.co/FrancisRing/StableAnimator)
- **Popularity:** 71 Hugging Face likes · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This paper presents StableAnimator, the first end-to-end ID-preserving video diffusion framework, which synthesizes high-quality videos without any post-processing, conditioned on a reference image and a sequence of poses.” [source](https://huggingface.co/FrancisRing/StableAnimator)

### UniAnimate-DiT

**neural-model** · by Alibaba (ali-vilab) · LoRA plus modules on Wan2.1-I2V-14B-720P params · needs about 14 GB of memory (estimate) · runs on nvidia · licence: not stated in the README (check repo) · released 2025-04 · stale

- **What it does:** Pose-driven human image animation on Wan 2.1 14B, shipping only the LoRA and extra modules. With persistent parameters set to zero it needs about 14 GB at 480p (26 GB at 720p), slowly.
- **Good at:** Long-video pose animation with TeaCache and multi-GPU options.
- **Weak at:** Superseded in practice by Wan-Animate; requires pose-aligned reference images; TeaCache can cause background inconsistency at 720p; last repo push April 2025.
- **What people say:** Issues are mostly out-of-memory and RAM-overflow reports during inference.
- **Links:** [Hugging Face](https://huggingface.co/ZheWang123/UniAnimate-DiT) · [Repo](https://github.com/ali-vilab/UniAnimate-DiT) · [Paper](https://arxiv.org/pdf/2504.11289)
- **Discussion:** [1](https://github.com/ali-vilab/UniAnimate-DiT/issues/25) · [2](https://github.com/ali-vilab/UniAnimate-DiT/issues/38)
- **Popularity:** 857 GitHub stars · 25 Hugging Face likes · licence on record: mit

## Where to watch

- Wan-AI, Comfy-Org and QuantStack on Hugging Face (new Animate builds and GGUFs)
- zai-org/SCAIL-2 and MCG-NJU/SteadyDancer
- kijai/ComfyUI-WanVideoWrapper
- r/StableDiffusion and r/comfyui for workflow comparisons
