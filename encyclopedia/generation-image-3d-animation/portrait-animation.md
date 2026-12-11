# Portrait animation

*Family: [Generation: image, 3D & animation](README.md) · 22 entries · maturity: moving-fast · researched 2026-12-02*

Animates a single still face image so it moves and talks, driven by a reference video (expression transfer), by audio (talking head) or by a webcam.

**Uses:** Avatars and virtual presenters; Lip-syncing dubbed video; Bringing old photos to life; Live-streaming a stylised avatar; Game NPC faces

## State of play

Two families coexist. Implicit-keypoint models (LivePortrait, Ditto, IMTalker, JoyVASA on top of LivePortrait) are tiny, fast and need only a few GB, which is why LivePortrait, with 19,000+ stars, is the community default and has real-time TensorRT and webcam forks. Diffusion-based models (Hallo, AniPortrait, V-Express, EchoMimic, LatentSync, MuseTalk, PersonaLive) give richer motion and lip-sync but are heavier; the lighter ones now fit 4-12 GB (MuseTalk 1.5 on a 4 GB laptop in fp16, LatentSync 1.5 at 8 GB, EchoMimicV3 at 12 GB, PersonaLive at 12 GB). The largest recent models (Sonic tested on 32 GB, HunyuanPortrait 24 GB, FantasyPortrait on Wan 14B, InfiniteTalk 14B) are outside 16 GB. Licensing is a recurring snag: Wav2Lip, Sonic, InfiniteYou-style checkpoints and several weights are non-commercial, and InsightFace dependencies appear in many pipelines. Open problems: teeth and jaw artefacts, 256-512 px face resolution, expression leakage and RTX 50-series compatibility. A second tier appeared in 2025: Wan2.1-based audio avatars (InfiniteTalk, FantasyPortrait, FantasyTalking, OmniAvatar, StableAvatar) give much richer body and camera motion than the older face-only models, but the 14B ones only fit small cards through offload that moves the weights into system RAM; the 1.3B StableAvatar is the lightest of them.

## What's still missing

No open model that combines audio-driven full-expression animation, 512+ px output, real-time speed and a clean commercial licence in under 16 GB: the best (Sonic, HunyuanPortrait, FantasyPortrait, InfiniteTalk) are 24-32 GB or on 14B bases, and fast ones lack lip-sync. Many 2026 real-time papers (RAP, Teller, MirrorMe, MobilePortrait) have no code.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Ditto](#ditto) | neural-model | 5.8 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [EchoMimicV3 (1.3B)](#echomimicv3-13b) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [FantasyPortrait](#fantasyportrait) | neural-model | 5 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [FantasyTalking](#fantasytalking) | neural-model | 5 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [FasterLivePortrait](#fasterliveportrait) | tool-app | 6 GB | ≤16 GB | nvidia, apple | Code MIT; models keep their own licences | maintained |
| [IMTalker](#imtalker) | neural-model | ? | ? | nvidia | Apache-2.0 | maintained |
| [InfiniteTalk](#infinitetalk) | neural-model | 16 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [JoyVASA](#joyvasa) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | maintained |
| [LatentSync 1.5 / 1.6](#latentsync-15--16) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 code; users asked ByteDance to clarify terms for the 1.5/1.6 weights | maintained |
| [LivePortrait](#liveportrait) | neural-model | 4 GB | ≤16 GB | nvidia, apple | Models MIT on the Hugging Face page; GitHub shows NOASSERTION; InsightFace face detector is non-commercial and commenters said it can be swapped | maintained |
| [MimicTalk](#mimictalk) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | maintained |
| [MuseTalk 1.5](#musetalk-15) | neural-model | 4 GB | ≤16 GB | nvidia | MIT code; weights stated usable for any purpose including commercial, with a caveat to contact the HDTF dataset owner | active |
| [OmniAvatar](#omniavatar) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [PersonaLive](#personalive) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 (academic-research use stated) | active |
| [Rhubarb Lip Sync](#rhubarb-lip-sync) | classical-method | 0.1 GB | ≤16 GB | cpu | Licence file present, type not read | maintained |
| [StableAvatar](#stableavatar) | neural-model | 3 GB | ≤16 GB | nvidia | MIT | active |
| [AniPortrait](#aniportrait) | neural-model | ? | ? | nvidia | Apache-2.0 | stale |
| [FLOAT](#float) | neural-model | ? | ? | nvidia | Non-commercial (CC BY-NC-ND 4.0 per README); research use only | stale |
| [Hallo](#hallo) | neural-model | ? | ? | nvidia | MIT | stale |
| [SadTalker](#sadtalker) | neural-model | ? | ? | nvidia | README says licence updated to Apache-2.0 with the non-commercial restriction removed; GitHub shows NOASSERTION | superseded |
| [V-Express](#v-express) | neural-model | 8 GB | ≤16 GB | nvidia | Code academic and commercial; released checkpoints research-only | stale |
| [Wav2Lip](#wav2lip) | neural-model | ? | ? | nvidia | Personal, research and non-commercial use only; pretrained models trained on LRS2 prohibit commercial use | superseded |

## Entries

### Ditto

**neural-model** · by Ant Group · motion-space diffusion with ONNX/TensorRT params · needs about 5.8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-01 · maintained

- **What it does:** ACM MM 2025 real-time talking-head synthesis: audio-driven diffusion in a motion space that drives a renderer; weights on Hugging Face in ONNX, TensorRT and PyTorch (July 2025).
- **Good at:** Apache-2.0 and real-time oriented; training code released Nov 2025.
- **Weak at:** Prebuilt TensorRT engines need Ampere or newer; tested only on an A100; no VRAM figures given.
- **Links:** [Hugging Face](https://huggingface.co/digital-avatar/ditto-talkinghead) · [Repo](https://github.com/antgroup/ditto-talkinghead)
- **Popularity:** 943 GitHub stars · 42 Hugging Face likes · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/antgroup/ditto-talkinghead/pull/74) · [2](https://github.com/antgroup/ditto-talkinghead/issues/2)

### EchoMimicV3 (1.3B)

**neural-model** · by Ant Group · 1.3B on Wan2.1-Fun-1.3B-InP params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** AAAI 2026 unified audio- and text-driven portrait and half-body animation built on a 1.3B Wan model; the Flash weights (Jan 2026) list a 12 GB requirement and ComfyUI support runs on 16 GB.
- **Good at:** Small enough for a 12 GB card yet does body as well as face; Apache-2.0.
- **Weak at:** Higher audio CFG improves sync but lowers visual quality; body animation needs 15-25 steps versus 5 for faces.
- **What people say:** Users hit VRAM trouble early: one reported that even a 4090 could not run V3, and another with a 24 GB RTX 3090 still got out-of-memory errors in the Gradio app despite shortening the inference length. A quantized Gradio UI (app_mm.py) was released that needs at least 12 GB, though it reportedly takes about 7 minutes to render a 5-second video, and a community PR added a Gradio demo as well.
- **Links:** [Repo](https://github.com/antgroup/echomimic_v3)
- **Discussion:** [1](https://github.com/antgroup/echomimic_v3/issues/11) · [2](https://github.com/antgroup/echomimic_v3/issues/47) · [3](https://github.com/antgroup/echomimic_v3/issues/24) · [4](https://github.com/antgroup/echomimic_v3/pull/10)
- **Popularity:** 1,145 GitHub stars · licence on record: Apache-2.0

### FantasyPortrait

**neural-model** · by Fantasy-AMAP (Alibaba AMAP) · expression adapter on Wan2.1-I2V-14B params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** Animates one or several portrait images from driving videos with an expression-augmented diffusion transformer, including cross-subject and multi-person cases.
- **Good at:** Multi-person portraits with separate drivers; README measured about 5 GB at zero persistent parameters on an A100.
- **Weak at:** 5 GB mode is slow (about 42 s per step) and relies on the 14B base sitting in system RAM, so the real constraint is RAM; flash attention required.
- **What people say:** Users are interested in the model and ask about hardware requirements and a Replicate listing, but most of the feedback is troubleshooting. Reported problems include blurry output with a grid-like overlay and a Triton compilation error in the ComfyUI workflow, and others ask for the CogVLM2 training prompts and clarification of the paper's architecture figure.
- **Links:** [Hugging Face](https://huggingface.co/acvlab/FantasyPortrait) · [Repo](https://github.com/Fantasy-AMAP/fantasy-portrait) · [Paper](https://arxiv.org/abs/2507.12956)
- **Discussion:** [1](https://github.com/Fantasy-AMAP/fantasy-portrait/issues/3) · [2](https://github.com/Fantasy-AMAP/fantasy-portrait/issues/14) · [3](https://github.com/Fantasy-AMAP/fantasy-portrait/issues/16) · [4](https://github.com/Fantasy-AMAP/fantasy-portrait/issues/11) · [5](https://github.com/Fantasy-AMAP/fantasy-portrait/issues/10) · [6](https://github.com/Fantasy-AMAP/fantasy-portrait/issues/4)
- **Popularity:** 511 GitHub stars · 38 Hugging Face likes · licence on record: apache-2.0

### FantasyTalking

**neural-model** · by Fantasy-AMAP · audio adapter on Wan2.1-I2V-14B-720P params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** Talking portrait video from an image, audio and optional text prompt, with coherent facial and body motion.
- **Good at:** README measured about 5 GB VRAM with zero persistent parameters (slow), 20 GB with 7B persistent.
- **Weak at:** 14B base needs large system RAM in the low-VRAM mode; several multi-GB downloads; lip sync depends on audio-CFG tuning.
- **What people say:** The GitHub issues show people are interested in using their own audio and in other languages like Mandarin and Japanese. Reported problems include running out of memory on a 32GB RTX 5090 even at minimal settings, a fence-like mesh artifact when parallelizing inference across eight GPUs, and the first few frames flickering from dark to bright. One user was also confused that the face encoder and motion module described for the model don't seem to be in the released code.
- **Links:** [Repo](https://github.com/Fantasy-AMAP/fantasy-talking)
- **Discussion:** [1](https://github.com/Fantasy-AMAP/fantasy-talking/issues/17) · [2](https://github.com/Fantasy-AMAP/fantasy-talking/issues/1) · [3](https://github.com/Fantasy-AMAP/fantasy-talking/issues/52) · [4](https://github.com/Fantasy-AMAP/fantasy-talking/issues/54) · [5](https://github.com/Fantasy-AMAP/fantasy-talking/issues/22) · [6](https://github.com/Fantasy-AMAP/fantasy-talking/issues/5)
- **Popularity:** 1,630 GitHub stars · licence on record: Apache-2.0

### FasterLivePortrait

**tool-app** · by warmshao (community) · LivePortrait via ONNX/TensorRT params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: Code MIT; models keep their own licences · released 2024-07 · maintained

- **What it does:** Real-time LivePortrait using TensorRT or ONNX Runtime with webcam mode, Gradio UI, multi-face support, JoyVASA audio driving and Kokoro-82M text-to-video; author reports 30+ fps on an RTX 3090.
- **Good at:** Real-time webcam avatars; Windows integrated package and Docker image.
- **Weak at:** TensorRT 8.x only (10.x incompatible); custom grid_sample plugin; CPU impractical; macOS slow; RTX 50-series trouble. VRAM figure is an estimate.
- **What people say:** Issues show RTX 50-series users unable to run it and ask for one-click packages and full-body driving; a commenter points to PersonaLive as the newer real-time option.
- **Links:** [Repo](https://github.com/warmshao/FasterLivePortrait)
- **Discussion:** [1](https://github.com/warmshao/FasterLivePortrait/issues/195)
- **Popularity:** 1,218 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43428432) · [2](https://github.com/warmshao/FasterLivePortrait/issues/14) · [3](https://github.com/warmshao/FasterLivePortrait/issues/136) · [4](https://github.com/warmshao/FasterLivePortrait/issues/160) · [5](https://github.com/warmshao/FasterLivePortrait/issues/112)

### IMTalker

**neural-model** · by BIGAI NLCo · implicit-motion generator and renderer params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-11 · maintained

- **What it does:** Efficient audio- or video-driven talking face at 512x512 with head-pose and gaze inputs; authors report about 42 fps audio-driven on an RTX 4090.
- **Good at:** Fast and small-footprint design, with Apache-2.0 weights on Hugging Face.
- **Weak at:** Head-and-face only; mostly English training data; complex backgrounds cause jitter; no VRAM figure published.
- **Research note (no link, unverified):** Brand-new project.
- **Links:** [Repo](https://github.com/bigai-nlco/IMTalker) · [Paper](https://arxiv.org/abs/2511.22167)
- **Popularity:** 202 GitHub stars · licence on record: Apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Since our model is explicitly trained on facial data, it does not support full-body video generation.” [source](https://github.com/bigai-nlco/IMTalker)

### InfiniteTalk

**neural-model** · by MeiGen-AI · audio adapter on Wan2.1-I2V-14B-480P params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** Audio-driven video dubbing or image-to-video talking avatar with unlimited-length streaming and multi-person support; syncs lips plus head, body and expression.
- **Good at:** Long (about a minute and more) talking clips; fp8 build and a zero-persistent-parameter low-VRAM flag; 4-8 step LoRAs.
- **Weak at:** 14B base: borderline for 16 GB even with fp8, so treat as the heaviest tier in this catalog; color drift after about a minute; FusionX LoRA worsens ID preservation.
- **What people say:** The HN posts about InfiniteTalk read as promotional, so the practitioner reports come from GitHub issues. Users call it excellent work and run it in ComfyUI with Kijai's workflow, but they ask whether image-to-video is capped in length. They also report poor lip-sync timing with Japanese audio, background people lip-syncing along with the main speaker, motion that looks exaggerated and jerky compared with MultiTalk, and install trouble with flash_attn and numpy versions.
- **Links:** [Hugging Face](https://huggingface.co/MeiGen-AI/InfiniteTalk) · [Repo](https://github.com/MeiGen-AI/InfiniteTalk) · [Paper](https://arxiv.org/abs/2508.14033)
- **Discussion:** [1](https://github.com/MeiGen-AI/InfiniteTalk/issues/10) · [2](https://github.com/MeiGen-AI/InfiniteTalk/issues/69) · [3](https://github.com/MeiGen-AI/InfiniteTalk/issues/70) · [4](https://github.com/MeiGen-AI/InfiniteTalk/issues/65) · [5](https://github.com/MeiGen-AI/InfiniteTalk/issues/177) · [6](https://github.com/MeiGen-AI/InfiniteTalk/issues/77)
- **Popularity:** 8,516 GitHub stars · 249 Hugging Face likes · 231,426 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Given an input video and audio track, InfiniteTalk synthesizes a new video with accurate lip synchronization while simultaneously aligning head movements, body posture, and facial expressions with the audio.” [source](https://huggingface.co/MeiGen-AI/InfiniteTalk)

### JoyVASA

**neural-model** · by jdh-algo · diffusion transformer motion generator on top of LivePortrait params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-11 · maintained

- **What it does:** Audio-driven talking portrait and animal animation: a diffusion transformer turns audio (wav2vec2 or Chinese HuBERT) into motion that drives LivePortrait's 3D keypoints, with sliding-window long videos.
- **Good at:** Adds audio driving to the LivePortrait stack at small cost; bilingual; tested on an 8 GB laptop RTX 4060.
- **Weak at:** wav2vec2 motion model not yet released; animal mode needs an optional MultiScaleDeformableAttention build; mismatched mode and image gives wrong results.
- **What people say:** The relevant reports are GitHub issues that mostly concern setup and output quality. Users hit Windows errors, dependency trouble on CUDA 11.5, and a case where custom audio produced no output video while the bundled example audio worked. Others say frame transitions look harsh and not smooth, and one raised a concern about how training handles short motion sequences by repeating them.
- **Links:** [Repo](https://github.com/jdh-algo/JoyVASA) · [Paper](https://arxiv.org/abs/2411.09209)
- **Discussion:** [1](https://github.com/jdh-algo/JoyVASA/issues/5) · [2](https://github.com/jdh-algo/JoyVASA/issues/7) · [3](https://github.com/jdh-algo/JoyVASA/issues/14) · [4](https://github.com/jdh-algo/JoyVASA/issues/31) · [5](https://github.com/jdh-algo/JoyVASA/issues/30)
- **Popularity:** 888 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “In this paper, we propose JoyVASA, a diffusion-based method for generating facial dynamics and head motion in audio-driven facial animation.” [source](https://github.com/jdh-algo/JoyVASA)
- **When to use it, from the project's page** (picked by a model, not rewritten): “With the decoupled facial representation and the identity-independent motion generation process, JoyVASA extends beyond human portraits to animate animal faces seamlessly.” [source](https://github.com/jdh-algo/JoyVASA)

### LatentSync 1.5 / 1.6

**neural-model** · by ByteDance · Stable Diffusion based latent diffusion with Whisper audio params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 code; users asked ByteDance to clarify terms for the 1.5/1.6 weights · released 2024-12 · maintained

- **What it does:** End-to-end audio-conditioned latent diffusion lip-sync: video plus audio in, lip-synced video out, no intermediate motion representation; 1.6 (Jun 2025) trains at 512x512.
- **Good at:** High-quality lip-sync on real and stylised faces; Gradio UI and ComfyUI wrapper.
- **Weak at:** 1.5 inference needs 8 GB, 1.6 about 18 GB; a T4 ran out of memory until fp16 and VAE slicing were forced; static plates can dissolve the lip line and smear teeth; higher guidance causes jitter.
- **What people say:** A T4 user showed fp16 plus VAE slicing makes it fit in about 5.5 GiB; others complained about teeth rendering, RTX 50-series compatibility and unclear commercial weight licences.
- **Links:** [Repo](https://github.com/bytedance/LatentSync)
- **Discussion:** [1](https://github.com/bytedance/LatentSync/issues/374)
- **Popularity:** 6,369 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We present *LatentSync*, an end-to-end lip-sync method based on audio-conditioned latent diffusion models without any intermediate motion representation, diverging from previous diffusion-based lip-sync methods based on pixel-space diffusion or two-stage generation.” [source](https://github.com/bytedance/LatentSync)
- **Discussions that name it:** [1](https://github.com/bytedance/LatentSync/issues/67) · [2](https://github.com/bytedance/LatentSync/issues/151) · [3](https://github.com/bytedance/LatentSync/issues/268) · [4](https://github.com/bytedance/LatentSync/issues/35)

### LivePortrait

**neural-model** · by Kuaishou (KlingAIResearch) · five small modules (about 130M parameters total, per the model card table) params · needs about 4 GB of memory (estimate) · runs on nvidia, apple · licence: Models MIT on the Hugging Face page; GitHub shows NOASSERTION; InsightFace face detector is non-commercial and commenters said it can be swapped · released 2024-07 · maintained

- **What it does:** Efficient implicit-keypoint portrait animation with stitching and retargeting control: drives a source image or video from a driving video or motion template, with expression/pose editing, regional control and an animals mode for cats and dogs.
- **Good at:** Very fast and small (per-module times under 8 ms on an RTX 4090), controllable, huge ecosystem of ComfyUI nodes, web UIs and real-time forks.
- **Weak at:** No lip-sync from audio by itself; large head rotations deform faces; jaw-open often creates unwanted teeth; Apple Silicon is about 20x slower than an RTX 4090; animals mode is Linux/Windows NVIDIA only. Footprint figure is an estimate from the small module sizes, not published.
- **What people say:** On Hacker News people called it fast and impressive, with caveats: slight head bobbing, deformation on large rotations and a licensing question about InsightFace that the author answered by pointing to MIT code and a swappable detector. Issues now cover fp16 overflow on CPU, memory leaks on long video and unwanted teeth.
- **Links:** [Hugging Face](https://huggingface.co/KwaiVGI/LivePortrait) · [Repo](https://github.com/KlingAIResearch/LivePortrait) · [Paper](https://arxiv.org/abs/2407.03168)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40876840) · [2](https://github.com/KlingAIResearch/LivePortrait/issues/565)
- **Popularity:** 19,662 GitHub stars · 521 Hugging Face likes · 28,333 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43428432) · [2](https://github.com/KlingAIResearch/LivePortrait/issues/126) · [3](https://github.com/KlingAIResearch/LivePortrait/issues/53)

### MimicTalk

**neural-model** · by yerfor (NeurIPS 2024) · per-identity adapted Real3D-Portrait params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024 · maintained

- **What it does:** Fine-tunes a 3D talking-face model on a short video of one person (about 10 minutes for 2,000 steps per README), then drives it with audio plus optional style and pose videos.
- **Good at:** Personalized, expressive 3D-aware faces; training reported at about 8 GB for batch size 1.
- **Weak at:** Setup needs the BFM 3DMM model and many checkpoints; static pose unless you supply a pose video; consent disclaimer.
- **What people say:** The only relevant reports are GitHub issues. One user followed the README but could not reproduce the paper's quality, calling the results unsatisfactory. Others hit setup and runtime problems, including a segmentation fault during inference, a memory error and a missing config directory when training, and a failure loading the background image during training data loading. Early on, someone also asked whether the code would be released.
- **Links:** [Repo](https://github.com/yerfor/MimicTalk)
- **Discussion:** [1](https://github.com/yerfor/MimicTalk/issues/13) · [2](https://github.com/yerfor/MimicTalk/issues/58) · [3](https://github.com/yerfor/MimicTalk/issues/6) · [4](https://github.com/yerfor/MimicTalk/issues/34) · [5](https://github.com/yerfor/MimicTalk/issues/10) · [6](https://github.com/yerfor/MimicTalk/issues/1)
- **Popularity:** 829 GitHub stars · licence on record: MIT

### MuseTalk 1.5

**neural-model** · by Tencent Music Lyra Lab · single-step latent inpainting UNet (SD 1.4) with whisper-tiny params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT code; weights stated usable for any purpose including commercial, with a caveat to contact the HDTF dataset owner · released 2024-04 · active

- **What it does:** Real-time lip-sync that inpaints the mouth region of an existing face video or image in a frozen VAE's latent space, not a diffusion process; 1.5 (Mar 2025) improves clarity and identity.
- **Good at:** Runs on a 4 GB laptop GPU in fp16 and the authors cite 30+ fps on a V100; MIT licence; training code released.
- **Weak at:** Face region only 256x256, so pair with a super-resolution model; can lose mustaches and lip shape; frame-by-frame jitter; static photo input is a feature request.
- **What people say:** Users asked the maintainers to clarify licensing because GitHub shows NOASSERTION; another posted a working RTX 5060 Ti Blackwell setup with Python 3.12 and a mediapipe patch.
- **Links:** [Repo](https://github.com/TMElyralab/MuseTalk)
- **Discussion:** [1](https://github.com/TMElyralab/MuseTalk/issues/428) · [2](https://github.com/TMElyralab/MuseTalk/issues/409)
- **Popularity:** 7,118 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/TMElyralab/MuseTalk/issues/81) · [2](https://github.com/TMElyralab/MuseTalk/issues/334) · [3](https://github.com/TMElyralab/MuseTalk/issues/32) · [4](https://github.com/TMElyralab/MuseTalk/issues/184)

### OmniAvatar

**neural-model** · by Omni-Avatar · 1.3B and 14B Wan2.1-based params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-06 · maintained

- **What it does:** Audio-driven full-body avatar video with adaptive body animation from prompt, reference image and audio; 14B weights June 2025, 1.3B in July 2025.
- **Good at:** 14B drops to 8 GB with zero persistent parameters (22 s per step on A800); the 1.3B variant is the realistic small option.
- **Weak at:** 480p only; quality depends heavily on prompt; overlap setting trades coherence for error build-up; needs separate Wan2.1 and wav2vec downloads.
- **What people say:** The comments are mostly GitHub issues about practical hurdles rather than praise. Users with little VRAM try the 1.3B model and ask for 14B output to compare, while others struggle to run multi-GPU inference on 4090s and to get it working on RTX 50-series cards under Windows. People trying to reproduce training report difficulty, such as no lip-sync alignment after days of training, and ask for details on input setup and data-cleaning thresholds.
- **Links:** [Repo](https://github.com/Omni-Avatar/OmniAvatar) · [Paper](https://arxiv.org/abs/2506.18866)
- **Discussion:** [1](https://github.com/Omni-Avatar/OmniAvatar/issues/19) · [2](https://github.com/Omni-Avatar/OmniAvatar/issues/21) · [3](https://github.com/Omni-Avatar/OmniAvatar/issues/23) · [4](https://github.com/Omni-Avatar/OmniAvatar/issues/70) · [5](https://github.com/Omni-Avatar/OmniAvatar/issues/52) · [6](https://github.com/Omni-Avatar/OmniAvatar/issues/37)
- **Popularity:** 1,876 GitHub stars · licence on record: Apache-2.0

### PersonaLive

**neural-model** · by GVCLab · diffusion on Stable Diffusion image-variations base params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (academic-research use stated) · released 2025-12 · active

- **What it does:** CVPR 2026 real-time streamable diffusion framework for live-streaming portrait animation of unlimited length; TensorRT conversion roughly doubles speed.
- **Good at:** Genuinely streaming diffusion; 12 GB for long offline videos; training code released May 2026.
- **Weak at:** xformers partly incompatible with RTX 50-series; bundled TensorRT engine built on H100 should be rebuilt locally; latency depends on device.
- **What people say:** Users report that offline inference on a longer video renders well, but getting the 25fps online mode to run smoothly is harder: the shipped TensorRT engine is built for an H100 and has to be rebuilt with torch2trt.py on other GPUs. Setup problems are common in the issues, including dependency build errors on Windows, a CUDA-less torch install breaking the TRT conversion, xformers failing on RTX 50-series Blackwell cards, and the online demo stuck on "Wait..." on an RTX 3090.
- **Links:** [Repo](https://github.com/GVCLab/PersonaLive)
- **Discussion:** [1](https://github.com/GVCLab/PersonaLive/issues/8) · [2](https://github.com/GVCLab/PersonaLive/issues/10) · [3](https://github.com/GVCLab/PersonaLive/issues/6) · [4](https://github.com/GVCLab/PersonaLive/issues/54) · [5](https://github.com/GVCLab/PersonaLive/issues/34)
- **Popularity:** 4,277 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We present PersonaLive, a real-time and streamable diffusion framework capable of generating infinite-length portrait animations.” [source](https://github.com/GVCLab/PersonaLive)

### Rhubarb Lip Sync

**classical-method** · by Daniel Wolf · PocketSphinx speech recognition (not a generative model) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Licence file present, type not read · released unknown · maintained

- **What it does:** Command-line tool that derives 2D mouth-shape timing from a recording using speech recognition, outputting TSV, XML, JSON and Moho/OpenToonz data for After Effects, Spine, Vegas and others.
- **Good at:** Not neural video generation: it drives 2D cartoon mouths deterministically on a CPU and is a standard in 2D indie animation.
- **Weak at:** English-tuned (a phonetic recogniser handles other languages); only a small set of mouth shapes (A-F plus optional G, H, X).
- **What people say:** Users like it for turning audio into 2D mouth-shape timing for tools such as Spine and After Effects. Reported issues include a crash on a WAV that starts with music, and requests for other languages and Spine skin placeholders. A streaming developer found the latency too high for real-time use, and a C++20 library refactor was proposed to ease embedding.
- **Links:** [Repo](https://github.com/DanielSWolf/rhubarb-lip-sync)
- **Discussion:** [1](https://github.com/DanielSWolf/rhubarb-lip-sync/issues/25) · [2](https://github.com/DanielSWolf/rhubarb-lip-sync/issues/5) · [3](https://github.com/DanielSWolf/rhubarb-lip-sync/issues/108) · [4](https://news.ycombinator.com/item?id=46774352) · [5](https://github.com/DanielSWolf/rhubarb-lip-sync/pull/175)
- **Popularity:** 2,836 GitHub stars

### StableAvatar

**neural-model** · by Francis-Rings · StableAvatar-1.3B on Wan2.1-1.3B params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-08 · active

- **What it does:** Infinite-length, identity-preserving audio-driven avatar video from a reference image, audio and prompt at 512x512, 480x832 or 832x480.
- **Good at:** Small 1.3B base: about 18 GB full-load, roughly half with model CPU offload, about 3 GB with sequential offload (slower); about 3 minutes for 5 s at 480x832 on an RTX 4090.
- **Weak at:** Output has no audio track (mux with ffmpeg); background music hurts sync; VAE decode of very long clips needs a lot of memory; Blackwell needs a cu128 torch build.
- **What people say:** Users praise the easy installation, but GitHub issues report mixed results: with TeaCache enabled, noise is not eliminated, and without it, lip sync is poor, though a 10-second clip took about three minutes and used roughly 28 GB of VRAM. Others report garbled frames, different outputs between single-GPU and multi-GPU inference, an attention assertion error when running the 14B model with DeepSpeed ZeRO-3, and setup errors on Windows and with checkpoint loading.
- **Links:** [Hugging Face](https://huggingface.co/FrancisRing/StableAvatar) · [Repo](https://github.com/Francis-Rings/StableAvatar) · [Paper](https://arxiv.org/abs/2508.08248)
- **Family** (as declared on Hugging Face): quantized from [Wan-AI/Wan2.1-T2V-14B](https://huggingface.co/Wan-AI/Wan2.1-T2V-14B)
- **Discussion:** [1](https://github.com/Francis-Rings/StableAvatar/issues/17) · [2](https://github.com/Francis-Rings/StableAvatar/issues/31) · [3](https://github.com/Francis-Rings/StableAvatar/issues/50) · [4](https://github.com/Francis-Rings/StableAvatar/issues/54) · [5](https://github.com/Francis-Rings/StableAvatar/issues/33) · [6](https://github.com/Francis-Rings/StableAvatar/issues/63)
- **Popularity:** 1,275 GitHub stars · 80 Hugging Face likes · 221 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Conditioned on a reference image and audio, StableAvatar integrates tailored training and inference modules to enable infinite-length video generation.” [source](https://huggingface.co/FrancisRing/StableAvatar)

### AniPortrait

**neural-model** · by Zejun Yang et al. · Stable Diffusion 1.5 pipeline params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024-03 · stale

- **What it does:** Audio-driven, face-reenactment (vid2vid) and pose-driven portrait animation with an audio2pose model on SD1.5 and wav2vec2.
- **Good at:** Three modes in one repo; Apache-2.0; 5,000 stars.
- **Weak at:** Generation is slow without a frame-interpolation flag; head pose control needs a separate pose file; training needs preprocessing of VFHQ/CelebV-HQ.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Zejun-Yang/AniPortrait)
- **Popularity:** 5,010 GitHub stars · licence on record: Apache-2.0

### FLOAT

**neural-model** · by DeepBrain AI (ICCV 2025) · flow-matching in a motion latent space params · memory need unknown · runs on nvidia · licence: Non-commercial (CC BY-NC-ND 4.0 per README); research use only · released 2025-02 · stale

- **What it does:** Audio-driven talking portrait from one image using flow matching in a learned motion latent, with emotion inferred from audio or set to one of seven labels.
- **Good at:** Few sampling steps and lower memory than pixel diffusion; emotion control.
- **Weak at:** Frontal heads only; heavy background music hurts it; inference code only, no training code; non-commercial.
- **Research note (no link, unverified):** README calls it a one-time research code drop; commercial use needs contacting the authors.
- **Links:** [Repo](https://github.com/deepbrainai-research/float)
- **Popularity:** 498 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “This paper presents FLOAT, an audio-driven talking portrait video generation method based on flow matching generative model.” “Instead of a pixel-based latent space, we take advantage of a learned orthogonal motion latent space, enabling efficient generation and editing of temporally consistent motion.” [source](https://github.com/deepbrainai-research/float)

### Hallo

**neural-model** · by Fudan Generative Vision · Stable Diffusion 1.5 plus AnimateDiff params · memory need unknown · runs on nvidia · licence: MIT · released 2024-06 · stale

- **What it does:** Hierarchical audio-driven portrait animation on SD1.5 with AnimateDiff motion modules; Hallo2 (long, high resolution) and Hallo3 (video-DiT) followed.
- **Good at:** MIT licence, training code, widely cited baseline.
- **Weak at:** Tested only on A100 and no VRAM figure; square face crops covering 50-70% of frame, English WAV audio; 114 open issues; no commits since 2024-09.
- **Research note (no link, unverified):** Open issues include Windows problems, frame loss and sensitivity to audio volume.
- **Links:** [Repo](https://github.com/fudan-generative-vision/hallo)
- **Popularity:** 8,677 GitHub stars · licence on record: MIT

### SadTalker

**neural-model** · by OpenTalker · 3D motion coefficients plus face renderer params · memory need unknown · runs on nvidia · licence: README says licence updated to Apache-2.0 with the non-commercial restriction removed; GitHub shows NOASSERTION · released 2022-11 · superseded

- **What it does:** CVPR 2023 single-image audio-driven talking head via 3D motion coefficients; the long-time default in Stable Diffusion web UIs and tutorials.
- **Good at:** Runs on modest GPUs; huge tutorial ecosystem; has a full-body mode.
- **Weak at:** Faces rendered at 256 (a 512 'beta' exists); the repo has 632 open issues and no changelog entry since mid-2023.
- **Research note (no link, unverified):** The repo shows 632 open issues and 43 open pull requests, so maintainer capacity is clearly saturated.
- **Links:** [Repo](https://github.com/OpenTalker/SadTalker) · [Paper](https://arxiv.org/abs/2211.12194)
- **Popularity:** 14,235 GitHub stars

### V-Express

**neural-model** · by Tencent AI Lab · diffusion with V-Kps conditioning params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Code academic and commercial; released checkpoints research-only · released 2024-05 · stale

- **What it does:** Talking-head video from a reference portrait, audio and optional keypoint video, with balanced conditioning so audio is not drowned out by pose; peak about 8 GB on a V100 with --save_gpu_memory.
- **Good at:** Works in three modes (fixed face, video-driven, retarget); training code released Oct 2024.
- **Weak at:** Naive retargeting; slow on long audio (about 2,600 s for 31 s); English works best; checkpoints are research-only.
- **What people say:** One commenter says V-Express appeared to be a fully working open-source release when it came out, noting it was linked from discussion of the EMO project.
- **Links:** [Repo](https://github.com/tencent-ailab/V-Express)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40698979)
- **Popularity:** 2,355 GitHub stars

### Wav2Lip

**neural-model** · by Rudrabha Mukhopadhyay et al. · GAN lip-sync with SyncNet expert params · memory need unknown · runs on nvidia · licence: Personal, research and non-commercial use only; pretrained models trained on LRS2 prohibit commercial use · released 2020-08 · superseded

- **What it does:** The classic speech-to-lip generator that re-renders the mouth region of a video to match any audio, including CGI faces and synthetic voices.
- **Good at:** Ubiquitous baseline; trivial pipeline; wrapped by countless Wav2Lip-GFPGAN style repos.
- **Weak at:** Low-resolution mouths (needs separate face enhancement); two-mouth artefacts without --nosmooth; the README itself points users to a hosted API with 'much higher quality'.
- **Research note (no link, unverified):** The README admits fine-tuning on a few minutes of a single speaker may give poor results and calls it an unsolved research problem.
- **Links:** [Repo](https://github.com/Rudrabha/Wav2Lip)
- **Popularity:** 13,302 GitHub stars

## Where to watch

- KlingAIResearch/LivePortrait issues (ecosystem hub)
- warmshao/FasterLivePortrait and GVCLab/PersonaLive for real-time
- antgroup (EchoMimic, Ditto)
- bytedance/LatentSync and TMElyralab/MuseTalk
- r/StableDiffusion, r/comfyui, r/aivideo
- arXiv cs.CV 'portrait animation' (2026 entries: Emo-LiveSync, SyncCache, Knot Forcing)
