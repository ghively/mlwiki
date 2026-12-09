# Radar gesture and presence sensing

*Family: [Tiny, TinyML & on-device](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-02*

Uses a small mmWave or pulsed radar chip to detect presence, micro-motion and hand gestures without a camera.

**Uses:** touchless gestures on wearables and appliances; room occupancy and people counting; sleep and breathing monitoring; smart-home presence

## State of play

The commodity route is ready-made presence and gesture sensors (Hi-Link LD2410 and LD2450, Aqara FP2, Seeed modules) that output presence over UART, with ESPHome and Home Assistant as the glue. Chip vendors such as Infineon (BGT60TR13C) and Acconeer (A121) publish gesture and presence libraries, but Infineon's are binary-only under a vendor licence while Acconeer's example code is BSD. The open research artefacts are mostly datasets and small CNN or LSTM recipes (deep-soli from Google's Soli, RadHAR, a BGT60 CNN+LSTM, TI IWR6843 TinyML projects), and Google's own production Soli models are closed. Open permissive pretrained gesture models for 60 GHz chips are scarce, and what exists is trained on a few people in one room. Hacker News commenters ask for sensors open enough to tinker with.

## What's still missing

No permissive, pretrained, well-maintained gesture model for a mainstream 60 GHz chip that works across users and rooms. Google's Soli production models are closed. No common gesture vocabulary or benchmark across vendors.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Acconeer A121 gesture control and Exploration Tool](#acconeer-a121-gesture-control-and-exploration-tool) | library | 0 MB | ≤16 GB | mcu, cpu | BSD | maintained |
| [ESPHome LD2410 / LD2450 / LD2402 presence radar components](#esphome-ld2410--ld2450--ld2402-presence-radar-components) | library | 0 MB | ≤16 GB | mcu | ESPHome: MIT (Python) plus GPL-3.0 (C++ runtime) | active |
| [esphome_fp2_ng (Aqara FP2 on ESPHome)](#esphome_fp2_ng-aqara-fp2-on-esphome) | tool-app | 0 MB | ≤16 GB | mcu | MIT | active |
| [Everything Presence One (ESPHome configs)](#everything-presence-one-esphome-configs) | tool-app | 0 MB | ≤16 GB | mcu | no licence file seen in the repo; hardware is a commercial product | active |
| [Infineon BGT60 drivers and sensor-dsp (open MIT/Apache)](#infineon-bgt60-drivers-and-sensor-dsp-open-mitapache) | library | 0 MB | ≤16 GB | mcu | Apache-2.0 (sensor-xensiv-bgt60trxx, sensor-dsp) and MIT (Arduino and MicroPython drivers) | maintained |
| [Infineon XENSIV Radar Gestures library](#infineon-xensiv-radar-gestures-library) | library | 0 MB | ≤16 GB | mcu | Infineon Radar Embedded Solution Software Licence Agreement (proprietary, binary library) | maintained |
| [Infineon XENSIV Radar Presence library](#infineon-xensiv-radar-presence-library) | library | 0 MB | ≤16 GB | mcu | Infineon Radar Embedded Solution Software Licence Agreement (proprietary, binary library) | maintained |
| [RadarStream (TI MIMO raw-data toolchain)](#radarstream-ti-mimo-raw-data-toolchain) | tool-app | 1 GB | ≤16 GB | cpu | Creative Commons Attribution-NonCommercial 4.0 | active |
| [Stillpoint (open-hardware 60 GHz ceiling sensor)](#stillpoint-open-hardware-60-ghz-ceiling-sensor) | tool-app | 0 MB | ≤16 GB | mcu | CERN-OHL-S-2.0 for the hardware; check the repo for firmware terms | active |
| [deep-soli (Google Soli gesture dataset and model)](#deep-soli-google-soli-gesture-dataset-and-model) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [FMCW gesture recognition for BGT60TR13C (CNN + LSTM)](#fmcw-gesture-recognition-for-bgt60tr13c-cnn--lstm) | neural-model | 0.2 GB | ≤16 GB | cpu | no licence file detected | stale |
| [OpenRadar (PreSense)](#openradar-presense) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [RadHAR (point-cloud activity recognition)](#radhar-point-cloud-activity-recognition) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | BSD | stale |
| [TI IWR6843 gesture TinyML projects](#ti-iwr6843-gesture-tinyml-projects) | neural-model | 0.1 GB | ≤16 GB | cpu, mcu | LGPL-2.1 (tinyml repo) and MIT (companion IWR6843 repo) | stale |

## Entries

### Acconeer A121 gesture control and Exploration Tool

**library** · by Acconeer · needs about 0 MB of memory (estimate) · runs on mcu, cpu · licence: BSD · released 2023 · maintained

- **What it does:** Open example that records radar data, trains a small classifier in a notebook and runs it in real time; the companion Python exploration tool streams and visualises the pulsed coherent radar.
- **Good at:** A complete open record-train-deploy gesture example with a permissive licence.
- **Weak at:** Acconeer sensors only; the gesture repo has not changed since April 2023.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/acconeer/acconeer-a121-gesture-control) · [Home](https://github.com/acconeer/acconeer-python-exploration)
- **Popularity:** 11 GitHub stars

### ESPHome LD2410 / LD2450 / LD2402 presence radar components

**library** · by ESPHome community (Hi-Link sensors) · needs about 0 MB of memory (estimate) · runs on mcu · licence: ESPHome: MIT (Python) plus GPL-3.0 (C++ runtime) · released 2022 · active

- **What it does:** ESPHome support for cheap 24 GHz Hi-Link radars: the LD2450 tracks up to three targets with x/y position and speed and supports polygon zones; the LD2410 family reports moving and still presence with per-distance sensitivity.
- **Good at:** Dollar-class modules working in Home Assistant with zones and still-person detection.
- **Weak at:** Only three targets, firmware version quirks that can silence the UART, throttled default reporting, and calibration used to require a Bluetooth phone app.
- **What people say:** A long-running ESPHome pull request added an engineering mode and gate-threshold tuning to LD2410 because calibration otherwise needed the vendor's Bluetooth app. HN readers asked for exactly this kind of open, tinker-friendly radar.
- **Links:** [Repo](https://github.com/Mc-Joung/hlk_ld2402_esphome) · [Home](https://esphome.io/components/sensor/ld2450.html)
- **Discussion:** [1](https://github.com/esphome/esphome/pull/4434) · [2](https://news.ycombinator.com/item?id=42882593)
- **Popularity:** 39 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This component integrates the HLK-LD2402 24GHz radar module with ESPHome, providing presence detection, micromovement sensing, and distance measurement.” [source](https://github.com/Mc-Joung/hlk_ld2402_esphome)

### esphome_fp2_ng (Aqara FP2 on ESPHome)

**tool-app** · by community (JameZUK) · needs about 0 MB of memory (estimate) · runs on mcu · licence: MIT · released 2026 · active

- **What it does:** Replaces the Aqara FP2's firmware with ESPHome over Wi-Fi to unlock per-zone people counting, live maps, heat-map history and sleep tracking with no cloud, and can restore stock firmware.
- **Good at:** Turns a consumer mmWave presence sensor into an open local sensor without opening the case.
- **Weak at:** Linux-only migration tool; only three units reported migrated at the time of writing.
- **Research note (no link, unverified):** The project page invites trying it with a one-command rollback.
- **Links:** [Repo](https://github.com/JameZUK/esphome_fp2_ng)
- **Popularity:** 18 GitHub stars · licence on record: MIT

### Everything Presence One (ESPHome configs)

**tool-app** · by Everything Smart Technology · needs about 0 MB of memory (estimate) · runs on mcu · licence: no licence file seen in the repo; hardware is a commercial product · released 2022 · active

- **What it does:** An open-config presence sensor combining mmWave, PIR, light and climate sensing with ready-made ESPHome YAML for Home Assistant.
- **Good at:** Reliable presence in smart homes with tuned open configs.
- **Weak at:** Radar output is classical presence logic, not a trained gesture model.
- **Research note (no link, unverified):** The repo has about 540 stars and 420 commits with many hardware-variant configs; a popular reference design in Home Assistant circles.
- **Links:** [Repo](https://github.com/EverythingSmartHome/everything-presence-one)
- **Popularity:** 539 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “It combines a mmWave sensor, motion sensor, light illuminance sensor, temperature and humidity sensor and integrates directly with Home Assistant through ESPHome.” [source](https://github.com/EverythingSmartHome/everything-presence-one)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44703445) · [2](https://news.ycombinator.com/item?id=44702315)

### Infineon BGT60 drivers and sensor-dsp (open MIT/Apache)

**library** · by Infineon · needs about 0 MB of memory (estimate) · runs on mcu · licence: Apache-2.0 (sensor-xensiv-bgt60trxx, sensor-dsp) and MIT (Arduino and MicroPython drivers) · released 2022 · maintained

- **What it does:** Open drivers for the BGT60TR13C 60 GHz radar (ModusToolbox, Arduino, MicroPython) and a signal-processing library of FFT and filter primitives for building your own radar pipelines.
- **Good at:** Lets hobbyists pull raw radar frames and train their own models.
- **Weak at:** Raw access only; the finished gesture and presence logic is in the closed libraries.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Infineon/sensor-xensiv-bgt60trxx) · [Home](https://github.com/Infineon/micropython-radar-bgt60)
- **Popularity:** 37 GitHub stars · licence on record: Apache-2.0

### Infineon XENSIV Radar Gestures library

**library** · by Infineon · needs about 0 MB of memory (estimate) · runs on mcu · licence: Infineon Radar Embedded Solution Software Licence Agreement (proprietary, binary library) · released 2023 · maintained

- **What it does:** Ready-made static library that detects push and four swipe directions from a XENSIV 60 GHz FMCW radar at 0.2 to 1.0 m using neural networks plus DSP, in under a second.
- **Good at:** Production-grade gestures with three simple API calls on a PSoC or similar MCU.
- **Weak at:** Closed binary, five fixed gestures, Infineon radar only, vendor licence.
- **Research note (no link, unverified):** The Infineon README and code examples are the only voice.
- **Links:** [Repo](https://github.com/Infineon/xensiv-radar-gestures) · [Home](https://github.com/Infineon/mtb-example-psoc6-radar-gestures)
- **Popularity:** 2 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “The XENSIV™ Radar Gestures library is designed to detect human hand gestures using XENSIV™ FMCW radar sensor.” [source](https://github.com/Infineon/xensiv-radar-gestures)

### Infineon XENSIV Radar Presence library

**library** · by Infineon · needs about 0 MB of memory (estimate) · runs on mcu · licence: Infineon Radar Embedded Solution Software Licence Agreement (proprietary, binary library) · released 2023 · maintained

- **What it does:** Detects macro (walking) and micro (breathing-scale) movement in a configurable range band from the radar's FMCW data, with selectable modes and sensitivity thresholds.
- **Good at:** Handles still people through micro-motion, runs on small MCUs.
- **Weak at:** Classical DSP not a learned model; closed licence.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Infineon/xensiv-radar-presence)
- **Popularity:** 4 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “The XENSIV™ Radar Presence Detection library detects both macro and micro movements in a configurable range using the data acquired by XENSIV™ FMCW radar sensor.” [source](https://github.com/Infineon/xensiv-radar-presence)

### RadarStream (TI MIMO raw-data toolchain)

**tool-app** · by community (Tkwer) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Creative Commons Attribution-NonCommercial 4.0 · released 2025 · active

- **What it does:** Real-time raw radar data capture, multi-dimensional processing and gesture recognition for TI MIMO mmWave radars, with a visual dashboard.
- **Good at:** An integrated capture-to-gesture tool that was updated in 2026.
- **Weak at:** Non-commercial licence; TI hardware.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Tkwer/RadarStream)
- **Popularity:** 75 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “RadarStream is a real-time RAWDATA acquisition, processing, and visualization system for TI MIMO mmWave radar series.” [source](https://github.com/Tkwer/RadarStream)

### Stillpoint (open-hardware 60 GHz ceiling sensor)

**tool-app** · by community (techmiguel) · needs about 0 MB of memory (estimate) · runs on mcu · licence: CERN-OHL-S-2.0 for the hardware; check the repo for firmware terms · released 2026 · active

- **What it does:** KiCad board and C firmware for a camera-free ceiling sensor using the BGT60TR13C that counts people, reports posture and falls, finds still people by their breathing, and speaks Matter over Thread to Home Assistant.
- **Good at:** A fully open radar presence and fall design with local processing.
- **Weak at:** Hand-built hobby hardware; no independent validation yet.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/techmiguel/stillpoint)
- **Popularity:** 29 GitHub stars · licence on record: CERN-OHL-S-2.0

### deep-soli (Google Soli gesture dataset and model)

**neural-model** · by ETH Zurich with Google ATAP · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2016 · stale

- **What it does:** Open evaluation code, dataset and trained network for fine-grained dynamic gesture recognition from Google's Project Soli radar.
- **Good at:** The classic public radar gesture dataset, still used for pretraining and comparison.
- **Weak at:** Last updated in 2018 and uses the early Soli sensor data, not today's chips.
- **What people say:** On Hacker News the 2016 Soli threads were long-running and enthusiastic; later Pixel use was described as rumoured before launch. The open dataset is what practitioners still reuse.
- **Links:** [Repo](https://github.com/simonwsw/deep-soli)
- **Discussion:** [1](https://news.ycombinator.com/item?id=12016155)
- **Popularity:** 159 GitHub stars · licence on record: MIT

### FMCW gesture recognition for BGT60TR13C (CNN + LSTM)

**neural-model** · by community (4uf04eG) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: no licence file detected · released 2024 · stale

- **What it does:** A CNN plus LSTM pretrained on the Soli dataset and fine-tuned on a small self-recorded set from a BGT60TR13C radar, with seven gesture classes.
- **Good at:** A worked example of transfer from Soli data to an off-the-shelf 60 GHz chip.
- **Weak at:** The author states it is not production-ready: about 350 samples from one person.
- **Research note (no link, unverified):** The author's own warning is the main voice here.
- **Links:** [Repo](https://github.com/4uf04eG/FMCW-gesture-recognition)
- **Popularity:** 16 GitHub stars

### OpenRadar (PreSense)

**library** · by PreSense team · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019 · stale

- **What it does:** Python implementation of TI's mmWave DSP stack (raw ADC reading, range-Doppler processing, tracking, clustering) plus demos.
- **Good at:** A transparent open version of the usual TI radar processing chain.
- **Weak at:** Last commit March 2020; older TI hardware.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/PreSenseRadar/OpenRadar) · [Home](https://openradar.readthedocs.io/en/latest/)
- **Popularity:** 966 GitHub stars · licence on record: Apache-2.0

### RadHAR (point-cloud activity recognition)

**neural-model** · by UCLA NESL · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD · released 2019 · stale

- **What it does:** Code and data for classifying human activities from voxelised mmWave radar point clouds, from a 2019 MobiCom-affiliated workshop paper.
- **Good at:** A reference baseline for radar point-cloud HAR.
- **Weak at:** Old research code; last commit 2024 but model recipes predate current practice.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/nesl/RadHAR)
- **Popularity:** 244 GitHub stars · licence on record: BSD-3-Clause

### TI IWR6843 gesture TinyML projects

**neural-model** · by community (gigwegbe) · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu · licence: LGPL-2.1 (tinyml repo) and MIT (companion IWR6843 repo) · released 2022 · stale

- **What it does:** Data collection scripts and models for gesture recognition on a Texas Instruments mmWave radar, aimed at running small models on microcontrollers.
- **Good at:** Shows a full TI radar to TinyML flow including firmware flashing.
- **Weak at:** Needs TI mmWave SDK 2.01 and a specific board; stale since early 2023.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/gigwegbe/gesture-recognition-with-mmwave-radar-tinyml)
- **Popularity:** 6 GitHub stars · licence on record: LGPL-2.1

## Where to watch

- Infineon radar GitHub org and ModusToolbox examples
- Acconeer GitHub org
- Home Assistant community radar threads and ESPHome release notes
- Hi-Link LD24xx firmware changelogs
- TI Radar Toolbox
- MiliPoint and RadHAR dataset follow-ups
