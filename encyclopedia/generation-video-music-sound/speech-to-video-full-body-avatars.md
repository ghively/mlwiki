# Speech-to-video full-body avatars

*Family: [Generation: video, music & sound](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-02*

Turns one portrait image (or an existing video) and an audio track into a talking video with matching lips, head, gestures and body motion, often for unlimited length.

**Uses:** Talking-head and presenter videos from a photo and a voice recording; Dubbing an existing video to new audio with lip and body re-sync; Multi-person conversation clips and singing characters

## State of play

The field is dominated by Wan-based models. MultiTalk introduced multi-person audio binding, InfiniteTalk extended it to unlimited-length sparse-frame dubbing, and Wan2.2-S2V brought a first-party model with optional pose control. Smaller entrants matter for 16 GB users: StableAvatar and OmniAvatar have 1.3B variants or heavy offload modes that run in single-digit gigabytes, and FantasyTalking can offload down to about 5 GB. Newer releases such as HuMo and Meituan's LongCat-Video-Avatar (version 1.6 in late 2026) push long-form stability. Common problems are colour shift in long runs, exaggerated head motion, unwanted lip movement on background people, and VRAM claims in papers that real users cannot reproduce.

## What's still missing

Nothing under about 5B matches the 14B models for full-body motion; the 1.3B options (StableAvatar, OmniAvatar) are mostly head-and-shoulders. No model handles multi-speaker without audio separation being done by the user.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [HuMo](#humo) | neural-model | ? | ? | nvidia | Apache-2.0 | maintained |
| [InfiniteTalk](#infinitetalk) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [InfiniteTalk (Wan 2.1 14B base)](#infinitetalk-wan-21-14b-base) | neural-model | 22 GB | 32 GB class | nvidia, amd | Apache-2.0 | active |
| [LongCat-Video-Avatar (quantized)](#longcat-video-avatar-quantized) | neural-model | 22 GB | 32 GB class | nvidia, amd | MIT | active |
| [LongCat-Video-Avatar 1.6](#longcat-video-avatar-16) | neural-model | 12 GB | ≤16 GB | nvidia | MIT | active |
| [MultiTalk](#multitalk) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [StableAvatar](#stableavatar) | neural-model | 3 GB | ≤16 GB | nvidia | MIT | maintained |
| [Wan 2.2 S2V 14B (GGUF Q4)](#wan-22-s2v-14b-gguf-q4) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd | Apache-2.0 | active |
| [Wan2.2-S2V-14B](#wan22-s2v-14b) | neural-model | 14 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Wan2GP (WanGP)](#wan2gp-wangp) | tool-app | ? | ? | nvidia | not clearly stated (GitHub shows no SPDX licence) | active |
| [FantasyTalking](#fantasytalking) | neural-model | 5 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [OmniAvatar](#omniavatar) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | stale |

## Entries

### HuMo

**neural-model** · by ByteDance Research · 1.7B and 17B variants params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-09 · maintained

- **What it does:** Human-centric video generation that combines text, a reference image and audio; ComfyUI repackages 1.7B and 17B (fp16 and fp8) with a Whisper audio encoder and a ready workflow.
- **Good at:** A small 1.7B option and combined text-image-audio control.
- **Weak at:** Card gives no memory guidance; less talk about it than InfiniteTalk.
- **Research note (no link, unverified):** Moderate download counts through ComfyUI.
- **Links:** [Hugging Face](https://huggingface.co/bytedance-research/HuMo) · [Home](https://huggingface.co/Comfy-Org/HuMo)
- **Popularity:** 217 Hugging Face likes · 141 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “HuMo is a unified, human-centric video generation framework designed to produce high-quality, fine-grained, and controllable human videos from multimodal inputs—including text, images, and audio.” [source](https://huggingface.co/bytedance-research/HuMo)

### InfiniteTalk

**neural-model** · by MeiGen-AI · 14B (Wan2.1-I2V-14B-480P base plus audio modules) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** Audio-driven generation of unlimited length: video-to-video dubbing that re-syncs lips, head, body and expression to new audio, or image-plus-audio to video. Offers an fp8 mode and a very-low-VRAM persistence setting; ComfyUI and Wan2GP integrations exist. Footprint is an estimate from comparable 14B Q4 files.
- **Good at:** Long dubbing jobs and lip-sync with natural body motion.
- **Weak at:** Colour shift past about a minute in image-to-video; speed LoRAs worsen shift and identity; all faces in a scene move their mouths unless multi-person mode is used.
- **What people say:** Users compare it unfavourably with MultiTalk on motion naturalness in one thread (too exaggerated); the authors suggest tuning shift and audio CFG and the FusionX LoRA. Another thread: how to stop background people from lip-syncing; answer is the multi-person checkpoint with bounding boxes.
- **Links:** [Hugging Face](https://huggingface.co/MeiGen-AI/InfiniteTalk) · [Repo](https://github.com/MeiGen-AI/InfiniteTalk) · [Paper](https://arxiv.org/abs/2508.14033)
- **Discussion:** [1](https://github.com/MeiGen-AI/InfiniteTalk/issues/65) · [2](https://github.com/MeiGen-AI/InfiniteTalk/issues/70) · [3](https://github.com/MeiGen-AI/InfiniteTalk/issues/10)
- **Popularity:** 8,516 GitHub stars · 249 Hugging Face likes · 231,426 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Given an input video and audio track, InfiniteTalk synthesizes a new video with accurate lip synchronization while simultaneously aligning head movements, body posture, and facial expressions with the audio.” [source](https://huggingface.co/MeiGen-AI/InfiniteTalk)
- **Discussions that name it:** [1](https://github.com/MeiGen-AI/InfiniteTalk/issues/69) · [2](https://github.com/MeiGen-AI/InfiniteTalk/issues/177) · [3](https://github.com/MeiGen-AI/InfiniteTalk/issues/77)

### InfiniteTalk (Wan 2.1 14B base)

**neural-model** · by MeiGen-AI · 14B params · needs about 22 GB of memory (estimate) · runs on nvidia, amd · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** Sparse-frame audio-to-video dubbing with unlimited length.
- **Good at:** Long talking videos, body motion follows speech.
- **Weak at:** Heavy for 24 GB without quant.
- **What people say:** Users ask for a working Hugging Face demo they could duplicate, since local runs need large resources. Others ask whether ComfyUI workflows exist for video-to-video or image-to-talking tasks, and the brief replies do not describe a working setup.
- **Links:** [Hugging Face](https://huggingface.co/MeiGen-AI/InfiniteTalk)
- **Discussion:** [1](https://huggingface.co/MeiGen-AI/InfiniteTalk/discussions/7) · [2](https://huggingface.co/MeiGen-AI/InfiniteTalk/discussions/1)
- **Popularity:** 249 Hugging Face likes · 231,426 recent downloads · licence on record: apache-2.0

### LongCat-Video-Avatar (quantized)

**neural-model** · by Meituan · 13.6B params · needs about 22 GB of memory (estimate) · runs on nvidia, amd · licence: MIT · released 2026-01 · active

- **What it does:** Avatar extension of LongCat-Video with GGUF ports.
- **Good at:** Long avatar clips.
- **Weak at:** Footprint estimated.
- **What people say:** Users ask for a ComfyUI workflow, and one says that finding a basic test workflow was frustrating. Several commenters say the model needs about 64 GB or more of VRAM and ask whether Apple Silicon machines are practical. Another asks for the model to be extended beyond talking heads to general human actions.
- **Links:** [Hugging Face](https://huggingface.co/meituan-longcat/LongCat-Video-Avatar-1.5)
- **Family** (as declared on Hugging Face): quantized from [LongCat-Video](../generation-video-music-sound/text-to-video.md#longcat-video)
- **Discussion:** [1](https://huggingface.co/meituan-longcat/LongCat-Video-Avatar-1.5/discussions/3) · [2](https://huggingface.co/meituan-longcat/LongCat-Video-Avatar-1.5/discussions/2) · [3](https://huggingface.co/meituan-longcat/LongCat-Video-Avatar-1.5/discussions/4)
- **Popularity:** 896 Hugging Face likes · 2,904 recent downloads · licence on record: mit

### LongCat-Video-Avatar 1.6

**neural-model** · by Meituan LongCat · 13.6B-class (LongCat-Video base) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2026-11 · active

- **What it does:** Audio-driven human video with text and image conditioning plus continuation, tuned for stable generation beyond 10 minutes, more natural lips and faster inference. The earlier 1.5 version has Q4 GGUF files of about 12 GB; the repo added a low-VRAM single-RTX-4090 path.
- **Good at:** Very long, identity-stable talking video.
- **Weak at:** Full model needs a 24 GB-class card without quantization; the GGUF route is community-made; 1.6 GGUFs not yet checked.
- **What people say:** Base LongCat-Video threads show the team testing on 80 GB and suggesting 48 GB tricks; Kijai was building a ComfyUI path that ran on a 4090.
- **Links:** [Hugging Face](https://huggingface.co/meituan-longcat/LongCat-Video-Avatar-1.6) · [Repo](https://github.com/meituan-longcat/LongCat-Video)
- **Family** (as declared on Hugging Face): quantized from [LongCat-Video](../generation-video-music-sound/text-to-video.md#longcat-video)
- **Discussion:** [1](https://github.com/meituan-longcat/LongCat-Video/issues/20)
- **Popularity:** 9,841 GitHub stars · 370 Hugging Face likes · 8,345 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/meituan-longcat/LongCat-Video/issues/120)

### MultiTalk

**neural-model** · by MeiGen-AI · 14B (Wan2.1 base) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-06 · maintained

- **What it does:** Audio-driven conversational video for one or several people, using a label rotary embedding to bind each audio stream to the right person; also cartoons and singing, up to about 15 seconds at 480p or 720p. Footprint is an estimate for community quantized or WanGP builds.
- **Good at:** Multi-person talking scenes where each person has their own voice.
- **Weak at:** 15-second limit; first release asked for about 48 GB; users want a Wan 2.2 version.
- **What people say:** The authors first said 48 GB then promised a 24 GB version; community ports (Wan2GP low-VRAM VACE MultiTalk) are how most people run it.
- **Links:** [Hugging Face](https://huggingface.co/MeiGen-AI/MeiGen-MultiTalk) · [Repo](https://github.com/MeiGen-AI/MultiTalk) · [Paper](https://arxiv.org/abs/2505.22647) · [Home](https://meigen-ai.github.io/multi-talk)
- **Discussion:** [1](https://github.com/MeiGen-AI/MultiTalk/issues/7) · [2](https://github.com/MeiGen-AI/MultiTalk/issues/86)
- **Popularity:** 3,047 GitHub stars · 198 Hugging Face likes · 1,343 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We propose a novel framework, MultiTalk, for audio-driven multi-person conversational video generation.” [source](https://huggingface.co/MeiGen-AI/MeiGen-MultiTalk)
- **Discussions that name it:** [1](https://github.com/MeiGen-AI/MultiTalk/issues/39) · [2](https://github.com/MeiGen-AI/MultiTalk/issues/68) · [3](https://github.com/MeiGen-AI/MultiTalk/issues/125)

### StableAvatar

**neural-model** · by academic (Francis-Rings) · 1.3B (Wan2.1-1.3B based) params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-08 · maintained

- **What it does:** Audio-driven avatar video of effectively infinite length from a reference image plus audio, without post-processing, at 512x512, 480x832 or 832x480. Sequential CPU offload brings GPU use to about 3 GB at a large speed cost.
- **Good at:** Small model that runs on modest GPUs and keeps identity over long clips.
- **Weak at:** VAE decode of very long runs eats memory; noisy background music hurts lip sync (separate the vocals first); output has no audio track until you mux it back with ffmpeg.
- **What people say:** One user on an RTX 5090 reported 88 minutes for 50 steps and out-of-memory at VAE decode, far from the paper's numbers; the author pointed to the GPU memory mode setting.
- **Links:** [Hugging Face](https://huggingface.co/FrancisRing/StableAvatar) · [Repo](https://github.com/Francis-Rings/StableAvatar) · [Paper](https://arxiv.org/abs/2508.08248) · [Home](https://francis-rings.github.io/StableAvatar)
- **Family** (as declared on Hugging Face): quantized from [Wan-AI/Wan2.1-T2V-14B](https://huggingface.co/Wan-AI/Wan2.1-T2V-14B)
- **Discussion:** [1](https://github.com/Francis-Rings/StableAvatar/issues/6) · [2](https://github.com/Francis-Rings/StableAvatar/issues/17)
- **Popularity:** 1,275 GitHub stars · 80 Hugging Face likes · 221 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Conditioned on a reference image and audio, StableAvatar integrates tailored training and inference modules to enable infinite-length video generation.” [source](https://huggingface.co/FrancisRing/StableAvatar)
- **Discussions that name it:** [1](https://github.com/Francis-Rings/StableAvatar/issues/50) · [2](https://github.com/Francis-Rings/StableAvatar/issues/54) · [3](https://github.com/Francis-Rings/StableAvatar/issues/31) · [4](https://github.com/Francis-Rings/StableAvatar/issues/63) · [5](https://github.com/Francis-Rings/StableAvatar/issues/33)

### Wan 2.2 S2V 14B (GGUF Q4)

**neural-model** · by Alibaba Wan-AI · 14B params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** Audio-driven video from image plus speech.
- **Good at:** Expressive cinematic characters.
- **Weak at:** Slow.
- **What people say:** Users share workflows built around the GGUF loaders, including one that sets the video length from the audio length.
- **Links:** [Hugging Face](https://huggingface.co/QuantStack/Wan2.2-S2V-14B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Wan2.2-S2V-14B](../generation-video-music-sound/talking-head-video.md#wan22-s2v-14b)
- **Discussion:** [1](https://huggingface.co/QuantStack/Wan2.2-S2V-14B-GGUF/discussions/2)
- **Popularity:** 89 Hugging Face likes · 87,495 recent downloads · licence on record: apache-2.0

### Wan2.2-S2V-14B

**neural-model** · by Alibaba (Wan-AI) · 14B (metadata lists 16B) params · needs about 14 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** First-party audio-driven cinematic video: reference image, audio clip and optional prompt, with an optional pose video to drive motion; 480p and 720p. The official single-GPU recipe needs 80 GB, but Q4 GGUF builds are 13-14 GB.
- **Good at:** Cinematic framing and body motion beyond a static talking head.
- **Weak at:** Tight on 16 GB even quantized; reports of repeated extension washing the colours out and of a mosaic banner at the bottom of some outputs.
- **What people say:** Users of the extend feature report each continuation making the picture whiter; others note long generation times.
- **Links:** [Hugging Face](https://huggingface.co/Wan-AI/Wan2.2-S2V-14B) · [Repo](https://github.com/Wan-Video/Wan2.2) · [Paper](https://arxiv.org/abs/2508.18621) · [Home](https://humanaigc.github.io/wan-s2v-webpage)
- **Family** (as declared on Hugging Face): others here built on it: [Wan 2.2 S2V 14B (GGUF Q4)](../generation-video-music-sound/speech-to-video-full-body-avatars.md#wan-22-s2v-14b-gguf-q4)
- **Discussion:** [1](https://github.com/Wan-Video/Wan2.2/issues/206) · [2](https://github.com/Wan-Video/Wan2.2/issues/216) · [3](https://github.com/Wan-Video/Wan2.2/issues/319)
- **Popularity:** 19,133 GitHub stars · 511 Hugging Face likes · 54,626 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This repository features the Wan2.2-S2V-14B model, designed for audio-driven cinematic video generation.” [source](https://huggingface.co/Wan-AI/Wan2.2-S2V-14B)
- **Discussions that name it:** [1](https://github.com/Wan-Video/Wan2.2/issues/161) · [2](https://github.com/Wan-Video/Wan2.2/issues/111)

### Wan2GP (WanGP)

**tool-app** · by community (deepbeepmeep) · memory need unknown · runs on nvidia · licence: not clearly stated (GitHub shows no SPDX licence) · released 2025 · active

- **What it does:** A Gradio app focused on running Wan-family video models on low-VRAM GPUs, with integrations for InfiniteTalk, MultiTalk and VACE.
- **Good at:** Getting 14B video and avatar models onto 8-16 GB cards without building ComfyUI graphs.
- **Weak at:** Licence is unclear; tracks upstream quickly so behaviour changes often.
- **What people say:** Named by InfiniteTalk's README and in MultiTalk's tracker as the low-VRAM route.
- **Links:** [Repo](https://github.com/deepbeepmeep/Wan2GP)
- **Discussion:** [1](https://github.com/MeiGen-AI/MultiTalk/issues/86)
- **Popularity:** 12,500 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49255492) · [2](https://news.ycombinator.com/item?id=44931082) · [3](https://github.com/deepbeepmeep/WanGP/issues/743)

### FantasyTalking

**neural-model** · by Alibaba AMAP CV Lab · audio modules on Wan2.1-I2V-14B-720P params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-04 · stale

- **What it does:** Realistic talking-portrait video from one image and audio, steerable by a text prompt for gestures and style. The card lists about 5 GB of GPU memory with zero persistent parameters (very slow) and 20 GB at a medium setting.
- **Good at:** Prompt-steered portrait animation.
- **Weak at:** Slow in low-memory mode; needs lots of system RAM; out-of-memory reports even on 24-32 GB cards.
- **What people say:** An RTX 5090 owner could not run it with minimum settings and switched to Kijai's ComfyUI implementation.
- **Links:** [Hugging Face](https://huggingface.co/acvlab/FantasyTalking) · [Repo](https://github.com/Fantasy-AMAP/fantasy-talking) · [Paper](https://arxiv.org/abs/2504.04842) · [Home](https://fantasy-amap.github.io/fantasy-talking/)
- **Family** (as declared on Hugging Face): fine-tuned from [Wan-AI/Wan2.1-I2V-14B-720P](https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-720P)
- **Discussion:** [1](https://github.com/Fantasy-AMAP/fantasy-talking/issues/17)
- **Popularity:** 1,630 GitHub stars · 42 Hugging Face likes · licence on record: apache-2.0

### OmniAvatar

**neural-model** · by academic (Omni-Avatar) · 14B (Wan2.1-T2V-14B LoRA) and a 1.3B variant params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-06 · stale

- **What it does:** Efficient audio-driven avatar video with adaptive body animation from a prompt, reference image and audio. The card lists about 36 GB unrestricted, 21 GB with partial offload and about 8 GB with full offload on an A800.
- **Good at:** Body motion with prompt control and a 1.3B option for lower memory.
- **Weak at:** 480p only; coherence versus error accumulation trade-off in the overlap setting; RTX 50-series compatibility was an open issue; last repo push August 2025.
- **What people say:** Threads cover the 1.3B model's output quality and RTX 50xx support.
- **Links:** [Hugging Face](https://huggingface.co/OmniAvatar/OmniAvatar-14B) · [Repo](https://github.com/Omni-Avatar/OmniAvatar) · [Paper](https://arxiv.org/abs/2506.18866) · [Home](https://omni-avatar.github.io)
- **Family** (as declared on Hugging Face): fine-tuned from [Wan-AI/Wan2.1-T2V-14B](https://huggingface.co/Wan-AI/Wan2.1-T2V-14B)
- **Discussion:** [1](https://github.com/Omni-Avatar/OmniAvatar/issues/19) · [2](https://github.com/Omni-Avatar/OmniAvatar/issues/23)
- **Popularity:** 1,876 GitHub stars · 114 Hugging Face likes · 396 recent downloads · licence on record: apache-2.0

## Where to watch

- MeiGen-AI (InfiniteTalk, MultiTalk) and meituan-longcat on GitHub
- Kijai WanVideoWrapper and Wan2GP release notes
- r/StableDiffusion for talking-avatar comparisons
- Skywork SkyReels V3 audio-to-video (19B, left out here as too large)
