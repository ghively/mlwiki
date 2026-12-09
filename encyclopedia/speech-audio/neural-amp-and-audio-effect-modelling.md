# Neural amp and audio-effect modelling

*Family: [Speech & audio](README.md) · 10 entries · maturity: mature · researched 2026-12-02*

Learns to copy the sound of a guitar amp, pedal or other analogue effect from recordings, then runs that copy in real time as a plugin or on a pedal-sized device.

**Uses:** Guitar amp and pedal captures in a DAW; DIY Raspberry Pi and Linux pedals; Embedded stompboxes; Research on differentiable effect models

## State of play

Neural Amp Modeler (NAM) is the community standard: a free trainer, MIT-licensed core and a plugin, with model sizes from standard down to feather and nano for weaker CPUs. AIDA-X (MOD Audio) uses RTNeural, a small real-time inference library that also runs NAM-style models, and targets the MOD Dwarf, Raspberry Pi and Linux hosts. Linux plugins such as NeuralRack and Ratatouille load both NAM and AIDA-X files. Older GuitarML projects (Proteus, NeuralPi, SmartGuitarAmp) pioneered small LSTM models on cheap hardware. Open problems are heavier models on weak CPUs, DC offset quirks, UI crashes on some Linux hosts, and capturing very dynamic or fuzzy gear.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AIDA-X](#aida-x) | tool-app | 0.1 GB | ≤16 GB | cpu, mcu, apple | GPL-3.0-or-later | maintained |
| [Neural Amp Modeler (trainer)](#neural-amp-modeler-trainer) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [neural-amp-modeler-lv2](#neural-amp-modeler-lv2) | tool-app | 0.1 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [NeuralAmpModelerCore and NeuralAmpModelerPlugin](#neuralampmodelercore-and-neuralampmodelerplugin) | library | 0.2 GB | ≤16 GB | cpu, apple | MIT | active |
| [NeuralAudio](#neuralaudio) | library | 0.1 GB | ≤16 GB | cpu, apple, mcu | MIT | active |
| [NeuralRack](#neuralrack) | tool-app | 0.1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [Ratatouille.lv2](#ratatouillelv2) | tool-app | 0.1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [RTNeural](#rtneural) | library | 10 MB | ≤16 GB | cpu, mcu, apple, browser | BSD-3-Clause | active |
| [GuitarML Proteus, NeuralPi and SmartGuitarAmp](#guitarml-proteus-neuralpi-and-smartguitaramp) | tool-app | 50 MB | ≤16 GB | cpu, apple | GPL-3.0 (Proteus, NeuralPi); Apache-2.0 (SmartGuitarAmp) | stale |
| [micro-tcn](#micro-tcn) | neural-model | 50 MB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |

## Entries

### AIDA-X

**tool-app** · by AIDA DSP and MOD Audio · small RTNeural recurrent or convolutional models params · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu, apple · licence: GPL-3.0-or-later · released 2023 · maintained

- **What it does:** Open amp-model player as CLAP, LV2, VST2, VST3 and standalone with a built-in cabinet impulse-response loader; a headless LV2 version targets MOD Dwarf, Raspberry Pi and Portenta-X8. Models are trained in a Colab notebook.
- **Good at:** Runs on embedded Linux; free end to end.
- **Weak at:** Plugin GUI crashes reported on some Linux hosts (Ardour with Wayland); unsigned builds; 23 open issues.
- **What people say:** An Arch/KDE user and a Fedora user both reported the plugin UI hanging then crashing Ardour; the generic host UI works. Discussion and model sharing happens on the MOD forum.
- **Links:** [Repo](https://github.com/AidaDSP/AIDA-X)
- **Discussion:** [1](https://github.com/AidaDSP/AIDA-X/issues/44)
- **Popularity:** 278 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Its main intended use is to provide high fidelity simulations of amplifiers.” [source](https://github.com/AidaDSP/AIDA-X)
- **Discussions that name it:** [1](https://github.com/AidaDSP/AIDA-X/issues/6) · [2](https://github.com/AidaDSP/AIDA-X/issues/5) · [3](https://github.com/AidaDSP/AIDA-X/pull/47)

### Neural Amp Modeler (trainer)

**neural-model** · by Steve Atkinson · WaveNet variants (standard, lite, feather and nano presets) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019 · active

- **What it does:** Python trainer that builds .nam models of guitar amps and pedals from a recorded reamp pair, using WaveNet-style networks.
- **Good at:** High-quality captures that sound close to the source; huge community library of shared models.
- **Weak at:** Standard models are heavy on weaker CPUs; LSTM models are harder to train and sound worse in comparison.
- **What people say:** The performance-versus-quality thread shows the maintainer and plugin author weighing lighter WaveNets (the 'feather' preset) against LSTMs: LSTMs are lighter to play back but 'have not sounded as good as even the feather version'.
- **Links:** [Repo](https://github.com/sdatkinson/neural-amp-modeler) · [Home](https://neural-amp-modeler.readthedocs.io)
- **Discussion:** [1](https://github.com/sdatkinson/neural-amp-modeler/issues/142)
- **Popularity:** 3,187 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48427054) · [2](https://github.com/sdatkinson/neural-amp-modeler/pull/552) · [3](https://news.ycombinator.com/item?id=49063720)

### neural-amp-modeler-lv2

**tool-app** · by MOD Audio · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2023 · active

- **What it does:** LV2 plugin that runs NAM models on Linux hosts and MOD hardware.
- **Good at:** Brings NAM to LV2 and embedded Linux pedalboards.
- **Weak at:** Tiny project (3 stars).
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/mod-audio/neural-amp-modeler-lv2)
- **Popularity:** 3 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “LV2 plugin for neural network machine learning amp model playback using the NeuralAudio engine.” [source](https://github.com/mod-audio/neural-amp-modeler-lv2)

### NeuralAmpModelerCore and NeuralAmpModelerPlugin

**library** · by Steve Atkinson · needs about 0.2 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2022 · active

- **What it does:** The real-time DSP core for loading .nam models and the VST3, AU and standalone plugin built on it.
- **Good at:** Reference real-time implementation used by most NAM hosts.
- **Weak at:** Plugin issues include a DC offset on loaded models and standalone audio-input limits.
- **What people say:** A user reported that models add a fixed positive DC offset even with silent input and the plugin developer reproduced it; the plugin tracker also has a very long UI reskin request.
- **Links:** [Repo](https://github.com/sdatkinson/NeuralAmpModelerPlugin) · [Home](https://github.com/sdatkinson/NeuralAmpModelerCore)
- **Discussion:** [1](https://github.com/sdatkinson/NeuralAmpModelerPlugin/issues/271)
- **Popularity:** 3,096 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/sdatkinson/NeuralAmpModelerPlugin/issues/415) · [2](https://github.com/sdatkinson/NeuralAmpModelerPlugin/issues/23)

### NeuralAudio

**library** · by Mike Oliphant · needs about 0.1 GB of memory (estimate) · runs on cpu, apple, mcu · licence: MIT · released 2024 · active

- **What it does:** High-performance C++ inference library for NAM and other audio network models, designed to be embedded in plugins.
- **Good at:** Faster playback code than the reference core; active (push 2026-12).
- **Weak at:** Small project; fewer users than the reference core.
- **What people say:** Its author is the same community developer who joined the NAM performance-versus-quality discussion.
- **Links:** [Repo](https://github.com/mikeoliphant/NeuralAudio)
- **Discussion:** [1](https://github.com/sdatkinson/neural-amp-modeler/issues/142)
- **Popularity:** 153 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “NeuralAudio is a C++ library designed to make it easy to use neural network machine learning models (ie: guitar amplifier captures/profiles) in real-time audio applications.” [source](https://github.com/mikeoliphant/NeuralAudio)
- **Discussions that name it:** [1](https://github.com/mikeoliphant/NeuralAudio/issues/42) · [2](https://github.com/mikeoliphant/NeuralAudio/issues/17)

### NeuralRack

**tool-app** · by brummer10 (Hermann Meyer) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2025 · active

- **What it does:** Linux and Windows plugin that loads NAM or AIDA-X neural models plus impulse-response files.
- **Good at:** One Linux plugin handles both common model formats.
- **Weak at:** Linux-focused; smaller community than the NAM plugin.
- **What people say:** A user asked whether it would add NAM A2 model support, and a fork has an experimental A2 patch that builds from the same code.
- **Links:** [Repo](https://github.com/brummer10/NeuralRack)
- **Discussion:** [1](https://github.com/brummer10/NeuralRack/issues/39)
- **Popularity:** 224 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/brummer10/NeuralRack/issues/35) · [2](https://github.com/brummer10/NeuralRack/issues/22) · [3](https://github.com/brummer10/NeuralRack/issues/27)

### Ratatouille.lv2

**tool-app** · by brummer10 (Hermann Meyer) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2024 · active

- **What it does:** LV2 neural model loader and mixer for Linux and Windows that supports both NAM and RTNeural/AIDA-X models.
- **Good at:** Mixing two models and handling both formats in one plugin.
- **Weak at:** Linux-first.
- **What people say:** Cited in the RTNeural issue as an example of implementing both engines side by side.
- **Links:** [Repo](https://github.com/brummer10/Ratatouille.lv2)
- **Discussion:** [1](https://github.com/jatinchowdhury18/RTNeural/issues/143)
- **Popularity:** 199 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/brummer10/Ratatouille.lv2/issues/53) · [2](https://github.com/brummer10/Ratatouille.lv2/issues/43) · [3](https://github.com/brummer10/Ratatouille.lv2/issues/30) · [4](https://github.com/brummer10/Ratatouille.lv2/issues/6) · [5](https://github.com/brummer10/Ratatouille.lv2/issues/46)

### RTNeural

**library** · by Jatin Chowdhury · needs about 10 MB of memory (estimate) · runs on cpu, mcu, apple, browser · licence: BSD-3-Clause · released 2020 · active

- **What it does:** Lightweight C++ library for running small neural networks in real time audio code, with Eigen, xsimd and STL back ends; it underpins AIDA-X and many plugins.
- **Good at:** Tiny runtime footprint and no heap allocation in the audio thread.
- **Weak at:** Needs the user to export compatible model layers; no NAM parser built in yet.
- **What people say:** A long thread asks for NAM-file support: the author says a NAM-style network should be buildable from RTNeural layers, while another dev points to Ratatouille.lv2, which embeds both engines.
- **Links:** [Repo](https://github.com/jatinchowdhury18/RTNeural)
- **Discussion:** [1](https://github.com/jatinchowdhury18/RTNeural/issues/143)
- **Popularity:** 857 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “A lightweight neural network inferencing engine written in C++.” [source](https://github.com/jatinchowdhury18/RTNeural)
- **Discussions that name it:** [1](https://github.com/jatinchowdhury18/RTNeural/pull/128) · [2](https://github.com/jatinchowdhury18/RTNeural/pull/116) · [3](https://github.com/jatinchowdhury18/RTNeural/pull/108) · [4](https://github.com/jatinchowdhury18/RTNeural/pull/89) · [5](https://news.ycombinator.com/item?id=49063720)

### GuitarML Proteus, NeuralPi and SmartGuitarAmp

**tool-app** · by GuitarML (Keith Bloemer) · small LSTM models params · needs about 50 MB of memory (estimate) · runs on cpu, apple · licence: GPL-3.0 (Proteus, NeuralPi); Apache-2.0 (SmartGuitarAmp) · released 2020 · stale

- **What it does:** JUCE plugins and a Raspberry Pi pedal (NeuralPi) that run small LSTM amp and pedal models; Proteus captures both amps and pedals.
- **Good at:** Early, approachable Raspberry Pi guitar pedal project; low CPU.
- **Weak at:** Superseded in sound quality by NAM; last pushes 2023 to 2024.
- **What people say:** The NAM thread notes LSTMs are lighter but sound worse than even feather WaveNets.
- **Links:** [Repo](https://github.com/GuitarML/NeuralPi) · [Home](https://github.com/GuitarML/Proteus)
- **Discussion:** [1](https://github.com/sdatkinson/neural-amp-modeler/issues/142)
- **Popularity:** 1,235 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “NeuralPi is a guitar pedal using neural networks to emulate real amps and pedals on a Raspberry Pi 4.” [source](https://github.com/GuitarML/NeuralPi)
- **Discussions that name it:** [1](https://github.com/GuitarML/NeuralPi/issues/9) · [2](https://github.com/GuitarML/NeuralPi/issues/33) · [3](https://github.com/GuitarML/NeuralPi/issues/2)

### micro-tcn

**neural-model** · by Christian Steinmetz · tiny temporal convolutional networks params · needs about 50 MB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020 · stale

- **What it does:** Efficient neural networks for modelling analogue compressors and other effects, from a 2020 research paper with released code.
- **Good at:** Compact effect models for dynamics processing.
- **Weak at:** Research code, not a plugin; last push 2022.
- **Links:** [Repo](https://github.com/csteinmetz1/micro-tcn)
- **Popularity:** 177 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Efficient neural networks for real-time modeling of analog dynamic range compression.” [source](https://github.com/csteinmetz1/micro-tcn)
- **Discussions that name it:** [1](https://github.com/csteinmetz1/micro-tcn/issues/2)

## Where to watch

- sdatkinson (NAM)
- AidaDSP and MOD Audio forum (Neural Modelling section)
- GuitarML
- brummer10 Linux plugins
- ToneHunt and similar community model hubs
