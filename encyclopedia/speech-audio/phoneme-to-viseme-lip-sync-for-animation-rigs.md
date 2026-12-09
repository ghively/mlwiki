# Phoneme-to-viseme lip-sync for animation rigs

*Family: [Speech & audio](README.md) · 7 entries · maturity: mature · researched 2026-12-02*

Converts speech audio (and sometimes its transcript) into timed mouth shapes, or visemes, that drive a 2D or 3D character's mouth.

**Uses:** 2D cartoon and Spine/After Effects animation; Game dialogue (Unity, Godot, Blender); VTuber and avatar mouth movement; Cheap automated lip-sync for indie productions

## State of play

Rhubarb Lip Sync is the standard free command-line tool for 2D rigs: it finds phonemes in a recording with PocketSphinx and outputs mouth-shape timings in the Preston Blair-style alphabet, with add-ons for Spine, After Effects, Blender and others. Its main limit is English-only speech recognition, with a lower-quality language-neutral fallback. Papagayo-NG offers a manual phoneme-align workflow, while uLipSync (Unity) estimates vowels directly from audio features in real time. For 3D faces, NVIDIA's Audio2Face-3D SDK (MIT-licensed code, gated emotion model) drives full facial blendshapes rather than a handful of mouth cards. Multilingual, open, accurate viseme timing remains an open gap.

## What's still missing

No open multilingual viseme tool matches Rhubarb's ease of use outside English; open audio-to-blendshape models other than NVIDIA's are not well packaged. Proprietary tools (for example commercial Unity and Moho lip-sync assets) were left out.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Amplitude and phoneme-table mouth drivers (rule-based)](#amplitude-and-phoneme-table-mouth-drivers-rule-based) | classical-method | 10 MB | ≤16 GB | cpu, browser, phone, mcu | n/a | active |
| [NVIDIA Audio2Face-3D SDK](#nvidia-audio2face-3d-sdk) | neural-model | 4 GB | ≤16 GB | nvidia | SDK MIT; Audio2Emotion models gated behind a Hugging Face licence click-through | maintained |
| [Rhubarb Lip Sync](#rhubarb-lip-sync) | tool-app | 0.5 GB | ≤16 GB | cpu | Custom licence file in the repo (GitHub reports NOASSERTION); check LICENSE.md before commercial use | maintained |
| [uLipSync](#ulipsync) | library | 50 MB | ≤16 GB | cpu, phone | MIT | maintained |
| [Allosaurus](#allosaurus) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | stale |
| [Blender Rhubarb Lipsync](#blender-rhubarb-lipsync) | tool-app | 0.5 GB | ≤16 GB | cpu | none stated | stale |
| [Papagayo-NG](#papagayo-ng) | tool-app | 0.1 GB | ≤16 GB | cpu | none stated | stale |

## Entries

### Amplitude and phoneme-table mouth drivers (rule-based)

**classical-method** · by community · needs about 10 MB of memory (estimate) · runs on cpu, browser, phone, mcu · licence: n/a · released n/a · active

- **What it does:** Simple methods such as opening a jaw with the audio envelope or mapping eSpeak or TTS phonemes to a fixed viseme table, used for avatars and robots.
- **Good at:** Zero model cost and real time; works for TTS-driven characters where phonemes are already known.
- **Weak at:** Looks mechanical for close-up speech.
- **Research note (no link, unverified):** Common in VTuber and avatar tools, where the envelope approach is the default.

### NVIDIA Audio2Face-3D SDK

**neural-model** · by NVIDIA · needs about 4 GB of memory (estimate) · runs on nvidia · licence: SDK MIT; Audio2Emotion models gated behind a Hugging Face licence click-through · released 2025-08 · maintained

- **What it does:** C++/CUDA SDK that turns speech audio into 3D facial animation (blendshape weights) with optional emotion inference, using TensorRT.
- **Good at:** Full-face animation for 3D characters, runs locally with 8 GB RAM and 4 GB or more GPU memory recommended.
- **Weak at:** NVIDIA GPU needed; produces blendshapes for a specific rig layout rather than simple 2D mouth cards; gated model download.
- **What people say:** One user reports that the build fails with a ZLIB version mismatch when running the provided build script.
- **Links:** [Repo](https://github.com/NVIDIA/Audio2Face-3D-SDK)
- **Discussion:** [1](https://github.com/NVIDIA/Audio2Face-3D-SDK/issues/1)
- **Popularity:** 242 GitHub stars · licence on record: MIT

### Rhubarb Lip Sync

**tool-app** · by Daniel Wolf · n/a (PocketSphinx speech recogniser) params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Custom licence file in the repo (GitHub reports NOASSERTION); check LICENSE.md before commercial use · released 2016 · maintained

- **What it does:** Command-line tool that recognises phonemes in a WAV or Ogg recording (optionally helped by a dialog text file) and writes mouth-shape cues as TSV, XML, JSON or a Papagayo-style DAT.
- **Good at:** Cartoon and game lip-sync from English speech; works with After Effects, Moho, OpenToonz, Spine and Vegas Pro per the README.
- **Weak at:** English only for the good recogniser; the phonetic fallback is less precise; a known crash on audio with long music intros in older reports.
- **What people say:** The author states he has no plans to support other languages because the speech-recognition step is the obstacle, not the animation; users also hit a threading-related segfault on a podcast that began with music.
- **Links:** [Repo](https://github.com/DanielSWolf/rhubarb-lip-sync)
- **Discussion:** [1](https://github.com/DanielSWolf/rhubarb-lip-sync/issues/5) · [2](https://github.com/DanielSWolf/rhubarb-lip-sync/issues/25)
- **Popularity:** 2,836 GitHub stars
- **Discussions that name it:** [1](https://github.com/DanielSWolf/rhubarb-lip-sync/issues/108)

### uLipSync

**library** · by hecomi · n/a (MFCC matching) params · needs about 50 MB of memory (estimate) · runs on cpu, phone · licence: MIT · released 2020 · maintained

- **What it does:** Unity plug-in that matches MFCC features of live or recorded audio to calibrated vowel profiles to drive mouth blendshapes, using the Job System and Burst for speed.
- **Good at:** Real-time, no transcript needed, works with any language's vowels.
- **Weak at:** Unity only; vowel-level rather than full phoneme accuracy.
- **What people say:** A pull request adding a delta calculation to the MFCC matching is said to greatly improve phoneme identification. Some users report the mouth not moving in a WebGL build on Unity 2022.3 or in a UniVRM project, while audio still plays, and one asks how to calibrate vowel profiles from labelled phoneme recordings.
- **Links:** [Repo](https://github.com/hecomi/uLipSync)
- **Discussion:** [1](https://github.com/hecomi/uLipSync/pull/44) · [2](https://github.com/hecomi/uLipSync/issues/57) · [3](https://github.com/hecomi/uLipSync/issues/59) · [4](https://github.com/hecomi/uLipSync/issues/60)
- **Popularity:** 1,730 GitHub stars · licence on record: MIT

### Allosaurus

**neural-model** · by Xinjian Li (CMU) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2020 · stale

- **What it does:** Pretrained universal phone recogniser covering more than 2000 languages, a possible front end for language-independent viseme mapping.
- **Good at:** Language-independent phone output where Rhubarb's English recogniser does not apply.
- **Weak at:** Not a lip-sync tool by itself; you must map phones to visemes; last push 2024-04.
- **Research note (no link, unverified):** This is a suggested building block, not a packaged lip-sync solution.
- **Links:** [Repo](https://github.com/xinjli/allosaurus)
- **Popularity:** 758 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/xinjli/allosaurus/issues/40) · [2](https://github.com/xinjli/allosaurus/issues/19) · [3](https://github.com/xinjli/allosaurus/issues/38)

### Blender Rhubarb Lipsync

**tool-app** · by scaredyfish (community) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: none stated · released 2018 · stale

- **What it does:** Blender add-on that runs Rhubarb on a sound clip and places the resulting mouth shapes as pose-library keyframes on a character.
- **Good at:** Brings Rhubarb straight into Blender animation.
- **Weak at:** Last push 2023-09; inherits Rhubarb's English limit.
- **Links:** [Repo](https://github.com/scaredyfish/blender-rhubarb-lipsync)
- **Popularity:** 230 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Blender Rhubarb Lipsync is an addon for Blender that integrates Rhubarb Lip Sync and uses it to generate mouth-shape keyframes from a pose library.” [source](https://github.com/scaredyfish/blender-rhubarb-lipsync)
- **Discussions that name it:** [1](https://github.com/scaredyfish/blender-rhubarb-lipsync/issues/45) · [2](https://github.com/scaredyfish/blender-rhubarb-lipsync/issues/2) · [3](https://github.com/scaredyfish/blender-rhubarb-lipsync/issues/32) · [4](https://github.com/scaredyfish/blender-rhubarb-lipsync/issues/41) · [5](https://github.com/scaredyfish/blender-rhubarb-lipsync/issues/63)

### Papagayo-NG

**tool-app** · by Morevna Project (community) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: none stated · released 2013 · stale

- **What it does:** Lip-sync editor where you type the dialog, convert it to phonemes with a dictionary, and line the phonemes up with the waveform by hand.
- **Good at:** Supports more languages than Rhubarb through dictionaries; manual control.
- **Weak at:** Needs accurate dialog text and manual alignment; not automatic.
- **What people say:** In the Rhubarb language-support thread, the Rhubarb author explained that Papagayo needs perfect dialog and leaves alignment to the user, which is why its language plug-ins do not drop into Rhubarb.
- **Links:** [Repo](https://github.com/morevnaproject-org/papagayo-ng)
- **Discussion:** [1](https://github.com/DanielSWolf/rhubarb-lip-sync/issues/5)
- **Popularity:** 294 GitHub stars
- **Discussions that name it:** [1](https://github.com/morevnaproject-org/papagayo-ng/issues/53) · [2](https://github.com/morevnaproject-org/papagayo-ng/issues/54)

## Where to watch

- DanielSWolf/rhubarb-lip-sync
- hecomi (uLipSync)
- NVIDIA Audio2Face open-source releases
- r/animation and Spine, Godot and Blender forums
