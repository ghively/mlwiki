# Drum transcription and drum stem separation

*Family: [Speech & audio](README.md) · 8 entries · maturity: moving-fast · researched 2026-12-02*

Writes the drum hits in a recording as MIDI (transcription) or splits a drum track into kick, snare, toms, hi-hat and cymbals (separation).

**Uses:** Remixing and drum replacement; Sheet or MIDI drum charts and rhythm-game charts; Isolating a kick or snare for sampling; Producer practice and analysis

## State of play

General stem separators only produce a single drums stem, so the drum-specific tools fill the gap. LarsNet and the community DrumSep models (a Hybrid Demucs model and an MDX23C six-stem model from the UVR scene) split a drum stem into pieces, while ADTOF and the very small dettato-drums transcribe hits to MIDI. Licences are a frequent snag: LarsNet weights are non-commercial, ADTOF is CC-BY-NC-SA and the MDX23C DrumSep weights have no stated licence at all. ONNX, GGUF and OpenVINO conversions of DrumSep are spreading, which makes local use easy. Hi-hat open versus closed, ghost notes and heavy cymbal bleed remain hard.

## What's still missing

No commercial-friendly open model gives high-quality full-mix drum transcription with many classes (open and closed hi-hat, ghost notes); the best options are non-commercial or unlicensed.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ADTOF](#adtof) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-SA-4.0 (check repo, listed as non-standard) | maintained |
| [ADTOF-pytorch](#adtof-pytorch) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | none stated (inherits ADTOF terms) | active |
| [Demucs drums stem and the MSST training toolkit](#demucs-drums-stem-and-the-msst-training-toolkit) | library | 3 GB | ≤16 GB | nvidia, cpu, apple | MIT | maintained |
| [dettato-drums](#dettato-drums) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [DrumSep (Hybrid Demucs, inagoy)](#drumsep-hybrid-demucs-inagoy) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [DrumSep MDX23C (aufr33 and jarredou)](#drumsep-mdx23c-aufr33-and-jarredou) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, amd | No licence stated for the original weights; some ports label it 'other' or non-commercial | maintained |
| [LarsNet](#larsnet) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Weights CC-BY-NC-4.0; code licence not stated; StemGMD dataset CC-BY-4.0 | maintained |
| [ADTLib](#adtlib) | neural-model | 0.5 GB | ≤16 GB | cpu | BSD-2-Clause | stale |

## Entries

### ADTOF

**neural-model** · by Mickaël Zehren et al. · n/a (small CNN) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-SA-4.0 (check repo, listed as non-standard) · released 2021 · maintained

- **What it does:** CNN drum transcriber trained on rhythm-game charts that outputs five drum classes as onsets from full mixes.
- **Good at:** Drum hits from a full mix, trained on lots of real non-synthetic music.
- **Weak at:** Five classes only; non-commercial licence.
- **What people say:** In an issue a researcher found that testing on drum-only stems gave different numbers than the paper because the paper used full mixes; the author confirmed and the thread led to work combining ADTOF with stem separation.
- **Links:** [Repo](https://github.com/MZehren/ADTOF)
- **Discussion:** [1](https://github.com/MZehren/ADTOF/issues/18)
- **Popularity:** 112 GitHub stars
- **Discussions that name it:** [1](https://github.com/MZehren/ADTOF/issues/15) · [2](https://github.com/MZehren/ADTOF/issues/21) · [3](https://github.com/MZehren/ADTOF/issues/17)

### ADTOF-pytorch

**neural-model** · by Xavier Riley (community) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: none stated (inherits ADTOF terms) · released 2025 · active

- **What it does:** A PyTorch port of ADTOF with minimal dependencies (torch, librosa, pretty_midi) that writes drum audio to MIDI.
- **Good at:** Easy install compared to the original TensorFlow code.
- **Weak at:** No licence file; ADTOF's own terms are non-commercial.
- **What people say:** The original ADTOF README now points to this port.
- **Links:** [Repo](https://github.com/xavriley/ADTOF-pytorch)
- **Discussion:** [1](https://github.com/MZehren/ADTOF/issues/18)
- **Popularity:** 40 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Automatic transcription of drum audio to MIDI, using minimal dependencies (torch, librosa, pretty_midi).” [source](https://github.com/xavriley/ADTOF-pytorch)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Automatic transcription of drum audio to MIDI, using minimal dependencies (torch, librosa, pretty_midi).” [source](https://github.com/xavriley/ADTOF-pytorch)
- **Discussions that name it:** [1](https://github.com/xavriley/ADTOF-pytorch/issues/3)

### Demucs drums stem and the MSST training toolkit

**library** · by Meta (Demucs); ZFTurbo (MSST) · varies params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2023 · maintained

- **What it does:** General stem separators that give a single drums stem, the usual first step before LarsNet, DrumSep or a drum transcriber; ZFTurbo's repo also hosts training code for drum and other models.
- **Good at:** Reliable isolation of the whole drum kit from a mix.
- **Weak at:** Does not split individual drum pieces.
- **What people say:** Users report that multi-GPU training froze while a single GPU ran fine on an RTX 6000 Ada, that errors occur in the ensemble script's fft mode, and that AMD and integrated-graphics users want ROCm or OpenCL support.
- **Links:** [Repo](https://github.com/ZFTurbo/Music-Source-Separation-Training) · [Home](https://github.com/adefossez/demucs)
- **Discussion:** [1](https://github.com/ZFTurbo/Music-Source-Separation-Training/issues/42) · [2](https://github.com/ZFTurbo/Music-Source-Separation-Training/issues/32) · [3](https://github.com/ZFTurbo/Music-Source-Separation-Training/issues/107)
- **Popularity:** 1,664 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ZFTurbo/Music-Source-Separation-Training/issues/63) · [2](https://github.com/ZFTurbo/Music-Source-Separation-Training/issues/16)

### dettato-drums

**neural-model** · by kobimusic · 5.0M in total (a 189K drum-kit model, an orchestral model and a router) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026 · active

- **What it does:** Very small drum transcriber that writes General MIDI drum keys for drum kits and orchestral percussion, with timpani written at pitch; part of the dettato family.
- **Good at:** Tiny, openly licensed, covers orchestral percussion that other tools skip.
- **Weak at:** Needs audio recorded at 40 kHz or more (lower rates give no drums); the router picks one model per recording so mixed kit-plus-orchestra pieces are only half covered.
- **What people say:** One user found the MIDI output is quantised when transcribing a human-played piano piece, which contradicts the readme.
- **Links:** [Hugging Face](https://huggingface.co/kobimusic/dettato-drums) · [Repo](https://github.com/kobimusic/dettato)
- **Discussion:** [1](https://github.com/kobimusic/dettato/issues/6)
- **Popularity:** 395 GitHub stars · 4 Hugging Face likes · 20,419 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It writes the drum hits of a recording on General MIDI drum keys.” [source](https://huggingface.co/kobimusic/dettato-drums)

### DrumSep (Hybrid Demucs, inagoy)

**neural-model** · by Universidad Nacional de Quilmes (inagoy) · Hybrid Demucs size (not stated) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2022 · maintained

- **What it does:** Hybrid Demucs model from a thesis that splits a drum recording into kick, snare, cymbals and toms.
- **Good at:** Simple four-way drum split with a Colab notebook.
- **Weak at:** Only four outputs (no hi-hat versus ride versus crash).
- **What people say:** A recording studio user says drumsep works well for de-bleeding drum stems and as a reference tool, and uses it on most drum sessions. Others report that the download link returns 404, that Linux setup fails with a 'neither a single pre-trained model' error, and that a newer MDX23C model works in UVR. A user has also asked about the licence for commercial use.
- **Links:** [Hugging Face](https://huggingface.co/Audante/drumsep-v2-hdemucs-int8) · [Repo](https://github.com/inagoy/drumsep)
- **Discussion:** [1](https://github.com/inagoy/drumsep/issues/2) · [2](https://github.com/inagoy/drumsep/issues/3) · [3](https://github.com/inagoy/drumsep/issues/7) · [4](https://github.com/inagoy/drumsep/issues/5) · [5](https://github.com/inagoy/drumsep/issues/4) · [6](https://github.com/inagoy/drumsep/issues/9)
- **Popularity:** 152 GitHub stars · licence on record: mit

### DrumSep MDX23C (aufr33 and jarredou)

**neural-model** · by aufr33 and jarredou (community); ports by thepatch, Intel and others · about 0.1B (417 MiB F32 GGUF) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: No licence stated for the original weights; some ports label it 'other' or non-commercial · released 2024 · maintained

- **What it does:** Six-stem drum splitter (kick, snare, toms, hi-hat, ride, crash) using an MDX23C network, now available in GGUF (for stems.cpp), ONNX and OpenVINO builds.
- **Good at:** Finer split than four-stem models, including ride versus crash; runs on CPU, CUDA, Vulkan and Metal through stems.cpp.
- **Weak at:** Unclear licensing; the original release page is no longer online.
- **Research note (no link, unverified):** The GGUF model card warns plainly that no licence exists upstream and not to assume one. It is the commonly used six-piece drum model in the UVR and MSST community.
- **Links:** [Hugging Face](https://huggingface.co/thepatch/mdx23c-drumsep-GGUF)
- **Popularity:** 511 recent downloads · licence on record: other

### LarsNet

**neural-model** · by Politecnico di Milano (ISPL) · n/a (562 MB of weights) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Weights CC-BY-NC-4.0; code licence not stated; StemGMD dataset CC-BY-4.0 · released 2023 · maintained

- **What it does:** Parallel dedicated U-Nets that split a stereo drum mix into kick, snare, toms, hi-hat and cymbals faster than real time.
- **Good at:** Splits one drum stem into five parts.
- **Weak at:** Expects an already isolated drum track; non-commercial weights; the Git repository was reported at about 6 GB and the weights link has broken before.
- **What people say:** A community member made a quick Google Colab for inference and asked for training code; the authors released the code and a preprint after publication.
- **Links:** [Hugging Face](https://huggingface.co/JosefKuchar/LarsNet) · [Repo](https://github.com/polimi-ispl/larsnet) · [Paper](https://arxiv.org/pdf/2312.09663.pdf)
- **Discussion:** [1](https://github.com/polimi-ispl/larsnet/issues/1)
- **Popularity:** 108 GitHub stars · licence on record: cc-by-nc-4.0

### ADTLib

**neural-model** · by Carl Southall et al. · small params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2016 · stale

- **What it does:** Earlier open automatic drum transcription library detecting kick, snare and hi-hat onsets.
- **Good at:** Permissively licensed and simple.
- **Weak at:** Only three classes; old code (last push 2024-04).
- **Research note (no link, unverified):** Superseded in practice by ADTOF and newer models.
- **Links:** [Repo](https://github.com/CarlSouthall/ADTLib)
- **Popularity:** 210 GitHub stars · licence on record: BSD-2-Clause
- **Discussions that name it:** [1](https://github.com/CarlSouthall/ADTLib/issues/9) · [2](https://github.com/CarlSouthall/ADTLib/issues/10) · [3](https://github.com/CarlSouthall/ADTLib/issues/1)

## Where to watch

- jarredou and aufr33 (UVR community releases)
- polimi-ispl
- kobimusic
- ISMIR drum transcription papers
