# Flow feature extraction and deep packet inspection (NFStream, nDPI, Zeek, CICFlowMeter)

*Family: [Security & ops](README.md) · 9 entries · maturity: mature · researched 2026-12-02*

Turns raw packets into flow records, protocol labels and statistical features that analysts or ML models can use.

**Uses:** Building ML datasets from pcaps; Application visibility on a home or campus network; Feeding detectors with consistent features; Passive logging for threat hunting

## State of play

This layer is almost all classical software. Zeek gives rich protocol logs, nDPI gives rule-based protocol and risk labels, NFStream wraps nDPI in a Python flow-feature framework, and CICFlowMeter is the Java extractor behind the CIC datasets. Mercury and Joy cover fingerprinting-oriented extraction, nfdump handles NetFlow and sFlow collection, ntopng and Arkime provide UIs and full-packet search. Many ML papers rely on CICFlowMeter-derived CSVs, and results depend heavily on which extractor made the features. Silent loss of flows on unusual link layers is a recurring complaint.

## What's still missing

No single agreed feature definition across CICFlowMeter forks, NFStream and others, so ML results are not directly comparable. Web search was exhausted; Tranalyzer, Argus and YAF were not examined.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Arkime](#arkime) | tool-app | 8 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Cisco Mercury and Joy (extraction side)](#cisco-mercury-and-joy-extraction-side) | tool-app | 0.2 GB | ≤16 GB | cpu | Joy: BSD; Mercury: see repo licence files | maintained |
| [nDPI](#ndpi) | library | 0.1 GB | ≤16 GB | cpu, mcu | LGPL-3.0 historically; release 6.0 notes mention updated terms for for-profit versus not-for-profit use | active |
| [nDPId](#ndpid) | tool-app | 0.1 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [nfdump](#nfdump) | tool-app | 0.5 GB | ≤16 GB | cpu | BSD | active |
| [NFStream](#nfstream) | library | 1 GB | ≤16 GB | cpu | LGPL-3.0 | maintained |
| [ntopng](#ntopng) | tool-app | 2 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [Zeek](#zeek) | tool-app | 2 GB | ≤16 GB | cpu | BSD | active |
| [CICFlowMeter](#cicflowmeter) | tool-app | 1 GB | ≤16 GB | cpu | licence file in repo (type not named on the page read) | stale |

## Entries

### Arkime

**tool-app** · by Arkime project · needs about 8 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2012 · active

- **What it does:** Full-packet capture, indexing and search over standard PCAP with an OpenSearch or Elasticsearch backend and a web UI.
- **Good at:** Packet-level forensics at scale; JA4 is listed as supported by FoxIO.
- **Weak at:** Needs a search cluster; storage heavy.
- **Research note (no link, unverified):** 7.6k stars.
- **Links:** [Repo](https://github.com/arkime/arkime)
- **Popularity:** 7,605 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Arkime augments your current security infrastructure to store and index network traffic in standard PCAP format, providing fast, indexed access.” “Arkime stores and exports all packets in standard PCAP format, allowing you to also use your favorite PCAP ingesting tools, such as Wireshark, during your analysis workflow.” [source](https://github.com/arkime/arkime)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Arkime is built to be deployed across many systems and can scale to handle tens of gigabits/sec of traffic.” “Arkime was created to replace commercial full packet systems at AOL in 2012.” [source](https://github.com/arkime/arkime)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35159549) · [2](https://news.ycombinator.com/item?id=35164240)

### Cisco Mercury and Joy (extraction side)

**tool-app** · by Cisco · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Joy: BSD; Mercury: see repo licence files · released 2016 · maintained

- **What it does:** Joy (archived) and its successor Mercury extract per-flow JSON with packet-length and time sequences, byte entropy and TLS, DNS and HTTP metadata, which suits ML research feature sets.
- **Good at:** Fingerprint and sequence features not offered by simpler flow exporters.
- **Weak at:** Joy is read-only; Mercury is beta.
- **Research note (no link, unverified):** See the fingerprinting category for detail.
- **Links:** [Repo](https://github.com/cisco/mercury)
- **Popularity:** 524 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Mercury reads network packets, identifies metadata of interest, and writes out the metadata in JSON format.” “Mercury can scale up to high data rates (40Gbps on server-class hardware); it uses zero-copy ring buffers to acquire packets, and packets are processed by independent worker threads.” [source](https://github.com/cisco/mercury)
- **Discussions that name it:** [1](https://github.com/cisco/mercury/issues/11) · [2](https://github.com/cisco/mercury/issues/13) · [3](https://github.com/cisco/mercury/issues/3) · [4](https://github.com/cisco/mercury/issues/12) · [5](https://github.com/cisco/mercury/issues/29)

### nDPI

**library** · by ntop · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu · licence: LGPL-3.0 historically; release 6.0 notes mention updated terms for for-profit versus not-for-profit use · released 2011 · active

- **What it does:** C library for protocol and application detection with a catalogue of flow risks (TLS issues, suspicious HTTP content, DNS oddities, periodic flows, obfuscated traffic, probing). Release 6.0 added Slowloris detection, USDT tracing probes and runtime-loadable dissectors.
- **Good at:** Speed, small footprint and broad protocol coverage; embedded in many products.
- **Weak at:** Misclassification regressions between versions; high memory and slow start with very large category lists; licence terms changed in 6.0.
- **What people say:** Open issues include an Instagram misclassification regression in 5.0, Suricata 8 integration trouble with nDPI 5, high memory use with large category lists, and a performance question. The 4.7k-star repo is active.
- **Links:** [Repo](https://github.com/ntop/nDPI) · [Home](http://www.ntop.org/products/ndpi/)
- **Discussion:** [1](https://github.com/ntop/nDPI/issues/3089) · [2](https://github.com/ntop/nDPI/issues/3151) · [3](https://github.com/ntop/nDPI/issues/3072)
- **Popularity:** 4,686 GitHub stars · licence on record: LGPL-3.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “While we do our best to detect network protocols, we cannot guarantee that our software is error free and 100% accurate in protocol detection.” [source](https://github.com/ntop/nDPI)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46405411) · [2](https://github.com/ntop/nDPI/issues/1610)

### nDPId

**tool-app** · by utoni (community) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2020 · active

- **What it does:** Daemon that classifies traffic with libnDPI and emits JSON events (new flow, detected, end and others) to a UNIX socket, UDP or TCP, with a separate distributor (nDPIsrvd) for consumers.
- **Good at:** Event stream design with formal JSON schemas; good for feeding SIEM or ML pipelines.
- **Weak at:** Small community (97 stars); depends on libnDPI 5.0 or dev branch.
- **Research note (no link, unverified):** Posted on Hacker News as a tiny DPI daemon and toolkit.
- **Links:** [Repo](https://github.com/utoni/nDPId)
- **Popularity:** 97 GitHub stars · licence on record: GPL-3.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “The purpose of this software is not to spy on others, but to detect network anomalies and malicious traffic.” [source](https://github.com/utoni/nDPId)
- **Discussions that name it:** [1](https://github.com/utoni/nDPId/issues/27) · [2](https://github.com/utoni/nDPId/issues/11) · [3](https://github.com/utoni/nDPId/issues/41) · [4](https://github.com/utoni/nDPId/issues/47)

### nfdump

**tool-app** · by phaag (community) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD · released 2004 · active

- **What it does:** Command-line collectors and processing tools for NetFlow v1, v5, v7, v9, IPFIX and sFlow, with filtering, aggregation, JSON or CSV output and optional geolocation and Tor enrichment.
- **Good at:** Handles router-exported flow data cheaply; long-lived and stable.
- **Weak at:** Flow records only, no payload; legacy tools like nfprofile may be deprecated.
- **Research note (no link, unverified):** Described by its own README as actively maintained and compatible with NfSen; 929 stars.
- **Links:** [Repo](https://github.com/phaag/nfdump)
- **Popularity:** 929 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=6778749) · [2](https://news.ycombinator.com/item?id=34175581)

### NFStream

**library** · by NFStream project (Aouini et al.) · needs about 1 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released 2019 · maintained

- **What it does:** Python framework that reads live interfaces or pcaps, builds flows, computes 48 post-mortem statistical features (packet size and inter-arrival stats per direction, TCP flag counts), adds nDPI labels and metadata, and exposes an NFPlugin hook for custom features in a few lines of Python.
- **Good at:** Easiest route from pcap to a pandas frame with DPI labels; reproducible features for ML comparisons.
- **Weak at:** Silent zero-flow output for 802.1ad QinQ and Linux cooked v2 captures; late export of idle flows; install problems on Windows, FreeBSD and some Debian setups.
- **What people say:** Open issues describe packet drops during live capture, a CPU affinity bug (18 comments), idle-timeout and timer problems, and silent zero-flow output on QinQ and SLL2 captures.
- **Links:** [Repo](https://github.com/nfstream/nfstream)
- **Discussion:** [1](https://github.com/nfstream/nfstream/issues/265) · [2](https://github.com/nfstream/nfstream/issues/266) · [3](https://github.com/nfstream/nfstream/issues/159)
- **Popularity:** 1,224 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=22504794) · [2](https://news.ycombinator.com/item?id=25095982)

### ntopng

**tool-app** · by ntop · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2013 · active

- **What it does:** Web-based traffic and security monitoring (NetFlow, sFlow, IPFIX, eBPF) with packages for Debian, RHEL, Windows, Raspberry Pi and OPNsense or pfSense.
- **Good at:** Quick visibility on a small network; runs on Pi-class boards.
- **Weak at:** 364 open issues; some features sit behind paid editions (not detailed on the page read).
- **Research note (no link, unverified):** Large community (8.4k stars).
- **Links:** [Repo](https://github.com/ntop/ntopng)
- **Popularity:** 8,382 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50015148) · [2](https://news.ycombinator.com/item?id=42914414) · [3](https://news.ycombinator.com/item?id=36734931)

### Zeek

**tool-app** · by Zeek project · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD · released 1990s (as Bro) · active

- **What it does:** Network analysis framework that parses application protocols and writes structured logs (conn, dns, http, ssl and others) with a scripting language for site policy and a package manager for add-ons.
- **Good at:** High-quality protocol logs that RITA, Slips and many research pipelines consume.
- **Weak at:** Learning curve for scripting; third-party packages such as the JA4 Zeek package have had integration bugs; heavy on busy links without tuning.
- **What people say:** Open issues on the JA4 repo show Zeek script errors and missing JA4 fields as the single largest group of reports.
- **Links:** [Repo](https://github.com/zeek/zeek)
- **Discussion:** [1](https://github.com/FoxIO-LLC/ja4/issues/175)
- **Popularity:** 8,317 GitHub stars
- **Discussions that name it:** [1](https://github.com/zeek/zeek/pull/4163) · [2](https://github.com/zeek/zeek/pull/2273)

### CICFlowMeter

**tool-app** · by Canadian Institute for Cybersecurity (UNB) · needs about 1 GB of memory (estimate) · runs on cpu · licence: licence file in repo (type not named on the page read) · released 2017 · stale

- **What it does:** Java bi-flow generator and analyser (formerly ISCXFlowMeter) that produced the feature CSVs behind CIC-IDS2017 and related datasets.
- **Good at:** Reproduces the features of many published IDS datasets.
- **Weak at:** Java, jnetpcap and Gradle build; 12 open pull requests; feature definitions are not stable across forks, so results are hard to compare.
- **What people say:** Users report build and setup trouble: a Gradle build fails because the jnetpcap 1.4.1 dependency cannot be found, and a Ubuntu beginner cannot run the Python cicflowmeter package. Others ask how to read the output CSV in real time, and one reports that a correlation matrix fails because text columns such as the flow ID are not numeric.
- **Links:** [Repo](https://github.com/ahlashkari/CICFlowMeter)
- **Discussion:** [1](https://stackoverflow.com/questions/61939324) · [2](https://stackoverflow.com/questions/75538820) · [3](https://stackoverflow.com/questions/73354125) · [4](https://stackoverflow.com/questions/71636025)
- **Popularity:** 719 GitHub stars
- **Discussions that name it:** [1](https://github.com/ahlashkari/CICFlowMeter/issues/10) · [2](https://github.com/ahlashkari/CICFlowMeter/issues/13) · [3](https://github.com/ahlashkari/CICFlowMeter/issues/139) · [4](https://github.com/ahlashkari/CICFlowMeter/issues/92)

## Where to watch

- github.com/ntop
- github.com/nfstream
- zeek.org community
- r/networking
- r/netsec
