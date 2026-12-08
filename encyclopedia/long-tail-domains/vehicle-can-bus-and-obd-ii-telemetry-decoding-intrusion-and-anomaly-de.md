# Vehicle CAN-bus and OBD-II telemetry (decoding, intrusion and anomaly detection)

*Family: [Long-tail domains](README.md) · 12 entries · maturity: mature · researched 2026-12-02*

Reads, decodes and analyses the messages cars send over CAN and OBD-II, including reverse-engineering signals and detecting injected or abnormal traffic.

**Uses:** Decoding raw CAN frames into signals with DBC files; Reading live OBD-II sensor data on a Raspberry Pi; Researching intrusion detection and security testing on in-vehicle networks

## State of play

The decoding and tooling side is mature and mostly classical: python-can and can-utils for bus access, cantools for DBC and other database formats, SavvyCAN for GUI reverse engineering, and opendbc plus the panda interface for openpilot supported cars. Python-OBD reads standard OBD-II over ELM327 adapters. Intrusion and anomaly detection is a research field with public datasets (HCRL Car-Hacking from Korea University, ROAD from Oak Ridge) and a few code releases such as CANShield (autoencoder ensembles) and KD-GAT (a small graph attention model distilled from a larger one). Security testing tools like Caring Caribou cover UDS and fuzzing. These datasets are academic use and none of the detectors is a product-ready model.

## What's still missing

Intrusion detection models are research prototypes tied to a few datasets; no maintained open detector with a standard interface, and no open model that automatically reverse-engineers signals from raw CAN without a DBC. OBD-II has no learned components worth listing.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [can-utils](#can-utils) | library | 50 MB | ≤16 GB | cpu, phone | see LICENSES folder in the repo | active |
| [cantools](#cantools) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [Caring Caribou](#caring-caribou) | tool-app | 0.1 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [ICSim](#icsim) | tool-app | 0.1 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [KD-GAT (CAN intrusion detection)](#kd-gat-can-intrusion-detection) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, mcu | MIT | active |
| [opendbc](#opendbc) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [panda](#panda) | tool-app | 1 MB | ≤16 GB | mcu | MIT | active |
| [python-can](#python-can) | library | 0.1 GB | ≤16 GB | cpu | LGPL-3.0 | active |
| [python-OBD](#python-obd) | library | 0.1 GB | ≤16 GB | cpu | GPL-2.0 | maintained |
| [SavvyCAN](#savvycan) | tool-app | 0.2 GB | ≤16 GB | cpu | MIT | maintained |
| [udsoncan](#udsoncan) | library | 50 MB | ≤16 GB | cpu | MIT | maintained |
| [CANShield](#canshield) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | unknown (not stated) | stale |

## Entries

### can-utils

**library** · by Linux CAN project · needs about 50 MB of memory (estimate) · runs on cpu, phone · licence: see LICENSES folder in the repo · released unknown · active

- **What it does:** Userspace SocketCAN tools: candump, cansend, cangen, canplayer, cansniffer, gateways, ISO-TP and J1939 tools, and log converters.
- **Good at:** Low-level capture, replay and generation on Linux, including Raspberry Pi and Android builds.
- **Weak at:** Command-line only.
- **What people say:** A commenter notes that ELM327 readers are enough for standard data such as speed, but for more involved CAN work the usual method is sniffing traffic, performing an action and seeing what changes. A contributor added 29-bit ID support to cansniffer.
- **Links:** [Repo](https://github.com/linux-can/can-utils)
- **Discussion:** [1](https://news.ycombinator.com/item?id=22045901) · [2](https://github.com/linux-can/can-utils/pull/88)
- **Popularity:** 2,981 GitHub stars
- **Discussions that name it:** [1](https://github.com/linux-can/can-utils/issues/469) · [2](https://github.com/linux-can/can-utils/issues/133)

### cantools

**library** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** Python library and command-line tools to parse CAN databases (DBC, KCD, SYM, ARXML, CDD), encode and decode messages, decode candump logs, plot signals and generate C code.
- **Good at:** The standard way to turn raw frames into named signals once you have a DBC.
- **Weak at:** Needs a database; around 80 open issues.
- **What people say:** A pull request adds support for CDD piecewise-linear scaling (COMPTBL), so data types with different scaling across value ranges can be handled.
- **Links:** [Repo](https://github.com/cantools/cantools)
- **Discussion:** [1](https://github.com/cantools/cantools/pull/537)
- **Popularity:** 2,335 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/cantools/cantools/pull/40) · [2](https://github.com/cantools/cantools/pull/788) · [3](https://github.com/cantools/cantools/pull/536) · [4](https://github.com/cantools/cantools/pull/246)

### Caring Caribou

**tool-app** · by community (HEAVENS research project origin) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released unknown · maintained

- **What it does:** Python tool for security exploration of CAN networks: discover ECUs, enumerate UDS services, collect seeds, fuzz and replay traffic.
- **Good at:** Probing unknown vehicle networks and ECUs.
- **Weak at:** Security testing tool for authorised use only; no ML.
- **What people say:** A contributor added PCAN support on Windows, CAN-FD and ECU unlocking with custom key and seed functions to Caring Caribou, and said they used it for XCP research on a project.
- **Links:** [Repo](https://github.com/CaringCaribou/caringcaribou)
- **Discussion:** [1](https://github.com/CaringCaribou/caringcaribou/pull/76)
- **Popularity:** 977 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/CaringCaribou/caringcaribou/pull/70) · [2](https://github.com/CaringCaribou/caringcaribou/pull/54) · [3](https://github.com/CaringCaribou/caringcaribou/issues/13)

### ICSim

**tool-app** · by OpenGarages (zombieCraig) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released unknown · maintained

- **What it does:** Instrument-cluster simulator for SocketCAN with a randomisation mode, used to practise CAN reverse engineering.
- **Good at:** Safe, repeatable CAN hacking practice and generating sample traffic.
- **Weak at:** Teaching tool, not a detector.
- **What people say:** A user reported a READ BAD ADDRESS error when starting the ICSim cluster with ./icsim vcan0 and then ./controls vcan0.
- **Links:** [Repo](https://github.com/zombieCraig/ICSim)
- **Discussion:** [1](https://github.com/zombieCraig/ICSim/issues/16)
- **Popularity:** 1,014 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/zombieCraig/ICSim/pull/6) · [2](https://github.com/zombieCraig/ICSim/issues/20) · [3](https://github.com/zombieCraig/ICSim/pull/9) · [4](https://github.com/zombieCraig/ICSim/issues/19)

### KD-GAT (CAN intrusion detection)

**neural-model** · by Ohio State University Center for Automotive Research · 0.32M student, 5M teacher params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, mcu · licence: MIT · released 2026-09 · active

- **What it does:** Turns windows of CAN traffic into graphs and classifies benign versus attack with a graph attention network, then distils a large teacher into a small student for in-vehicle use.
- **Good at:** A compact detector small enough for resource-limited hardware.
- **Weak at:** Research code; window-level labels only.
- **Research note (no link, unverified):** Brand-new; no outside discussion.
- **Links:** [Hugging Face](https://huggingface.co/SidraBhatti/kd-gat-can-intrusion-detection)
- **Popularity:** licence on record: mit

### opendbc

**library** · by comma.ai · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** Repository of DBC files and a parser plus per-brand car interfaces and safety firmware models so openpilot can read and control cars.
- **Good at:** The largest open set of community-maintained car signal definitions.
- **Weak at:** Tuned to openpilot; reverse engineering still starts from recorded drives in a separate tool called cabana.
- **What people say:** A pull request adds a port for non-Chinese BYD models, starting with the Atto 3, with validation from a dongle route. In a used-car discussion, a site links to opendbc.com for per-model support details.
- **Links:** [Repo](https://github.com/commaai/opendbc)
- **Discussion:** [1](https://github.com/commaai/opendbc/pull/2429) · [2](https://news.ycombinator.com/item?id=47765347)
- **Popularity:** 3,616 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/commaai/opendbc/pull/2379) · [2](https://github.com/commaai/opendbc/issues/1298)

### panda

**tool-app** · by comma.ai · needs about 1 MB of memory (estimate) · runs on mcu · licence: MIT · released unknown · active

- **What it does:** Firmware and Python library for the comma.ai panda CAN and CAN FD interface (STM32H725), compiled with vehicle-specific safety rules from opendbc.
- **Good at:** Safe, silent-by-default bus access for car projects.
- **Weak at:** Tied to comma hardware.
- **What people say:** Contributors work on the vehicle-specific safety rules compiled into panda firmware, such as Subaru gen1 longitudinal safety with its tests and DBC references. The discussion is about maintenance of per-car safety code rather than user opinions.
- **Links:** [Repo](https://github.com/commaai/panda)
- **Discussion:** [1](https://github.com/commaai/panda/pull/1500)
- **Popularity:** 1,710 GitHub stars · licence on record: MIT

### python-can

**library** · by community (hardbyte and contributors) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released unknown · active

- **What it does:** Python library for CAN bus communication across many adapters, with CAN FD, periodic sending, and logging formats (ASC, BLF, MF4, TRC, CSV, SQLite, candump).
- **Good at:** One API over SocketCAN and many vendor interfaces.
- **Weak at:** Main branch now requires Python 3.11 or later; hundreds of open issues.
- **What people say:** A pull request adds experimental CAN FD support for IXXAT adapters, tested on an IXXAT USB-to-CAN FD device.
- **Links:** [Repo](https://github.com/hardbyte/python-can)
- **Discussion:** [1](https://github.com/hardbyte/python-can/pull/1119)
- **Popularity:** 1,629 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://github.com/hardbyte/python-can/pull/554) · [2](https://github.com/hardbyte/python-can/pull/1490) · [3](https://github.com/hardbyte/python-can/pull/511) · [4](https://github.com/hardbyte/python-can/pull/562)

### python-OBD

**library** · by community (Brendan Whitfield) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released unknown · maintained

- **What it does:** Python module for reading real-time OBD-II sensor data from ELM327 adapters, returning unit-aware values; suited to a Raspberry Pi.
- **Good at:** Quick RPM, speed and temperature logging.
- **Weak at:** Bluetooth adapters can misbehave (the readme suggests slower settings); command support varies by car.
- **What people say:** Hobbyists use python-OBD over a Bluetooth OBD-II adapter to log car diagnostics, including on a Raspberry Pi, and one commenter says people report success with it. A GitHub pull request added initial Mode 9 support, which reads the VIN and calibration IDs across several OBD-II devices.
- **Links:** [Repo](https://github.com/brendan-w/python-OBD)
- **Discussion:** [1](https://news.ycombinator.com/item?id=20265341) · [2](https://news.ycombinator.com/item?id=17293620) · [3](https://github.com/brendan-w/python-OBD/pull/151)
- **Popularity:** 1,338 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://github.com/brendan-w/python-OBD/issues/22) · [2](https://github.com/brendan-w/python-OBD/issues/21)

### SavvyCAN

**tool-app** · by community (Collin Kidder) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · maintained

- **What it does:** Qt desktop app that captures, loads and saves CAN frames in many log formats for visualisation, reverse engineering and debugging; works from log files alone.
- **Good at:** Visual reverse engineering without hardware.
- **Weak at:** Qt6 support is on a beta branch; over 260 open issues.
- **What people say:** One GitHub user asked whether SavvyCAN will support CANtact, CANable and CANable Pro interfaces running the stock slcan firmware or candleLight firmware.
- **Links:** [Repo](https://github.com/collin80/SavvyCAN)
- **Discussion:** [1](https://github.com/collin80/SavvyCAN/issues/238)
- **Popularity:** 1,967 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A Qt6 based cross platform tool which can be used to load, save, and capture canbus frames.” [source](https://github.com/collin80/SavvyCAN)
- **Discussions that name it:** [1](https://github.com/collin80/SavvyCAN/issues/675) · [2](https://github.com/collin80/SavvyCAN/issues/600) · [3](https://github.com/collin80/SavvyCAN/pull/835)

### udsoncan

**library** · by community (pylessard) · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released unknown · maintained

- **What it does:** Python implementation of the UDS (ISO-14229) diagnostic protocol, used with an ISO-TP layer over CAN.
- **Good at:** Scripting ECU diagnostics beyond basic OBD-II.
- **Weak at:** Needs a CAN interface and transport layer.
- **What people say:** One commenter calls udsoncan pretty well done and notes it indirectly supports DoIP. A user flashing an ECU with udsoncan and python-can asked why the next request is not sent immediately after a response when STmin and sleep time are set to 0.
- **Links:** [Repo](https://github.com/pylessard/python-udsoncan)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37519068) · [2](https://github.com/pylessard/python-udsoncan/issues/169)
- **Popularity:** 749 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This project is an implementation of the Unified Diagnostic Services (UDS) protocol defined by ISO-14229 written in Python 3.” [source](https://github.com/pylessard/python-udsoncan)
- **Discussions that name it:** [1](https://github.com/pylessard/python-udsoncan/issues/178) · [2](https://github.com/pylessard/python-udsoncan/issues/42) · [3](https://github.com/pylessard/python-udsoncan/issues/229) · [4](https://github.com/pylessard/python-udsoncan/issues/185)

### CANShield

**neural-model** · by academic authors (shahriar0651) · ensemble of deep autoencoders params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: unknown (not stated) · released 2023 · stale

- **What it does:** Signal-level CAN intrusion detector: turns the CAN stream into time-series images and scores them with an ensemble of autoencoders at several temporal scales. Evaluated on the SynCAN dataset.
- **Good at:** Detecting several attack types including flooding, suppress, plateau, continuous and playback.
- **Weak at:** Needs the DBC to extract signals; weights are on Google Drive; no licence; small repo.
- **Research note (no link, unverified):** Compared against CANet in its README; few stars, no forum threads read.
- **Links:** [Repo](https://github.com/shahriar0651/CANShield)
- **Popularity:** 25 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “This is a official implementation of CANShield, a deep learning-based signal-level intrusion detection framework for the CAN bus.” [source](https://github.com/shahriar0651/CANShield)

## Where to watch

- comma.ai opendbc and panda repos
- linux-can and python-can projects
- HCRL (Korea University) and ORNL ROAD dataset pages
- automotive security conferences (escar, VehicleSec) for CAN IDS papers
