# Music stem separation

*Family: [Speech & audio](README.md) · 16 entries · maturity: moving-fast · researched 2026-12-02*

Splits a finished song into separate stems such as vocals, drums, bass, guitar, piano and the rest, or into just vocals and instrumental.

**Uses:** Karaoke and backing tracks; Practising along with a band minus your instrument; Sampling, remixing and DJ tools; Cleaning vocals before transcription or voice conversion; Pre-processing for audio-to-MIDI and lyric alignment

## State of play

Demucs v4 (HTDemucs, with a fine-tuned bag and a six-stem model including guitar and piano) is still the reliable all-rounder and is MIT licensed, but the original Facebook repo is archived and an adefossez fork continues it. For vocals the current community-favourite checkpoints are Roformer models (Mel-Band RoFormer and BS-RoFormer variants by Kimberley Jensen, viperx, becruily, anvuew and others), distributed through Ultimate Vocal Remover (UVR), python-audio-separator, and ZFTurbo's Music-Source-Separation-Training framework. Ensembles of several models (BS-Roformer, Mel-Roformer, SCNet) are what hosted services benchmark. Newer entrants include Meta's prompt-driven SAM Audio, tiny Mini-BS-RoFormer (18M), browser and Rust ports of Demucs, and the StemDeck desktop app. Licences are the trap: code is usually MIT but community checkpoints range from MIT to GPL-3 and non-commercial. Open problems: guitar and piano stems, bleed and artefacts at high quality, and clarity about training-data rights.

## What's still missing

Clear, permissively licensed training data and weights for top-tier Roformer models are scarce; guitar, piano and strings stems remain weak; a trusted open leaderboard that is independent of the model authors is missing.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BandIt / BandIt Plus (cinematic dialogue-music-effects separation)](#bandit--bandit-plus-cinematic-dialogue-music-effects-separation) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [BS-RoFormer (band-split RoPE transformer)](#bs-roformer-band-split-rope-transformer) | neural-model | 6 GB | ≤16 GB | nvidia, cpu, apple | code MIT; checkpoints vary (for example GPL-3.0 for some anvuew models) | active |
| [Demucs v4 (HTDemucs, htdemucs_ft, htdemucs_6s)](#demucs-v4-htdemucs-htdemucs_ft-htdemucs_6s) | neural-model | 4 GB | ≤16 GB | cpu, nvidia, apple, amd, browser | MIT | maintained |
| [demucs.cpp and demucs-rs (native and browser ports)](#demucscpp-and-demucs-rs-native-and-browser-ports) | library | 2 GB | ≤16 GB | cpu, browser, nvidia, apple | MIT (demucs.cpp); Apache-2.0 (demucs-rs) | active |
| [LarsNet (drum stem separation)](#larsnet-drum-stem-separation) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Weights CC-BY-NC-4.0; code licence not stated in README | maintained |
| [MDX-Net and MDX23C (UVR models)](#mdx-net-and-mdx23c-uvr-models) | neural-model | 3 GB | ≤16 GB | nvidia, cpu, amd, apple | MIT (KUIELAB code and UVR); per-model terms | maintained |
| [Mel-Band RoFormer (community vocal / karaoke / guitar checkpoints)](#mel-band-roformer-community-vocal--karaoke--guitar-checkpoints) | neural-model | 6 GB | ≤16 GB | nvidia, cpu, apple, amd | code MIT (lucidrains implementation); each checkpoint has its own terms (MIT to CC-BY-NC) | active |
| [Mini-BS-RoFormer (18M)](#mini-bs-roformer-18m) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [Music-Source-Separation-Training (ZFTurbo)](#music-source-separation-training-zfturbo) | library | 6 GB | ≤16 GB | nvidia, cpu | MIT (code; check each checkpoint) | active |
| [python-audio-separator](#python-audio-separator) | library | 4 GB | ≤16 GB | nvidia, cpu, apple, amd | MIT | active |
| [SAM Audio (text-prompted separation)](#sam-audio-text-prompted-separation) | neural-model | 3 GB | ≤16 GB | nvidia, cpu, apple | SAM licence (gated) | active |
| [SCNet (sparse compression network)](#scnet-sparse-compression-network) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 on the Hub conversions; research code varies | active |
| [StemDeck](#stemdeck) | tool-app | 4 GB | ≤16 GB | nvidia, apple, cpu | AGPL-3.0 | active |
| [Ultimate Vocal Remover (UVR)](#ultimate-vocal-remover-uvr) | tool-app | 4 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT (GUI); each model has its own terms | maintained |
| [Open-Unmix (UMX)](#open-unmix-umx) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [Spleeter](#spleeter) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### BandIt / BandIt Plus (cinematic dialogue-music-effects separation)

**neural-model** · by Kwatcharasupat et al. · ~26-83M by variant params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024 · maintained

- **What it does:** Band-split RNN family trained to split film audio into dialogue, music and effects stems, with checkpoints on Zenodo.
- **Good at:** Pulling speech out of a film or video mix; also supported as a model type in ZFTurbo training repo.
- **Weak at:** Aimed at cinematic content rather than pop vocals; weights hosted outside Hugging Face.
- **What people say:** One user found it very good at separating voices from music and ambient noise, but saw much higher GPU memory use than expected when running the dnr-3s-mus64-l1snd-plus checkpoint.
- **Links:** [Repo](https://github.com/kwatcharasupat/bandit)
- **Discussion:** [1](https://github.com/kwatcharasupat/bandit/issues/5)
- **Popularity:** 187 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/kwatcharasupat/bandit/issues/8) · [2](https://github.com/kwatcharasupat/bandit/issues/10)

### BS-RoFormer (band-split RoPE transformer)

**neural-model** · by ByteDance (architecture); community checkpoints · n/a (tens to over a hundred million; varies) params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: code MIT; checkpoints vary (for example GPL-3.0 for some anvuew models) · released 2023 · active

- **What it does:** Band-split transformer used for top results in music separation challenges; community models for vocals, dereverb, karaoke and multi-stem.
- **Good at:** Strong on bass and drums when latency does not matter; widely used inside ensembles.
- **Weak at:** Slower than Demucs; heavy VRAM.
- **What people say:** A 2026 benchmark blog says BS-RoFormer is better mainly on bass and only when you can wait roughly two to three times longer than htdemucs; vendors view it as current state of the art.
- **Links:** [Hugging Face](https://huggingface.co/anvuew/BS-RoFormer) · [Repo](https://github.com/lucidrains/BS-RoFormer)
- **Discussion:** [1](https://dev.to/codesugar_lin_037a57b06a4/htdemucs-vs-bs-roformer-vs-spleeter-a-2026-audio-source-separation-benchmark-2ll8)
- **Popularity:** 1,041 GitHub stars · 13 Hugging Face likes · 1,395 recent downloads · licence on record: gpl-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50581445) · [2](https://github.com/lucidrains/BS-RoFormer/issues/4) · [3](https://github.com/lucidrains/BS-RoFormer/issues/26)

### Demucs v4 (HTDemucs, htdemucs_ft, htdemucs_6s)

**neural-model** · by Meta FAIR (Alexandre Defossez); fork maintained by adefossez · about 42M per model (ft is a bag of four) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, apple, amd, browser · licence: MIT · released 2022-11 · maintained

- **What it does:** Hybrid transformer model working on both waveform and spectrogram that outputs drums, bass, vocals and other (six-stem variant adds guitar and piano).
- **Good at:** Dependable all-round separation with no tuning; very widely packaged (CLI, GUI, browser, Core ML, MLX, ONNX, C++).
- **Weak at:** Vocal quality now trails Roformer models; guitar and piano stems in the 6-stem model are weaker; upstream Facebook repo archived since April 2024.
- **What people say:** A 2026 StemDeck HN thread's top skeptic noted it is 'just a wrapper of htdemucs', which commenters accepted as the baseline. UVR users typically ensemble it with MDX-Net vocal models.
- **Links:** [Repo](https://github.com/adefossez/demucs) · [Home](https://github.com/facebookresearch/demucs)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49486081) · [2](https://github.com/Anjok07/ultimatevocalremovergui/discussions/444)
- **Popularity:** 3,634 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The v4 version features \[Hybrid Transformer Demucs\]\[htdemucs\], a hybrid spectrogram/waveform separation model using Transformers.” [source](https://github.com/adefossez/demucs)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38840777) · [2](https://news.ycombinator.com/item?id=38555466)

### demucs.cpp and demucs-rs (native and browser ports)

**library** · by Sevag H.; Nikhil Unni · HTDemucs weights ported params · needs about 2 GB of memory (estimate) · runs on cpu, browser, nvidia, apple · licence: MIT (demucs.cpp); Apache-2.0 (demucs-rs) · released 2023 · active

- **What it does:** C++ (ggml) and Rust (burn, WebAssembly) reimplementations of Demucs that run without PyTorch, including in the browser.
- **Good at:** Embeddable binaries and client-side separation; no GPU required.
- **Weak at:** Slower than CUDA PyTorch; fewer model variants.
- **What people say:** A 2026 Show HN for the Rust browser build drew about 19 points and positive comments from users who tested it on their own songs.
- **Links:** [Repo](https://github.com/nikhilunni/demucs-rs) · [Home](https://github.com/sevagh/demucs.cpp)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47234566)
- **Popularity:** 170 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/nikhilunni/demucs-rs/issues/4) · [2](https://github.com/nikhilunni/demucs-rs/issues/5) · [3](https://github.com/nikhilunni/demucs-rs/issues/2)

### LarsNet (drum stem separation)

**neural-model** · by Politecnico di Milano (ISPL) · n/a (562 MB weights) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Weights CC-BY-NC-4.0; code licence not stated in README · released 2024 · maintained

- **What it does:** Parallel dedicated U-Nets that split a stereo drum track into kick, snare, toms, hi-hat and cymbals faster than real time.
- **Good at:** Breaking a drum stem into five parts, which general stem separators do not do.
- **Weak at:** Non-commercial weights; input is expected to be an already isolated drum stem.
- **Research note (no link, unverified):** Used as the standard open option for drum-piece splitting.
- **Links:** [Repo](https://github.com/polimi-ispl/larsnet)
- **Popularity:** 108 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “We leverage StemGMD to develop and release LarsNet, a new deep drums demixing model that can separate five stems from a stereo drum mixture faster than real-time using a parallel arrangement of dedicated U-Nets.” [source](https://github.com/polimi-ispl/larsnet)

### MDX-Net and MDX23C (UVR models)

**neural-model** · by KUIELAB; Anjok07 and the UVR community · n/a (tens of millions) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu, amd, apple · licence: MIT (KUIELAB code and UVR); per-model terms · released 2021 · maintained

- **What it does:** Frequency-domain convolutional models from the 2021 Music Demixing Challenge, retrained by UVR contributors for vocals, instrumentals, drums (drumsep) and more.
- **Good at:** Lightweight and fast; many specialised checkpoints; still used inside UVR ensembles.
- **Weak at:** Overtaken in quality by Roformers; the original repo is idle since 2023.
- **What people say:** In UVR discussions users recommend 'MDX-NET Inst 3' plus Kim Vocal and htdemucs_ft ensembles for instrumentals.
- **Links:** [Repo](https://github.com/kuielab/mdx-net)
- **Discussion:** [1](https://github.com/Anjok07/ultimatevocalremovergui/discussions/444)
- **Popularity:** 253 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/kuielab/mdx-net/issues/39) · [2](https://github.com/kuielab/mdx-net/issues/35)

### Mel-Band RoFormer (community vocal / karaoke / guitar checkpoints)

**neural-model** · by ByteDance (architecture); Kimberley Jensen, viperx, becruily and others (checkpoints) · n/a (tens to a few hundred million; varies by checkpoint) params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu, apple, amd · licence: code MIT (lucidrains implementation); each checkpoint has its own terms (MIT to CC-BY-NC) · released 2023-10 · active

- **What it does:** Transformer on mel-scale frequency bands; community checkpoints are trained for vocals, karaoke (lead vs backing), guitar, dereverb and instrumental extraction.
- **Good at:** Cleanest vocal and instrumental separation available openly; huge ecosystem of fine-tunes; GGUF and ComfyUI ports exist.
- **Weak at:** Heavy on VRAM and slow on CPU; mel-band projection is weaker on bass; checkpoint licences and provenance vary.
- **What people say:** The most-used vocal checkpoint (Kimberley Jensen's) is called the recommended default on community model lists. UVR discussions repeatedly say to chain or ensemble models for the best result, and low-VRAM users lower the segment size.
- **Links:** [Hugging Face](https://huggingface.co/becruily/mel-band-roformer-vocals) · [Repo](https://github.com/lucidrains/BS-RoFormer) · [Paper](https://arxiv.org/abs/2310.01809)
- **Discussion:** [1](https://github.com/Anjok07/ultimatevocalremovergui/discussions/689) · [2](https://huggingface.co/AEmotionStudio/roformer-models/blob/main/README.md)
- **Popularity:** 1,041 GitHub stars · 17 Hugging Face likes · 358 recent downloads · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/lucidrains/BS-RoFormer/issues/4) · [2](https://github.com/lucidrains/BS-RoFormer/issues/3) · [3](https://github.com/lucidrains/BS-RoFormer/issues/26) · [4](https://github.com/lucidrains/BS-RoFormer/issues/44) · [5](https://github.com/lucidrains/BS-RoFormer/issues/40)

### Mini-BS-RoFormer (18M)

**neural-model** · by HiDolen (community) · 18M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-09 · active

- **What it does:** Compact BS-RoFormer variant intended to run on modest hardware with a GGUF build available.
- **Good at:** Fits low-end GPUs and CPUs while staying close to the Roformer approach.
- **Weak at:** Lower quality ceiling than full Roformers; single-maintainer project.
- **Research note (no link, unverified):** A small but visible signal that people want lighter Roformer models.
- **Links:** [Hugging Face](https://huggingface.co/HiDolen/Mini-BS-RoFormer-18M)
- **Family** (as declared on Hugging Face): superseded by [HiDolen/Mini-BS-RoFormer-V2-46.8M](https://huggingface.co/HiDolen/Mini-BS-RoFormer-V2-46.8M)
- **Popularity:** 5 Hugging Face likes · 296 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “Model for the Music source separation task.” [source](https://huggingface.co/HiDolen/Mini-BS-RoFormer-18M)

### Music-Source-Separation-Training (ZFTurbo)

**library** · by ZFTurbo · n/a (trains and runs BS-/Mel-RoFormer, SCNet, MDX23C, Demucs) params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT (code; check each checkpoint) · released 2023 · active

- **What it does:** Framework for training and inferring many separation architectures, with a registry of community checkpoints and configs that other tools reuse. Supports many architectures including BandIt, SCNet, Apollo, MDX23C and Mel-Band RoFormer.
- **Good at:** Reference implementation for custom stems (guitar, drums subparts, dereverb); pushed the day of research.
- **Weak at:** Training-oriented; needs ML experience.
- **Research note (no link, unverified):** Referenced across Hub model cards as the config source for Roformer and SCNet checkpoints.
- **Links:** [Repo](https://github.com/ZFTurbo/Music-Source-Separation-Training)
- **Popularity:** 1,664 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ZFTurbo/Music-Source-Separation-Training/issues/107) · [2](https://github.com/ZFTurbo/Music-Source-Separation-Training/issues/42) · [3](https://github.com/ZFTurbo/Music-Source-Separation-Training/issues/63)

### python-audio-separator

**library** · by nomadkaraoke · runs UVR-supported models (MDX, VR, Demucs, MDXC, Roformer) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu, apple, amd · licence: MIT · released 2023 · active

- **What it does:** CLI and Python package that runs UVR-style models headlessly; the engine behind many karaoke and Hugging Face Space front ends, with AMD ROCm and Apple support added in 2026.
- **Good at:** Scriptable batch separation with auto model download; actively maintained.
- **Weak at:** No built-in ensemble yet (a long-open feature request); speed depends heavily on GPU.
- **What people say:** Users ask about speeding it up, adding new Roformer models and ensemble mode in its issue tracker.
- **Links:** [Repo](https://github.com/nomadkaraoke/python-audio-separator)
- **Discussion:** [1](https://github.com/nomadkaraoke/python-audio-separator/issues/12) · [2](https://github.com/nomadkaraoke/python-audio-separator/issues/32)
- **Popularity:** 1,530 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Audio Separator is a Python package that allows you to separate an audio file into various stems, using models trained by @Anjok07 for use with Ultimate Vocal Remover.” [source](https://github.com/nomadkaraoke/python-audio-separator)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The simplest (and probably most used) use case for this package is to separate an audio file into two stems, Instrumental and Vocals, which can be very useful for producing karaoke videos!” [source](https://github.com/nomadkaraoke/python-audio-separator)

### SAM Audio (text-prompted separation)

**neural-model** · by Meta · small / base / large (bf16 GGUF 2.8 / 4.1 / 7.7 GB) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: SAM licence (gated) · released 2025-12 · active

- **What it does:** General audio separation steered by text, visual or time-span prompts, including music; not a fixed stem set.
- **Good at:** Pull out arbitrary sounds (an instrument, a voice) from complex mixes without training.
- **Weak at:** Gated licence; less predictable than dedicated stem models; heavy in original form.
- **What people say:** HN commenters were impressed by demos but one broke it on espresso and train sounds; a Moises user complained that benchmark rankings did not match their experience of commercial tools.
- **Links:** [Hugging Face](https://huggingface.co/facebook/sam-audio-small) · [Home](https://ai.meta.com/blog/sam-audio/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46293932)
- **Popularity:** 194 Hugging Face likes · 4,526 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47500177)

### SCNet (sparse compression network)

**neural-model** · by research; community ports · up to ~130M (Huge); smaller variants exist params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 on the Hub conversions; research code varies · released 2024 · active

- **What it does:** Efficient frequency-band compression network for multi-stem separation, supported by ZFTurbo's training framework and used in hosted ensembles.
- **Good at:** Good speed-quality trade-off; four-stem and vocal variants.
- **Weak at:** Fewer ready-to-run checkpoints than Roformer; small community.
- **What people say:** Appears mostly as an ensemble member in MVSEP-style leaderboards rather than a standalone favourite.
- **Links:** [Hugging Face](https://huggingface.co/Aname-Tommy/Huge-SCNet-4stems) · [Repo](https://github.com/ZFTurbo/Music-Source-Separation-Training)
- **Discussion:** [1](https://www.mvsep.com/algorithms)
- **Popularity:** 1,664 GitHub stars · 1 Hugging Face likes · 244 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/ZFTurbo/Music-Source-Separation-Training/issues/107) · [2](https://github.com/ZFTurbo/Music-Source-Separation-Training/issues/16) · [3](https://github.com/ZFTurbo/Music-Source-Separation-Training/issues/42)

### StemDeck

**tool-app** · by stemdeckapp (community) · wraps Demucs-family models params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: AGPL-3.0 · released 2026-07 · active

- **What it does:** Free local desktop app that splits a song into up to six stems and opens a practice studio with mute, solo, loop, key change, tempo slowdown and karaoke mode.
- **Good at:** Friendly practice tooling for musicians; no accounts or uploads.
- **Weak at:** Quality equals the underlying model (htdemucs); AGPL licence; heavy installer.
- **What people say:** The HN launch drew about 250 points and 65 comments, with praise for accuracy and a few comments that it is a wrapper around htdemucs.
- **Links:** [Repo](https://github.com/stemdeckapp/stemdeck)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49486081)
- **Popularity:** 4,726 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “StemDeck splits a song into up to six stems, vocals, drums, bass, guitar, piano and other, and opens them in a studio where you can mute, solo, slow down, loop, change the key and play along with a click.” [source](https://github.com/stemdeckapp/stemdeck)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Sing along in Karaoke, or film yourself playing along in Performance.” [source](https://github.com/stemdeckapp/stemdeck)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50098392) · [2](https://github.com/stemdeckapp/stemdeck/issues/502) · [3](https://github.com/stemdeckapp/stemdeck/issues/125) · [4](https://github.com/stemdeckapp/stemdeck/issues/29)

### Ultimate Vocal Remover (UVR)

**tool-app** · by Anjok07 and contributors · hosts VR Arch, MDX-Net, Demucs, MDX23C and Roformer models params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT (GUI); each model has its own terms · released 2019 · maintained

- **What it does:** The reference desktop GUI for stem and vocal removal that downloads and runs many separator architectures with ensemble mode and advanced options.
- **Good at:** One place to try every community model; ensemble mode; mature and free.
- **Weak at:** GUI-only workflow; heavy VRAM use; CPU is very slow; model terms are not centrally documented.
- **What people say:** 27,000+ GitHub stars; threads asking for the best model for instrumentals or clean vocals show users rely on community advice and ensembles.
- **Links:** [Repo](https://github.com/Anjok07/ultimatevocalremovergui)
- **Discussion:** [1](https://github.com/Anjok07/ultimatevocalremovergui/discussions/444) · [2](https://github.com/Anjok07/ultimatevocalremovergui/discussions/689)
- **Popularity:** 27,492 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46363894) · [2](https://news.ycombinator.com/item?id=42776575) · [3](https://news.ycombinator.com/item?id=41105808)

### Open-Unmix (UMX)

**neural-model** · by Inria / SigSep · ~9M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019 · stale

- **What it does:** Reference BLSTM spectrogram model for four-stem separation designed as a clean open baseline.
- **Good at:** Small, readable, trainable; good teaching and research baseline.
- **Weak at:** Quality behind modern models; repo idle since June 2024.
- **Research note (no link, unverified):** Cited as a baseline; MLX conversions exist on the Hub.
- **Links:** [Repo](https://github.com/sigsep/open-unmix-pytorch)
- **Popularity:** 1,524 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This repository contains the PyTorch (1.8+) implementation of Open-Unmix, a deep neural network reference implementation for music source separation, applicable for researchers, audio engineers and artists. Open-Unmix provides ready-to-use models that allow users to separate pop music into four stems: vocals, drums, bass and the remaining other instruments.” “The model learns to predict the magnitude spectrogram of a target source, like _vocals_, from the magnitude spectrogram of a mixture input.” [source](https://github.com/sigsep/open-unmix-pytorch)

### Spleeter

**neural-model** · by Deezer · ~19M (2/4/5-stem U-Nets) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019 · stale

- **What it does:** The model that popularised AI stem separation: TensorFlow U-Nets for 2, 4 or 5 stems that run fast on CPU.
- **Good at:** Very fast and light; trivial to run; still fine for rough vocal removal.
- **Weak at:** Clearly lower quality than Demucs and Roformers; TensorFlow dependency issues.
- **What people say:** Benchmarks and community advice today call it a speed-only option; 28,000 GitHub stars show its legacy.
- **Links:** [Repo](https://github.com/deezer/spleeter)
- **Discussion:** [1](https://dev.to/codesugar_lin_037a57b06a4/htdemucs-vs-bs-roformer-vs-spleeter-a-2026-audio-source-separation-benchmark-2ll8)
- **Popularity:** 28,546 GitHub stars · licence on record: MIT

## Where to watch

- ZFTurbo/Music-Source-Separation-Training
- Anjok07/ultimatevocalremovergui discussions
- nomadkaraoke/python-audio-separator
- becruily, anvuew, viperx and Kimberley Jensen model pages
- MVSEP algorithm pages (hosted benchmark; ensembles)
- SigSep and the Music Demixing Challenge
- HN 'stem separation' threads
