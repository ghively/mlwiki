# Automatic mixing and mastering

*Family: [Speech & audio](README.md) · 9 entries · maturity: early · researched 2026-12-02*

Balances levels, EQ and dynamics across tracks (mixing) or shapes a finished mix toward a reference or loudness target (mastering) with little manual input.

**Uses:** Quick reference-matched masters for demos and releases; Loudness normalisation for streaming; Research and tools for auto-mixing multitrack sessions; Batch processing podcasts and sample packs

## State of play

The most widely used open tool is non-neural: Matchering matches RMS, frequency response, peak level and stereo width of your track to a reference you choose, and it is wired into UVR, ComfyUI and Docker front ends. Neural auto-mixing is mostly research code: Sony's FxNorm-automix, Diff-MST (differentiable mixing console with reference style transfer), a mixing style transfer model and the automix-toolkit. Spotify's Pedalboard and the differentiable dasp-pytorch are building blocks for chains of effects. Loudness meters (BS.1770) are solved and cheap. Open neural mastering that a producer can drop in as a plugin hardly exists, and results depend heavily on the reference.

## What's still missing

No open, plugin-ready neural mastering model comparable to commercial services; reference-based DSP (Matchering) is the practical ceiling. Cloud mastering services were excluded as closed.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Matchering](#matchering) | library | 0.5 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [matchering-cli](#matchering-cli) | tool-app | 0.5 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [Pedalboard](#pedalboard) | library | 0.1 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [pyloudnorm (ITU-R BS.1770 loudness)](#pyloudnorm-itu-r-bs1770-loudness) | library | 50 MB | ≤16 GB | cpu | MIT | maintained |
| [automix-toolkit and dasp-pytorch](#automix-toolkit-and-dasp-pytorch) | library | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [ComfyUI-Matchering](#comfyui-matchering) | tool-app | 1 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | stale |
| [Diff-MST](#diff-mst) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | not stated on the repository | stale |
| [FxNorm-automix](#fxnorm-automix) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [Music mixing style transfer (MixingStyleTransfer)](#music-mixing-style-transfer-mixingstyletransfer) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | stale |

## Entries

### Matchering

**library** · by Sergey Grishakov (sergree) and contributors · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2018 · active

- **What it does:** Open-source reference mastering: matches the RMS, frequency response, peak amplitude and stereo width of a target track to a reference track and applies its own brickwall limiter (Hyrax).
- **Good at:** Instant, understandable result from a reference; Python library, CLI, Docker and web app; no neural model to host.
- **Weak at:** Limiter can pump or over-compress, especially with very loud references; result depends on picking a good reference.
- **What people say:** Issues ask for a gentler limiter and mention heavy bass reduction and pumping with loud references; a community member points to a ComfyUI node as a way to adjust it.
- **Links:** [Repo](https://github.com/sergree/matchering)
- **Discussion:** [1](https://github.com/sergree/matchering/issues/65) · [2](https://github.com/sergree/matchering/issues/15)
- **Popularity:** 2,750 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47672495) · [2](https://github.com/sergree/matchering/issues/9)

### matchering-cli

**tool-app** · by sergree · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2020 · maintained

- **What it does:** Command-line front end for Matchering 2.0, including a no-limiter option for getting the processed audio before the final limiting step.
- **Good at:** Scriptable batch mastering.
- **Weak at:** Same limiter caveats as Matchering.
- **What people say:** The maintainer pointed a user wanting pre-limiter output to this tool's --no_limiter switch.
- **Links:** [Repo](https://github.com/sergree/matchering-cli)
- **Discussion:** [1](https://github.com/sergree/matchering/issues/15)
- **Popularity:** 100 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/sergree/matchering-cli/issues/2) · [2](https://github.com/sergree/matchering-cli/issues/1)

### Pedalboard

**library** · by Spotify · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2021 · active

- **What it does:** Python library that runs studio-quality effects (compressor, limiter, reverb, EQ) and hosts VST3 and AU plugins, used to script mixing and mastering chains.
- **Good at:** Fast, well-maintained; lets you build a rule-based mastering chain in a few lines.
- **Weak at:** GPL-3.0; not itself an auto-mixer.
- **What people say:** A pull request added high-shelf, low-shelf, notch and peaking filters, which its author said were missing, built from JUCE filter coefficients.
- **Links:** [Repo](https://github.com/spotify/pedalboard)
- **Discussion:** [1](https://github.com/spotify/pedalboard/pull/54)
- **Popularity:** 6,532 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/spotify/pedalboard/issues/187)

### pyloudnorm (ITU-R BS.1770 loudness)

**library** · by Christian Steinmetz · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2017 · maintained

- **What it does:** Python loudness meter and normaliser implementing the BS.1770-4 standard, used to hit streaming loudness targets.
- **Good at:** Accurate, simple loudness normalisation.
- **Weak at:** Loudness only; no tonal or dynamic processing.
- **What people say:** Users say it works well for normalising audio to loudness targets on small files, but report memory growth and hangs on large WAV files, readings up to 0.4 dB off other BS.1770 meters, a divide-by-zero warning on some inputs, and missing short-term and momentary loudness maxima. One user asked why multichannel input is capped at five channels.
- **Links:** [Repo](https://github.com/csteinmetz1/pyloudnorm)
- **Discussion:** [1](https://github.com/csteinmetz1/pyloudnorm/issues/40) · [2](https://github.com/csteinmetz1/pyloudnorm/issues/4) · [3](https://github.com/csteinmetz1/pyloudnorm/issues/2) · [4](https://github.com/csteinmetz1/pyloudnorm/issues/11) · [5](https://github.com/csteinmetz1/pyloudnorm/issues/41)
- **Popularity:** 796 GitHub stars · licence on record: MIT

### automix-toolkit and dasp-pytorch

**library** · by Christian Steinmetz · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2022 · stale

- **What it does:** A training toolkit for deep-learning mixing models, and a library of differentiable audio signal processors (EQ, compressor and more) in PyTorch.
- **Good at:** Building blocks for anyone training a neural mixer or effect.
- **Weak at:** Research libraries, not user-facing apps; last pushes 2023 to 2024.
- **Links:** [Repo](https://github.com/csteinmetz1/automix-toolkit) · [Home](https://github.com/csteinmetz1/dasp-pytorch)
- **Popularity:** 119 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/csteinmetz1/automix-toolkit/pull/5) · [2](https://github.com/csteinmetz1/automix-toolkit/pull/8)

### ComfyUI-Matchering

**tool-app** · by MuziekMagie · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2024 · stale

- **What it does:** Matchering as a ComfyUI node, so mastering can sit inside node graphs next to audio generation.
- **Good at:** Fits generative-audio workflows.
- **Weak at:** Repository is archived.
- **What people say:** Recommended in the Matchering issues as the way to tweak limiter behaviour.
- **Links:** [Repo](https://github.com/MuziekMagie/ComfyUI-Matchering)
- **Discussion:** [1](https://github.com/sergree/matchering/issues/65)
- **Popularity:** 64 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/MuziekMagie/ComfyUI-Matchering/issues/5) · [2](https://github.com/MuziekMagie/ComfyUI-Matchering/issues/6)

### Diff-MST

**neural-model** · by Soumya Sai Vanka, Christian Steinmetz et al. (Queen Mary) · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: not stated on the repository · released 2024 · stale

- **What it does:** Multitrack mixing style transfer: takes raw stems and a reference song and sets a differentiable mixing console to match the reference style.
- **Good at:** Gives an editable console setting instead of a baked result.
- **Weak at:** Research code with no licence declared; needs multitrack input.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/sai-soum/Diff-MST)
- **Popularity:** 69 GitHub stars

### FxNorm-automix

**neural-model** · by Sony Research · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2022 · stale

- **What it does:** Automatic music mixing systems trained on wet multitrack data by first normalising the effects in the stems.
- **Good at:** Research baseline with released code.
- **Weak at:** Not updated since 2024-03.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/sony/FxNorm-automix)
- **Popularity:** 148 GitHub stars · licence on record: MIT

### Music mixing style transfer (MixingStyleTransfer)

**neural-model** · by Junghyun Koo et al. · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2022 · stale

- **What it does:** Contrastive-learned model that transfers the mixing style of a reference to a multitrack mix.
- **Good at:** Open weights and code from an ICASSP-era paper.
- **Weak at:** Not updated since 2023-10.
- **Links:** [Repo](https://github.com/jhtonyKoo/music_mixing_style_transfer)
- **Popularity:** 183 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/jhtonyKoo/music_mixing_style_transfer/issues/2) · [2](https://github.com/jhtonyKoo/music_mixing_style_transfer/issues/3)

## Where to watch

- csteinmetz1 (Steinmetz) repos
- Queen Mary C4DM and Sony Research
- sergree/matchering
- r/audioengineering and r/WeAreTheMusicMakers threads on AI mastering
