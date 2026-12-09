# IoT device fingerprinting

*Family: [Security & ops](README.md) · 14 entries · maturity: unsolved · researched 2026-12-02*

Works out what kind of device is on a network (a camera, a smart plug, a printer, an iPhone) from how it behaves on the wire, so you can inventory devices and spot rogue ones.

**Uses:** Network inventory and naming of unknown clients; Rogue or new-device alerts on a home or small-office network; Applying VLAN or firewall policy by device type; Research on IoT traffic and privacy

## State of play

The field is split between a few strong databases and a lot of research code. The best fingerprint database, Fingerbank (run by Akamai, 'millions of fingerprints' by its own site), is reached through an API with a free key, so it is out of scope as a local model, although tools such as the KYD Zeek package and the Omada-based sdn-identity-engine consume it. Open local building blocks are DHCP option fingerprints, MAC vendor (OUI) lookups, mDNS service names, passive OS fingerprinting (p0f, Satori), active probing (Nmap -O), TLS and TCP fingerprints (JA3, then JA4+), and discovery tools such as NetAlertX and IoT Inspector. ML approaches (IoT Sentinel, IoTDevID and its successor, several CNN and tree classifiers) are academic: they train on a few public captures (Aalto, UNSW, CIC-IoT) and the code is mostly single-author research. Hub search finds almost nothing usable. Open problems are generalising to new firmware and new device models, and devices that all look alike because they share a chip vendor's stack.

## What's still missing

No open, maintained, pretrained model for IoT device type from traffic; the best database (Fingerbank) is API-only, and the research classifiers are single-author code trained on a few old captures.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [IoT Inspector](#iot-inspector) | tool-app | ? | ? | cpu | Apache-2.0 | active |
| [IoT Sentinel (paper plus Python 3 port)](#iot-sentinel-paper-plus-python-3-port) | classical-method | 0.2 GB | ≤16 GB | cpu | MIT (the port) | maintained |
| [IoTDevIDv2](#iotdevidv2) | classical-method | ? | ? | cpu | MIT | maintained |
| [JA4+ (JA4, JA4S, JA4H, JA4T, JA4D and others)](#ja4-ja4-ja4s-ja4h-ja4t-ja4d-and-others) | classical-method | <1 MB | ≤16 GB | cpu | JA4 (TLS client) BSD-3-Clause; all other JA4+ methods under the FoxIO License 1.1 (free for internal and academic use, OEM licence for products) | active |
| [MAC vendor (OUI) lookup](#mac-vendor-oui-lookup) | classical-method | <1 MB | ≤16 GB | cpu | public registry | active |
| [NetAlertX](#netalertx) | tool-app | ? | ? | cpu | GPL-3.0 | active |
| [Nmap OS and service detection (-O, -sV)](#nmap-os-and-service-detection--o--sv) | tool-app | 0.1 GB | ≤16 GB | cpu | Nmap Public Source License (custom, free to use) | active |
| [Recog (Rapid7)](#recog-rapid7) | library | 0.1 GB | ≤16 GB | cpu | licence file in repo (GitHub: NOASSERTION) | active |
| [Satori](#satori) | classical-method | 0.1 GB | ≤16 GB | cpu | GPL-2.0 | maintained |
| [sdn-identity-engine](#sdn-identity-engine) | tool-app | ? | ? | cpu | MIT per repo listing | active |
| [JA3](#ja3) | classical-method | <1 MB | ≤16 GB | cpu | BSD-3-Clause | superseded |
| [KYD (Know Your Device) Zeek package](#kyd-know-your-device-zeek-package) | classical-method | 0.1 GB | ≤16 GB | cpu | BSD-3-Clause | stale |
| [p0f](#p0f) | classical-method | 50 MB | ≤16 GB | cpu | no licence detected by GitHub (unofficial mirror) | stale |
| [Revisiting IoT Device Identification (TMA 2021 code)](#revisiting-iot-device-identification-tma-2021-code) | classical-method | ? | ? | cpu | GPL-3.0 | stale |

## Entries

### IoT Inspector

**tool-app** · by NYU mLab · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2018-11 · active

- **What it does:** Shows which smart devices are on your home network, who they talk to and how much data they send, with a local dashboard on port 8080; now shipped as a prebuilt Go program with the older Python version still available.
- **Good at:** Free, local, good for seeing what a new smart device phones home to.
- **Weak at:** Needs admin rights and an Npcap driver on Windows; a local capture tool rather than a classifier.
- **Research note (no link, unverified):** The README points to a wiki user guide and says the main version moved to Go.
- **Links:** [Repo](https://github.com/nyu-mlab/iot-inspector-client)
- **Popularity:** 486 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “IoT Inspector shows you what the smart devices on your home network are doing: which devices are there, who they talk to, and how much data they send.” [source](https://github.com/nyu-mlab/iot-inspector-client)
- **Discussions that name it:** [1](https://github.com/nyu-mlab/iot-inspector-client/issues/3) · [2](https://news.ycombinator.com/item?id=19650597)

### IoT Sentinel (paper plus Python 3 port)

**classical-method** · by Miettinen et al. (paper); andypitcher (port) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT (the port) · released 2016 · maintained

- **What it does:** The 2016 method for identifying IoT device types from the first packets a device sends: 23 packet features (protocols present, sizes, destination counters, port classes) grouped into windows of about a dozen packets, then classified. The port reads pcaps and writes the feature CSVs.
- **Good at:** The reference design most later work compares with; tiny compute.
- **Weak at:** The port is a feature extractor only, with no classifier documented, and its usage examples do not match the file names.
- **Research note (no link, unverified):** The repo was updated as recently as November 2026, but the README itself says the code dates from 2017 and was only moved to Python 3.
- **Links:** [Repo](https://github.com/andypitcher/IoT_Sentinel) · [Paper](https://arxiv.org/abs/1611.04880)
- **Popularity:** 49 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/andypitcher/IoT_Sentinel/issues/6)

### IoTDevIDv2

**classical-method** · by kahramankostas (research) · decision tree (tuned) params · memory need unknown · runs on cpu · licence: MIT · released unknown · maintained

- **What it does:** Packet-level IoT device identification: per-packet features including non-IP and low-energy protocols, feature selection by voting and a genetic algorithm, and classifiers such as decision tree, random forest and gradient boosting; the authors picked a decision tree for its balance of speed and quality.
- **Good at:** Ships processed feature CSVs for the Aalto, UNSW, CIC-IoT-22 and LSIF datasets, so you can reproduce it; authors say the feature set generalises to unseen data.
- **Weak at:** Needs tshark; Python 3.6-era scripts; the README gives no runtime figures beyond an 8 GB test machine.
- **Links:** [Repo](https://github.com/kahramankostas/IoTDevIDv2)
- **Popularity:** 63 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “In this study, we present a machine learning-based method, *IoTDevID*, that recognises devices through characteristics of their network packets.” “Unlike most existing approaches to IoT device identification, IoTDevID is able to detect devices using non-IP and low-energy protocols.” [source](https://github.com/kahramankostas/IoTDevIDv2)
- **Discussions that name it:** [1](https://github.com/kahramankostas/IoTDevIDv2/issues/2) · [2](https://github.com/kahramankostas/IoTDevIDv2/issues/4) · [3](https://github.com/kahramankostas/IoTDevIDv2/issues/9) · [4](https://github.com/kahramankostas/IoTDevIDv2/issues/8) · [5](https://github.com/kahramankostas/IoTDevIDv2/issues/5)

### JA4+ (JA4, JA4S, JA4H, JA4T, JA4D and others)

**classical-method** · by FoxIO · needs about <1 MB of memory (estimate) · runs on cpu · licence: JA4 (TLS client) BSD-3-Clause; all other JA4+ methods under the FoxIO License 1.1 (free for internal and academic use, OEM licence for products) · released 2023-09 · active

- **What it does:** A family of readable network fingerprints: JA4 for TLS clients, plus server TLS, HTTP client, latency, X.509, SSH, TCP client and server, DHCP (JA4D), NTP and active-scan variants, with Wireshark and Zeek support.
- **Good at:** Stable under TLS extension randomisation, which broke JA3; JA4T and JA4D help tell device stacks apart without payload.
- **Weak at:** Most variants are not under an open licence; Suricata support is described as still in development.
- **What people say:** Zeek forum users are already asking about JA4 calculation edge cases such as tunnelled traffic, a sign of real use.
- **Links:** [Repo](https://github.com/FoxIO-LLC/ja4)
- **Discussion:** [1](https://community.zeek.org/t/zeek-8-2-2-ja4-fingerprint-calc-for-tcp-inner-packets-of-geneve-decapsulated/8071)
- **Popularity:** 2,194 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46018822) · [2](https://news.ycombinator.com/item?id=49507478)

### MAC vendor (OUI) lookup

**classical-method** · by IEEE registry; many tools · needs about <1 MB of memory (estimate) · runs on cpu · licence: public registry · released 1990s · active

- **What it does:** Maps the first three bytes of a MAC address to the manufacturer; the cheapest first guess of what a device is.
- **Good at:** Instant, offline, built into every network scanner and router UI.
- **Weak at:** Randomised MACs on phones hide it; chip vendors appear on many different products.
- **Research note (no link, unverified):** The Omada identity tool lists OUI among the signals it combines, because the vendor alone is not enough.

### NetAlertX

**tool-app** · by jokob-sk (community) · memory need unknown · runs on cpu · licence: GPL-3.0 · released 2021-12 · active

- **What it does:** A self-hosted network visibility tool that discovers devices through arp-scan, Pi-hole and DHCP imports, UniFi controller and SNMP routers, alerts on new or changed devices and runs in Docker, as a Home Assistant add-on or an Unraid app.
- **Good at:** Practical homelab inventory with new-device alerts; plugin system for custom scanners.
- **Weak at:** Inventory and change alerts, not deep fingerprinting; the research did not confirm its device-type guessing.
- **Research note (no link, unverified):** It is a large community project with a Discord.
- **Links:** [Repo](https://github.com/netalertx/NetAlertX) · [Home](https://docs.netalertx.com)
- **Popularity:** 7,490 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “NetAlertX is a network visibility and asset intelligence platform for homelabs, IT teams, MSPs, and distributed environments.” “It provides centralized network visibility and continuous asset discovery across remote sites, VLANs, branch offices, and segmented networks from a single interface.” “NetAlertX scans your local network and can store metadata about connected devices.” [source](https://github.com/netalertx/NetAlertX)
- **When to use it, from the project's page** (picked by a model, not rewritten): “NetAlertX gives you a real-time source of truth for connected devices, helps identify shadow IT and unauthorized hardware, supports compliance initiatives, and automates operational workflows across distributed customer environments.” “Use NetAlertX to spot shadow IT, unauthorized hardware, IPAM drift, and other changes that matter to service teams.” [source](https://github.com/netalertx/NetAlertX)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50152064)

### Nmap OS and service detection (-O, -sV)

**tool-app** · by Nmap project · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Nmap Public Source License (custom, free to use) · released 1997 · active

- **What it does:** Actively probes a host with TCP/IP probes and matches responses against nmap-os-db to guess OS and device type; version detection probes open ports separately.
- **Good at:** The standard active fingerprinting tool; works on any reachable host with open ports.
- **Weak at:** Active, so it generates traffic and can upset fragile IoT devices; the docs include a procedure for unidentified hosts.
- **Research note (no link, unverified):** The Nmap book chapter itself covers misidentified and unidentified hosts and how to submit fingerprints, which tells you it is common for IoT gear.
- **Links:** [Repo](https://github.com/nmap/nmap) · [Home](https://nmap.org/book/osdetect.html)
- **Popularity:** 14,178 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=4005049) · [2](https://news.ycombinator.com/item?id=2316972)

### Recog (Rapid7)

**library** · by Rapid7 · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: licence file in repo (GitHub: NOASSERTION) · released 2013-12 · active

- **What it does:** A framework and fingerprint database for identifying products, services, operating systems and hardware from network probe responses such as web banners and SNMP system descriptions.
- **Good at:** Machine-readable fingerprints for banners; implementations in several languages.
- **Weak at:** Needs probe data to match; not passive.
- **Links:** [Repo](https://github.com/rapid7/recog)
- **Popularity:** 806 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Recog is a framework for identifying products, services, operating systems, and hardware by matching fingerprints against data returned from various network probes.” [source](https://github.com/rapid7/recog)
- **Discussions that name it:** [1](https://github.com/rapid7/recog/pull/382) · [2](https://github.com/rapid7/recog/pull/264)

### Satori

**classical-method** · by xnih · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released unknown · maintained

- **What it does:** A Python rewrite of passive OS fingerprinting that identifies devices from captured traffic; updated in September 2026.
- **Good at:** Passive, readable, still being updated.
- **Weak at:** Small project; coverage depends on its fingerprint files.
- **Links:** [Repo](https://github.com/xnih/satori)
- **Popularity:** 231 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://github.com/xnih/satori/issues/17) · [2](https://github.com/xnih/satori/issues/15)

### sdn-identity-engine

**tool-app** · by farsonic (community) · memory need unknown · runs on cpu · licence: MIT per repo listing · released 2026-05 · active

- **What it does:** A self-hosted dashboard that names and types every client on a TP-Link Omada network by passively capturing DHCP fingerprints (matched to Fingerbank with a free key) and mDNS announcements, with an optional cloud LLM step for naming that sends device metadata to Google.
- **Good at:** Shows the practical recipe for homelabs: DHCP plus mDNS plus a fingerprint database.
- **Weak at:** Needs a Linux host on the same layer-2 segment; DHCP fingerprints only arrive on lease renewals, often hours to days apart; the AI step is cloud.
- **Research note (no link, unverified):** The README is candid about the caveats above, in particular the slow DHCP signal and the privacy cost of the optional Gemini call.
- **Links:** [Repo](https://github.com/farsonic/sdn-identity-engine)
- **Popularity:** 1 GitHub stars · licence on record: MIT

### JA3

**classical-method** · by Salesforce · needs about <1 MB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2017-06 · superseded

- **What it does:** The original TLS client fingerprint hash, still found in many feeds and logs.
- **Good at:** Huge existing blocklists and tooling support.
- **Weak at:** The repo is archived; JA4 was designed as its successor because TLS extension randomisation weakens JA3.
- **Research note (no link, unverified):** The repository is archived.
- **Links:** [Repo](https://github.com/salesforce/ja3)
- **Popularity:** 3,096 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50398990) · [2](https://github.com/salesforce/ja3/issues/88) · [3](https://github.com/salesforce/ja3/issues/79)

### KYD (Know Your Device) Zeek package

**classical-method** · by fatemabw · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2020 · stale

- **What it does:** A Zeek package that hashes the order of options in a DHCP client's parameter request list and looks it up in a local dhcp-db.txt, returning a device type with a confidence score; a helper script queries the Fingerbank API for fingerprints missing from the local file.
- **Good at:** Local, explainable, nearly free; installs with zkg install kyd.
- **Weak at:** Local database is small because Fingerbank's full database grew too large for GitHub; DHCP fingerprints appear only when a device asks for a lease.
- **Research note (no link, unverified):** Last pushed in 2020.
- **Links:** [Repo](https://github.com/fatemabw/kyd)
- **Popularity:** 30 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/fatemabw/kyd/pull/1)

### p0f

**classical-method** · by Michal Zalewski (original) · needs about 50 MB of memory (estimate) · runs on cpu · licence: no licence detected by GitHub (unofficial mirror) · released 2012 · stale

- **What it does:** Passive OS fingerprinting from TCP/IP quirks of SYN packets; no probes are sent.
- **Good at:** Silent and tiny; still a reference for the technique.
- **Weak at:** Mirror last pushed in 2019; fingerprints for newer stacks are thin.
- **Research note (no link, unverified):** Satori's own description is 'Python rewrite of passive OS fingerprinting tool'.
- **Links:** [Repo](https://github.com/p0f/p0f)
- **Popularity:** 524 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8806376) · [2](https://news.ycombinator.com/item?id=8803812) · [3](https://news.ycombinator.com/item?id=8804099) · [4](https://news.ycombinator.com/item?id=9950345) · [5](https://github.com/p0f/p0f/issues/16) · [6](https://github.com/p0f/p0f/pull/1)

### Revisiting IoT Device Identification (TMA 2021 code)

**classical-method** · by DADABox research · memory need unknown · runs on cpu · licence: GPL-3.0 · released 2021 · stale

- **What it does:** Code for four IoT device identification approaches from the paper, with links to the datasets used, for re-evaluating how well such classifiers hold up.
- **Good at:** A way to test whether a method generalises beyond its own capture.
- **Weak at:** Research code from 2022.
- **Research note (no link, unverified):** The README does not summarise results.
- **Links:** [Repo](https://github.com/DADABox/revisiting-iot-device-identification)
- **Popularity:** 7 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/DADABox/revisiting-iot-device-identification/issues/1)

## Where to watch

- FoxIO JA4+ releases
- Zeek packages (kyd, ja4)
- Stratosphere Lab datasets (IoT)
- UNSW IoT and CIC-IoT dataset papers on arXiv
- r/homelab, r/ubiquiti, r/homeassistant for device-ID workflows
- NYU mLab IoT Inspector
