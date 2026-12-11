# Audio-driven gesture and dance generation

*Family: [Generation: image, 3D & animation](README.md) · 11 entries · maturity: research-only · researched 2026-12-02*

Generates full-body gestures and facial motion from speech audio, or dance from music, as SMPL-X/BVH-style motion or video.

**Uses:** Idle and talking gestures for game NPCs and virtual presenters; Choreography prototyping from a music track; Driving VTuber or avatar bodies from voice; Humanoid-robot gestures during speech

## State of play

Most releases are academic repositories with SMPL-X output and a Blender visualisation step; there is no polished consumer tool. EMAGE (with the BEAT2 dataset) is the best-known co-speech option, while EDGE and Bailando are the reference dance models. Diffusion and flow-matching variants (DiffuseStyleGesture, GestureLSM, LODGE, AtomicDance) add speed and long-sequence control. Typical complaints are foot sliding, overfitting to the training speaker, missing preprocessing code and no BVH/FBX export out of the box. Model sizes are small, so VRAM is rarely the constraint.

## What's still missing

No open model packaged as a drop-in BVH/FBX gesture or dance generator for game engines; most output SMPL-X npz and need Blender conversion.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AtomicDance](#atomicdance) | neural-model | ? | ? | nvidia | MIT | active |
| [DiffGesture](#diffgesture) | neural-model | 0.2 GB | ≤16 GB | nvidia | GPL-3.0 | maintained |
| [DiffuseStyleGesture](#diffusestylegesture) | neural-model | ? | ? | nvidia | MIT | maintained |
| [EMAGE (PantoMatrix / character-policy)](#emage-pantomatrix--character-policy) | neural-model | 0.7 GB | ≤16 GB | nvidia, cpu | Apache-2.0 (HF weights); repo licence not stated | active |
| [GestureLSM](#gesturelsm) | neural-model | ? | ? | nvidia | MIT / Apache-2.0 per repo | active |
| [LODGE](#lodge) | neural-model | ? | ? | nvidia | not stated | maintained |
| [RoboGesture](#robogesture) | neural-model | ? | ? | nvidia | MIT | active |
| [StreamTalk](#streamtalk) | neural-model | ? | ? | nvidia | MIT | active |
| [TANGO](#tango) | neural-model | ? | ? | nvidia | NOASSERTION (check repo) | maintained |
| [Bailando](#bailando) | neural-model | ? | ? | nvidia | NOASSERTION (custom) | superseded |
| [EDGE](#edge) | neural-model | 16 GB | ≤16 GB | nvidia | MIT | stale |

## Entries

### AtomicDance

**neural-model** · by oceanflowlab (academic) · unknown params · memory need unknown · runs on nvidia · licence: MIT · released 2026-06 · active

- **What it does:** Music-to-dance generation built from atomic movements (ECCV 2026).
- **Good at:** Composable atomic movement units.
- **Weak at:** Very new; small audience.
- **Research note (no link, unverified):** About 27 stars.
- **Links:** [Repo](https://github.com/oceanflowlab/AtomicDance) · [Home](https://cxhcmhhh.github.io/AtomicDanceProject/)
- **Popularity:** 27 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/oceanflowlab/AtomicDance/issues/3) · [2](https://github.com/oceanflowlab/AtomicDance/issues/1)

### DiffGesture

**neural-model** · by Lingting Zhu et al. · diffusion transformer params · needs about 0.2 GB of memory (estimate) · runs on nvidia · licence: GPL-3.0 · released 2023-03 · maintained

- **What it does:** The first diffusion approach to audio-driven co-speech gesture generation (CVPR 2023), taming temporal coherence with cross-attention.
- **Good at:** A clear baseline implementation.
- **Weak at:** GPL licence; upper body only.
- **Research note (no link, unverified):** About 260 stars; mainly used as a research baseline.
- **Links:** [Repo](https://github.com/Advocate99/DiffGesture)
- **Popularity:** 264 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “In this work, we propose a novel diffusion-based framework, named Diffusion Co-Speech Gesture (DiffGesture), to effectively capture the cross-modal audio-to-gesture associations and preserve temporal coherence for high-fidelity audio-driven co-speech gesture generation.” [source](https://github.com/Advocate99/DiffGesture)
- **Discussions that name it:** [1](https://github.com/Advocate99/DiffGesture/issues/4) · [2](https://github.com/Advocate99/DiffGesture/issues/16) · [3](https://github.com/Advocate99/DiffGesture/issues/22) · [4](https://github.com/Advocate99/DiffGesture/issues/24) · [5](https://github.com/Advocate99/DiffGesture/issues/18)

### DiffuseStyleGesture

**neural-model** · by Sicheng Yang et al. · small diffusion transformer params · memory need unknown · runs on nvidia · licence: MIT · released 2023-05 · maintained

- **What it does:** Stylised audio-driven co-speech gesture generation with a diffusion model conditioned on WavLM audio features and a style label.
- **Good at:** Controllable gesture style with an MIT licence.
- **Weak at:** Question threads show training your own model is hard to reproduce.
- **What people say:** The most-commented issues ask how to train on custom data and about the codebook and SMPL model; pushed as recently as April 2026.
- **Links:** [Repo](https://github.com/YoungSeng/DiffuseStyleGesture)
- **Discussion:** [1](https://github.com/YoungSeng/DiffuseStyleGesture/issues/14) · [2](https://github.com/YoungSeng/DiffuseStyleGesture/issues/33)
- **Popularity:** 216 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/YoungSeng/DiffuseStyleGesture/issues/8) · [2](https://github.com/YoungSeng/DiffuseStyleGesture/issues/23) · [3](https://github.com/YoungSeng/DiffuseStyleGesture/issues/11)

### EMAGE (PantoMatrix / character-policy)

**neural-model** · by Haiyang Liu et al. · small transformer / VQ models params · needs about 0.7 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 (HF weights); repo licence not stated · released 2023-12 · active

- **What it does:** A masked audio-gesture transformer that generates holistic co-speech motion (face, hands, body, global translation) at 30 fps from audio, trained on the BEAT2 (BEAT-SMPLX-FLAME) data.
- **Good at:** Whole-body plus facial output from audio alone, with a real-time-stream variant listed in the repo and a Hugging Face demo.
- **Weak at:** Fitted to one pre-training speaker so custom voices degrade; npz output needs Blender to turn into BVH/FBX.
- **What people say:** A user asked how to get face shapekey values and BVH/FBX out of the npz; the author replied that EMAGE can run in real time without TextGrid and that SMPL-X bones can be exported to BVH from Blender, and that the pretrained speaker causes overfitting on custom audio.
- **Links:** [Hugging Face](https://huggingface.co/haiyangliu0/emage_audio) · [Repo](https://github.com/haiyangliu0/character-policy) · [Paper](https://arxiv.org/abs/2401.00374) · [Home](https://pantomatrix.github.io/EMAGE/)
- **Discussion:** [1](https://github.com/haiyangliu0/character-policy/issues/150) · [2](https://github.com/haiyangliu0/character-policy/issues/151)
- **Popularity:** 1,323 GitHub stars · 1,944 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/haiyangliu0/character-policy/issues/130) · [2](https://github.com/haiyangliu0/character-policy/issues/143)

### GestureLSM

**neural-model** · by Pinxin Liu et al. (Rochester) · flow-matching model params · memory need unknown · runs on nvidia · licence: MIT / Apache-2.0 per repo · released 2025-01 · active

- **What it does:** Latent shortcut flow-matching for co-speech gesture generation (ICCV 2025), including a one-step MeanFlow mode for real-time use.
- **Good at:** Fast inference with a single-step option.
- **Weak at:** Small community (about 80 stars).
- **Research note (no link, unverified):** The repo emphasises real-time applications.
- **Links:** [Repo](https://github.com/andypinxinliu/GestureLSM)
- **Popularity:** 80 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/andypinxinliu/GestureLSM/issues/36) · [2](https://github.com/andypinxinliu/GestureLSM/issues/20) · [3](https://github.com/andypinxinliu/GestureLSM/issues/15) · [4](https://github.com/andypinxinliu/GestureLSM/issues/38) · [5](https://github.com/andypinxinliu/GestureLSM/issues/35)

### LODGE

**neural-model** · by Ronghui Li et al. · coarse-to-fine diffusion params · memory need unknown · runs on nvidia · licence: not stated · released 2024-03 · maintained

- **What it does:** A coarse-to-fine diffusion network for long dance sequences guided by characteristic dance primitives (CVPR 2024).
- **Good at:** Long-form dances that stay coherent over minutes.
- **Weak at:** No licence; heavy preprocessing.
- **Research note (no link, unverified):** About 180 stars.
- **Links:** [Repo](https://github.com/li-ronghui/LODGE)
- **Popularity:** 178 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “TL;DR: We propose a two-stage diffusion model that can generate extremely long dance from given music in a parallel manner.” [source](https://github.com/li-ronghui/LODGE)
- **Discussions that name it:** [1](https://github.com/li-ronghui/LODGE/issues/17) · [2](https://github.com/li-ronghui/LODGE/issues/21) · [3](https://github.com/li-ronghui/LODGE/issues/27)

### RoboGesture

**neural-model** · by GalaxyGeneralRobotics (academic) · unknown params · memory need unknown · runs on nvidia · licence: MIT · released 2026-09 · active

- **What it does:** Real-time, semantically aligned co-speech gesture generation for humanoid robots (ECCV 2026).
- **Good at:** Gestures mapped onto a humanoid robot's joints.
- **Weak at:** Robot-specific; new.
- **Research note (no link, unverified):** Under 30 stars.
- **Links:** [Repo](https://github.com/GalaxyGeneralRobotics/RoboGesture)
- **Popularity:** 29 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “RoboGesture brings speech and body language together for humanoid interaction.” [source](https://github.com/GalaxyGeneralRobotics/RoboGesture)

### StreamTalk

**neural-model** · by Xiangyue Zhang et al. · unknown params · memory need unknown · runs on nvidia · licence: MIT · released 2026-08 · active

- **What it does:** Streaming co-speech gesture generation with key-pose anchoring (ECCV 2026), producing gestures online rather than from complete audio.
- **Good at:** Low-latency live gesture generation.
- **Weak at:** Very new; unverified outside the paper.
- **Research note (no link, unverified):** About 60 stars.
- **Links:** [Repo](https://github.com/Xiangyue-Zhang/StreamTalk) · [Home](https://xiangyuezhang.com/StreamTalk/)
- **Popularity:** 58 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Xiangyue-Zhang/StreamTalk/issues/2)

### TANGO

**neural-model** · by CyberAgent AI Lab · hierarchical audio-motion embedding + diffusion frame interpolation params · memory need unknown · runs on nvidia · licence: NOASSERTION (check repo) · released 2024-10 · maintained

- **What it does:** Co-speech gesture video reenactment: retrieves matching motion graph nodes for an audio track and renders a talking video of the reference person (ICLR 2025 oral).
- **Good at:** Produces finished video of a real person gesturing to new audio.
- **Weak at:** Video reenactment, not skeletal motion; custom licence.
- **Research note (no link, unverified):** Over 1,100 stars; popular as a demo.
- **Links:** [Repo](https://github.com/CyberAgentAILab/TANGO) · [Home](https://pantomatrix.github.io/TANGO/)
- **Popularity:** 1,166 GitHub stars
- **Discussions that name it:** [1](https://github.com/CyberAgentAILab/TANGO/issues/15) · [2](https://github.com/CyberAgentAILab/TANGO/issues/8)

### Bailando

**neural-model** · by Siyao Li et al. · actor-critic GPT with VQ choreographic memory params · memory need unknown · runs on nvidia · licence: NOASSERTION (custom) · released 2022-03 · superseded

- **What it does:** Generates 3D dance from music using a VQ-VAE codebook of dance units and an actor-critic GPT (CVPR 2022).
- **Good at:** A widely cited early dance-generation baseline.
- **Weak at:** Custom licence; last commit December 2023.
- **Research note (no link, unverified):** About 440 stars; replaced by diffusion-based approaches in most comparisons.
- **Links:** [Repo](https://github.com/lisiyao21/Bailando)
- **Popularity:** 444 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “To tackle these challenges, we propose a novel music-to-dance framework, Bailando, with two powerful components: 1) a choreographic memory that learns to summarize meaningful dancing units from 3D pose sequence to a quantized codebook, 2) an actor-critic Generative Pre-trained Transformer (GPT) that composes these units to a fluent dance coherent to the music.” [source](https://github.com/lisiyao21/Bailando)

### EDGE

**neural-model** · by Stanford TML · diffusion transformer params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023-03 · stale

- **What it does:** A diffusion model that generates editable dance (SMPL motion) from a music track, with inpainting for constraints and variable length.
- **Good at:** Editable dances with joint-wise constraints; MIT licence.
- **Weak at:** Foot sliding in outputs; the README asks for 16 GB GPUs; training data prep takes about 24 hours and 50 GB for Jukebox features; no commits since January 2024.
- **What people say:** Users report the dancer's feet 'skating' constantly and an SMPL-to-FBX conversion error; the issue is still open.
- **Links:** [Repo](https://github.com/Stanford-TML/EDGE) · [Home](https://edge-dance.github.io)
- **Discussion:** [1](https://github.com/Stanford-TML/EDGE/issues/9) · [2](https://github.com/Stanford-TML/EDGE/issues/1)
- **Popularity:** 589 GitHub stars · licence on record: MIT

## Where to watch

- pantomatrix.github.io
- github.com/Stanford-TML
- HF Papers (co-speech gesture)
- GENEA Challenge
- r/MachineLearning and r/gamedev
