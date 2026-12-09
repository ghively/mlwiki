# Subject and identity-preserving video generation

*Family: [Generation: video, music & sound](README.md) · 7 entries · maturity: moving-fast · researched 2026-12-02*

Generates new video of a specific person, character or object given one or a few reference images, keeping the identity consistent without per-subject fine-tuning.

**Uses:** Put the same person into new scenes from a single face photo; Product or character consistency across shots; Multi-subject scenes from several reference images

## State of play

Adapter-style methods on top of Wan 2.1 14B dominate: Stand-In adds only about 153M parameters for face identity, Phantom and MAGREF take multiple reference images, Lynx and BindWeave (ByteDance) add identity adapters or a multimodal language model front end. ConsisID is the older CogVideoX-based option that actually has a documented low-memory mode (about 5 GB with offloading, slowly). VACE's reference-to-video mode (see the editing category) covers the same ground inside a general model. The official VRAM numbers are for 40 GB cards, so 16 GB use relies on community GGUF or fp8 builds. Face similarity drifts with side views and long prompts matter.

## What's still missing

No open identity-video model with a first-party sub-16 GB build; all depend on community quantization. Wan 2.2 versions of Stand-In and Phantom are still pending.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BindWeave](#bindweave) | neural-model | 11 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Lynx](#lynx) | neural-model | ? | ? | nvidia | Apache-2.0 | maintained |
| [Phantom-Wan 1.3B](#phantom-wan-13b) | neural-model | 8 GB | ≤16 GB | nvidia, apple | Apache-2.0 | maintained |
| [Phantom-Wan 14B (GGUF builds)](#phantom-wan-14b-gguf-builds) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Stand-In](#stand-in) | neural-model | 14 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [ConsisID](#consisid) | neural-model | 5 GB | ≤16 GB | nvidia | Apache-2.0 code; CogVideoX licence applies to the base transformer | stale |
| [MAGREF](#magref) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 (GGUF repack); original card has no licence tag | stale |

## Entries

### BindWeave

**neural-model** · by ByteDance and USTC · 14B-class (MLLM plus Wan2.1 DiT) params · needs about 11 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-11 · maintained

- **What it does:** Subject-consistent video for single or multiple subjects, using a multimodal language model to parse the prompt and ground each entity before conditioning the video model. Q4_K_M GGUF is about 10.9 GB.
- **Good at:** Complex prompts with several named subjects.
- **Weak at:** Extra moving parts (language model plus DiT) and thin community use.
- **What people say:** Users note that the release included model checkpoints without inference code and ask for the training data input format, which they say differs from the OpenS2V fields.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance/BindWeave) · [Repo](https://github.com/bytedance/BindWeave)
- **Discussion:** [1](https://github.com/bytedance/BindWeave/issues/2) · [2](https://github.com/bytedance/BindWeave/issues/8)
- **Popularity:** 343 GitHub stars · 91 Hugging Face likes · 755 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “BindWeave is a unified subject-consistent video generation framework for single- and multi-subject prompts, built on an MLLM-DiT architecture that couples a pretrained multimodal large language model with a diffusion transformer.” “It achieves cross-modal integration via entity grounding and representation alignment, leveraging the MLLM to parse complex prompts and produce subject-aware hidden states that condition the DiT for high-fidelity generation.” [source](https://huggingface.co/ByteDance/BindWeave)

### Lynx

**neural-model** · by ByteDance Intelligent Creation · ID and reference adapters on Wan2.1-T2V-14B; Lite variant is smaller params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-09 · maintained

- **What it does:** High-fidelity personalised video from a single image using lightweight ID and reference adapters. Full and Lite variants; Lite drops the reference adapter and targets 24 fps 121-frame output.
- **Good at:** Identity fidelity and spatial detail.
- **Weak at:** Memory needs not documented; no GGUF builds found.
- **Research note (no link, unverified):** Around 140 likes.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance/lynx) · [Repo](https://github.com/bytedance/lynx) · [Paper](https://arxiv.org/abs/2509.15496)
- **Family** (as declared on Hugging Face): fine-tuned from [Wan-AI/Wan2.1-T2V-14B](https://huggingface.co/Wan-AI/Wan2.1-T2V-14B)
- **Popularity:** 341 GitHub stars · 141 Hugging Face likes · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Built on a Diffusion Transformer (DiT) foundation model with lightweight ID-adapters and Ref-adapters for identity preservation and spatial detail enhancement.” [source](https://huggingface.co/ByteDance/lynx)
- **Discussions that name it:** [1](https://github.com/bytedance/lynx/issues/4) · [2](https://github.com/bytedance/lynx/issues/8)

### Phantom-Wan 1.3B

**neural-model** · by ByteDance · 1.3B params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** Subject-consistent video from one to four reference images plus a prompt on a Wan 2.1 1.3B base, at 480p. An MLX port exists. Footprint follows the base Wan 1.3B size.
- **Good at:** Multi-subject references on a small model.
- **Weak at:** Quality below the 14B model; prompts must describe the reference images accurately; horizontal videos preferred.
- **What people say:** One user runs the 1.3B model well on a 48 GB L40 but cannot fit the 14B; maintainers point to GGUF builds.
- **Links:** [Hugging Face](https://huggingface.co/mlx-community/Phantom-Wan-1.3B) · [Repo](https://github.com/Phantom-video/Phantom) · [Paper](https://arxiv.org/abs/2502.11079)
- **Family** (as declared on Hugging Face): fine-tuned from [bytedance-research/Phantom](https://huggingface.co/bytedance-research/Phantom)
- **Discussion:** [1](https://github.com/Phantom-video/Phantom/issues/35)
- **Popularity:** 1,537 GitHub stars · 80 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/Phantom-video/Phantom/issues/11) · [2](https://github.com/Phantom-video/Phantom/issues/19) · [3](https://github.com/Phantom-video/Phantom/issues/26)

### Phantom-Wan 14B (GGUF builds)

**neural-model** · by ByteDance; GGUF by QuantStack · 14B params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** The larger Phantom model supporting 480p and 720p. Official runs OOM even on an 80 GB card with some settings; unofficial fp16 and GGUF builds are the route to single consumer GPUs (footprint estimated from 14B Q4 file sizes).
- **Good at:** Strong multi-reference consistency.
- **Weak at:** Trained on 480p; 720p may be unstable; official memory use is high.
- **What people say:** Users report the official 14B going out of memory on an H800 80 GB with offload enabled.
- **Links:** [Hugging Face](https://huggingface.co/QuantStack/Phantom_Wan_14B_FusionX-GGUF) · [Repo](https://github.com/Phantom-video/Phantom)
- **Family** (as declared on Hugging Face): quantized from [vrgamedevgirl84/Wan14BT2VFusioniX](https://huggingface.co/vrgamedevgirl84/Wan14BT2VFusioniX)
- **Discussion:** [1](https://github.com/Phantom-video/Phantom/issues/19) · [2](https://github.com/Phantom-video/Phantom/issues/41)
- **Popularity:** 1,537 GitHub stars · 36 Hugging Face likes · 3,160 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/Phantom-video/Phantom/issues/11)

### Stand-In

**neural-model** · by WeChatCV (Tencent) · about 153M adapter on Wan2.1-T2V-14B params · needs about 14 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** Plug-in identity control: give a face image and a prompt and the Wan 2.1 14B text-to-video model keeps that identity. Also used for face swap, non-human subjects and pose-guided generation with VACE. Footprint is an estimate for an fp8-quantized 14B base; the authors measure about 39 GB peak unquantized.
- **Good at:** Light adapter with almost no extra memory over the base model; frontal, medium-to-close-up shots.
- **Weak at:** Needs a clear frontal face image; no Wan 2.2 version yet; training code unreleased; community wrapper differs from the official one.
- **What people say:** In the VRAM thread the authors say peak is about 39 GB versus 38 GB for the base model at 480p and 81 frames; users ask for ComfyUI nodes, which the team later provided as a preprocessor.
- **Links:** [Hugging Face](https://huggingface.co/BowenXue/Stand-In) · [Repo](https://github.com/WeChatCV/Stand-In) · [Paper](https://arxiv.org/abs/2508.07901) · [Home](https://www.stand-in.tech)
- **Family** (as declared on Hugging Face): fine-tuned from [Wan-AI/Wan2.1-T2V-14B](https://huggingface.co/Wan-AI/Wan2.1-T2V-14B)
- **Discussion:** [1](https://github.com/WeChatCV/Stand-In/issues/1) · [2](https://github.com/WeChatCV/Stand-In/issues/2)
- **Popularity:** 797 GitHub stars · 81 Hugging Face likes · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/WeChatCV/Stand-In/issues/4) · [2](https://github.com/WeChatCV/Stand-In/issues/28) · [3](https://github.com/WeChatCV/Stand-In/issues/52)

### ConsisID

**neural-model** · by Peking University (PKU-YuanGroup) · about 6B (CogVideoX-5B based) params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 code; CogVideoX licence applies to the base transformer · released 2024-11 · stale

- **What it does:** Tuning-free identity-preserving text-to-video from a face image, using frequency decomposition so facial detail survives. Supported in diffusers, with community ComfyUI nodes.
- **Good at:** Identity consistency from one photo on a small base model with real memory-saving modes.
- **Weak at:** Needs long detailed prompts and a clearly visible face; 44 GB by default for 720x480 49 frames, about 5 GB only with offloading and VAE tiling (slow, possibly lower quality); only a preview checkpoint and part of the data released.
- **What people say:** The README admits it is not possible on consumer GPUs without offloading. Issues are mostly about training from scratch and an out-of-CPU-memory error in the Gradio demo.
- **Links:** [Hugging Face](https://huggingface.co/BestWishYsh/ConsisID-preview) · [Repo](https://github.com/PKU-YuanGroup/ConsisID) · [Paper](https://arxiv.org/abs/2411.17440) · [Home](https://pku-yuangroup.github.io/ConsisID)
- **Family** (as declared on Hugging Face): fine-tuned from [CogVideoX-2B / 5B](../generation-video-music-sound/text-to-video.md#cogvideox-2b--5b)
- **Discussion:** [1](https://github.com/PKU-YuanGroup/ConsisID/issues/19) · [2](https://github.com/PKU-YuanGroup/ConsisID/issues/46)
- **Popularity:** 866 GitHub stars · 27 Hugging Face likes · 145 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/PKU-YuanGroup/ConsisID/issues/22) · [2](https://github.com/PKU-YuanGroup/ConsisID/issues/47) · [3](https://github.com/PKU-YuanGroup/ConsisID/issues/17) · [4](https://github.com/PKU-YuanGroup/ConsisID/issues/8)

### MAGREF

**neural-model** · by academic (MAGREF-Video) · 14B (Wan2.1 I2V base) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (GGUF repack); original card has no licence tag · released 2025-06 · stale

- **What it does:** Masked-guidance multi-reference video generation on Wan 2.1 I2V 14B, with a GGUF build by QuantStack. Footprint estimated from 14B Q4 sizes.
- **Good at:** Several references of people and objects in one clip.
- **Weak at:** Little documentation or community.
- **Research note (no link, unverified):** Very low download counts.
- **Links:** [Hugging Face](https://huggingface.co/MAGREF-Video/MAGREF)
- **Popularity:** 14 Hugging Face likes · 685 recent downloads

## Where to watch

- ByteDance on Hugging Face and GitHub (Phantom, Lynx, BindWeave, HuMo)
- WeChatCV/Stand-In and its ComfyUI preprocessor
- QuantStack and vantagewithai GGUF uploads
- r/StableDiffusion identity-video threads
