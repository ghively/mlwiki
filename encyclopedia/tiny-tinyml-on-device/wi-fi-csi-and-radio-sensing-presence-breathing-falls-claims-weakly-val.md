# Wi-Fi CSI and radio sensing (presence, breathing, falls; claims weakly validated)

*Family: [Tiny, TinyML & on-device](README.md) · 11 entries · maturity: early · researched 2026-12-02*

Reads channel state information from Wi-Fi radios (mostly ESP32) and infers motion, presence and sometimes breathing or pose from how bodies disturb the signal.

**Uses:** camera-free room motion and occupancy for home automation; research on breathing and fall detection; low-cost ESP32 mesh sensing experiments

## State of play

Motion detection on a single ESP32 with plain statistics is now credible and packaged (ESPectre, with ESPHome, Matter and MQTT frontends and an explicit warning that it does not count people, prove a room is empty or replace safety systems). Breathing, falls, heart rate and through-wall pose claims are far less settled: they are mostly papers, small datasets and one hugely starred repo family (RuView / wifi-densepose) that Hacker News and its own issue tracker repeatedly called mock-ups or hard to reproduce, while other users confirm basic presence works on real ESP32-S3 hardware. Common practical problems are Wi-Fi/Bluetooth radio contention, packet-rate jitter, link-line geometry (movement beside the line may not register) and needing CSI-capable hardware. A Wi-Fi 802.11bf sensing standard is in progress, but open validated models for vitals and falls do not exist yet.

## What's still missing

No independently validated open model for breathing, fall detection or pose; no shared multi-room cross-environment datasets; the most visible project (RuView) is disputed. Plain motion detection is the only well-grounded capability.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CSI-BERT2](#csi-bert2) | neural-model | 30 MB | ≤16 GB | cpu, nvidia | apache-2.0 | maintained |
| [CSIKit](#csikit) | library | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [ESPectre](#espectre) | library | 0 MB | ≤16 GB | mcu | GPL-3.0 (commercial licence also offered) | active |
| [Espressif esp-csi](#espressif-esp-csi) | library | 0 MB | ≤16 GB | mcu | Apache-2.0 | maintained |
| [Nexmon CSI](#nexmon-csi) | library | 0.5 GB | ≤16 GB | cpu | see repo (no single SPDX id detected) | maintained |
| [RuView / WiFi-DensePose](#ruview--wifi-densepose) | tool-app | ? | ? | mcu, cpu | MIT | active |
| [csiread](#csiread) | library | 0.1 GB | ≤16 GB | cpu | MIT | stale |
| [ESP32-CSI-Tool](#esp32-csi-tool) | library | 0 MB | ≤16 GB | mcu | MIT | stale |
| [FeitCSI](#feitcsi) | tool-app | 1 GB | ≤16 GB | cpu | GPL-3.0 | stale |
| [Linux 802.11n CSI Tool](#linux-80211n-csi-tool) | library | 1 GB | ≤16 GB | cpu | see repo (no single SPDX id detected) | superseded |
| [SenseFi / WiFi-CSI-Sensing-Benchmark](#sensefi--wifi-csi-sensing-benchmark) | library | 2 GB | ≤16 GB | nvidia, cpu | MIT | stale |

## Entries

### CSI-BERT2

**neural-model** · by RS2002 (academic) · unknown (BERT-style) params · needs about 30 MB of memory (estimate) · runs on cpu, nvidia · licence: apache-2.0 · released 2025-08 · maintained

- **What it does:** A BERT-style model for Wi-Fi CSI sequences hosted on Hugging Face with a linked arXiv paper; one of the few CSI checkpoints on the Hub.
- **Good at:** Pretrained sequence representation experiments on CSI data.
- **Weak at:** Very low downloads and little documentation; research artefact.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/RS2002/CSI-BERT2) · [Paper](https://arxiv.org/abs/2412.06861)
- **Popularity:** 1 Hugging Face likes · 71 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “CSI-BERT2 is an upgraded BERT-inspired transformer model for Channel State Information (CSI) prediction and classification in wireless communication and sensing.” “The model processes CSI amplitude data and supports adversarial training with a GAN-based discriminator.” [source](https://huggingface.co/RS2002/CSI-BERT2)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It improves upon CSI-BERT with optimized model and code structure, supporting tasks like CSI recovery, prediction, gesture recognition, fall detection, people identification, and people number estimation.” [source](https://huggingface.co/RS2002/CSI-BERT2)

### CSIKit

**library** · by Gi-z (community) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019 · active

- **What it does:** Python tools to parse, process and visualise CSI files from Atheros, Intel, Nexmon, ESP32, FeitCSI and PicoScenes captures.
- **Good at:** One consistent loader across the many CSI file formats.
- **Weak at:** Parsing and plotting only; no detection models.
- **Links:** [Repo](https://github.com/Gi-z/CSIKit)
- **Popularity:** 310 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Tools for extracting Channel State Information from formats produced by a range of WiFi hardware/drivers, written in Python with numpy.” “CSIKit provides a command line tool for parsing, processing, converting, and visualisation of CSI data, as well as libraries for use in other Python applications such as those working with Tensorflow, PyTorch, etc.” [source](https://github.com/Gi-z/CSIKit)
- **Discussions that name it:** [1](https://github.com/Gi-z/CSIKit/issues/10) · [2](https://github.com/Gi-z/CSIKit/issues/9) · [3](https://github.com/Gi-z/CSIKit/issues/39)

### ESPectre

**library** · by Francesco Pace (community) · tiny (statistical detector with small trained weights) params · needs about 0 MB of memory (estimate) · runs on mcu · licence: GPL-3.0 (commercial licence also offered) · released 2025-11 · active

- **What it does:** Turns an ESP32 (C3, C5, C6, S2, S3 or classic) into a local Wi-Fi motion sensor using CSI and a moving-variance style detector, with ESPHome, Matter, native MQTT and MicroPython frontends, browser flashing tools, an open dataset and published detector weights. One board covers one area.
- **Good at:** Reliable-enough room motion on a single ESP32 plus ordinary 2.4 GHz router; integrates with Home Assistant and Matter.
- **Weak at:** Does not identify or count people or prove an empty room; sensitive to Bluetooth activity and packet-rate jitter; needs calibration and a traffic source.
- **What people say:** On the Show HN thread people compared it with other CSI work and asked about mesh routers, one hobbyist listing the filters and detectors they had tried without getting stats quite right. Issues show calibration that never finishes when Bluetooth is active and occupancy stuck at about 50 percent on one ESP32-S3 board, which the maintainer traced to packet timing and radio contention.
- **Links:** [Repo](https://github.com/francescopace/espectre) · [Home](https://espectre.dev)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45953977) · [2](https://github.com/francescopace/espectre/issues/165) · [3](https://github.com/francescopace/espectre/issues/203)
- **Popularity:** 9,925 GitHub stars · licence on record: GPL-3.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Use ESPectre to turn on lights or a display when someone walks in, adjust heating when a room is in use, or send an alert when there is movement where nobody should be.” [source](https://github.com/francescopace/espectre)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It does not identify people, count them, prove that a room is empty, or replace a safety-certified security, medical, or emergency system.” [source](https://github.com/francescopace/espectre)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49003316) · [2](https://news.ycombinator.com/item?id=48189518) · [3](https://news.ycombinator.com/item?id=49460378) · [4](https://news.ycombinator.com/item?id=49322176) · [5](https://news.ycombinator.com/item?id=48993160) · [6](https://github.com/francescopace/espectre/issues/76)

### Espressif esp-csi

**library** · by Espressif · needs about 0 MB of memory (estimate) · runs on mcu · licence: Apache-2.0 · released 2020 · maintained

- **What it does:** Official ESP-IDF examples for CSI collection and applications such as human detection and indoor positioning on ESP32 chips.
- **Good at:** The canonical starting point for getting CSI frames off an ESP32 reliably.
- **Weak at:** Examples, not a finished product; you supply the detection logic.
- **Links:** [Repo](https://github.com/espressif/esp-csi)
- **Popularity:** 1,775 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45134006) · [2](https://news.ycombinator.com/item?id=38463394) · [3](https://github.com/espressif/esp-csi/issues/121) · [4](https://github.com/espressif/esp-csi/issues/135) · [5](https://github.com/espressif/esp-csi/issues/75) · [6](https://github.com/espressif/esp-csi/issues/23)

### Nexmon CSI

**library** · by SEEMOO Lab (TU Darmstadt) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: see repo (no single SPDX id detected) · released 2018 · maintained

- **What it does:** Firmware patch to extract CSI from Broadcom Wi-Fi chips such as the Raspberry Pi's built-in radio, with community decoders (nexcsi, picsi) and a visualiser.
- **Good at:** Cheap CSI capture on Raspberry Pi 4 and phone-class Broadcom chips for research.
- **Weak at:** Chip- and firmware-version specific; tooling is research-grade.
- **What people say:** One thread asks how to stream Nexmon CSI captures live from a phone to a PC over USB instead of writing tcpdump captures to a file.
- **Links:** [Repo](https://github.com/seemoo-lab/nexmon_csi)
- **Discussion:** [1](https://stackoverflow.com/questions/76502973)
- **Popularity:** 485 GitHub stars
- **Discussions that name it:** [1](https://github.com/seemoo-lab/nexmon_csi/issues/137) · [2](https://github.com/seemoo-lab/nexmon_csi/issues/350) · [3](https://github.com/seemoo-lab/nexmon_csi/issues/133)

### RuView / WiFi-DensePose

**tool-app** · by ruvnet (community) · unknown (claims pose, vitals and presence models) params · memory need unknown · runs on mcu, cpu · licence: MIT · released 2025-12 · active

- **What it does:** A very large, very fast-moving project that claims through-wall presence, breathing, heart rate, activity, sleep and 17-keypoint pose from ESP32 CSI, with Home Assistant, Matter and an AI-agent harness. Its own README says its unified world-model accuracy is still synthetic until real-data validation.
- **Good at:** Basic presence and motion reportedly works on real two-ESP32-S3 setups per user confirmations; ships a lot of integration scaffolding.
- **Weak at:** Pose, vitals and through-wall claims are weakly validated; users report the UI showing simulated output without a connected CSI aggregator, and motion only along the link between nodes.
- **What people say:** The earlier wifi-densepose repo drew Hacker News comments calling it vibe-coded boilerplate with invented metrics and broken docs links. In the RuView tracker, an issue titled 'Has anyone got this project to work?' and another asking if it is real show a mixed picture, with some testers confirming presence on real ESP32-S3 hardware and others getting only simulated output.
- **Links:** [Repo](https://github.com/ruvnet/RuView)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46388904) · [2](https://github.com/ruvnet/RuView/issues/1125) · [3](https://github.com/ruvnet/RuView/issues/79) · [4](https://github.com/ruvnet/RuView/issues/249)
- **Popularity:** 105,954 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47238371) · [2](https://news.ycombinator.com/item?id=48235950)

### csiread

**library** · by citysu (community) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020 · stale

- **What it does:** Fast CSI parser for Intel, Atheros, Nexmon, ESP32 and PicoScenes formats. Last push Oct 2024.
- **Good at:** Fast bulk parsing of large CSI captures.
- **Weak at:** Not updated recently.
- **Links:** [Repo](https://github.com/citysu/csiread)
- **Popularity:** 143 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/citysu/csiread/issues/11) · [2](https://github.com/citysu/csiread/issues/30) · [3](https://github.com/citysu/csiread/issues/12) · [4](https://github.com/citysu/csiread/issues/40) · [5](https://github.com/citysu/csiread/issues/36)

### ESP32-CSI-Tool

**library** · by Steven M. Hernandez · needs about 0 MB of memory (estimate) · runs on mcu · licence: MIT · released 2019 · stale

- **What it does:** Academic tool for extracting CSI from the ESP32 in active and passive modes. Last push July 2024.
- **Good at:** Research data collection with documented setups.
- **Weak at:** Not updated for newer ESP-IDF and chips.
- **What people say:** One commenter suggests it as a route to Wi-Fi sensing with minimal hardware and full local control.
- **Links:** [Repo](https://github.com/StevenMHernandez/ESP32-CSI-Tool) · [Home](https://stevenmhernandez.github.io/ESP32-CSI-Tool/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44430707)
- **Popularity:** 591 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The purpose of this project is to allow for the collection of Channel State Information (CSI) from the ESP32 Wi-Fi enabled microcontroller.” [source](https://github.com/StevenMHernandez/ESP32-CSI-Tool)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45436360) · [2](https://github.com/StevenMHernandez/ESP32-CSI-Tool/issues/45)

### FeitCSI

**tool-app** · by KuskoSoft · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2023 · stale

- **What it does:** Linux CSI extraction tool for modern Intel Wi-Fi cards, one of the sources CSIKit can parse. Last push May 2025.
- **Good at:** Capturing CSI on newer Intel hardware under Linux.
- **Weak at:** Small project; hardware support narrow.
- **Links:** [Repo](https://github.com/KuskoSoft/FeitCSI)
- **Popularity:** 39 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FeitCSI is the first open-source tool that enables CSI extraction and injection frames for all formats (802.11a/g/n/ac/ax) in all bandwidths (20/40/80/160 MHz) from commodity intel NIC AX200, AX210 (There is high possibility that newest intel NIC is also supported).” [source](https://github.com/KuskoSoft/FeitCSI)
- **Discussions that name it:** [1](https://github.com/KuskoSoft/FeitCSI/issues/10) · [2](https://github.com/KuskoSoft/FeitCSI/issues/1) · [3](https://github.com/KuskoSoft/FeitCSI/issues/13) · [4](https://github.com/KuskoSoft/FeitCSI/issues/9)

### Linux 802.11n CSI Tool

**library** · by Daniel Halperin et al. · needs about 1 GB of memory (estimate) · runs on cpu · licence: see repo (no single SPDX id detected) · released 2011 · superseded

- **What it does:** The original CSI extraction tool for the Intel 5300 Wi-Fi card on Linux, behind much of the older published CSI work. Last push March 2022.
- **Good at:** Reproducing older papers; richest historical dataset support.
- **Weak at:** Needs an old Intel 5300 card and an old kernel; superseded by ESP32 and PicoScenes/FeitCSI setups.
- **What people say:** One commenter suggests it for channel state information work, and another notes that it was early public firmware for Wi-Fi sensing research.
- **Links:** [Repo](https://github.com/dhalperi/linux-80211n-csitool)
- **Discussion:** [1](https://news.ycombinator.com/item?id=12355443) · [2](https://news.ycombinator.com/item?id=29901979)
- **Popularity:** 323 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=13645609)

### SenseFi / WiFi-CSI-Sensing-Benchmark

**library** · by Chen Yang et al. (academic) · various small CNN/LSTM/Transformer baselines params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2022 · stale

- **What it does:** A PyTorch benchmark library of deep-learning baselines (MLP, CNN, ResNet, LSTM, transformer) for activity recognition on public CSI datasets. Last push Nov 2023.
- **Good at:** A common starting point to try deep models on public CSI datasets and compare them.
- **Weak at:** Public datasets are small and controlled; generalisation across rooms and people is the known weak point.
- **Links:** [Repo](https://github.com/xyanchen/WiFi-CSI-Sensing-Benchmark)
- **Popularity:** 649 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “SenseFi is the first open-source benchmark and library for WiFi CSI human sensing, implemented by PyTorch.” [source](https://github.com/xyanchen/WiFi-CSI-Sensing-Benchmark)
- **Discussions that name it:** [1](https://github.com/xyanchen/WiFi-CSI-Sensing-Benchmark/issues/17) · [2](https://github.com/xyanchen/WiFi-CSI-Sensing-Benchmark/issues/5) · [3](https://github.com/xyanchen/WiFi-CSI-Sensing-Benchmark/issues/3) · [4](https://github.com/xyanchen/WiFi-CSI-Sensing-Benchmark/issues/26)

## Where to watch

- francescopace/espectre and its GitHub Discussions
- espressif/esp-csi
- NTUMARS/Awesome-WiFi-CSI-Sensing list
- SEEMOO nexmon_csi
- IEEE 802.11bf standards coverage
- r/homeassistant and r/esp32
