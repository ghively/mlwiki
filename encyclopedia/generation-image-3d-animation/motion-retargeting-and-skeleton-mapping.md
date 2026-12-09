# Motion retargeting and skeleton mapping

*Family: [Generation: image, 3D & animation](README.md) · 13 entries · maturity: mature · researched 2026-12-02*

Transfers captured or generated animation from one skeleton to another (Mixamo, Unity humanoid, SMPL-X, BVH, game rigs or humanoid robots), mapping bones and fixing proportions and contacts.

**Uses:** Applying Mixamo or mocap clips to custom Blender/Unreal/Godot characters; Converting SMPL-X or BVH motion to a game rig; Retargeting human motion to humanoid robots; Applying text-to-motion or video-capture output to stylised rigs

## State of play

Game-side retargeting is dominated by Blender add-ons (Mixaify, ExpyKit, ReNim, Animation Retargeting, BVH-Motion-Retargeter), engine-built humanoid mapping in Unity and Godot, and the cloud service Mixamo (excluded here as a cloud service). The research side is now strongest in humanoid-robot retargeting (GMR, NVIDIA SOMA retargeter, UMR) because robot learning pipelines need SMPL-X/BVH to robot motion. Neural skeleton-aware retargeters (R2ET) exist but are older. New video-to-Mixamo pipelines (Motion2MixamoRig) combine pose estimation with retargeting and run on CPU or small GPUs. Typical problems are rest-pose offsets, hand/finger mapping and foot sliding.

## What's still missing

No single open tool maps arbitrary rigs semantically (bone names, proportions, finger and twist bones) without manual mapping; Unity/Godot humanoid bone mapping is built into the engines, not a separate model, so it has no standalone entry.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Animation Retargeting (Blender add-on)](#animation-retargeting-blender-add-on) | tool-app | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | not stated by GitHub; free | maintained |
| [BVH-Motion-Retargeter](#bvh-motion-retargeter) | tool-app | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [dex-retargeting (hand retargeting)](#dex-retargeting-hand-retargeting) | library | 0.5 GB | ≤16 GB | cpu | MIT | maintained |
| [GMR (General Motion Retargeting)](#gmr-general-motion-retargeting) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [Mixaify (Mixamo to Rigify)](#mixaify-mixamo-to-rigify) | tool-app | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | GPL-3.0 (free on GitHub; pay-what-you-like on Gumroad) | active |
| [Motion2MixamoRig](#motion2mixamorig) | tool-app | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [RGB MoCap (toyxyz)](#rgb-mocap-toyxyz) | tool-app | ? | ? | nvidia, cpu | NOASSERTION on GitHub; read the repo licence before commercial use | active |
| [robot_retargeter (SMPL-X to humanoid)](#robot_retargeter-smpl-x-to-humanoid) | library | ? | ? | cpu | not stated on GitHub | active |
| [SOMA Retargeter](#soma-retargeter) | library | ? | ? | nvidia | Apache-2.0 (source; bundled BONES-SEED motion samples used with permission) | active |
| [UMR (Unified Motion Retargeting)](#umr-unified-motion-retargeting) | library | ? | ? | cpu, nvidia | MIT | active |
| [ExpyKit](#expykit) | tool-app | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | free Blender add-on; licence not checked | stale |
| [R2ET (Residual Retargeting)](#r2et-residual-retargeting) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [ReNim](#renim) | tool-app | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | GPL-3.0 | stale |

## Entries

### Animation Retargeting (Blender add-on)

**tool-app** · by Mwni (community) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: not stated by GitHub; free · released 2020 · maintained

- **What it does:** A Blender add-on that transfers animations and poses from one armature to another using a bone-mapping list, then bakes the result.
- **Good at:** Quick Mixamo-to-custom-rig transfers; large user base (about 750 stars).
- **Weak at:** Corrections can reset parts of the rig, and baking has errors in some versions.
- **What people say:** A thread about corrections clearing the rest of the rig has 25 comments; others report location values being lost and baking errors. A Unity-integration request is still open.
- **Links:** [Repo](https://github.com/Mwni/blender-animation-retargeting)
- **Discussion:** [1](https://github.com/Mwni/blender-animation-retargeting/issues/9) · [2](https://github.com/Mwni/blender-animation-retargeting/issues/38)
- **Popularity:** 745 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “This addon enables the transfer of animations and poses from one armature to another.” [source](https://github.com/Mwni/blender-animation-retargeting)
- **Discussions that name it:** [1](https://github.com/Mwni/blender-animation-retargeting/issues/40) · [2](https://github.com/Mwni/blender-animation-retargeting/issues/7)

### BVH-Motion-Retargeter

**tool-app** · by BacteriaJun (community) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2026-01 · active

- **What it does:** A Blender add-on that retargets BVH motion to Mixamo, Unreal Engine 5 and VRM rigs.
- **Good at:** BVH from mocap or AI generators to game rigs, with ready presets.
- **Weak at:** Small, young project.
- **Research note (no link, unverified):** About 80 stars; updated in November 2026.
- **Links:** [Repo](https://github.com/BacteriaJun/BVH-Motion-Retargeter)
- **Popularity:** 77 GitHub stars · licence on record: MIT

### dex-retargeting (hand retargeting)

**library** · by dexsuite / Yuzhe Qin et al. · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023-08 · maintained

- **What it does:** Optimisers that map human hand motion to robot-hand joint targets for teleoperation and imitation.
- **Good at:** Hand-to-robot-hand mapping for many dexterous hands.
- **Weak at:** Hands only; last push August 2025.
- **What people say:** Users mostly bring questions and setup problems: tracking that drifts when a hand rotates on a laptop webcam, an ARM board where its sapien dependency fails, and reproducing it in Isaac Sim. One user asks whether VectorOptimizer or DexPilotOptimizer works better.
- **Links:** [Repo](https://github.com/dexsuite/dex-retargeting) · [Home](https://yzqin.github.io/anyteleop/)
- **Discussion:** [1](https://github.com/dexsuite/dex-retargeting/issues/31) · [2](https://github.com/dexsuite/dex-retargeting/issues/51) · [3](https://github.com/dexsuite/dex-retargeting/issues/6) · [4](https://github.com/dexsuite/dex-retargeting/issues/28)
- **Popularity:** 1,328 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/dexsuite/dex-retargeting/issues/20) · [2](https://github.com/dexsuite/dex-retargeting/issues/62)

### GMR (General Motion Retargeting)

**library** · by Yanjie Ze et al. (Stanford) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2025-08 · active

- **What it does:** Retargets human motion (SMPL-X, BVH, FBX, AMASS, live Xsens) onto many humanoid robots with real-time inverse-kinematics-based optimisation.
- **Good at:** Real-time, CPU-friendly retargeting with many supported robots; forks exist for several robot vendors.
- **Weak at:** Robot-oriented; mapping custom BVH skeletons can give odd results.
- **What people say:** About 2,900 stars and daily commits. Issues include odd results from an Xsens BVH mapping (17 comments) and an 'abnormal retargeting results' report; a feature proposal wants SOMA BVH sources.
- **Links:** [Repo](https://github.com/YanjieZe/GMR)
- **Discussion:** [1](https://github.com/YanjieZe/GMR/issues/87) · [2](https://github.com/YanjieZe/GMR/issues/23)
- **Popularity:** 2,856 GitHub stars · licence on record: MIT

### Mixaify (Mixamo to Rigify)

**tool-app** · by netherby (community) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: GPL-3.0 (free on GitHub; pay-what-you-like on Gumroad) · released 2026-02 · active

- **What it does:** A Blender 5+ add-on that retargets Mixamo FBX animations onto a Rigify rig and bakes the result as FK.
- **Good at:** Three-step workflow: import, scale the Mixamo rig, pick rigs, retarget, bake.
- **Weak at:** Blender 5 or newer only; Mixamo-to-Rigify only.
- **What people say:** On Blender Artists a user could not see the add-on in Blender 5.1; the author answered that the panel sits in the sidebar Item tab, which hides when nothing is selected.
- **Links:** [Repo](https://github.com/netherby/mixaify-retarget)
- **Discussion:** [1](https://blenderartists.org/t/addon-mixaify-mixamo-to-rigify/1630129)
- **Popularity:** 7 GitHub stars · licence on record: GPL-3.0

### Motion2MixamoRig

**tool-app** · by MaxLiu22 (community) · GVHMR weights about 5 GB (+2.7 GB for HaMeR hands) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** Takes a video, estimates human motion with GVHMR (and optionally hands with HaMeR) and retargets it to an Adobe Mixamo-rigged character, exporting GLB.
- **Good at:** Video to Mixamo rig with no mocap suit; runs on CPU in about 8-15 minutes for a 30-second clip.
- **Weak at:** Mixamo FBX rigs exported from other 3D software are not supported yet; upper-torso issues reported.
- **What people say:** About 2,200 stars in three months. Open issues ask for support for 3D-software-exported Mixamo rigs and report upper-torso problems.
- **Links:** [Repo](https://github.com/MaxLiu22/Motion2MixamoRig)
- **Discussion:** [1](https://github.com/MaxLiu22/Motion2MixamoRig/issues/8) · [2](https://github.com/MaxLiu22/Motion2MixamoRig/issues/2)
- **Popularity:** 2,190 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/MaxLiu22/Motion2MixamoRig/issues/1)

### RGB MoCap (toyxyz)

**tool-app** · by toyxyz (community) · memory need unknown · runs on nvidia, cpu · licence: NOASSERTION on GitHub; read the repo licence before commercial use · released 2026-10 · active

- **What it does:** A native Windows video-motion-capture app with contact correction, humanoid retargeting and FBX/VMD export; Linux and macOS exist as separate branches.
- **Good at:** End-to-end video to FBX with an interactive 3D preview.
- **Weak at:** Windows-first; AMD and Linux support were requested and live on branches.
- **What people say:** About 4,500 stars within two months; popular issues ask for Linux, AMD and Unreal Engine support.
- **Links:** [Repo](https://github.com/toyxyz/toyxyz_RGBMocap)
- **Discussion:** [1](https://github.com/toyxyz/toyxyz_RGBMocap/issues/56) · [2](https://github.com/toyxyz/toyxyz_RGBMocap/issues/65)
- **Popularity:** 4,566 GitHub stars
- **Discussions that name it:** [1](https://github.com/toyxyz/toyxyz_RGBMocap/issues/37) · [2](https://github.com/toyxyz/toyxyz_RGBMocap/issues/98) · [3](https://github.com/toyxyz/toyxyz_RGBMocap/issues/32)

### robot_retargeter (SMPL-X to humanoid)

**library** · by ccrpRepo (community) · memory need unknown · runs on cpu · licence: not stated on GitHub · released 2026-06 · active

- **What it does:** A motion-retargeting pipeline from SMPL-X or source robots to target humanoid robots.
- **Good at:** Direct SMPL-X input.
- **Weak at:** No licence stated; small community.
- **Research note (no link, unverified):** About 390 stars.
- **Links:** [Repo](https://github.com/ccrpRepo/robot_retargeter)
- **Popularity:** 394 GitHub stars
- **Discussions that name it:** [1](https://github.com/ccrpRepo/robot_retargeter/issues/1) · [2](https://github.com/ccrpRepo/robot_retargeter/issues/2) · [3](https://github.com/ccrpRepo/robot_retargeter/issues/5)

### SOMA Retargeter

**library** · by NVIDIA · memory need unknown · runs on nvidia · licence: Apache-2.0 (source; bundled BONES-SEED motion samples used with permission) · released 2026-03 · active

- **What it does:** Retargets SOMA-rig BVH motion to humanoid robots using Newton and NVIDIA Warp, with a viewer and a foot stabiliser.
- **Good at:** GPU-accelerated batch retargeting; documented support for customised humanoids.
- **Weak at:** NVIDIA stack; Linux aarch64 USD support is incomplete; its resemblance to GMR was questioned.
- **What people say:** An issue asked whether the pipeline is just GMR with a feet stabiliser; another noted usd-core is not available for Linux aarch64.
- **Links:** [Repo](https://github.com/NVIDIA/soma-retargeter)
- **Discussion:** [1](https://github.com/NVIDIA/soma-retargeter/issues/2) · [2](https://github.com/NVIDIA/soma-retargeter/issues/6)
- **Popularity:** 766 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SOMA Retargeter converts human motion in a SOMA-skeleton BVH file into joint animation for a humanoid robot.” [source](https://github.com/NVIDIA/soma-retargeter)
- **Discussions that name it:** [1](https://github.com/NVIDIA/soma-retargeter/issues/4) · [2](https://github.com/NVIDIA/soma-retargeter/issues/7)

### UMR (Unified Motion Retargeting)

**library** · by hanyang9 (academic) · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2026-09 · active

- **What it does:** A unified retargeting codebase for humanoid and loco-manipulation motion that sits alongside GMR and OmniRetarget-style methods.
- **Good at:** Contact-aware retargeting for manipulation tasks.
- **Weak at:** Young; the BVH-to-SMPL-X converter it relies on was not released at one point.
- **What people say:** Issues ask about the missing BVH-to-SMPL-X converter, licence clarification and loco-manipulation retargeting.
- **Links:** [Repo](https://github.com/hanyang9/UMR)
- **Discussion:** [1](https://github.com/hanyang9/UMR/issues/2) · [2](https://github.com/hanyang9/UMR/issues/8)
- **Popularity:** 535 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/hanyang9/UMR/issues/6) · [2](https://github.com/hanyang9/UMR/issues/7)

### ExpyKit

**tool-app** · by Todor Nikolov (community) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: free Blender add-on; licence not checked · released 2022 · stale

- **What it does:** A Blender add-on described as a bridge between Rigify, Mixamo, game engines and DAZ3D for easy Mixamo-to-Rigify retargeting.
- **Good at:** Rigify-centred workflows where Mixamo clips are common.
- **Weak at:** Compatibility with recent Blender versions was not verified.
- **What people say:** Recommended in Blender forum threads as a free Rigify/Mixamo bridge.
- **Links:** [Home](https://www.blendernation.com/2022/06/04/blender-expy-kit-addon-easy-mixamo-to-rigify-retargeting/)
- **Discussion:** [1](https://www.blendernation.com/2022/06/04/blender-expy-kit-addon-easy-mixamo-to-rigify-retargeting/)

### R2ET (Residual Retargeting)

**neural-model** · by Kebii (academic) · small PyTorch networks params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-03 · stale

- **What it does:** A neural skinned-motion retargeting network that corrects a naive retarget by learning residuals for motion semantics and geometry (CVPR 2023).
- **Good at:** Reduces mesh interpenetration and preserves meaning across different body shapes.
- **Weak at:** Mixamo-style training skeletons only; no commits since early 2025; retargeted output can be jittery.
- **What people say:** A user reported jittery retargeted motion; another asked for the evaluation code that was not released.
- **Links:** [Repo](https://github.com/Kebii/R2ET)
- **Discussion:** [1](https://github.com/Kebii/R2ET/issues/9) · [2](https://github.com/Kebii/R2ET/issues/7)
- **Popularity:** 234 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “R2ET is a neural motion retargeting model that can preserve the source motion semantics and avoid interpenetration in the target motion.” [source](https://github.com/Kebii/R2ET)

### ReNim

**tool-app** · by anasrar (community) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: GPL-3.0 · released 2020-10 · stale

- **What it does:** A node-based Blender add-on for retargeting animation by mapping bones with presets and baking.
- **Good at:** Visual bone-mapping with presets.
- **Weak at:** Source and target rest rotations must match; Mixamo's rotation offset has to be applied manually; no commits since April 2024.
- **Research note (no link, unverified):** Its README warns that the Mixamo armature comes with a rotation offset that must be applied with Ctrl+A first.
- **Links:** [Repo](https://github.com/anasrar/ReNim)
- **Popularity:** 148 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/anasrar/ReNim/issues/18) · [2](https://github.com/anasrar/ReNim/issues/12) · [3](https://github.com/anasrar/ReNim/issues/9) · [4](https://github.com/anasrar/ReNim/issues/10)

## Where to watch

- github.com/YanjieZe
- github.com/NVIDIA (Newton/Warp, ProtoMotions)
- blenderartists.org and BlenderNation add-on posts
- r/blender and r/gamedev
- Godot and Unity humanoid-avatar documentation
