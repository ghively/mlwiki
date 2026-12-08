# Loops and samples

*Family: [Generation: video, music & sound](README.md) · 11 entries · maturity: early · researched 2026-12-02*

Generates tempo-synced musical loops and individual one-shot sounds or playable instruments, usually controlled by BPM, bar count, key and instrument tags.

**Uses:** Producers filling a sampler or DAW with fresh material; Game developers needing looping beds; Building sample packs; Text-to-instrument keyboards

## State of play

This category went from a 2022-2024 niche of fine-tuned Stable Audio Open checkpoints to a real producer workflow in 2026. Foundation-1 (March 2026) is the first widely used model built around structured production tags (instrument, timbre, FX, BPM, bars, key), with variants for one-shots and pitch-consistent keybeds, and DAW plugins and ComfyUI/audio.cpp ports have already appeared. Stable Audio 3's variable-length output and inpainting make short loops cheap, and one community project generated ten thousand drum one-shots and five thousand multi-zone instruments with it as downloadable packs. The weak spots are licence terms (the best models sit under the Stability Community licence), uneven loop quality across genres, and tooling that still needs Python or a rented GPU. Classic signal-processing tools (Rubber Band, librosa) are still what actually fits generated audio to a project tempo and key.

## What's still missing

No fully permissively licensed (Apache/MIT) loop and one-shot model exists; BPM/key-conditioned models all descend from Stable Audio under the Stability Community licence.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Foundation-1 (original, 1.2 Samples, 1.2 Keybeds)](#foundation-1-original-12-samples-12-keybeds) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu, amd | Stability AI Community Licence plus its base-model terms (HF shows 'other'); read the model LICENSE before commercial use | active |
| [Foundation-1 VST3 / AU plugin](#foundation-1-vst3--au-plugin) | tool-app | 4 GB | ≤16 GB | apple | GPL (per LICENSE file); the model keeps its own licence | active |
| [librosa](#librosa) | library | 0.1 GB | ≤16 GB | cpu | ISC | active |
| [Rubber Band Library](#rubber-band-library) | library | 0.1 GB | ≤16 GB | cpu, phone, browser | GPL-2.0 (commercial licence available from the publisher) | maintained |
| [sas-sample-generator (Stable Audio 3 one-shot and instrument packs)](#sas-sample-generator-stable-audio-3-one-shot-and-instrument-packs) | tool-app | 6 GB | ≤16 GB | nvidia | MIT | active |
| [Stable Audio 3 Small-Music (loop and one-shot use)](#stable-audio-3-small-music-loop-and-one-shot-use) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple, amd, phone | Stability AI Community Licence (gated) | active |
| [Stable Audio Open Small](#stable-audio-open-small) | neural-model | 2 GB | ≤16 GB | apple, cpu, nvidia, phone | Stability AI Community Licence ('other' on HF) | maintained |
| [MusicGen Songstarter v0.2](#musicgen-songstarter-v02) | neural-model | 8 GB | ≤16 GB | nvidia, apple | CC-BY-NC-4.0 (non-commercial) | stale |
| [RC Infinite Pianos and Vocal Textures (Stable Audio Open fine-tunes)](#rc-infinite-pianos-and-vocal-textures-stable-audio-open-fine-tunes) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | Stability AI Community Licence ('other') | stale |
| [Riffusion](#riffusion) | neural-model | 4 GB | ≤16 GB | nvidia, cpu, apple | CreativeML OpenRAIL-M | stale |
| [tiny-audio-diffusion (kicks, snares, hi-hats, percussion)](#tiny-audio-diffusion-kicks-snares-hi-hats-percussion) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Not stated on the model cards | stale |

## Entries

### Foundation-1 (original, 1.2 Samples, 1.2 Keybeds)

**neural-model** · by RoyalCities (community, built on Stability's stable-audio-tools) · about 1.2B (2.4 GB fp16 checkpoints) params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu, amd · licence: Stability AI Community Licence plus its base-model terms (HF shows 'other'); read the model LICENSE before commercial use · released 2026-03 · active

- **What it does:** Text-conditioned model trained around production vocabulary: instrument, timbre, FX, musical behaviour, pitch, BPM, bars and key. The original makes loops, Samples handles loops and one-shots, and Keybeds generates pitch-consistent notes assembled into a playable sampler instrument.
- **Good at:** BPM-, bar- and key-aware loops; individual one-shots; text-to-synth keybeds that keep one timbre across the keyboard; runs through audio.cpp, a ComfyUI path and a DAW plugin.
- **Weak at:** Keybed checkpoint trades some general loop quality for cross-pitch consistency; the intended keybed workflow depends on the author's RC Stable Audio Tools; community ComfyUI nodes may not cover the text-to-synth part.
- **What people say:** People built a local VST3/AU plugin (about 20 s per generation on an M4 Mac), asked about a Neural Sampler VST and about ComfyUI support, and the author points ComfyUI users to the keybed strategy document and tells them to have an LLM write a node.
- **Links:** [Hugging Face](https://huggingface.co/RoyalCities/Foundation-1) · [Home](https://github.com/0xShug0/audio.cpp/blob/main/docs/models/foundation_1.md)
- **Family** (as declared on Hugging Face): fine-tuned from [Stable Audio Open 1.0](../generation-video-music-sound/instrumental-music-generation.md#stable-audio-open-10)
- **Discussion:** [1](https://huggingface.co/RoyalCities/Foundation-1/discussions/14) · [2](https://huggingface.co/RoyalCities/Foundation-1/discussions/16) · [3](https://huggingface.co/RoyalCities/Foundation-1/discussions/15)
- **Popularity:** 4,562 GitHub stars · 381 Hugging Face likes · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Foundation-1 is a family of text-conditioned audio models designed around music production workflows.” [source](https://huggingface.co/RoyalCities/Foundation-1)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The original Foundation-1 checkpoint focuses on structured loop generation.” [source](https://huggingface.co/RoyalCities/Foundation-1)

### Foundation-1 VST3 / AU plugin

**tool-app** · by community (annsts) · n/a (wraps Foundation-1) params · needs about 4 GB of memory (estimate) · runs on apple · licence: GPL (per LICENSE file); the model keeps its own licence · released 2026-06 · active

- **What it does:** macOS plugin and standalone that runs a local Python inference server and generates or transforms loops inside a DAW from text prompts with BPM, key and bar conditioning.
- **Good at:** Fully offline after first launch; works in Ableton and Logic; transform mode.
- **Weak at:** macOS only; about 20 s per generation on an M4.
- **What people say:** Posted on the Foundation-1 page for feedback; no independent reviews found.
- **Links:** [Repo](https://github.com/annsts/foundation-1-vst)
- **Discussion:** [1](https://huggingface.co/RoyalCities/Foundation-1/discussions/14)
- **Popularity:** 5 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Uses the Foundation-1 model to generate and transform audio loops from text prompts with BPM, key, and bar conditioning.” [source](https://github.com/annsts/foundation-1-vst)

### librosa

**library** · by librosa development team · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: ISC · released 2013 · active

- **What it does:** Python library for beat tracking, tempo and chroma/key estimation, onset detection and slicing; the usual front end for checking BPM and key of generated loops.
- **Good at:** Standard, well documented, ISC licence.
- **Weak at:** Beat and key estimates are heuristic and can be wrong on sparse loops.
- **What people say:** Users reach for librosa for pitch detection and feature extraction, and one says its built-in algorithms got them pretty close to what they needed. Another calls it incredible for offline Python audio processing. A pull request added YIN and pYIN pitch tracking to it.
- **Links:** [Repo](https://github.com/librosa/librosa)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50585511) · [2](https://news.ycombinator.com/item?id=46405427) · [3](https://news.ycombinator.com/item?id=46647227) · [4](https://github.com/librosa/librosa/pull/1063)
- **Popularity:** 9,369 GitHub stars · licence on record: ISC
- **How it works, from the project's page** (picked by a model, not rewritten): “It provides the foundational algorithms and tools required for building music information retrieval (MIR) systems.” [source](https://github.com/librosa/librosa)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50437693) · [2](https://news.ycombinator.com/item?id=50741088)

### Rubber Band Library

**library** · by Breakfast Quay · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: GPL-2.0 (commercial licence available from the publisher) · released 2007 · maintained

- **What it does:** Classical time-stretching and pitch-shifting library used to fit generated loops to a project tempo and key.
- **Good at:** Good-quality, real-time, no model needed.
- **Weak at:** GPL unless you buy a commercial licence.
- **What people say:** Developers mention Rubber Band for real-time clip warping and as one of the time-stretch algorithms used in Reaper. One commenter says the rubberband command-line tool is good enough that they would not notice a gain from higher-sample-rate source material, and a CMake build script was proposed.
- **Links:** [Repo](https://github.com/breakfastquay/rubberband)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40893889) · [2](https://news.ycombinator.com/item?id=46904051) · [3](https://news.ycombinator.com/item?id=32515519) · [4](https://github.com/breakfastquay/rubberband/pull/18)
- **Popularity:** 822 GitHub stars · licence on record: GPL-2.0

### sas-sample-generator (Stable Audio 3 one-shot and instrument packs)

**tool-app** · by community (shiehn / Signals & Sorcery) · n/a (drives Stable Audio 3 Medium) params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2026-05 · active

- **What it does:** Pipeline that batch-generates drum one-shots and pitched multi-zone instruments with Stable Audio 3 on a rented GPU, quality-gates and trims them, and publishes pre-built packs (about 10,000 drum one-shots and 5,000 instruments).
- **Good at:** Ready-made sample packs; prompt files for 52 categories; costs a few cents per slice on a rented GPU.
- **Weak at:** Large downloads (the instrument pack is about 27 GB); assumes an Apple Silicon control machine and a rented CUDA pod; Stable Audio 3 licence still applies to the output.
- **What people say:** The Show HN post (titled with 'a 110 GB download') drew a sound engineer's praise and a question about running generation on Apple Silicon instead of a rented GPU, which the author had not tried.
- **Links:** [Repo](https://github.com/shiehn/sas-sample-generator)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48345377)
- **Popularity:** 13 GitHub stars · licence on record: MIT

### Stable Audio 3 Small-Music (loop and one-shot use)

**neural-model** · by Stability AI · 0.57B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple, amd, phone · licence: Stability AI Community Licence (gated) · released 2026-05 · active

- **What it does:** Variable-length generation means a two-second one-shot or an eight-bar loop costs almost nothing; inpainting edits transients or extends a short recording.
- **Good at:** Speed, CPU use, licensed training data, editing by inpainting.
- **Weak at:** No built-in BPM and key grid like Foundation-1; gated weights.
- **What people say:** See the instrumental category; a groovebox developer reports integrating it in a morning.
- **Links:** [Hugging Face](https://huggingface.co/stabilityai/stable-audio-3-small-music) · [Paper](https://arxiv.org/abs/2605.17991)
- **Family** (as declared on Hugging Face): fine-tuned from [stabilityai/stable-audio-3-small-music-base](https://huggingface.co/stabilityai/stable-audio-3-small-music-base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48209105)
- **Popularity:** 278 Hugging Face likes · 29,221 recent downloads · licence on record: other

### Stable Audio Open Small

**neural-model** · by Stability AI · 0.5B params · needs about 2 GB of memory (estimate) · runs on apple, cpu, nvidia, phone · licence: Stability AI Community Licence ('other' on HF) · released 2025-05 · maintained

- **What it does:** Compact version of Stable Audio Open built for on-device use, making short stereo clips and one-shots in a few diffusion steps; Arm-optimised TFLite files ship in the repo. The HF repo includes a TFLite build for on-device use and is gated.
- **Good at:** Runs on phones: users report an iOS app via Core ML and an Android/OpenCL port; very short generation time.
- **Weak at:** Clip length is short; the TFLite GPU delegates did not run all submodels on iOS, so the app needed Core ML for the autoencoder.
- **What people say:** Two Hugging Face threads describe real on-device ports (iOS with Core ML, Android with OpenCL on older Adreno phones), and one early thread reports problems running on CPU.
- **Links:** [Hugging Face](https://huggingface.co/stabilityai/stable-audio-open-small)
- **Discussion:** [1](https://huggingface.co/stabilityai/stable-audio-open-small/discussions/5) · [2](https://huggingface.co/stabilityai/stable-audio-open-small/discussions/6)
- **Popularity:** 381 Hugging Face likes · 11,451 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44252127)

### MusicGen Songstarter v0.2

**neural-model** · by nateraw (community) · 3.3B (fine-tune of musicgen-stereo-melody-large) params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2024-04 · stale

- **What it does:** MusicGen melody-large fine-tuned on melody loops from a sample library to give producers song ideas in stereo at 32 kHz.
- **Good at:** Loop-like song seeds; melody conditioning.
- **Weak at:** Non-commercial; heavy for what it does; superseded by newer models.
- **Research note (no link, unverified):** 171 likes; the author wrote a detailed training post; little recent discussion.
- **Links:** [Hugging Face](https://huggingface.co/nateraw/musicgen-songstarter-v0.2)
- **Popularity:** 171 Hugging Face likes · 42 recent downloads · licence on record: cc-by-nc-4.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It's intended to be used to generate song ideas that are useful for music producers.” [source](https://huggingface.co/nateraw/musicgen-songstarter-v0.2)

### RC Infinite Pianos and Vocal Textures (Stable Audio Open fine-tunes)

**neural-model** · by RoyalCities (community) · 1.2B (full) and a smaller variant params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Stability AI Community Licence ('other') · released 2024-07 · stale

- **What it does:** Stable Audio Open fine-tunes that make BPM-synced, key-locked piano loops (three piano types, tremolo and reverb in the prompt) and vocal textures, trained on a custom FL Studio dataset.
- **Good at:** Precisely controlled piano loops in any key.
- **Weak at:** Narrow in scope; superseded in spirit by Foundation-1 from the same author.
- **Research note (no link, unverified):** 47 likes for the piano model; no active threads found.
- **Links:** [Hugging Face](https://huggingface.co/RoyalCities/RC_Infinite_Pianos)
- **Family** (as declared on Hugging Face): fine-tuned from [Stable Audio Open 1.0](../generation-video-music-sound/instrumental-music-generation.md#stable-audio-open-10)
- **Popularity:** 47 Hugging Face likes · licence on record: other

### Riffusion

**neural-model** · by Riffusion · about 1B (Stable Diffusion 1.5 based) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: CreativeML OpenRAIL-M · released 2022-12 · stale

- **What it does:** Stable Diffusion fine-tuned on spectrogram images, then inverted to audio; produced the first widely seen text-to-loop demos.
- **Good at:** Seamless-ish looping and prompt interpolation; historical interest.
- **Weak at:** Low audio quality from spectrogram inversion; clearly dated.
- **Research note (no link, unverified):** 649 likes; people cite it as the origin of spectrogram diffusion for music.
- **Links:** [Hugging Face](https://huggingface.co/riffusion/riffusion-model-v1)
- **Popularity:** 649 Hugging Face likes · 489 recent downloads · licence on record: creativeml-openrail-m
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47837943) · [2](https://news.ycombinator.com/item?id=45731761) · [3](https://news.ycombinator.com/item?id=49986760)

### tiny-audio-diffusion (kicks, snares, hi-hats, percussion)

**neural-model** · by crlandsc (community) · small (checkpoints about 0.5 GB) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Not stated on the model cards · released 2023-06 · stale

- **What it does:** Small unconditional diffusion models, one per drum type, that generate one-shot kick, snare, hi-hat and percussion samples.
- **Good at:** Tiny, trains on a laptop GPU; one model per instrument.
- **Weak at:** Unconditional (no text control); 2023 quality; no licence stated.
- **Research note (no link, unverified):** Only a few dozen downloads each; mostly a teaching and research reference.
- **Links:** [Hugging Face](https://huggingface.co/crlandsc/tiny-audio-diffusion-kicks) · [Repo](https://github.com/crlandsc/tiny-audio-diffusion)
- **Popularity:** 192 GitHub stars · 2 Hugging Face likes · 61 recent downloads · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/crlandsc/tiny-audio-diffusion/issues/1) · [2](https://github.com/crlandsc/tiny-audio-diffusion/issues/2) · [3](https://github.com/crlandsc/tiny-audio-diffusion/issues/3)

## Where to watch

- huggingface.co/RoyalCities
- audio.cpp releases (foundation_1, stable_audio)
- Stability-AI/stable-audio-tools issues
- r/WeAreTheMusicMakers and r/edmproduction (not reachable by this run)
- Foundation-1 discussions on Hugging Face
- Signals & Sorcery / sas-sample-generator
