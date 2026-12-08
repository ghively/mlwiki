# Talking-head video

*Family: [Generation: video, music & sound](README.md) · 18 entries · maturity: moving-fast · researched 2026-12-02*

Animates a single portrait (or a character) into a speaking or expressive video from audio and/or a driving video.

**Uses:** virtual presenters and avatars; dubbing a still image; VTubers and character puppeteering; interactive agents with a face

## State of play

Open talking-head work split into two lines: small, fast portrait animators (LivePortrait, Ditto, Ampixa TalkingHead at 173 MB, PersonaLive, SoulX-FlashHead) and large audio-driven video DiTs (InfiniteTalk, Wan2.2-S2V, LongCat-Video-Avatar, OmniAvatar, Kandinsky S2V, LTX-2.3 A2V) that animate the whole figure. GGUF, ONNX and C++ ports (audio.cpp, Ditto-GGUF) bring both to 8-16 GB or browsers. SadTalker and Hallo are legacy. Problems are licences (InsightFace non-commercial inside LivePortrait/Ditto-style pipelines), real-time claims that need multi-GPU, and long-clip identity drift.

## What's still missing

No open model combines real-time speed, full-body expressiveness and commercial-safe licensing on 16 GB; Hallo-Live (2 H200) and SkyReels-V3-A2V (19B), HunyuanVideo-Avatar and LiveAvatar-14B-class models are too large for most GPUs.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Ampixa TalkingHead](#ampixa-talkinghead) | neural-model | 2 GB | ≤16 GB | apple, nvidia, cpu, browser | Apache-2.0 | active |
| [audio.cpp (LatentSync, SoulX-FlashHead, TalkingHead, DITTO ports)](#audiocpp-latentsync-soulx-flashhead-talkinghead-ditto-ports) | library | 4 GB | ≤16 GB | cpu, nvidia, amd, apple, browser | Apache-2.0 | active |
| [Ditto](#ditto) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [EchoMimic V2 / V3](#echomimic-v2--v3) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [InfiniteTalk (video-to-video dubbing)](#infinitetalk-video-to-video-dubbing) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Kandinsky S2V 1.0 Lite](#kandinsky-s2v-10-lite) | neural-model | 12 GB | ≤16 GB | nvidia | MIT | active |
| [LivePortrait](#liveportrait) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu, browser | MIT code; face-detector weights from InsightFace are non-commercial | maintained |
| [LiveTalking](#livetalking) | tool-app | 6 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [LongCat-Video-Avatar 1.5 / 1.6](#longcat-video-avatar-15--16) | neural-model | 14 GB | ≤16 GB | nvidia | MIT | active |
| [LTX-2.3 audio-to-video (talking and singing avatars)](#ltx-23-audio-to-video-talking-and-singing-avatars) | neural-model | 12 GB | ≤16 GB | nvidia, apple | LTX-2 Community License | active |
| [MuseTalk 1.5](#musetalk-15) | neural-model | 6 GB | ≤16 GB | nvidia, apple | MIT | active |
| [OmniAvatar 1.3B / 14B](#omniavatar-13b--14b) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [PersonaLive](#personalive) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [SoulX-FlashHead 1.3B (Lite and Pro)](#soulx-flashhead-13b-lite-and-pro) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 weights (card lists 'other' for third-party parts) | active |
| [Wan2.2-S2V-14B](#wan22-s2v-14b) | neural-model | 12 GB | ≤16 GB | nvidia, amd | Apache-2.0 | maintained |
| [Hallo / Hallo2 / Hallo3](#hallo--hallo2--hallo3) | neural-model | 12 GB | ≤16 GB | nvidia | MIT (Hallo, Hallo2); Hallo3 follows the CogVideoX licence of its base | stale |
| [SadTalker](#sadtalker) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | stale |
| [Talking Head Anime 3](#talking-head-anime-3) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | stale |

## Entries

### Ampixa TalkingHead

**neural-model** · by Ampixa · about 173 MB distilled from Ditto params · needs about 2 GB of memory (estimate) · runs on apple, nvidia, cpu, browser · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A distilled Ditto pipeline that turns one photo and a speech clip into a lip-synced talking video in real time on a laptop (Apple Silicon ANE path) and in the browser; English and Nepali.
- **Good at:** Tiny (173 MB), real-time on laptops and in the browser, works with streaming audio via audio.cpp.
- **Weak at:** Early, limited languages and head motion range; very few external reports.
- **What people say:** The only feedback available is a GitHub issue from an M1 Mac user who hit install failures: pip reported dependency conflicts with packages like mlx-audio, tts, gradio, protobuf, and numpy versions. Nothing yet speaks to output quality or real-time performance.
- **Links:** [Hugging Face](https://huggingface.co/audio-cpp/TalkingHead-GGUF) · [Repo](https://github.com/Ampixa/talkinghead)
- **Family** (as declared on Hugging Face): quantized from [ampixa/talkinghead](https://huggingface.co/ampixa/talkinghead)
- **Discussion:** [1](https://github.com/Ampixa/talkinghead/issues/2)
- **Popularity:** 100 GitHub stars · 2 Hugging Face likes · 7,082 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The model animates a portrait from supplied speech audio; it does not generate speech.” [source](https://huggingface.co/audio-cpp/TalkingHead-GGUF)

### audio.cpp (LatentSync, SoulX-FlashHead, TalkingHead, DITTO ports)

**library** · by ShugoAI (0xShug0) · n/a (GGUF models, ggml runtime) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser · licence: Apache-2.0 · released 2026 · active

- **What it does:** A pure-C++ ggml-based inference engine for 100+ audio models that now also ships lip-sync and talking-portrait GGUFs (LatentSync 1.6, SoulX-FlashHead Lite, Ampixa TalkingHead, DITTO, LiveAvatar), with CPU, CUDA, ROCm, Vulkan, Metal and WebGPU backends.
- **Good at:** No Python/ONNX dependency, small quantised models (LatentSync Q8 about 2.1 GB, FlashHead Lite Q8 2.85 GB), streaming audio input, browser (WebGPU) runtime.
- **Weak at:** Experimental lip-sync/talking-head ports, tied to upstream licences (the LatentSync package carries non-commercial InsightFace weights).
- **What people say:** Commenters say it is an easy way to run many different audio models, and one reports getting their best TTS results from models they ran through it. Reported problems include Higgs Audio voice cloning not working and generation hitting max_tokens before the end token on CPU, while an experimental ROCm backend PR reports a test on an AMD Strix Halo GPU.
- **Links:** [Hugging Face](https://huggingface.co/audio-cpp/LatentSync-1.6-GGUF) · [Repo](https://github.com/0xShug0/audio.cpp)
- **Family** (as declared on Hugging Face): quantized from [LatentSync 1.5 / 1.6](../generation-video-music-sound/lip-sync.md#latentsync-15--16)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49820311) · [2](https://news.ycombinator.com/item?id=48983487) · [3](https://github.com/0xShug0/audio.cpp/issues/471) · [4](https://github.com/0xShug0/audio.cpp/pull/48)
- **Popularity:** 4,562 GitHub stars · 1 Hugging Face likes · 112,091 recent downloads · licence on record: other

### Ditto

**neural-model** · by Ant Group (antgroup) · LivePortrait-class renderer plus motion-space diffusion params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-01 · maintained

- **What it does:** Motion-space diffusion for controllable real-time talking-head synthesis: audio to motion latents, then a LivePortrait-style renderer; TensorRT and ONNX builds, and audio.cpp ports run it in GGUF.
- **Good at:** Real-time on a consumer GPU, streaming-friendly, controllable gaze and pose, Windows build reported working.
- **Weak at:** TensorRT install pain (version mismatches), portrait-only.
- **What people say:** GitHub users reported installation failures with TensorRT 8.6.1 and a successful Windows run; downstream teams (Ampixa, audio.cpp) distilled it into much smaller packages.
- **Links:** [Hugging Face](https://huggingface.co/digital-avatar/ditto-talkinghead) · [Repo](https://github.com/antgroup/ditto-talkinghead) · [Home](https://huggingface.co/audio-cpp/DITTO-GGUF)
- **Discussion:** [1](https://github.com/antgroup/ditto-talkinghead/issues/2)
- **Popularity:** 943 GitHub stars · 42 Hugging Face likes · 4,384 recent downloads · licence on record: Apache-2.0

### EchoMimic V2 / V3

**neural-model** · by Ant Group (antgroup) · V2 see card; V3 1.3B params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-07 · maintained

- **What it does:** Audio-driven human animation: V1 editable landmark conditioning, V2 semi-body (hands and gestures), V3 a unified 1.3B model for multi-modal, multi-task avatars with an NF4 quantised build.
- **Good at:** Expressive half-body avatars from audio and a reference image, Apache licence, NF4 and ComfyUI wrappers.
- **Weak at:** Memory heavy at full precision; setup complexity; older versions are slow.
- **What people say:** Users trying EchoMimic V2 on their own images report unstable head results, noticeable deformation and flickering in the generated video. Practical questions center on hardware and setup: Windows support and minimum NVIDIA GPU, a confusing missing-safetensors error that doesn't stop inference, and app_acc.py failing while app.py works. One 24GB 3090 user can only generate about 15 seconds before running out of VRAM and is looking for ways to make much longer videos.
- **Links:** [Hugging Face](https://huggingface.co/BadToBest/EchoMimicV3) · [Repo](https://github.com/antgroup/echomimic_v2)
- **Discussion:** [1](https://github.com/antgroup/echomimic_v2/issues/35) · [2](https://github.com/antgroup/echomimic_v2/issues/73) · [3](https://github.com/antgroup/echomimic_v2/issues/3) · [4](https://github.com/antgroup/echomimic_v2/issues/104) · [5](https://github.com/antgroup/echomimic_v2/issues/133) · [6](https://github.com/antgroup/echomimic_v2/issues/111)
- **Popularity:** 4,692 GitHub stars · 63 Hugging Face likes · licence on record: apache-2.0

### InfiniteTalk (video-to-video dubbing)

**neural-model** · by MeiGen-AI (Meituan) · 14B Wan2.1-based params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** A sparse-frame audio-driven model that re-animates the whole head, body and expression of an input video (or a still) to match new speech, with unlimited length via chunked streaming and a 'very low VRAM' mode.
- **Good at:** Natural full-face dubbing that keeps head and body motion in sync, long clips, GGUF/fp8 community builds, supported in Wan2GP.
- **Weak at:** Heavy base model; some users find movements too exaggerated or jerky; can make background people lip-sync; slow.
- **What people say:** Issues report movement looking exaggerated and fake versus MultiTalk, and ask how to stop background people lip-syncing; the repo itself recommends Wan2GP for low VRAM.
- **Links:** [Hugging Face](https://huggingface.co/MeiGen-AI/InfiniteTalk) · [Repo](https://github.com/MeiGen-AI/InfiniteTalk)
- **Discussion:** [1](https://github.com/MeiGen-AI/InfiniteTalk/issues/65)
- **Popularity:** 8,516 GitHub stars · 249 Hugging Face likes · 231,426 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Given an input video and audio track, InfiniteTalk synthesizes a new video with accurate lip synchronization while simultaneously aligning head movements, body posture, and facial expressions with the audio.” [source](https://huggingface.co/MeiGen-AI/InfiniteTalk)
- **Discussions that name it:** [1](https://github.com/MeiGen-AI/InfiniteTalk/issues/10) · [2](https://github.com/MeiGen-AI/InfiniteTalk/issues/69) · [3](https://github.com/MeiGen-AI/InfiniteTalk/issues/77) · [4](https://github.com/MeiGen-AI/InfiniteTalk/issues/177)

### Kandinsky S2V 1.0 Lite

**neural-model** · by Kandinsky Lab (Sber) · 2.3B (transformer 4.2 GiB) plus a Qwen2.5-Omni-based text encoder (16.6 GiB) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2026-09 · active

- **What it does:** Speech-to-video avatar generation from a reference frame and speech track that animates the whole figure, with a distilled Lite checkpoint in Diffusers.
- **Good at:** MIT licence and small DiT, distilled for few-step generation.
- **Weak at:** The Omni text encoder is large (about 17 GiB) so 16 GB needs offload or quantisation; new, with no community threads.
- **Research note (no link, unverified):** Too new for community discussion.
- **Links:** [Hugging Face](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers)
- **Popularity:** 2 Hugging Face likes · 386 recent downloads · licence on record: mit

### LivePortrait

**neural-model** · by Kuaishou / Kling Research (KlingAIResearch) · small (well under 1B across modules) params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu, browser · licence: MIT code; face-detector weights from InsightFace are non-commercial · released 2024-07 · maintained

- **What it does:** An efficient portrait animation framework that transfers expression and head pose from a driving video or webcam onto a still portrait (also animals), via implicit keypoints with stitching and retargeting; ONNX, TensorRT and Apple ports exist.
- **Good at:** Very fast, small (runs on laptop GPUs/Apple Silicon), good expression fidelity, big ecosystem (ComfyUI nodes, ONNX/TensorRT ports, video pipelines), also the renderer inside Ditto and TalkingHead.
- **Weak at:** Not audio-driven by itself; InsightFace licensing blocks commercial use for many users; closed-mouth video2video issues.
- **What people say:** The 2024 Hacker News launch thread drew 200+ points: people see it feeding SD/animation workflows and animals, and warn that the InsightFace weights are non-commercial; the repo's biggest issue thread is a community ONNX conversion of its five networks.
- **Links:** [Hugging Face](https://huggingface.co/KlingTeam/LivePortrait) · [Repo](https://github.com/KlingAIResearch/LivePortrait)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40876840) · [2](https://github.com/KlingAIResearch/LivePortrait/issues/126)
- **Popularity:** 19,662 GitHub stars · 521 Hugging Face likes · 28,333 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43428432) · [2](https://github.com/KlingAIResearch/LivePortrait/issues/53)

### LiveTalking

**tool-app** · by lipku (community) · n/a (wraps MuseTalk, Wav2Lip, ER-NeRF, Ultralight) params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024 · active

- **What it does:** A real-time interactive streaming digital-human platform that connects an LLM/TTS/ASR loop to MuseTalk, Wav2Lip or Ultralight avatars over WebRTC with interruption handling.
- **Good at:** Fully local talking-avatar stack with several lip-sync engines, concurrency options and active maintenance (11k+ stars).
- **Weak at:** Documentation is mostly Chinese; users report slow interruption response and stutter with multiple concurrent sessions even on a 4090.
- **What people say:** One Chinese-language issue reports that interruption is too weak for real-time use, with replies taking about three seconds at best. Clearing the TTS and speech buffers did not stop the lag, because WebRTC buffering and digital-human inference keep running.
- **Links:** [Repo](https://github.com/lipku/LiveTalking)
- **Discussion:** [1](https://github.com/lipku/LiveTalking/issues/510)
- **Popularity:** 11,708 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/lipku/LiveTalking/issues/516) · [2](https://github.com/lipku/LiveTalking/issues/317)

### LongCat-Video-Avatar 1.5 / 1.6

**neural-model** · by Meituan LongCat · 13.6B (LongCat-Video base) params · needs about 14 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-12 · active

- **What it does:** Audio-driven human video generation on LongCat-Video with minutes-long stable output, improved lip-audio sync in 1.6 and inference optimisations; Comfy-Org and community GGUF builds (vantagewithai) exist.
- **Good at:** Long (10+ minute) identity-stable talking videos with coordinated face and body motion, MIT licence.
- **Weak at:** 13.6B base is heavy for 16 GB; GGUF is community-made; new.
- **What people say:** Users report that VRAM is a pain point: people hit out-of-memory errors on 48GB cards even after reducing frames and resolution, and ask what the minimum is for long videos. For Avatar 1.5, one issue says it is more expressive than 1.0 but often over-animates, with exaggerated expressions, excessive mouth and head motion, and facial drift that builds up over time, and says video reviewers see the same. Another report says enabling the distilled mode makes the lips progressively redder.
- **Links:** [Hugging Face](https://huggingface.co/meituan-longcat/LongCat-Video-Avatar-1.6) · [Repo](https://github.com/meituan-longcat/LongCat-Video) · [Home](https://huggingface.co/vantagewithai/LongCat-Video-Avatar-1.5-GGUF-ComfyUI)
- **Family** (as declared on Hugging Face): quantized from [LongCat-Video](../generation-video-music-sound/text-to-video.md#longcat-video)
- **Discussion:** [1](https://github.com/meituan-longcat/LongCat-Video/issues/79) · [2](https://github.com/meituan-longcat/LongCat-Video/issues/20) · [3](https://github.com/meituan-longcat/LongCat-Video/issues/7) · [4](https://github.com/meituan-longcat/LongCat-Video/issues/120) · [5](https://github.com/meituan-longcat/LongCat-Video/issues/113)
- **Popularity:** 9,841 GitHub stars · 370 Hugging Face likes · 8,345 recent downloads · licence on record: mit

### LTX-2.3 audio-to-video (talking and singing avatars)

**neural-model** · by Lightricks / community · 22B (same as LTX-2.3; talking-head LoRAs add small deltas) params · needs about 12 GB of memory (estimate) · runs on nvidia, apple · licence: LTX-2 Community License · released 2026-03 · active

- **What it does:** The LTX-2.3 audio-video model can take an audio track and an image and generate a clip in which the speaker talks or sings, and community LoRAs (e.g. a talking-head AV LoRA) refine it.
- **Good at:** One model for voice-driven faces plus their body and scene; works in ComfyUI/Wan2GP.
- **Weak at:** Not a dedicated lip-sync model; 22B requires GGUF and offload on 16 GB.
- **What people say:** A Show HN 'Audio-to-Video with LTX-2' post (23 points) showed the use case; follow-up threads on the repo discuss frozen I2V frames.
- **Links:** [Hugging Face](https://huggingface.co/Lightricks/LTX-2.3) · [Home](https://huggingface.co/elix3r/LTX-2.3-22b-AV-LoRA-talking-head)
- **Family** (as declared on Hugging Face): others here built on it: [Sulphur-2 (community LTX-2.3 fine-tune)](../generation-video-music-sound/text-to-video.md#sulphur-2-community-ltx-23-fine-tune), [LTX-2.3 22B distilled (GGUF Q4_0)](../generation-video-music-sound/joint-video-audio-generation.md#ltx-23-22b-distilled-gguf-q4_0)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47214472) · [2](https://github.com/Lightricks/LTX-2/issues/11)
- **Popularity:** 2,038 Hugging Face likes · 962,451 recent downloads · licence on record: other

### MuseTalk 1.5

**neural-model** · by Tencent Music (Lyra Lab) · UNet working in the SD-VAE latent space params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: MIT · released 2024-04 · active

- **What it does:** A latent-space inpainting lip-sync model for real-time dubbing at 256x256 face crops with a realtime pipeline; 1.5 improved clarity, identity and sync, and MLX (fp16/q4) ports exist for Apple Silicon.
- **Good at:** Real-time capable on a single consumer GPU, MIT licence, high-quality mouth region for a small model, popular in digital-human and dubbing stacks.
- **Weak at:** Mouth keeps moving in silences, visible split between upper and lower face when fine-tuned, 256 px face resolution, patchy results across faces.
- **What people say:** A frequently-cited Chinese-language thread concludes that Wav2Lip, VideoReTalking, GeneFace++ and MuseTalk are all academic releases that nobody can drop straight into production without extra work, and issues report the mouth moving during silent passages.
- **Links:** [Hugging Face](https://huggingface.co/TMElyralab/MuseTalk) · [Repo](https://github.com/TMElyralab/MuseTalk) · [Home](https://huggingface.co/mlx-community/MuseTalk-1.5-fp16)
- **Family** (as declared on Hugging Face): others here built on it: [BiSeNet face parsing (face-parsing.PyTorch)](../vision/human-parsing-and-human-centric-dense-prediction.md#bisenet-face-parsing-face-parsingpytorch)
- **Discussion:** [1](https://github.com/TMElyralab/MuseTalk/issues/150)
- **Popularity:** 7,118 GitHub stars · 174 Hugging Face likes · 2,216 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/TMElyralab/MuseTalk/issues/81) · [2](https://github.com/TMElyralab/MuseTalk/issues/334) · [3](https://github.com/TMElyralab/MuseTalk/issues/32) · [4](https://github.com/TMElyralab/MuseTalk/issues/184)

### OmniAvatar 1.3B / 14B

**neural-model** · by OmniAvatar team (Zhejiang University and collaborators) · 1.3B and 14B (Wan2.1-based) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-06 · maintained

- **What it does:** Audio-driven full-body avatar video generation on Wan2.1 with text-controlled gestures and backgrounds; a 1.3B variant is the low-VRAM option.
- **Good at:** Prompt-controlled gesture, emotion and scene around a talking avatar; small 1.3B variant.
- **Weak at:** Quality below the Wan2.2-S2V and LongCat families on long clips; moderate community.
- **Research note (no link, unverified):** Few forum threads; present in several Comfy workflows as a lighter alternative.
- **Links:** [Hugging Face](https://huggingface.co/OmniAvatar/OmniAvatar-1.3B)
- **Popularity:** 21 Hugging Face likes · 404 recent downloads

### PersonaLive

**neural-model** · by GVCLab · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** A real-time streamable diffusion framework for infinite-length expressive portrait animation driven by a video (CVPR 2026), with offline streaming on 12 GB VRAM and an online TensorRT mode.
- **Good at:** Streamable portrait animation for live streaming, Apache licence, 12 GB offline path.
- **Weak at:** TensorRT engine build is slow or stuck on Windows; no RTX 50-series support at first (xformers/sm_120 issues).
- **What people say:** A GitHub thread reports torch2trt hanging for over an hour on Windows (the authors tested on Linux A6000/H100 where it takes about 20 minutes) and another asks for Blackwell GPU support.
- **Links:** [Hugging Face](https://huggingface.co/huaichang/PersonaLive) · [Repo](https://github.com/GVCLab/PersonaLive)
- **Discussion:** [1](https://github.com/GVCLab/PersonaLive/issues/8)
- **Popularity:** 4,277 GitHub stars · 148 Hugging Face likes · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We present PersonaLive, a real-time and streamable diffusion framework capable of generating infinite-length portrait animations on a single 12GB GPU.” [source](https://huggingface.co/huaichang/PersonaLive)
- **Discussions that name it:** [1](https://github.com/GVCLab/PersonaLive/issues/10) · [2](https://github.com/GVCLab/PersonaLive/issues/6) · [3](https://github.com/GVCLab/PersonaLive/issues/54)

### SoulX-FlashHead 1.3B (Lite and Pro)

**neural-model** · by Soul AI Lab · 1.3B (Wan-based, 6 GB checkpoints) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 weights (card lists 'other' for third-party parts) · released 2026-02 · active

- **What it does:** An audio-driven streaming talking-head model built for infinite-length, real-time avatars; Lite and Pro checkpoints, LTX VAE, and GGUF Q8/BF16 builds via audio.cpp.
- **Good at:** Real-time-class streaming avatars on a single high-end GPU, small checkpoints, GGUF port.
- **Weak at:** Users report end-to-end speed far below the headline real-time claim on a single GPU (the fastest figures assume multi-GPU); teeth are unclear without a separate face upscaler.
- **What people say:** A GitHub issue says the headline speed needs multi-GPU parallelism, that on one 4090 a 52 s output took a little longer than real time end to end, and that the Lite model needs a face super-resolution pass.
- **Links:** [Hugging Face](https://huggingface.co/Soul-AILab/SoulX-FlashHead-1_3B) · [Repo](https://github.com/Soul-AILab/SoulX-FlashHead) · [Paper](https://arxiv.org/pdf/2602.07449) · [Home](https://huggingface.co/audio-cpp/SoulX-FlashHead-GGUF)
- **Discussion:** [1](https://github.com/Soul-AILab/SoulX-FlashHead/issues/18)
- **Popularity:** 1,266 GitHub stars · 74 Hugging Face likes · 7,067 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://github.com/Soul-AILab/SoulX-FlashHead/issues/3) · [2](https://github.com/Soul-AILab/SoulX-FlashHead/issues/7)

### Wan2.2-S2V-14B

**neural-model** · by Alibaba (Wan-AI) · 14B params · needs about 12 GB of memory (estimate) · runs on nvidia, amd · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** Speech-to-video model that animates a reference image into a full-body, multi-shot talking or singing clip with cinematic motion; GGUF Q4-class builds by QuantStack make 12-16 GB possible.
- **Good at:** Whole-body expressive avatars and singing, Wan ecosystem tools and LoRAs, GGUF builds.
- **Weak at:** Heavy and slow; long clips need chunking; it is a full-body generator, not a dedicated dubbing tool, so mouth tightness varies.
- **Research note (no link, unverified):** Popular in the Wan community (GGUF 85k+ downloads); no specific thread read.
- **Links:** [Hugging Face](https://huggingface.co/Wan-AI/Wan2.2-S2V-14B) · [Repo](https://github.com/Wan-Video/Wan2.2) · [Home](https://huggingface.co/QuantStack/Wan2.2-S2V-14B-GGUF)
- **Family** (as declared on Hugging Face): others here built on it: [Wan 2.2 S2V 14B (GGUF Q4)](../generation-video-music-sound/speech-to-video-full-body-avatars.md#wan-22-s2v-14b-gguf-q4)
- **Popularity:** 19,133 GitHub stars · 511 Hugging Face likes · 54,626 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This repository features the Wan2.2-S2V-14B model, designed for audio-driven cinematic video generation.” [source](https://huggingface.co/Wan-AI/Wan2.2-S2V-14B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This repository supports the Wan2.2-S2V-14B Speech-to-Video model and can simultaneously support video generation at 480P and 720P resolutions.” [source](https://huggingface.co/Wan-AI/Wan2.2-S2V-14B)
- **Discussions that name it:** [1](https://github.com/Wan-Video/Wan2.2/issues/161) · [2](https://github.com/Wan-Video/Wan2.2/issues/111) · [3](https://github.com/Wan-Video/Wan2.2/issues/32)

### Hallo / Hallo2 / Hallo3

**neural-model** · by Fudan University (fudan-generative-vision) · SD1.5-based (Hallo/2), CogVideoX-5B-based (Hallo3) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: MIT (Hallo, Hallo2); Hallo3 follows the CogVideoX licence of its base · released 2024-06 · stale

- **What it does:** A family of audio-driven portrait animation models using diffusion with hierarchical audio-visual attention; Hallo2 adds long, 4K output and Hallo3 uses a video diffusion transformer; Hallo4 and Hallo-Live followed.
- **Good at:** Higher-quality talking portraits than SadTalker with expression and pose control; long-duration support in Hallo2.
- **Weak at:** Heavy (needs 12-24 GB), slow, older Stable Diffusion era; real-time Hallo-Live needs two H200 GPUs.
- **Research note (no link, unverified):** Used as a quality benchmark in repos and papers; most practical users have moved to EchoMimic, InfiniteTalk or LongCat-Avatar.
- **Links:** [Hugging Face](https://huggingface.co/fudan-generative-ai/hallo2) · [Repo](https://github.com/fudan-generative-vision/hallo2) · [Home](https://huggingface.co/fudan-generative-ai/Hallo-Live)
- **Popularity:** 3,765 GitHub stars · 135 Hugging Face likes · 2,340 recent downloads · licence on record: mit

### SadTalker

**neural-model** · by Xi'an Jiaotong University / Tencent AI Lab · n/a (several small networks) params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2023-03 · stale

- **What it does:** A single-image audio-driven talking-head model that predicts 3D motion coefficients (head pose and expression) and renders with a face renderer; the 2023 community darling.
- **Good at:** Runs on 4-6 GB, simple setup, whole-head motion from one photo, stylised faces work too.
- **Weak at:** Frontal/low-res (256-512 px) with rubbery motion and stiff expressions, installation breakage with modern Gradio, no commits since June 2024.
- **What people say:** GitHub issues are dominated by installation and WebUI errors; people recommend newer models (EchoMimic, Hallo, Ditto) when quality matters.
- **Links:** [Repo](https://github.com/OpenTalker/SadTalker)
- **Discussion:** [1](https://github.com/OpenTalker/SadTalker/issues/78)
- **Popularity:** 14,235 GitHub stars

### Talking Head Anime 3

**neural-model** · by Pramook Khungurn · small params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2022-11 · stale

- **What it does:** A 2D anime-character puppeteer that turns one character image plus facial/pose parameters (or a webcam) into real-time animation, the base of many VTuber setups.
- **Good at:** Runs in real time on a laptop GPU, no 3D model needed.
- **Weak at:** Single-image anime characters only; no audio-driven mode on its own; repo largely static.
- **Research note (no link, unverified):** A staple for VTubers who want animation from a single drawing; I found no new threads.
- **Links:** [Hugging Face](https://huggingface.co/ksuriuri/talking-head-anime-3-models)
- **Popularity:** 1 Hugging Face likes · licence on record: cc-by-4.0

## Where to watch

- github.com/antgroup/ditto-talkinghead
- github.com/Soul-AILab/SoulX-FlashHead
- github.com/GVCLab/PersonaLive
- github.com/meituan-longcat/LongCat-Video
- r/StableDiffusion
- VTuber and Live2D communities
