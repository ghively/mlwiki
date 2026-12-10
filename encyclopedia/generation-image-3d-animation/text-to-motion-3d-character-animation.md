# Text-to-motion (3D character animation)

*Family: [Generation: image, 3D & animation](README.md) · 19 entries · maturity: moving-fast · researched 2026-12-10*

Turns a short text prompt (and sometimes pose, path or keyframe constraints) into a skeletal 3D motion clip that can be retargeted onto a character.

**Uses:** Game and film previs animation; Filling in motion between keyframes; Humanoid robot motion data; VTuber and avatar gestures; Blender, Unity and Unreal rigs

## State of play

2026 changed this field: NVIDIA released Kimodo (Mar 2026), ARDY (Jul 2026) and MotionBricks, all trained on hundreds of hours of studio mocap, while Tencent released HY-Motion 1.0 (Dec 2025). The older academic line (MDM, T2M-GPT, MoMask, MotionLCM) is small and runs on almost anything, but it is trained on the HumanML3D/AMASS data and tops out at 22-joint skeletons with licence strings attached to the data. The new models are far better but heavy mostly because of the text encoder: Kimodo and ARDY use an 8B Llama-based LLM2Vec encoder (about 14-17 GB), and people have been quantizing or offloading it to get under 16 GB. Community C++/GGML ports (kimodo.cpp, motion-bricks.cpp) and Blender/ComfyUI/Unity front-ends appeared within weeks. Open problems are foot sliding, non-humanoid rigs, multi-person scenes, and clean retargeting to Mixamo-style skeletons. Several of the largest open models (HY-Motion 1.0 at 1B, MotionStreamer at about 20 GB measured) do not fit 16 GB in their stock form.

## What's still missing

No small (under 16 GB) model with Kimodo-class quality and a text encoder that is light by design: every strong 2026 model leans on an 8B LLM encoder and needs quantizing or offloading. No good open non-humanoid (animal, creature) generator for general use, no clean one-click Mixamo retargeting, and foot contact is still a weak spot.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ARDY](#ardy) | neural-model | 9 GB | ≤16 GB | nvidia | Code Apache-2.0; weights NVIDIA Open Model Agreement; gated Llama-3-based text encoder | active |
| [ComfyUI-HY-Motion1](#comfyui-hy-motion1) | tool-app | 8 GB | ≤16 GB | nvidia | Follows the HY-Motion 1.0 licence (no licence of its own stated) | maintained |
| [DartControl (DART)](#dartcontrol-dart) | neural-model | ? | ? | nvidia | Apache-2.0 for code and model (SMPL-X, AMASS keep their own licences) | maintained |
| [HY-Motion 1.0 (full)](#hy-motion-10-full) | neural-model | 5 GB | ≤16 GB | nvidia | Tencent HY-Motion licence (LICENSE.txt in the repository) | active |
| [HY-Motion 1.0-Lite](#hy-motion-10-lite) | neural-model | 8 GB | ≤16 GB | nvidia | Tencent HY-Motion Community License (not available in EU, UK and South Korea) | active |
| [Kimodo](#kimodo) | neural-model | 3 GB | ≤16 GB | nvidia, amd, cpu | Code Apache-2.0; weights NVIDIA Open Model License (SOMA, Unitree G1) or NVIDIA R&D Model License (SMPL-X); text encoder is a gated Llama-3-based LLM2Vec | active |
| [Kimodo front-ends for Blender, Unity and MMD](#kimodo-front-ends-for-blender-unity-and-mmd) | tool-app | ? | ? | nvidia | Mostly GPL-3.0 add-ons (toyxyz, atticus-lv kimodo_motion, animatica); the Unity bridge is Apache-2.0; underlying model terms still apply | active |
| [kimodo.cpp](#kimodocpp) | library | ? | ? | cpu, nvidia | Apache-2.0 code; model weights gated (Hugging Face licences for SMPL-X checkpoint and the Llama base must be accepted) | active |
| [MARDM](#mardm) | neural-model | ? | ? | nvidia | MIT | active |
| [Motion matching (learned and classic)](#motion-matching-learned-and-classic) | classical-method | 0.1 GB | ≤16 GB | cpu | MIT (example implementation) | maintained |
| [motion-bricks.cpp](#motion-brickscpp) | library | 0.73 GB | ≤16 GB | cpu, nvidia | Apache-2.0 code; NVIDIA Open Model License weights | active |
| [MotionBricks](#motionbricks) | neural-model | ? | ? | nvidia | Code Apache-2.0; models NVIDIA Open Model Agreement; sample motions evaluation-only licence | active |
| [MotionLCM / MotionLCM-V2](#motionlcm--motionlcm-v2) | neural-model | ? | ? | nvidia | Custom licence that does not allow commercial use | maintained |
| [SnapMoGen (MoMask++)](#snapmogen-momask) | neural-model | ? | ? | nvidia | Licence file present but its terms were not stated on the README; check the LICENSE before commercial use | maintained |
| [Human Motion Diffusion Model (MDM)](#human-motion-diffusion-model-mdm) | neural-model | ? | ? | nvidia | MIT | superseded |
| [MoMask](#momask) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT code; depends on SMPL/SMPL-X and datasets with their own (often non-commercial) terms | stale |
| [MotionGPT](#motiongpt) | neural-model | ? | ? | nvidia | MIT | stale |
| [T2M-GPT](#t2m-gpt) | neural-model | ? | ? | nvidia | Apache-2.0 | stale |
| [TMR (text-to-motion retrieval)](#tmr-text-to-motion-retrieval) | neural-model | ? | ? | nvidia | MIT | stale |

## Entries

### ARDY

**neural-model** · by NVIDIA · not stated params · needs about 9 GB of memory (estimate) · runs on nvidia · licence: Code Apache-2.0; weights NVIDIA Open Model Agreement; gated Llama-3-based text encoder · released 2026-07 · active

- **What it does:** Autoregressive diffusion model for interactive motion: streaming text prompts, root paths and keyframes with a browser demo and optional TensorRT. Core and G1 checkpoints came Jul 2026, SOMA in Oct 2026.
- **Good at:** Interactive, responsive generation and block-to-block transitions; works inside the toyxyz Blender add-on.
- **Weak at:** Default bf16 text encoder is about 14 GB; weights are gated; constraint sampling from motion files only works for the G1 skeleton; Windows demo needed an npm fix.
- **What people say:** A field report quantized the text encoder: INT8 cut steady memory from about 15 to about 8.5 GiB on an A100 with the motion model unchanged, INT4 shifted motions in action-dependent ways, and INT8 on the denoiser failed long-horizon checks. Verdict: INT8 text encoder is the usable path.
- **Links:** [Repo](https://github.com/nv-tlabs/ardy)
- **Discussion:** [1](https://github.com/nv-tlabs/ardy/issues/9)
- **Popularity:** 1,126 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ARDY is an autoregressive diffusion model designed for interactive motion generation, supporting online text prompting and flexible long-horizon kinematic constraints (root paths/waypoints, full-body keyframes, and sparse joint positions/rotations) with real-time responsiveness.” “We provide an interactive demo that enables real-time humanoid character control through a combination of streaming text prompts and interactive spatial constraints.” [source](https://github.com/nv-tlabs/ardy)

### ComfyUI-HY-Motion1

**tool-app** · by community (jtydhr88) · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Follows the HY-Motion 1.0 licence (no licence of its own stated) · released 2026-08 · maintained

- **What it does:** ComfyUI plugin around HY-Motion with int8/int4/AWQ and GGUF (Qwen3-8B Q4_K_M about 5 GB) text-encoder options, CPU offload, GLB/FBX export and Mixamo retargeting.
- **Good at:** Gets HY-Motion into low-VRAM territory; dependency-free GLB export; interactive viewer.
- **Weak at:** FBX export needs fbxsdkpy, which can be hard to install; GLB has to be exported manually from the viewer.
- **What people say:** Users want the Qwen3 8B text encoder supported as GGUF, since quantizing it through the pipeline takes about a minute and text inference is slow. Other reports include a GGUF load error through transformers (with llama-cpp-python suggested as faster), a preview that shows no character, and a large Qwen3 text encoder requirement.
- **Links:** [Repo](https://github.com/jtydhr88/ComfyUI-HY-Motion1)
- **Discussion:** [1](https://github.com/jtydhr88/ComfyUI-HY-Motion1/issues/34) · [2](https://github.com/jtydhr88/ComfyUI-HY-Motion1/issues/12) · [3](https://github.com/jtydhr88/ComfyUI-HY-Motion1/issues/5) · [4](https://github.com/jtydhr88/ComfyUI-HY-Motion1/issues/4)
- **Popularity:** 316 GitHub stars
- **Discussions that name it:** [1](https://github.com/jtydhr88/ComfyUI-HY-Motion1/issues/2)

### DartControl (DART)

**neural-model** · by Kaifeng Zhao et al. · not stated params · memory need unknown · runs on nvidia · licence: Apache-2.0 for code and model (SMPL-X, AMASS keep their own licences) · released 2025-02 · maintained

- **What it does:** Diffusion-based autoregressive motion model for real-time text-driven control: online text prompts, composition, in-betweening, scene interaction and waypoint goal reaching; the policy runs above 300 fps per the authors.
- **Good at:** Interactive text control with goals, joints or scenes; exports NPZ for Blender with the SMPL-X add-on.
- **Weak at:** Repo says it is 'under construction'; action coverage follows BABEL; custom scenes need SDF preprocessing; training needs AMASS and BABEL.
- **Research note (no link, unverified):** Authors profiled on an RTX 4090.
- **Links:** [Repo](https://github.com/zkf1997/DART)
- **Popularity:** 278 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/zkf1997/DART/issues/11) · [2](https://github.com/zkf1997/DART/issues/1) · [3](https://github.com/zkf1997/DART/issues/3) · [4](https://github.com/zkf1997/DART/issues/19) · [5](https://github.com/zkf1997/DART/issues/15)

### HY-Motion 1.0 (full)

**neural-model** · by Tencent Hunyuan · unknown params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: Tencent HY-Motion licence (LICENSE.txt in the repository) · released 2025-12 · active

- **What it does:** Full text-to-motion model from Tencent Hunyuan that generates 3D character motion from a written description. The Lite variant is listed separately; this entry is the full checkpoint, published as a single latest.ckpt file of about 4.2 GB.
- **Good at:** Generating character motion clips from text prompts, the same task as the Lite release in this catalog, with the full checkpoint.
- **Weak at:** The repository does not state the parameter count or memory need, so the footprint is estimated from the checkpoint file size. The licence text should be checked before commercial use.
- **What people say:** One thread reports a Windows startup traceback in the Gradio app; a maintainer advised numpy 1.26.4, and another user says the error persists with that version. Another asks how to retarget the animations, and a user reports Unreal IK Retargeter errors with a Reallusion source skeleton.
- **Links:** [Hugging Face](https://huggingface.co/tencent/HY-Motion-1.0)
- **Discussion:** [1](https://huggingface.co/tencent/HY-Motion-1.0/discussions/3) · [2](https://huggingface.co/tencent/HY-Motion-1.0/discussions/1)

### HY-Motion 1.0-Lite

**neural-model** · by Tencent Hunyuan · 0.46B (full model 1.0B) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Tencent HY-Motion Community License (not available in EU, UK and South Korea) · released 2025-12 · active

- **What it does:** Flow-matching diffusion transformer for text-to-skeleton animation, trained with large-scale pretraining plus reinforcement learning from feedback. Official guidance is 24 GB (Lite) to 26 GB (full).
- **Good at:** Broad vocabulary of humanoid actions from plain English; the community ComfyUI node adds GLB/FBX export, Mixamo retargeting and a Three.js viewer.
- **Weak at:** Official footprint is over 16 GB; the 8 GB figure is a community claim (about 4 GB for the Lite model plus a 3-4 GB quantized Qwen3-8B encoder). No non-humanoids, multi-person scenes, camera or loops; foot sliding and floating.
- **What people say:** A robotics user said foot sliding and floating make the motions unusable for RL training without cleanup, and the team replied they were working on it. Others struggled to convert output to a Mixamo-compatible FBX, saying retargeting messes up stance and arms.
- **Links:** [Repo](https://github.com/Tencent-Hunyuan/HY-Motion-1.0) · [Paper](https://arxiv.org/pdf/2512.23464)
- **Discussion:** [1](https://github.com/Tencent-Hunyuan/HY-Motion-1.0/issues/38) · [2](https://github.com/Tencent-Hunyuan/HY-Motion-1.0/issues/42)
- **Popularity:** 2,705 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “HY-Motion 1.0 is a series of text-to-3D human motion generation models based on Diffusion Transformer (DiT) and Flow Matching.” [source](https://github.com/Tencent-Hunyuan/HY-Motion-1.0)
- **Discussions that name it:** [1](https://github.com/Tencent-Hunyuan/HY-Motion-1.0/issues/7) · [2](https://github.com/Tencent-Hunyuan/HY-Motion-1.0/issues/23)

### Kimodo

**neural-model** · by NVIDIA · not stated params · needs about 3 GB of memory (estimate) · runs on nvidia, amd, cpu · licence: Code Apache-2.0; weights NVIDIA Open Model License (SOMA, Unitree G1) or NVIDIA R&D Model License (SMPL-X); text encoder is a gated Llama-3-based LLM2Vec · released 2026-03 · active

- **What it does:** Kinematic diffusion model that makes 3D human and humanoid-robot motion from text with kinematic constraints (keyframes, root paths, sparse joints). Trained on about 700 hours of optical mocap (or a public 288-hour subset); nine checkpoints across SOMA, Unitree G1 and SMPL-X skeletons, v1.2 shipped Oct 2026.
- **Good at:** Natural, controllable studio-quality motion; keyframe and path constraints; exports NPZ, MuJoCo CSV for the G1 robot and AMASS NPZ for SMPL-X; a lot of community tooling already (Blender, Unity, ComfyUI).
- **Weak at:** README says about 17 GB VRAM on GPU because of the text encoder; moving the encoder to CPU brings VRAM under 3 GB but then the 8B encoder needs a lot of system RAM (an inference, not stated). Encoder cannot simply be swapped for another LLM. Gated Llama weights need a Hugging Face token; Blackwell GPUs needed fixes.
- **What people say:** A maintainer explained that the Llama-3-8B is wrapped by LLM2Vec so you cannot just swap in Qwen without retraining that module. A user got it working on an AMD Radeon 9070 XT using AMD's PyTorch on Windows with Python 3.12. An RTX 5090 user reported it failing on the 50-series.
- **Links:** [Repo](https://github.com/nv-tlabs/kimodo) · [Home](https://kimodo.net/)
- **Discussion:** [1](https://github.com/nv-tlabs/kimodo/issues/39) · [2](https://github.com/nv-tlabs/kimodo/issues/30) · [3](https://github.com/nv-tlabs/kimodo/issues/53)
- **Popularity:** 4,483 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The model generates high-quality 3D human and robot motions, and is controlled through text prompts and an extensive set of constraints such as full-body pose keyframes, end-effector positions/rotations, 2D paths, and 2D waypoints.” [source](https://github.com/nv-tlabs/kimodo)
- **Discussions that name it:** [1](https://github.com/nv-tlabs/kimodo/issues/2) · [2](https://github.com/nv-tlabs/kimodo/issues/18) · [3](https://github.com/nv-tlabs/kimodo/issues/22) · [4](https://github.com/nv-tlabs/kimodo/issues/29)

### Kimodo front-ends for Blender, Unity and MMD

**tool-app** · by community (toyxyz, atticus-lv, animatica, OneYoungMean and others) · memory need unknown · runs on nvidia · licence: Mostly GPL-3.0 add-ons (toyxyz, atticus-lv kimodo_motion, animatica); the Unity bridge is Apache-2.0; underlying model terms still apply · released 2026 · active

- **What it does:** A cluster of add-ons that put Kimodo, ARDY and MotionBricks inside Blender (toyxyz Motion AI Tool needs Blender 5.2+ and a Windows companion app; default NF4 setup needs no Hugging Face token), Unity and an MMD in-betweener.
- **Good at:** Motion blocks, pose keys and paths, FBX export and retargeting onto your own rig, instead of a command line.
- **Weak at:** Windows companion and NVIDIA GPU required for the toyxyz tool; several are single-maintainer projects.
- **What people say:** Showcase posts in the Kimodo issue tracker suggest real adoption.
- **Links:** [Repo](https://github.com/toyxyz/toyxyz-motion-ai-tool)
- **Discussion:** [1](https://github.com/nv-tlabs/kimodo/issues/47)
- **Popularity:** 59 GitHub stars · licence on record: GPL-3.0

### kimodo.cpp

**library** · by LocalAI team (community port of NVIDIA Kimodo) · not stated params · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 code; model weights gated (Hugging Face licences for SMPL-X checkpoint and the Llama base must be accepted) · released 2026-08 · active

- **What it does:** Native C++/GGML port of Kimodo that runs on CPU or Vulkan with a C API, with the text encoder run in 8-layer chunks to cut memory.
- **Good at:** Removes the PyTorch/CUDA stack; runs off NVIDIA hardware; embeddable in game engines and Go via the C API.
- **Weak at:** Early: no quantized models yet, only SMPL-X skeleton, no constraints yet, no FBX/GLB export, no Blender integration; build needs Nix and CMake.
- **Research note (no link, unverified):** A 3D-tools review called it a building block rather than a DCC tool and praised a README that is direct about gaps. Open issues ask for Linux/Windows installers, a CUDA backend and AMD/Mac support.
- **Links:** [Repo](https://github.com/localai-org/kimodo.cpp) · [Home](https://3dxdev.com/assets/kimodo-cpp-text-to-motion-animation-running-locally-in-c/)
- **Popularity:** 989 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/localai-org/kimodo.cpp/pull/6) · [2](https://github.com/localai-org/kimodo.cpp/issues/5) · [3](https://github.com/localai-org/kimodo.cpp/issues/10) · [4](https://github.com/localai-org/kimodo.cpp/issues/9)

### MARDM

**neural-model** · by NEU 3DVI · not stated params · memory need unknown · runs on nvidia · licence: MIT · released 2024-11 · active

- **What it does:** CVPR 2025 method that combines diffusion with masked autoregression over continuous latents, with fixed-precision 'redundant representation' removal; actively updated through Dec 2026.
- **Good at:** Clean MIT-licensed research code and recent maintenance.
- **Weak at:** Same HumanML3D-scale data and skeleton limits as other academic models.
- **Links:** [Repo](https://github.com/neu-3dvi/MARDM)
- **Popularity:** 130 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/neu-3dvi/MARDM/issues/12) · [2](https://github.com/neu-3dvi/MARDM/issues/13) · [3](https://github.com/neu-3dvi/MARDM/issues/6) · [4](https://github.com/neu-3dvi/MARDM/issues/19) · [5](https://github.com/neu-3dvi/MARDM/issues/17)

### Motion matching (learned and classic)

**classical-method** · by Daniel Holden / community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT (example implementation) · released 2021 · maintained

- **What it does:** Non-neural way to animate: search a mocap database for the clip that best continues the current pose and blend into it. The linked repo is a Learned Motion Matching example, which replaces the big database lookup with small networks.
- **Good at:** Predictable, artist-controllable, no GPU needed; the baseline in many shipped games.
- **Weak at:** Needs a curated mocap database and does not follow free-form text prompts.
- **What people say:** People use motion matching to recover short fragments of motion that fit a target, such as matching phonemes in a talking-head video, though one reader found the resulting hand movement erratic. One user asked how to build the feature file for the classic Motion-Matching repo.
- **Links:** [Repo](https://github.com/orangeduck/Motion-Matching)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42249651) · [2](https://github.com/orangeduck/Motion-Matching/issues/3)
- **Popularity:** 949 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42003143) · [2](https://github.com/orangeduck/Motion-Matching/issues/8) · [3](https://github.com/orangeduck/Motion-Matching/issues/2) · [4](https://github.com/orangeduck/Motion-Matching/issues/31)

### motion-bricks.cpp

**library** · by LocalAI team (community port of MotionBricks) · 183M (G1 inference path) params · needs about 0.73 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 code; NVIDIA Open Model License weights · released 2026 · active

- **What it does:** GGML/C++ port of MotionBricks for G1 robot and SOMA characters with an interactive demo, C API and Go bindings. Published G1 F32 GGUF plus style bundles are about 0.73 GB.
- **Good at:** Tiny and fast on a plain CPU (project reports around a millisecond per encoder-decoder pair on one Ryzen 9 core); CPU/Vulkan parity checked.
- **Weak at:** Initial version; Kimodo-to-style conversion and some pose-encoder wiring are still integration work; token choices can differ between CPU and CUDA arithmetic.
- **What people say:** A user asked whether the port needed updating after NVIDIA released its own MotionBricks repository with a pretrained SOMA model.
- **Links:** [Repo](https://github.com/localai-org/motion-bricks.cpp)
- **Discussion:** [1](https://github.com/localai-org/motion-bricks.cpp/issues/3)
- **Popularity:** 381 GitHub stars · licence on record: Apache-2.0

### MotionBricks

**neural-model** · by NVIDIA · not stated params · memory need unknown · runs on nvidia · licence: Code Apache-2.0; models NVIDIA Open Model Agreement; sample motions evaluation-only licence · released 2026 · active

- **What it does:** Modular latent generative model that fills transitions between recent poses and up to four target poses at about 30 fps, for real-time character and robot control (SOMA human, Unitree G1).
- **Good at:** Real-time locomotion chaining and object-interaction poses (vaulting, sitting) without retraining.
- **Weak at:** TensorRT runtime needs an NVIDIA GPU and a few minutes to build a plan on first launch; no VRAM figure published; not accepting outside contributions.
- **Research note (no link, unverified):** Mostly discussed through its ports and tools; the toyxyz Blender add-on wraps it.
- **Links:** [Repo](https://github.com/NVlabs/motionbricks)
- **Popularity:** 1,805 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “MotionBricks is a modular latent generative model that animates characters and robots in real time.” [source](https://github.com/NVlabs/motionbricks)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The runtime uses TensorRT, which requires an NVIDIA GPU.” [source](https://github.com/NVlabs/motionbricks)
- **Discussions that name it:** [1](https://github.com/NVlabs/motionbricks/issues/2)

### MotionLCM / MotionLCM-V2

**neural-model** · by Dai et al. · not stated params · memory need unknown · runs on nvidia · licence: Custom licence that does not allow commercial use · released 2024-04 · maintained

- **What it does:** Latent consistency model for one- or few-step text-to-motion with a latent motion ControlNet for trajectory and pelvis control; V2 arrived Dec 2024.
- **Good at:** Very few sampling steps, so near-interactive control on one GPU.
- **Weak at:** Non-commercial licence; old pinned PyTorch 1.13 / Python 3.10 environment; HumanML3D skeleton only.
- **Links:** [Repo](https://github.com/Dai-Wenxun/MotionLCM)
- **Popularity:** 469 GitHub stars
- **Discussions that name it:** [1](https://github.com/Dai-Wenxun/MotionLCM/issues/12) · [2](https://github.com/Dai-Wenxun/MotionLCM/issues/6) · [3](https://github.com/Dai-Wenxun/MotionLCM/issues/23) · [4](https://github.com/Dai-Wenxun/MotionLCM/issues/1) · [5](https://github.com/Dai-Wenxun/MotionLCM/issues/28)

### SnapMoGen (MoMask++)

**neural-model** · by Snap Research · not stated params · memory need unknown · runs on nvidia · licence: Licence file present but its terms were not stated on the README; check the LICENSE before commercial use · released 2025-07 · maintained

- **What it does:** Expressive-text motion generator (MoMask++: multi-scale residual VQ-VAE plus a masked transformer) released with a text-motion dataset on Hugging Face.
- **Good at:** Handles longer, richer prompts than HumanML3D-style captions; weights are downloadable.
- **Weak at:** Pretrained weights are fetched via script/Google Drive; no VRAM figure; older Python 3.8 stack.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/snap-research/SnapMoGen) · [Paper](https://arxiv.org/abs/2507.09122)
- **Popularity:** 136 GitHub stars

### Human Motion Diffusion Model (MDM)

**neural-model** · by Tevet et al. · not stated params · memory need unknown · runs on nvidia · licence: MIT · released 2022-09 · superseded

- **What it does:** The original transformer-diffusion text-to-motion baseline that most later papers compare against; also the base for editing and prefix completion.
- **Good at:** Simple, readable, widely forked; good teaching and baseline model.
- **Weak at:** Slow multi-step sampling and weaker realism than 2025-26 models.
- **Research note (no link, unverified):** Still the code most later repos fork.
- **Links:** [Hugging Face](https://huggingface.co/guytevet/motion-diffusion-model) · [Repo](https://github.com/GuyTevet/motion-diffusion-model)
- **Popularity:** 4,160 GitHub stars · 2 Hugging Face likes · licence on record: mit

### MoMask

**neural-model** · by Eric Guo et al. (University of Alberta / Snap) · not stated params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT code; depends on SMPL/SMPL-X and datasets with their own (often non-commercial) terms · released 2023-12 · stale

- **What it does:** Generative masked transformer over residual-quantized motion tokens that generates 22-joint HumanML3D motion from text, with temporal inpainting.
- **Good at:** Small enough for CPU (about 0.5 GB of weights per a benchmark repo) and a long-standing reference model for quick tests.
- **Weak at:** HumanML3D skeleton only; foot IK 'sometimes fails'; retargeting with some tools gives large foot errors.
- **Research note (no link, unverified):** The README's own notes say naive foot IK is hit and miss and recommend keemap.rig.transfer over Rokoko retargeting. A VRM benchmark repo recommends it as a good first model because it runs on CPU.
- **Links:** [Repo](https://github.com/EricGuo5513/momask-codes) · [Home](https://github.com/arianpg/vrm-motion-bench)
- **Popularity:** 1,361 GitHub stars · licence on record: MIT

### MotionGPT

**neural-model** · by OpenMotionLab · not stated params · memory need unknown · runs on nvidia · licence: MIT · released 2023-06 · stale

- **What it does:** Treats motion as a foreign language so one language model does text-to-motion, motion captioning and prediction.
- **Good at:** Multi-task: caption motions as well as generate them.
- **Weak at:** Older HumanML3D-quality output; repo mostly dormant since mid-2025.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/OpenMotionLab/MotionGPT)
- **Popularity:** 2,007 GitHub stars · licence on record: MIT

### T2M-GPT

**neural-model** · by Zhang et al. · not stated params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2023-01 · stale

- **What it does:** VQ-VAE plus GPT that generates HumanML3D motions from text.
- **Good at:** Compact and easy to reproduce.
- **Weak at:** Surpassed by masked and diffusion successors; HumanML3D skeleton only.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Mael-zys/T2M-GPT)
- **Popularity:** 786 GitHub stars · licence on record: Apache-2.0

### TMR (text-to-motion retrieval)

**neural-model** · by Petrovich et al. · not stated params · memory need unknown · runs on nvidia · licence: MIT · released 2023-04 · stale

- **What it does:** Contrastive text-motion embedding that retrieves existing mocap clips for a text query instead of generating new motion.
- **Good at:** Returns real captured motion, so no foot-sliding invented by a generator; useful as a search layer over a mocap library.
- **Weak at:** Only returns what is in your library; no new motion.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Mathux/TMR)
- **Popularity:** 319 GitHub stars · licence on record: MIT

## Where to watch

- github.com/nv-tlabs and github.com/NVlabs (Kimodo, ARDY, MotionBricks)
- Tencent-Hunyuan/HY-Motion-1.0 issues
- github.com/hongify/awesome-text-to-motion
- github.com/arianpg/vrm-motion-bench (local benchmarking)
- localai-org (GGML ports)
- SIGGRAPH / SIGGRAPH Asia and CVPR motion-generation tracks
