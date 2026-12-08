# Lip-sync

*Family: [Generation: video, music & sound](README.md) · 9 entries · maturity: moving-fast · researched 2026-12-02*

Edits the mouth region of an existing video (or maps audio to mouth shapes) so lips match a new speech track.

**Uses:** video dubbing and translation; digital humans and virtual presenters; game/VTuber mouth animation; fixing AI-video speech sync

## State of play

Wav2Lip (2020, non-commercial) is still the dependable baseline in real-time stacks, MuseTalk 1.5 (MIT) is the real-time quality choice and LatentSync 1.5/1.6 (Apache-2.0) is the sharpest dubbing model; audio.cpp now ships a GGUF/CPU/Vulkan LatentSync that avoids Python. Whole-head dubbers (InfiniteTalk) and joint audio-video generators (LTX-2.x, H3) are absorbing lip-sync into generation. FaceFusion and LiveTalking package these models for users. Classical rule-based options (Rhubarb, uLipSync) remain the answer for 2D and Unity characters. Open problems are 256 px mouth blur, side views, silence handling and licence chains (InsightFace, Wav2Lip).

## What's still missing

No open lip-sync model gives full-face, high-resolution, side-view-safe dubbing at 16 GB with cheap speed; the strongest commercial lip-sync is closed; multilingual lip movement quality for non-English/Chinese languages is thin.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [audio.cpp (LatentSync, SoulX-FlashHead, TalkingHead, DITTO ports)](#audiocpp-latentsync-soulx-flashhead-talkinghead-ditto-ports) | library | 4 GB | ≤16 GB | cpu, nvidia, amd, apple, browser | Apache-2.0 | active |
| [FaceFusion (lip syncer processor)](#facefusion-lip-syncer-processor) | tool-app | 4 GB | ≤16 GB | nvidia, amd, apple, cpu | OpenRAIL-AS (use-restricted open licence) | active |
| [InfiniteTalk (video-to-video dubbing)](#infinitetalk-video-to-video-dubbing) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [LatentSync 1.5 / 1.6](#latentsync-15--16) | neural-model | 8 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 (code and weights); InsightFace face-detection weights in some bundles are non-commercial | maintained |
| [LiveTalking](#livetalking) | tool-app | 6 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [MuseTalk 1.5](#musetalk-15) | neural-model | 6 GB | ≤16 GB | nvidia, apple | MIT | active |
| [Rhubarb Lip Sync](#rhubarb-lip-sync) | classical-method | 0.5 GB | ≤16 GB | cpu | MIT | maintained |
| [uLipSync](#ulipsync) | classical-method | 0.5 GB | ≤16 GB | cpu, phone | MIT | maintained |
| [Wav2Lip (and Wav2Lip-HD)](#wav2lip-and-wav2lip-hd) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | Non-commercial research only (open-source release); a separate commercial service exists | stale |

## Entries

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
- **Discussions that name it:** [1](https://github.com/0xShug0/audio.cpp/issues/484)

### FaceFusion (lip syncer processor)

**tool-app** · by Henry Ruhs (facefusion) · n/a (Wav2Lip-family models via ONNX Runtime) params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: OpenRAIL-AS (use-restricted open licence) · released 2023 · active

- **What it does:** A face-manipulation GUI/CLI that includes a lip-sync processor (Wav2Lip variants through ONNX Runtime) beside face swap and enhancement; runs on CUDA, ROCm, DirectML, CoreML and CPU.
- **Good at:** Easy install, cross-hardware ONNX execution, batch video processing.
- **Weak at:** Face-swap-centred and ethically sensitive (OpenRAIL-AS restricts misuse); lip-sync quality is capped by Wav2Lip.
- **What people say:** Commenters call it the most convincing open face-swap tool they have seen and note it also supports real-time webcam swapping, continuing the roop line after roop's repository was shut down. Others see paid web front ends built on it as adding little that is new.
- **Links:** [Repo](https://github.com/facefusion/facefusion)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41210407) · [2](https://news.ycombinator.com/item?id=39395518) · [3](https://news.ycombinator.com/item?id=39067149) · [4](https://news.ycombinator.com/item?id=37274608)
- **Popularity:** 30,927 GitHub stars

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

### LatentSync 1.5 / 1.6

**neural-model** · by ByteDance · SD1.5-based temporal UNet plus Whisper encoder params · needs about 8 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 (code and weights); InsightFace face-detection weights in some bundles are non-commercial · released 2025-03 · maintained

- **What it does:** An end-to-end audio-conditioned latent diffusion lip-sync model with temporal consistency; 1.5 needs about 8 GB VRAM, 1.6 renders at 512x512 but about 18 GB, and audio.cpp ships Q8/F16 GGUF builds (2.1 GB) that run without Python.
- **Good at:** Sharpest open lip-sync for dubbing real footage, handles Chinese and English, GGUF/ComfyUI/Wan2GP ports.
- **Weak at:** 1.6 uses almost 20 GB in the reference code, slow, can show distorted mouths if configured with the wrong UNet YAML, quality degrades on clips longer than 30 seconds.
- **What people say:** Users on the repo report 1.6 mouths looking wrong until the config path is set to stage2_512.yaml, then complain it uses near 20 GB; others note quality decay after about 30 seconds.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance/LatentSync-1.6) · [Repo](https://github.com/bytedance/LatentSync) · [Home](https://huggingface.co/audio-cpp/LatentSync-1.6-GGUF)
- **Family** (as declared on Hugging Face): others here built on it: [audio.cpp (LatentSync, SoulX-FlashHead, TalkingHead, DITTO ports)](../generation-video-music-sound/lip-sync.md#audiocpp-latentsync-soulx-flashhead-talkinghead-ditto-ports)
- **Discussion:** [1](https://github.com/bytedance/LatentSync/issues/268)
- **Popularity:** 6,369 GitHub stars · 90 Hugging Face likes · 388,212 recent downloads · licence on record: openrail++
- **Discussions that name it:** [1](https://github.com/bytedance/LatentSync/issues/67) · [2](https://github.com/bytedance/LatentSync/issues/151) · [3](https://github.com/bytedance/LatentSync/issues/35)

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

### Rhubarb Lip Sync

**classical-method** · by Daniel Wolf · n/a (PocketSphinx-based phoneme recogniser) params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2016 · maintained

- **What it does:** A command-line tool that turns speech audio into a timed sequence of mouth shapes (Preston Blair/Hanna-Barbera set) for 2D character animation, using classical speech recognition, not a generative model.
- **Good at:** Deterministic mouth cues for cartoon characters, Spine/Blender/After Effects exporters, tiny CPU footprint.
- **Weak at:** English-focused, struggles with music or noise before speech (segfault report), outputs shapes not video.
- **What people say:** A top issue shows a crash on files with music before speech, and the maintainer could not reproduce it, a typical rough edge of the tool.
- **Links:** [Repo](https://github.com/DanielSWolf/rhubarb-lip-sync)
- **Discussion:** [1](https://github.com/DanielSWolf/rhubarb-lip-sync/issues/25)
- **Popularity:** 2,836 GitHub stars
- **Discussions that name it:** [1](https://github.com/DanielSWolf/rhubarb-lip-sync/issues/5) · [2](https://github.com/DanielSWolf/rhubarb-lip-sync/issues/108) · [3](https://github.com/DanielSWolf/rhubarb-lip-sync/pull/164) · [4](https://github.com/DanielSWolf/rhubarb-lip-sync/pull/175)

### uLipSync

**classical-method** · by hecomi · n/a (MFCC matching) params · needs about 0.5 GB of memory (estimate) · runs on cpu, phone · licence: MIT · released 2021 · maintained

- **What it does:** A Unity plugin that does real-time lip sync from microphone or audio using MFCC phoneme matching with Burst and Jobs; no neural net.
- **Good at:** Lightweight real-time mouth shapes for 3D/VTuber avatars on phones and desktop.
- **Weak at:** Needs per-voice calibration; vowel/phoneme set only; Unity-only.
- **What people say:** Users report the mouth often fails to move, including a WebGL build of the 3.0.2 package and a Unity project using VRM models where audio plays but the lips stay still. One pull request claims a delta-calculation change greatly improves phoneme identification, and a user asked how to calibrate MFCC profiles in editor mode from labelled recordings.
- **Links:** [Repo](https://github.com/hecomi/uLipSync)
- **Discussion:** [1](https://github.com/hecomi/uLipSync/issues/57) · [2](https://github.com/hecomi/uLipSync/issues/59) · [3](https://github.com/hecomi/uLipSync/pull/44) · [4](https://github.com/hecomi/uLipSync/issues/60)
- **Popularity:** 1,730 GitHub stars · licence on record: MIT

### Wav2Lip (and Wav2Lip-HD)

**neural-model** · by IIIT Hyderabad (Rudrabha Mukhopadhyay et al.) · tens of millions (generator) plus SyncNet expert params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Non-commercial research only (open-source release); a separate commercial service exists · released 2020-08 · stale

- **What it does:** A GAN that repaints the mouth region of any face video to match supplied speech, driven by a SyncNet lip-sync expert discriminator; HD variants and A1111/ComfyUI wrappers extend it.
- **Good at:** Tiny and fast, works on CPU or any GPU, robust on arbitrary faces and languages, ubiquitous in real-time digital-human stacks.
- **Weak at:** Blurry 96x96 mouth patches, poor on side views (users report a '90 degrees only' limit), no teeth detail, non-commercial licence.
- **What people say:** A GitHub thread asks how to fix the frontal-only limit and gets only face-alignment tips; many projects (LiveTalking, Wav2Lip-HD) still use it because nothing smaller is as dependable.
- **Links:** [Hugging Face](https://huggingface.co/commanderx/Wav2Lip-HD) · [Repo](https://github.com/Rudrabha/Wav2Lip)
- **Discussion:** [1](https://github.com/Rudrabha/Wav2Lip/issues/323)
- **Popularity:** 13,302 GitHub stars · 48 Hugging Face likes
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40696085) · [2](https://news.ycombinator.com/item?id=38835466) · [3](https://news.ycombinator.com/item?id=41718215) · [4](https://github.com/Rudrabha/Wav2Lip/issues/296)

## Where to watch

- github.com/bytedance/LatentSync
- github.com/TMElyralab/MuseTalk
- github.com/0xShug0/audio.cpp
- github.com/lipku/LiveTalking
- r/StableDiffusion (dubbing threads)
- bilibili / Zhihu digital-human threads
