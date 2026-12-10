# Unified audio scene generation

*Family: [Generation: video, music & sound](README.md) · 5 entries · maturity: early · researched 2026-12-02*

Generates a whole audio scene in one pass from one prompt, mixing speech, music, sound effects and ambience, instead of chaining separate speech, music and effects models.

**Uses:** Radio-drama or podcast bed with dialogue, music and ambience from one caption; Adding a complete soundtrack (speech, effects, music) to a silent video; Quick game or film sound mockups

## State of play

Most useful audio generators are specialists (TTS, text-to-music, text-to-SFX). Unified generators are new and small in number: AudioLDM 2 (2023) was the first widely used one model for speech, music and effects but is non-commercial and dated; AudioX (HKUST) takes text, video, image and audio prompts and outputs sound or music; MiDashengLM-Gen (Xiaomi, August 2026) uses a language model plus flow matching to produce 16 kHz mixed scenes from structured captions; Foley-Omni (June 2026) generates speech, effects and music together as a soundtrack for up to 10 seconds of video. Tencent's HunyuanVideo-Foley is effects only. Most have tiny communities, thin documentation and unstated memory needs.

## What's still missing

Almost no practical open unified generator: current options are 16 kHz or short-clip, non-commercial, or document no memory needs. A permissively licensed, 48 kHz speech-music-effects model that runs in 16 GB is missing; most people still chain TTS, music and SFX models.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AudioX](#audiox) | neural-model | 7.1 GB | ≤16 GB | nvidia | CC-BY-NC-4.0 (non-commercial) | active |
| [Foley-Omni](#foley-omni) | neural-model | 12 GB | ≤16 GB | nvidia | MIT weights; some third-party parts non-commercial | active |
| [HunyuanVideo-Foley](#hunyuanvideo-foley) | neural-model | 22.3 GB | 32 GB class | nvidia, apple | Tencent Hunyuan community licence (not OSI; EU excluded) | maintained |
| [MiDashengLM-Gen](#midashenglm-gen) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 plus use restrictions in the card | active |
| [AudioLDM 2](#audioldm-2) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-SA-4.0 (non-commercial) | stale |

## Entries

### AudioX

**neural-model** · by HKUST (HKUSTAudio) · diffusion transformer (size not stated on card) params · needs about 7.1 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-4.0 (non-commercial) · released 2025-04 · active

- **What it does:** Anything-to-audio and music generation: takes text, video, image, music or audio prompts and produces general audio or music in one diffusion transformer. Newer MAF and Turbo variants exist.
- **Good at:** Video-to-music and video-to-audio, plus text prompts, in one model.
- **Weak at:** Non-commercial; does not synthesize speech from a transcript as a main feature; setup uses stable-audio-tools on old Python.
- **Research note (no link, unverified):** Cited at ICLR 2026.
- **Links:** [Hugging Face](https://huggingface.co/HKUSTAudio/AudioX) · [Repo](https://github.com/ZeyueT/AudioX) · [Paper](https://arxiv.org/abs/2503.10522) · [Home](https://zeyuet.github.io/AudioX/)
- **Popularity:** 1,558 GitHub stars · 138 Hugging Face likes · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://github.com/ZeyueT/AudioX/issues/6) · [2](https://github.com/ZeyueT/AudioX/issues/34)

### Foley-Omni

**neural-model** · by SAIL-PRLab / Nanjing University · 5.5B params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: MIT weights; some third-party parts non-commercial · released 2026-06 · active

- **What it does:** Video-to-soundtrack: from a video plus optional text it jointly generates speech, sound effects and music, with separate blocks for words, audio caption and music description. Also generates single tracks from text. Footprint is an estimate from 5.5B parameters in half precision.
- **Good at:** A full soundtrack in one model for short clips.
- **Weak at:** Public checkpoint is built for videos up to 10 seconds; vendored components (EDM2 utilities, MMAudio checkpoints) are non-commercial; hosted demo not released.
- **What people say:** Early issues ask for local VRAM and speed figures and for a LICENSE file, which a pull request then clarified.
- **Links:** [Hugging Face](https://huggingface.co/CocoBro/Foley-Omni) · [Repo](https://github.com/SAIL-PRLab/Foley-Omni) · [Paper](https://arxiv.org/abs/2606.03672) · [Home](https://ty0402.github.io/Foley-omni-Web)
- **Discussion:** [1](https://github.com/SAIL-PRLab/Foley-Omni/issues/2) · [2](https://github.com/SAIL-PRLab/Foley-Omni/issues/3)
- **Popularity:** 29 GitHub stars · 3 Hugging Face likes · 41 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “The release focuses on Video-to-Soundtrack (V2ST) generation, where the model jointly generates synchronized speech, sound effects, and music from a video and optional text prompt.” [source](https://huggingface.co/CocoBro/Foley-Omni)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The release focuses on Video-to-Soundtrack (V2ST) generation, where the model jointly generates synchronized speech, sound effects, and music from a video and optional text prompt.” [source](https://huggingface.co/CocoBro/Foley-Omni)

### HunyuanVideo-Foley

**neural-model** · by Tencent Hunyuan · XL and standard variants (size not stated on card) params · needs about 22.3 GB of memory (estimate) · runs on nvidia, apple · licence: Tencent Hunyuan community licence (not OSI; EU excluded) · released 2025-08 · maintained

- **What it does:** Generates synchronized sound effects from video, text or both. Not a unified speech and music model, but included as the closest widely used neighbour; the XL release added offload inference to cut memory and an 8-bit MLX port exists.
- **Good at:** Video-synced sound effects and ambience.
- **Weak at:** Effects only (no speech or music); restrictive licence.
- **Research note (no link, unverified):** Moderate use.
- **Links:** [Hugging Face](https://huggingface.co/tencent/HunyuanVideo-Foley)
- **Popularity:** 182 Hugging Face likes · 1,342 recent downloads · licence on record: other

### MiDashengLM-Gen

**neural-model** · by Xiaomi (mispeech) · about 3B (Qwen3-1.7B backbone plus 16-layer flow-matching DiT) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 plus use restrictions in the card · released 2026-08 · active

- **What it does:** Generates 16 kHz mono audio scenes combining speech (with speaker, emotion and style tags), music, sound effects and environment from a structured multi-field caption; length is chosen by a learned stop head. Weights are 11.5 GB in fp32; footprint is an estimate for half precision.
- **Good at:** One-prompt mixed scenes with controllable speech content and nine languages with emotion control.
- **Weak at:** 16 kHz mono only; needs trust_remote_code and exact tags; quality claims are the authors' own; no hosted provider.
- **What people say:** Only one community post so far, a Hugging Face demo built by a user.
- **Links:** [Hugging Face](https://huggingface.co/mispeech/midashenglm-gen) · [Repo](https://github.com/xiaomi-research/midashenglm-gen) · [Paper](https://arxiv.org/abs/2608.11804) · [Home](https://xingws.github.io/midashenglm-gen-demo/)
- **Discussion:** [1](https://github.com/xiaomi-research/midashenglm-gen/issues/1)
- **Popularity:** 103 GitHub stars · 48 Hugging Face likes · 475 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MiDashengLM-Gen is an end-to-end framework that uses a pre-trained Large Language Model and audio tokenizer as the backbone, combined with per-token conditional flow matching for autoregressive, variable-length mixed-audio scene generation.” “It generates coherent 16 kHz audio scenes that simultaneously blend speech, music, sound effects, and environmental acoustics from structured text descriptions.” [source](https://huggingface.co/mispeech/midashenglm-gen)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It generates coherent 16 kHz audio scenes that simultaneously blend speech, music, sound effects, and environmental acoustics from structured text descriptions.” [source](https://huggingface.co/mispeech/midashenglm-gen)

### AudioLDM 2

**neural-model** · by University of Surrey and CVSSP · 1.1B (base and music) or 1.5B (large) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2023-08 · stale

- **What it does:** Latent diffusion text-to-audio that can produce sound effects, human speech and music from a text prompt, with a separate music-only checkpoint. Part of Hugging Face diffusers. Footprint is an estimate for the 1.1B model in fp16.
- **Good at:** Easy to run, supported in diffusers, covers all three kinds of audio in one model.
- **Weak at:** Speech is far less intelligible than dedicated TTS; short clips; non-commercial; 2023 technology.
- **Research note (no link, unverified):** Used as a baseline; remains the most downloaded unified generator by a margin.
- **Links:** [Hugging Face](https://huggingface.co/cvssp/audioldm2) · [Paper](https://arxiv.org/abs/2308.05734)
- **Popularity:** 71 Hugging Face likes · 11,729 recent downloads · licence on record: cc-by-nc-sa-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “AudioLDM 2 is a latent text-to-audio diffusion model capable of generating realistic audio samples given any text input.” “AudioLDM takes a text prompt as input and predicts the corresponding audio.” [source](https://huggingface.co/cvssp/audioldm2)

## Where to watch

- mispeech (Xiaomi) on Hugging Face
- SAIL-PRLab and NJU-Speech repos
- HKUSTAudio on Hugging Face
- r/LocalLLaMA and r/StableDiffusion audio threads
