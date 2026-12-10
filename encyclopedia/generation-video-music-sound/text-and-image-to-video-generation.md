# Text and image to video generation

*Family: [Generation: video, music & sound](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-02*

Generates short video clips from a text prompt or a still image.

**Uses:** short clips and b-roll; animating illustrations; storyboards; LoRA-styled animation

## State of play

Open video models now run on consumer cards: Wan 2.1 1.3B and Wan 2.2 TI2V-5B are the practical 8 GB choices, LTX-Video is the fast option, and the 13B-19B models (Wan 2.2 A14B, LTX-2) only fit 16 GB through GGUF or fp8 quantization and offload. Guides stress system RAM (24-32 GB) as much as VRAM when offloading. Older models like CogVideoX, Mochi and Pyramid Flow are mostly superseded. Clips remain a few seconds long at modest resolution. Second pass: added from Hub model cards and vendor-neutral guides.

## What's still missing

Long, coherent clips and fine audio sync under 8 GB; few open models below 2B.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AnimateDiff (motion adapter v1.5.3)](#animatediff-motion-adapter-v153) | neural-model | 6 GB | ≤16 GB | nvidia, amd, apple | No licence tag on the HF repo (repo licence is Apache-2.0 per project page; verify) | maintained |
| [LTX-2 (19B audio-video, GGUF/fp8 builds)](#ltx-2-19b-audio-video-gguffp8-builds) | neural-model | 16 GB | ≤16 GB | nvidia | LTX community licence (HF tag 'other') | active |
| [LTX-Video (2B original line)](#ltx-video-2b-original-line) | neural-model | 8 GB | ≤16 GB | nvidia, amd, apple | LTX Video community licence (HF tag 'other') | maintained |
| [Wan 2.1 T2V-1.3B](#wan-21-t2v-13b) | neural-model | 8 GB | ≤16 GB | nvidia, amd | Apache-2.0 | maintained |
| [Wan 2.2 T2V-A14B / I2V-A14B (quantized GGUF or fp8)](#wan-22-t2v-a14b--i2v-a14b-quantized-gguf-or-fp8) | neural-model | 12 GB | ≤16 GB | nvidia, amd | Apache-2.0 | active |
| [Wan 2.2 TI2V-5B](#wan-22-ti2v-5b) | neural-model | 8 GB | ≤16 GB | nvidia, amd | Apache-2.0 | active |
| [CogVideoX-2B](#cogvideox-2b) | neural-model | 12 GB | ≤16 GB | nvidia, amd | Apache-2.0 | stale |
| [CogVideoX-5B (and I2V)](#cogvideox-5b-and-i2v) | neural-model | 16 GB | ≤16 GB | nvidia | CogVideoX licence (HF tag 'other'; read the model licence for commercial use) | superseded |
| [LTX-Video 0.9.8 13B distilled](#ltx-video-098-13b-distilled) | neural-model | 14 GB | ≤16 GB | nvidia | LTX Video community licence (HF tag 'other') | superseded |
| [Mochi 1 (preview)](#mochi-1-preview) | neural-model | 16 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [Pyramid Flow (miniflux)](#pyramid-flow-miniflux) | neural-model | 10 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [Stable Video Diffusion (img2vid-xt)](#stable-video-diffusion-img2vid-xt) | neural-model | 8 GB | ≤16 GB | nvidia, amd, apple | Stability AI licence (HF tag 'other'; originally non-commercial, check current terms) | superseded |

## Entries

### AnimateDiff (motion adapter v1.5.3)

**neural-model** · by Guoyww / CUHK and Shanghai AI Lab · 0.4B adapter params · needs about 6 GB of memory (estimate) · runs on nvidia, amd, apple · licence: No licence tag on the HF repo (repo licence is Apache-2.0 per project page; verify) · released 2023-07 · maintained

- **What it does:** A plug-in motion module that turns any Stable Diffusion 1.5 image model into a short video generator.
- **Good at:** Runs on 6-8 GB cards, works with thousands of SD1.5 checkpoints and LoRAs.
- **Weak at:** Short loops, flicker, SD1.5 resolution.
- **What people say:** Commenters treat AnimateDiff as an early, accessible step in open text-to-video: something you plug together in ComfyUI or diffusers with SD, and the ecosystem is expected to adapt it to newer image models like Flux. One hobbyist director called it a cool start but still too time-consuming to use at home, and others note newer local models like Hunyuan and Wan 2.2 have since made it feel dated. The AnimateDiff-Lightning variant is mentioned as heavily downloaded on HuggingFace.
- **Links:** [Hugging Face](https://huggingface.co/guoyww/animatediff-motion-adapter-v1-5-3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39828994) · [2](https://news.ycombinator.com/item?id=41256850) · [3](https://news.ycombinator.com/item?id=40696354) · [4](https://news.ycombinator.com/item?id=45433152) · [5](https://news.ycombinator.com/item?id=42368898)
- **Popularity:** 11 Hugging Face likes · 18,378 recent downloads

### LTX-2 (19B audio-video, GGUF/fp8 builds)

**neural-model** · by Lightricks · 19B params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: LTX community licence (HF tag 'other') · released 2026-01 · active

- **What it does:** A joint text/image-to-video-and-audio model that generates synchronized sound with the picture; only fits 16 GB via aggressive quantization and offload.
- **Good at:** Native audio plus video from one prompt, camera-control LoRAs.
- **Weak at:** Heavy for 16 GB; a guide calls the 22B LTX-2.3 point release unlikely to fit 8 GB.
- **What people say:** Guides treat LTX-2.x as the current leading open local video family, but one notes its size makes 8 GB unrealistic.
- **Links:** [Hugging Face](https://huggingface.co/Lightricks/LTX-2) · [Paper](https://arxiv.org/abs/2601.03233)
- **Family** (as declared on Hugging Face): superseded by [LTX-2.3](../generation-video-music-sound/text-to-video.md#ltx-23)
- **Discussion:** [1](https://dev.to/jovan_chan_9500711396d4e6/wan-21-22-and-27-for-local-ai-video-generation-which-gpu-can-actually-run-it-2026-guide-12ka) · [2](https://insiderllm.com/guides/local-ai-video-generation/)
- **Popularity:** 1,775 Hugging Face likes · 565,576 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “LTX-2 is a DiT-based audio-video foundation model designed to generate synchronized video and audio within a single model.” [source](https://huggingface.co/Lightricks/LTX-2)

### LTX-Video (2B original line)

**neural-model** · by Lightricks · 1.9B params · needs about 8 GB of memory (estimate) · runs on nvidia, amd, apple · licence: LTX Video community licence (HF tag 'other') · released 2024-11 · maintained

- **What it does:** Real-time-class latent video diffusion; makes short clips quickly on small GPUs, with image-to-video and keyframe conditioning.
- **Good at:** Speed, low VRAM, runs in ComfyUI and diffusers.
- **Weak at:** Quality and prompt adherence below Wan; licence is not OSI open.
- **What people say:** Guides say LTX Video runs on 8 GB-plus cards and is the fast option.
- **Links:** [Hugging Face](https://huggingface.co/Lightricks/LTX-Video)
- **Discussion:** [1](https://dev.to/jovan_chan_9500711396d4e6/wan-21-22-and-27-for-local-ai-video-generation-which-gpu-can-actually-run-it-2026-guide-12ka) · [2](https://insiderllm.com/guides/local-ai-video-generation/)
- **Popularity:** 2,427 Hugging Face likes · 1,559,453 recent downloads · licence on record: other

### Wan 2.1 T2V-1.3B

**neural-model** · by Wan-AI (Alibaba) · 1.4B params · needs about 8 GB of memory (estimate) · runs on nvidia, amd · licence: Apache-2.0 · released 2025-02 · maintained

- **What it does:** The small Wan 2.1 text-to-video model; makes short 480p clips and is the usual starting point for 8 GB GPUs.
- **Good at:** Low VRAM, short 480p clips, large LoRA and ComfyUI ecosystem.
- **Weak at:** Low resolution, limited motion and prompt detail versus the 14B sibling.
- **What people say:** One guide says the checkpoint needs about 8 GB VRAM with no tricks and takes several minutes per 5-second 480p clip on an RTX 4060 8GB.
- **Links:** [Hugging Face](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B)
- **Family** (as declared on Hugging Face): others here built on it: [StereoPilot](../generation-video-music-sound/2d-to-stereo-3d-video.md#stereopilot), [CLEAR (mask-free video subtitle removal)](../generation-video-music-sound/video-editing-inpainting-and-camera-re-direction.md#clear-mask-free-video-subtitle-removal)
- **Discussion:** [1](https://dev.to/jovan_chan_9500711396d4e6/wan-21-22-and-27-for-local-ai-video-generation-which-gpu-can-actually-run-it-2026-guide-12ka)
- **Popularity:** 697 Hugging Face likes · 88,743 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We propose a novel 3D causal VAE architecture, termed Wan-VAE specifically designed for video generation.” “Wan2.1 is designed using the Flow Matching framework within the paradigm of mainstream Diffusion Transformers.” [source](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This repository hosts our T2V-1.3B model, a versatile solution for video generation that is compatible with nearly all consumer-grade GPUs.” [source](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B)

### Wan 2.2 T2V-A14B / I2V-A14B (quantized GGUF or fp8)

**neural-model** · by Wan-AI (Alibaba) · 14B (mixture of two experts) params · needs about 12 GB of memory (estimate) · runs on nvidia, amd · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** The larger Wan 2.2 mixture-of-experts video model; only fits 16 GB or less with community GGUF or fp8 quantization and heavy offloading.
- **Good at:** Best motion and detail of the Wan open line when it does fit.
- **Weak at:** Borderline on 16 GB, slow, needs lots of system RAM.
- **What people say:** Guides say the 14B class needs far more memory than the 5B and is the quality tier for 16-24 GB cards.
- **Links:** [Hugging Face](https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B)
- **Family** (as declared on Hugging Face): others here built on it: [Wan2.2 T2V/I2V A14B (Q8_0 GGUF, two experts)](../runtimes-tooling-serving/local-diffusion-and-video-generation-runtimes-and-offload-stable-diffu.md#wan22-t2vi2v-a14b-q8_0-gguf-two-experts), [Wan2.2 VACE-Fun A14B](../generation-video-music-sound/video-editing-inpainting-and-camera-re-direction.md#wan22-vace-fun-a14b)
- **Discussion:** [1](https://dev.to/jovan_chan_9500711396d4e6/wan-21-22-and-27-for-local-ai-video-generation-which-gpu-can-actually-run-it-2026-guide-12ka) · [2](https://insiderllm.com/guides/local-ai-video-generation/)
- **Popularity:** 649 Hugging Face likes · 7,537 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44731318) · [2](https://news.ycombinator.com/item?id=44717051)

### Wan 2.2 TI2V-5B

**neural-model** · by Wan-AI (Alibaba) · 5B params · needs about 8 GB of memory (estimate) · runs on nvidia, amd · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** A 5B text-and-image-to-video model in one checkpoint; a compact high-compression VAE makes 720p clips feasible on consumer cards.
- **Good at:** One model for text and image prompts, runs on 8 GB with offloading, permissive licence.
- **Weak at:** Needs 24-32 GB of system RAM when offloading; slow on small cards.
- **What people say:** A June 2026 guide recommends it as the pick for low-end hardware once ComfyUI offloading is on, with at least 24 GB system RAM.
- **Links:** [Hugging Face](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B) · [Paper](https://arxiv.org/abs/2503.20314)
- **Family** (as declared on Hugging Face): others here built on it: [Matrix-Game 3.0 / 4.0](../generation-video-music-sound/real-time-streaming-video-generation.md#matrix-game-30--40), [Wan2.2-Fun Control (5B and A14B)](../generation-video-music-sound/character-and-pose-driven-animation.md#wan22-fun-control-5b-and-a14b)
- **Discussion:** [1](https://dev.to/jovan_chan_9500711396d4e6/wan-21-22-and-27-for-local-ai-video-generation-which-gpu-can-actually-run-it-2026-guide-12ka) · [2](https://localaimaster.com/blog/local-text-to-video-low-vram)
- **Popularity:** 1,099 Hugging Face likes · 19,855 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Wan2.2 introduces Mixture-of-Experts (MoE) architecture into the video generation diffusion model.” “In Wan2.2, the A14B model series adopts a two-expert design tailored to the denoising process of diffusion models: a high-noise expert for the early stages, focusing on overall layout; and a low-noise expert for the later stages, refining video details.” [source](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model supports both text-to-video and image-to-video generation at 720P resolution with 24fps and can also run on consumer-grade graphics cards like 4090.” “This model supports both text-to-video and image-to-video generation at 720P resolution with 24fps and can runs on single consumer-grade GPU such as the 4090.” “This repository supports the Wan2.2-TI2V-5B Text-Image-to-Video model and can support video generation at 720P resolutions.” [source](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44731318) · [2](https://news.ycombinator.com/item?id=47896750)

### CogVideoX-2B

**neural-model** · by Zhipu AI / THUDM (now zai-org) · 2B params · needs about 12 GB of memory (estimate) · runs on nvidia, amd · licence: Apache-2.0 · released 2024-08 · stale

- **What it does:** Early open text-to-video diffusion transformer producing short low-fps clips.
- **Good at:** Small, diffusers-native, easy to fine-tune.
- **Weak at:** Older and lower quality than Wan and LTX; superseded.
- **What people say:** A guide lists the 2B as running in about 12 GB with headroom, so it does not reach 8 GB cards.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/CogVideoX-2b) · [Paper](https://arxiv.org/abs/2408.06072)
- **Discussion:** [1](https://localaimaster.com/blog/local-text-to-video-low-vram)
- **Popularity:** 383 Hugging Face likes · 13,865 recent downloads · licence on record: apache-2.0

### CogVideoX-5B (and I2V)

**neural-model** · by Zhipu AI / THUDM (now zai-org) · 5.6B params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: CogVideoX licence (HF tag 'other'; read the model licence for commercial use) · released 2024-08 · superseded

- **What it does:** Bigger CogVideoX with better quality; runs on 16 GB with offload and 8-bit tricks.
- **Good at:** Fine-tuning ecosystem, image-to-video variant.
- **Weak at:** Superseded by Wan 2.x; licence is not plain Apache.
- **What people say:** Mostly mentioned in guides as the older option next to Wan.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/CogVideoX-5b)
- **Family** (as declared on Hugging Face): others here built on it: [ConsisID](../generation-video-music-sound/subject-and-identity-preserving-video-generation.md#consisid)
- **Discussion:** [1](https://insiderllm.com/guides/local-ai-video-generation/)
- **Popularity:** 709 Hugging Face likes · 6,341 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42368898)

### LTX-Video 0.9.8 13B distilled

**neural-model** · by Lightricks · 13B params · needs about 14 GB of memory (estimate) · runs on nvidia · licence: LTX Video community licence (HF tag 'other') · released 2025-07 · superseded

- **What it does:** A 13B distilled LTX model that makes video in a few steps; quantized builds target 16 GB cards.
- **Good at:** Few-step generation, good quality for the speed.
- **Weak at:** Borderline on 16 GB without fp8; superseded by LTX-2.
- **What people say:** Quantized community builds are the way it is run on consumer cards.
- **Links:** [Hugging Face](https://huggingface.co/Lightricks/LTX-Video-0.9.8-13B-distilled)
- **Discussion:** [1](https://insiderllm.com/guides/local-ai-video-generation/)
- **Popularity:** 43 Hugging Face likes · 2,953 recent downloads · licence on record: other
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model works on resolutions that are divisible by 32 and number of frames that are divisible by 8 + 1 (e.g. 257).” [source](https://huggingface.co/Lightricks/LTX-Video-0.9.8-13B-distilled)

### Mochi 1 (preview)

**neural-model** · by Genmo · 10B params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-10 · stale

- **What it does:** A 10B text-to-video diffusion model with fluid motion; community fp8 and GGUF builds squeeze it near 16 GB.
- **Good at:** Natural motion, permissive licence.
- **Weak at:** Large, 480p, slow, overtaken by Wan and LTX.
- **What people say:** Mentioned as a historical option; runs on 16 GB only with quantization.
- **Links:** [Hugging Face](https://huggingface.co/genmo/mochi-1-preview)
- **Discussion:** [1](https://insiderllm.com/guides/local-ai-video-generation/)
- **Popularity:** 1,377 Hugging Face likes · 68,672 recent downloads · licence on record: apache-2.0

### Pyramid Flow (miniflux)

**neural-model** · by Rain1011 / PKU and Kuaishou researchers · 2B params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-10 · stale

- **What it does:** Autoregressive pyramidal flow-matching video model that generates up to about 10 seconds with image-to-video.
- **Good at:** Efficient training and long clips for its size.
- **Weak at:** Older, lower fidelity than Wan.
- **What people say:** One commenter, frustrated by the lack of open video diffusion transformers that run locally, calls Pyramid Flow one of a few options worth trying, alongside Mochi 1 and LTX Video.
- **Links:** [Hugging Face](https://huggingface.co/rain1011/pyramid-flow-miniflux) · [Paper](https://arxiv.org/abs/2410.05954)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42253334)
- **Popularity:** 178 Hugging Face likes · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This is the model repository for Pyramid Flow, a training-efficient Autoregressive Video Generation method based on Flow Matching.” [source](https://huggingface.co/rain1011/pyramid-flow-miniflux)

### Stable Video Diffusion (img2vid-xt)

**neural-model** · by Stability AI · 1.5B params · needs about 8 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Stability AI licence (HF tag 'other'; originally non-commercial, check current terms) · released 2023-11 · superseded

- **What it does:** Image-to-video model that animates a still into a 25-frame clip; no text prompt.
- **Good at:** Image animation on 8 GB cards, huge adapter ecosystem (keyframe interpolation, depth, motion).
- **Weak at:** Short clips, no text control, superseded.
- **Research note (no link, unverified):** Still the most downloaded video repo on the Hub, mostly as a base for derived research projects.
- **Links:** [Hugging Face](https://huggingface.co/stabilityai/stable-video-diffusion-img2vid-xt)
- **Popularity:** 3,409 Hugging Face likes · 299,376 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40159780) · [2](https://news.ycombinator.com/item?id=39936108)

## Where to watch

- huggingface.co/Wan-AI
- huggingface.co/Lightricks
- r/StableDiffusion
- ComfyUI
- Kijai ComfyUI wrappers
