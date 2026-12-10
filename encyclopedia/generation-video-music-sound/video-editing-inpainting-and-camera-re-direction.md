# Video editing, inpainting and camera re-direction

*Family: [Generation: video, music & sound](README.md) · 15 entries · maturity: moving-fast · researched 2026-12-02*

Takes an existing video and removes, replaces, extends or restyles parts of it (objects, subtitles, people, the camera path) while keeping the rest of the footage and its motion.

**Uses:** Remove a person, prop or watermark-like object from a clip and fill the hole; Erase burned-in (hardcoded) subtitles from a video; Swap, move or extend a subject with a mask and a text prompt; Re-render a finished clip with a new camera move (pan, zoom, arc); Instruction-style edits such as changing clothing or the scene

## State of play

The centre of gravity moved from single-purpose inpainters (ProPainter, E2FGVI-style flow and transformer models) to diffusion video models fine-tuned for editing. Wan VACE is the general-purpose open workhorse: one model for mask-based edit, reference-to-video, extend and move/swap, with 1.3B and 14B versions and many GGUF builds. Dedicated object-removal models (DiffuEraser, MiniMax-Remover, Netflix VOID, which also removes the physical effects an object caused) are newer and aimed at one job. Hardcoded-subtitle removal is still dominated by the classical-plus-small-network desktop tool video-subtitle-remover; mask-free diffusion approaches like CLEAR exist but are research code. Camera re-direction is the thinnest area: ReCamMaster and CamCloneMaster run on a Wan 1.3B base, while TrajectoryCrafter-style methods that need depth estimation plus a large video model ask for 28 GB or more and were left out here. Common complaints are colour drift when clips are chained, slow generation, and memory use on long clips.

## What's still missing

No small open model for camera re-direction that matches the closed ones: ReCamMaster is a 1.3B re-implementation and depth-based methods like TrajectoryCrafter need 28 GB or more with no quantized release (maintainers said none planned). No open hardcoded-subtitle remover is both mask-free and fast. Instruction editing (Lucy Edit) is non-commercial.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CamCloneMaster](#camclonemaster) | neural-model | 7.5 GB | ≤16 GB | nvidia | not stated on the model card | maintained |
| [ChronoEdit 14B (fp8)](#chronoedit-14b-fp8) | neural-model | 22 GB | 32 GB class | nvidia, amd | see repo | active |
| [CLEAR (mask-free video subtitle removal)](#clear-mask-free-video-subtitle-removal) | neural-model | ? | ? | nvidia | Apache-2.0 tag; card says research use and defers to the Wan2.1 community licence | active |
| [Lucy Edit 1.1 Dev](#lucy-edit-11-dev) | neural-model | 24 GB | 32 GB class | nvidia | Lucy Edit Dev non-commercial licence | active |
| [MiniMax-Remover](#minimax-remover) | neural-model | 2.7 GB | ≤16 GB | nvidia | CC-BY-NC-4.0 (non-commercial) | maintained |
| [OpenCV inpainting (Telea and Navier-Stokes)](#opencv-inpainting-telea-and-navier-stokes) | classical-method | 0.1 GB | ≤16 GB | cpu, mcu, browser | Apache-2.0 (OpenCV) | maintained |
| [ProPainter](#propainter) | neural-model | 7 GB | ≤16 GB | nvidia | NTU S-Lab License 1.0 (non-commercial) | maintained |
| [ReCamMaster](#recammaster) | neural-model | 3.6 GB | ≤16 GB | nvidia | MIT (code); Apache-2.0 on the HF checkpoint | maintained |
| [video-subtitle-remover](#video-subtitle-remover) | tool-app | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [VOID (Video Object and Interaction Deletion)](#void-video-object-and-interaction-deletion) | neural-model | 6 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Wan 2.2 VACE Fun A14B (fp8/GGUF)](#wan-22-vace-fun-a14b-fp8gguf) | neural-model | 22 GB | 32 GB class | nvidia, amd | Apache-2.0 | active |
| [Wan2.1 VACE 1.3B](#wan21-vace-13b) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Wan2.1 VACE 14B (GGUF builds)](#wan21-vace-14b-gguf-builds) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Wan2.2 VACE-Fun A14B](#wan22-vace-fun-a14b) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [DiffuEraser](#diffueraser) | neural-model | 10.6 GB | ≤16 GB | nvidia | Apache-2.0 | stale |

## Entries

### CamCloneMaster

**neural-model** · by Kling AI Research (Kuaishou) · Wan2.1 base plus conditioning params · needs about 7.5 GB of memory (estimate) · runs on nvidia · licence: not stated on the model card · released 2025-10 · maintained

- **What it does:** Copies the camera movement of a reference video onto new generated content, without needing explicit camera parameters.
- **Good at:** Reusing a real camera move (for example a handheld dolly) in a generated clip.
- **Weak at:** Little community documentation; hardware needs not stated.
- **Research note (no link, unverified):** Very little discussion found; mostly known as the sibling of ReCamMaster.
- **Links:** [Hugging Face](https://huggingface.co/KlingTeam/CamCloneMaster-Wan2.1) · [Paper](https://arxiv.org/abs/2506.03140) · [Home](https://camclonemaster.github.io/)
- **Popularity:** 16 Hugging Face likes

### ChronoEdit 14B (fp8)

**neural-model** · by NVIDIA · 14B params · needs about 22 GB of memory (estimate) · runs on nvidia, amd · licence: see repo · released 2025-10 · active

- **What it does:** Image/video editing with temporal reasoning on a Wan 14B base; fp16 32.8 GB so use fp8.
- **Good at:** Physically plausible edits.
- **Weak at:** Licence not verified.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged)
- **Family** (as declared on Hugging Face): fine-tuned from [Wan2.2-Animate 14B](../generation-video-music-sound/image-to-video.md#wan22-animate-14b)
- **Popularity:** 1,053 Hugging Face likes · 11,337,672 recent downloads · licence on record: apache-2.0

### CLEAR (mask-free video subtitle removal)

**neural-model** · by academic (charlesw09) · Wan2.1-T2V-1.3B plus rank-64 LoRA (about 0.77% trainable) params · memory need unknown · runs on nvidia · licence: Apache-2.0 tag; card says research use and defers to the Wan2.1 community licence · released 2026-03 · active

- **What it does:** Removes subtitles end to end in a single diffusion pass without a text detector or mask, trained on Chinese subtitles and said to generalise to other scripts. A CogVideoX variant is also published.
- **Good at:** Mask-free removal; no OCR stage to fail.
- **Weak at:** About 5 seconds per frame; needs Wan2.1 and DiffSynth-Studio set up first; authors test on their own Chinese subtitle set only.
- **Research note (no link, unverified):** Treat as research code.
- **Links:** [Hugging Face](https://huggingface.co/charlesw09/CLEAR-mask-free-video-subtitle-removal)
- **Family** (as declared on Hugging Face): adapter on [Wan2.1 T2V-1.3B](../generation-video-music-sound/text-to-video.md#wan21-t2v-13b)
- **Popularity:** 8 Hugging Face likes · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “CLEAR is a mask-free video subtitle removal framework built on top of Wan2.1.” “It achieves end-to-end inference through a two-stage context-aware adaptive learning design — requiring no external text detection or segmentation modules at inference time.” [source](https://huggingface.co/charlesw09/CLEAR-mask-free-video-subtitle-removal)

### Lucy Edit 1.1 Dev

**neural-model** · by Decart · 5B (Wan2.2 5B architecture) params · needs about 24 GB of memory (estimate) · runs on nvidia · licence: Lucy Edit Dev non-commercial licence · released 2025-11 · active

- **What it does:** Open instruction-guided video editor: type an edit such as changing clothing, replacing a character or swapping the scene and it keeps the original motion and composition. GGUF builds and a ComfyUI node exist.
- **Good at:** Wardrobe, character and scenery changes from plain text, keeping motion.
- **Weak at:** Non-commercial dev licence; edits can drift from the source on complex scenes.
- **Links:** [Hugging Face](https://huggingface.co/decart-ai/Lucy-Edit-1.1-Dev) · [Repo](https://github.com/DecartAI/lucy-edit-comfyui)
- **Popularity:** 818 GitHub stars · 27 Hugging Face likes · 255 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Lucy Edit 1.1 Dev is an open-weight video editing model that performs instruction-guided edits on videos using free-text prompts — it supports a variety of edits, such as clothing & accessory changes, character changes, object insertions, and scene replacements while preserving the motion and composition perfectly.” [source](https://huggingface.co/decart-ai/Lucy-Edit-1.1-Dev)
- **Discussions that name it:** [1](https://github.com/DecartAI/Lucy-Edit-ComfyUI/issues/3) · [2](https://github.com/DecartAI/Lucy-Edit-ComfyUI/issues/6) · [3](https://github.com/DecartAI/Lucy-Edit-ComfyUI/issues/19) · [4](https://github.com/DecartAI/Lucy-Edit-ComfyUI/issues/12)

### MiniMax-Remover

**neural-model** · by academic (Zi et al.) · simplified video DiT (size not stated) params · needs about 2.7 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-4.0 (non-commercial) · released 2025-05 · maintained

- **What it does:** Fast video object remover that needs only 6 steps and no classifier-free guidance after distillation; stresses not regenerating the removed object inside the mask.
- **Good at:** Quick object removal with few sampling steps.
- **Weak at:** Non-commercial licence; hardware needs not documented on the card.
- **What people say:** One thread reports a loader error ('AutoencoderKLWan' is not defined) when running the model in a node-based workflow. A reply says the workflow was not made by the reply's author and points to a Gradio demo instead.
- **Links:** [Hugging Face](https://huggingface.co/zibojia/minimax-remover) · [Repo](https://github.com/zibojia/MiniMax-Remover) · [Paper](https://arxiv.org/abs/2505.24873) · [Home](https://minimax-remover.github.io)
- **Discussion:** [1](https://huggingface.co/zibojia/minimax-remover/discussions/1)
- **Popularity:** 630 GitHub stars · 51 Hugging Face likes · 7 recent downloads · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://github.com/zibojia/MiniMax-Remover/issues/17) · [2](https://github.com/zibojia/MiniMax-Remover/issues/47) · [3](https://github.com/zibojia/MiniMax-Remover/issues/32) · [4](https://github.com/zibojia/MiniMax-Remover/issues/18) · [5](https://github.com/zibojia/MiniMax-Remover/issues/33)

### OpenCV inpainting (Telea and Navier-Stokes)

**classical-method** · by community (OpenCV) · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu, browser · licence: Apache-2.0 (OpenCV) · released 2004 · maintained

- **What it does:** Non-neural image inpainting that fills a masked region from surrounding pixels; applied per frame it is the cheapest subtitle or small-mark remover and is the fallback mode in subtitle-removal tools.
- **Good at:** Instant, tiny, no GPU; fine for thin text or scratches on plain backgrounds.
- **Weak at:** Smears on textured backgrounds and flickers because there is no temporal model.
- **What people say:** Practitioners say OpenCV heuristics with inpainting are fast but fragile: they work on flat backgrounds and fail on textured images, as one watermark-removal project found.
- **Discussion:** [1](https://news.ycombinator.com/item?id=46805140)

### ProPainter

**neural-model** · by S-Lab, Nanyang Technological University · small (non-diffusion flow + transformer) params · needs about 7 GB of memory (estimate) · runs on nvidia · licence: NTU S-Lab License 1.0 (non-commercial) · released 2023-09 · maintained

- **What it does:** Classic neural video inpainting and object removal: propagates pixels along optical flow and fills the rest with a transformer. Takes a video plus per-frame masks. Still the default engine inside many tools.
- **Good at:** Fast, predictable removal of small or moving objects; low memory compared with diffusion models.
- **Weak at:** Blurry or smeared fills for large holes; high resolutions run out of memory (the README lists about 7 GB in fp16 for 720x480, 50-frame chunks); non-commercial licence.
- **What people say:** Users report out-of-memory on 12 GB cards at 720x480 and call it slow; the repo got a SAM 2.1 demo update in late 2026 so it is still alive.
- **Links:** [Repo](https://github.com/sczhou/ProPainter) · [Paper](https://arxiv.org/abs/2309.03897) · [Home](https://shangchenzhou.com/projects/ProPainter/)
- **Discussion:** [1](https://github.com/sczhou/ProPainter/issues/76)
- **Popularity:** 7,118 GitHub stars
- **Discussions that name it:** [1](https://github.com/sczhou/ProPainter/issues/9) · [2](https://github.com/sczhou/ProPainter/issues/44)

### ReCamMaster

**neural-model** · by Kling AI Research (Kuaishou) · Wan2.1-T2V-1.3B base plus conditioning params · needs about 3.6 GB of memory (estimate) · runs on nvidia · licence: MIT (code); Apache-2.0 on the HF checkpoint · released 2025-04 · maintained

- **What it does:** Re-renders a single existing video from a new camera path (ten presets: pans, tilts, zooms, arcs) while keeping the content and motion. The public checkpoint is a re-implementation on Wan 2.1 1.3B, not the internal model from the paper.
- **Good at:** Simple camera moves on short clips.
- **Weak at:** Open version may not match the paper's quality; needs at least 81 frames of input; custom trajectories and image-to-video are not straightforward; VRAM need is not documented.
- **What people say:** Issues ask about custom trajectories, I2V use and training cost. The maintainers say the open model was trained about 3 days on Wan2.1-1.3B.
- **Links:** [Hugging Face](https://huggingface.co/KlingTeam/ReCamMaster-Wan2.1) · [Repo](https://github.com/KwaiVGI/ReCamMaster) · [Paper](https://arxiv.org/abs/2503.11647) · [Home](https://jianhongbai.github.io/ReCamMaster/)
- **Discussion:** [1](https://github.com/KlingAIResearch/ReCamMaster/issues/26) · [2](https://github.com/KlingAIResearch/ReCamMaster/issues/23)
- **Popularity:** 1,911 GitHub stars · 23 Hugging Face likes · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/KlingAIResearch/ReCamMaster/issues/11) · [2](https://github.com/KlingAIResearch/ReCamMaster/issues/42) · [3](https://github.com/KlingAIResearch/ReCamMaster/issues/48)

### video-subtitle-remover

**tool-app** · by community (YaoFANGUK) · n/a (wraps STTN, LaMa, ProPainter and OpenCV inpainting plus an OCR detector) params · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released unknown · active

- **What it does:** Desktop and CLI tool that detects burned-in subtitles and text-like watermarks with OCR, masks them, and inpaints each frame at the original resolution. Offers five modes from classic OpenCV inpainting through STTN, LaMa and ProPainter.
- **Good at:** Hardcoded subtitle removal with prebuilt Windows packages and Docker images; works on CPU, CUDA, DirectML and Apple Silicon.
- **Weak at:** Slow; the skip-detection speed mode can miss subtitles or alter clean frames; ProPainter mode is memory hungry; OCR is less accurate on Apple Silicon.
- **What people say:** Issues praise the results but report slow runs and low GPU use (about 3 seconds per frame in the removal stage on a laptop 3070 Ti, about 2 on a 4090).
- **Links:** [Repo](https://github.com/YaoFANGUK/video-subtitle-remover)
- **Discussion:** [1](https://github.com/YaoFANGUK/video-subtitle-remover/issues/3)
- **Popularity:** 14,007 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/YaoFANGUK/video-subtitle-remover/issues/1) · [2](https://github.com/YaoFANGUK/video-subtitle-remover/issues/8)

### VOID (Video Object and Interaction Deletion)

**neural-model** · by Netflix · 5B (CogVideoX-Fun 5B base) params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Removes an object and also the things it caused in the scene (shadows, reflections, and physical effects such as a held guitar falling when the person is removed), using a four-value mask and a prompt describing the cleaned scene. Optional second pass improves temporal stability. ComfyUI supports it natively with SAM3 masking from a text label.
- **Good at:** Object removal where the object interacts with its surroundings.
- **Weak at:** Official notebook asks for a 40 GB+ GPU; 16 GB needs CPU offload and takes minutes per clip. Poor masks, chaotic motion or a target that fills the frame give weak results.
- **What people say:** In the lower-VRAM issue a user ran pass 1 with sequential CPU offload using about 5-6 GB on the GPU (spikes to about 14 GB) at roughly five minutes per run.
- **Links:** [Hugging Face](https://huggingface.co/netflix/void-model) · [Repo](https://github.com/Netflix/void-model) · [Paper](https://arxiv.org/pdf/2604.02296) · [Home](https://void-model.github.io/)
- **Discussion:** [1](https://github.com/Netflix/void-model/issues/4) · [2](https://docs.comfy.org/tutorials/utility/void-video-inpainting)
- **Popularity:** 2,007 GitHub stars · 976 Hugging Face likes · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “VOID removes objects from videos along with all interactions they induce on the scene — not just secondary effects like shadows and reflections, but physical interactions like objects falling when a person is removed.” [source](https://huggingface.co/netflix/void-model)
- **Discussions that name it:** [1](https://github.com/Netflix/void-model/issues/24) · [2](https://github.com/Netflix/void-model/issues/17) · [3](https://github.com/Netflix/void-model/issues/10)

### Wan 2.2 VACE Fun A14B (fp8/GGUF)

**neural-model** · by Alibaba PAI · 14B params · needs about 22 GB of memory (estimate) · runs on nvidia, amd · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** All-in-one video creation and editing, reference-to-video, inpaint.
- **Good at:** One model for many edits.
- **Weak at:** Heavy.
- **What people say:** Users ask for support for multiple reference images and multiple control inputs, and for higher-resolution output suitable for production. One thread asks for FP32 weights to produce better FP16 and FP8 builds, and the maintainers reply that the FP32 weights were not kept.
- **Links:** [Hugging Face](https://huggingface.co/alibaba-pai/Wan2.2-VACE-Fun-A14B)
- **Family** (as declared on Hugging Face): fine-tuned from [Wan2.2 A14B (T2V and I2V)](../generation-video-music-sound/text-to-video.md#wan22-a14b-t2v-and-i2v)
- **Discussion:** [1](https://huggingface.co/alibaba-pai/Wan2.2-VACE-Fun-A14B/discussions/1) · [2](https://huggingface.co/alibaba-pai/Wan2.2-VACE-Fun-A14B/discussions/2)
- **Popularity:** 132 Hugging Face likes · 427,744 recent downloads · licence on record: apache-2.0

### Wan2.1 VACE 1.3B

**neural-model** · by Alibaba (Wan-AI / Tongyi Lab) · 1.3B (card metadata lists 2B on disk) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** All-in-one video creation and editing model: reference-to-video, video-to-video (depth, pose and similar controls) and masked editing in one network, driven by a text prompt plus optional video, mask and image inputs. The 1.3B version is the small one that suits consumer cards.
- **Good at:** Masked inpainting and object replacement, extending or joining clips with a mask, and reference-based generation, at 480p.
- **Weak at:** Only 480p; the video-to-video modes need a preprocessing step (depth, pose, mask); repeated passes can tint the colour of the clip.
- **What people say:** Widely used through ComfyUI workflows for inpainting and clip extension. A heavily commented issue reports a slow orange-red colour shift each time a clip is re-extended, which users reduce but do not remove with masks and PNG sequences.
- **Links:** [Hugging Face](https://huggingface.co/Wan-AI/Wan2.1-VACE-1.3B) · [Repo](https://github.com/ali-vilab/VACE) · [Paper](https://arxiv.org/abs/2503.07598) · [Home](https://comfy.org/hub/workflows/wan2-1-vace-inpainting-a1bb55d904c9/)
- **Discussion:** [1](https://github.com/ali-vilab/VACE/issues/44) · [2](https://github.com/ali-vilab/VACE/issues/27) · [3](https://www.reddit.com/r/StableDiffusion/comments/1k83h9e/seamlessly_extending_and_joining_existing_videos/)
- **Popularity:** 4,084 GitHub stars · 163 Hugging Face likes · 53,937 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/ali-vilab/VACE/issues/99)

### Wan2.1 VACE 14B (GGUF builds)

**neural-model** · by Alibaba (Wan-AI); GGUF by QuantStack · 14B params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** The larger VACE model, supporting up to 720p. The Q4 GGUF files are about 10-12 GB, so it fits a 16 GB card with the text encoder offloaded (footprint is an estimate from file size, not a measured peak).
- **Good at:** Higher-quality masked editing, identity-preserving reference-to-video and expansion than the 1.3B model.
- **Weak at:** Slow on 16 GB cards because of offloading; quality drops with the lowest quants; same colour-drift issue when chaining clips.
- **What people say:** The 14B GGUFs are among the most downloaded VACE files, and users in the VACE tracker say VACE 2.1 only partly works on Wan 2.2 (outpainting fine, temporal extension fails).
- **Links:** [Hugging Face](https://huggingface.co/QuantStack/Wan2.1_14B_VACE-GGUF) · [Repo](https://github.com/ali-vilab/VACE) · [Paper](https://arxiv.org/abs/2503.07598)
- **Family** (as declared on Hugging Face): quantized from [Wan-AI/Wan2.1-VACE-14B](https://huggingface.co/Wan-AI/Wan2.1-VACE-14B)
- **Discussion:** [1](https://github.com/ali-vilab/VACE/issues/113)
- **Popularity:** 4,084 GitHub stars · 249 Hugging Face likes · 115,755 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/ali-vilab/VACE/issues/44) · [2](https://github.com/ali-vilab/VACE/issues/99) · [3](https://github.com/ali-vilab/VACE/issues/21)

### Wan2.2 VACE-Fun A14B

**neural-model** · by Alibaba PAI · 14B active (two experts, high-noise and low-noise) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** A VACE-style editing and reference model built on Wan 2.2, released by the PAI group because the original VACE project had no Wan 2.2 version. Ships as two expert checkpoints; GGUF Q4 files are about 10-12 GB each and only one expert is loaded at a time.
- **Good at:** The same masked edit, extend and reference jobs as VACE but on the newer Wan 2.2 base.
- **Weak at:** Community rather than first-party; two-expert setup is more fiddly; few written reports on quality.
- **Research note (no link, unverified):** Most downloaded VACE variant on the Hub by a wide margin, mainly through ComfyUI.
- **Links:** [Hugging Face](https://huggingface.co/alibaba-pai/Wan2.2-VACE-Fun-A14B)
- **Family** (as declared on Hugging Face): fine-tuned from [Wan2.2 A14B (T2V and I2V)](../generation-video-music-sound/text-to-video.md#wan22-a14b-t2v-and-i2v)
- **Popularity:** 132 Hugging Face likes · 427,744 recent downloads · licence on record: apache-2.0

### DiffuEraser

**neural-model** · by Alibaba (Li et al.) · Stable Diffusion-based video inpainter params · needs about 10.6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-01 · stale

- **What it does:** Video inpainting with a diffusion model that uses ProPainter-style propagation as a prior, aiming for more complete fills and steadier motion than ProPainter alone. ONNX and TensorRT ports exist from third parties.
- **Good at:** Fills large holes with more plausible texture than flow-only methods.
- **Weak at:** Slower than ProPainter; no recent upstream activity (last repo push April 2025).
- **Research note (no link, unverified):** Mentioned as the quality upgrade over ProPainter.
- **Links:** [Hugging Face](https://huggingface.co/lixiaowen/diffuEraser) · [Repo](https://github.com/lixiaowen-xw/DiffuEraser) · [Paper](https://arxiv.org/abs/2501.10018) · [Home](https://lixiaowen-xw.github.io/DiffuEraser-page)
- **Popularity:** 712 GitHub stars · 21 Hugging Face likes · licence on record: apache-2.0

## Where to watch

- Wan-AI and alibaba-pai on Hugging Face (VACE, Fun variants)
- ali-vilab/VACE and KlingAIResearch repos on GitHub
- Kijai ComfyUI-WanVideoWrapper and Wan2GP (deepbeepmeep/WanGP) for low-VRAM ports
- r/StableDiffusion and r/comfyui for VACE workflows
- Netflix/void-model
