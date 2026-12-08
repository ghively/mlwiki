# Network intrusion detection (signatures and ML)

*Family: [Security & ops](README.md) · 15 entries · maturity: mature · researched 2026-12-02*

Spots attacks and malicious behaviour in network traffic, either by matching rule signatures or by learning what normal flows look like.

**Uses:** Home or office gateway on a mirror port; Small SOC and homelab network monitoring; Finding beaconing and command-and-control traffic; Classifying encrypted traffic without decrypting it

## State of play

Signature engines dominate real deployments: Suricata (GPL-2.0, forum guidance now says version 8 for new installs and Suricata 7 reaches end of life in July 2026), Snort 3 (still has a long tail of crash reports) and Zeek, which produces rich logs rather than alerts. Security Onion packages these into a distribution, though under the Elastic License 2.0 rather than a fully open one. ML sits on top as research or add-ons: Slips (Zeek-based behavioural IPS, 8 GB in its Docker example), Kitsune (an ensemble of tiny autoencoders, the standard 'learns normal' demo), RITA for beaconing and DNS tunnelling, and Maltrail, which matches public blacklists with simple heuristics and runs on a 256 MB Raspberry Pi. Encrypted-traffic classifiers (ET-BERT, NetMamba, Deep Packet, nPrint) are academic; users repeatedly report they cannot match the papers. Flow feature extractors (NFStream, with nDPI) are the glue that lets you build your own classifier. Open problems are false positives, datasets such as CIC-IDS that are old and artificial, and the fact that nothing replaces keeping rules current.

## What's still missing

No small, maintained, pretrained ML model that detects attacks on a home gateway out of the box; the ML options are research prototypes or add-ons that need Zeek and lots of tuning.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CrowdSec Security Engine](#crowdsec-security-engine) | tool-app | ? | ? | cpu | MIT (repo); hub detection rules MIT | active |
| [ET-BERT](#et-bert) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [Maltrail](#maltrail) | tool-app | 0.25 GB | ≤16 GB | cpu | MIT (engine); the static trails set has separate terms for commercial use | active |
| [nDPI](#ndpi) | library | ? | ? | cpu | LGPL-3.0 core; some dissectors dual-licensed (commercial licence needed for for-profit use of those) | active |
| [NetMamba](#netmamba) | neural-model | ? | ? | nvidia | none declared | maintained |
| [NFStream](#nfstream) | library | 0.3 GB | ≤16 GB | cpu | LGPL-3.0 | maintained |
| [nPrint and nPrintML](#nprint-and-nprintml) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [RITA (Real Intelligence Threat Analytics)](#rita-real-intelligence-threat-analytics) | tool-app | ? | ? | cpu | GPL-3.0 | active |
| [Security Onion](#security-onion) | tool-app | ? | ? | cpu | Elastic License 2.0 (source-available, not OSI open source) | active |
| [Slips (Stratosphere Linux IPS)](#slips-stratosphere-linux-ips) | tool-app | 8 GB | ≤16 GB | cpu | GPL-2.0 | active |
| [Snort 3](#snort-3) | tool-app | ? | ? | cpu | GPL-2.0 | maintained |
| [Suricata](#suricata) | tool-app | ? | ? | cpu, nvidia | GPL-2.0 | active |
| [Zeek](#zeek) | tool-app | ? | ? | cpu | BSD-3-Clause (UC Regents licence text) | active |
| [Deep Packet](#deep-packet) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [Kitsune (Kitsune-py, KitNET)](#kitsune-kitsune-py-kitnet) | neural-model | 0.5 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### CrowdSec Security Engine

**tool-app** · by CrowdSec · memory need unknown · runs on cpu · licence: MIT (repo); hub detection rules MIT · released 2020-05 · active

- **What it does:** Open-source IDS/IPS, WAF and bot detector that reads logs, applies behavioural scenarios (brute force, scans) and shares attacker IPs with a crowd-sourced blocklist; remediation is done by separate bouncers, and the WAF is built on Coraza and the OWASP Core Rule Set.
- **Good at:** Easy to deploy on a server or in Docker; blocks at firewall, proxy or CDN; very active.
- **Weak at:** Behaviour is rule-based scenarios plus an IP blocklist, not packet-level ML; the community blocklist depends on the crowd service.
- **What people say:** The busiest issues are an update that roughly doubled or tripled CPU use in Docker (v1.7.8), a 403 downloading the GeoLite2 database in the container image and large WAF uploads failing at a size limit.
- **Links:** [Repo](https://github.com/crowdsecurity/crowdsec)
- **Discussion:** [1](https://github.com/crowdsecurity/crowdsec/issues/4464) · [2](https://github.com/crowdsecurity/crowdsec/issues/4160) · [3](https://github.com/crowdsecurity/crowdsec/issues/3837)
- **Popularity:** 15,900 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “It detects bad behaviors by analyzing log sources and HTTP requests, and allows active remediation thanks to the Remediation Components.” “Crowdsec is designed for modern infrastructures, with its "*Detect Here, Remedy There*" approach, letting you analyze logs coming from several sources in one place and block threats at various levels (applicative, system, infrastructural) of your stack.” [source](https://github.com/crowdsecurity/crowdsec)

### ET-BERT

**neural-model** · by linwhitehat (WWW 2022) · BERT-base scale (~110M) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2022-02 · maintained

- **What it does:** A BERT-style model pre-trained on raw encrypted-traffic payload bytes to classify applications and VPN traffic without decrypting it.
- **Good at:** Strong research baseline for encrypted-traffic classification, still receiving commits in 2026.
- **Weak at:** Hard to reproduce; checkpoints and datasets are hosted off GitHub; classifies known applications rather than detecting attacks.
- **What people say:** The most-commented issues are people whose fine-tuned results differ from the paper by several points, the author's reply being to compare against his published pre-processed data; many threads are in Chinese about data formatting and poor performance.
- **Links:** [Repo](https://github.com/linwhitehat/ET-BERT)
- **Discussion:** [1](https://github.com/linwhitehat/ET-BERT/issues/28) · [2](https://github.com/linwhitehat/ET-BERT/issues/38)
- **Popularity:** 687 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “ET-BERT is a method for learning datagram contextual relationships from encrypted traffic, which could be directly applied to different encrypted traffic scenarios and accurately identify classes of traffic.” “First, ET-BERT employs multi-layer attention in large scale unlabelled traffic to learn both inter-datagram contextual and inter-traffic transport relationships.” “ET-BERT: A Contextualized Datagram Representation with Pre-training Transformers for Encrypted Traffic Classification.” [source](https://github.com/linwhitehat/ET-BERT)
- **Discussions that name it:** [1](https://github.com/linwhitehat/ET-BERT/issues/108) · [2](https://github.com/linwhitehat/ET-BERT/issues/100)

### Maltrail

**tool-app** · by stamparm (community) · needs about 0.25 GB of memory (estimate) · runs on cpu · licence: MIT (engine); the static trails set has separate terms for commercial use · released 2014-12 · active

- **What it does:** A malicious-traffic detection system: a sensor (a multithreaded Rust program using libpcap) matches domains, URLs, IPs and user agents against public blacklists and adds heuristics for scanning, DNS exhaustion, DGA-like lookups and suspicious downloads; a Python server gives a browser interface.
- **Good at:** Runs on a Raspberry Pi (docs say the sensor fits in 256 MB) and gives a readable list of what looks bad.
- **Weak at:** Mostly blacklist-driven; the docs say it does not replace endpoint telemetry or an IPS; logs are not rotated.
- **What people say:** Issues are small: upstream feeds changing or breaking (the 360 DGA feed), regular expressions missing part of a domain and the process occasionally being killed.
- **Links:** [Repo](https://github.com/stamparm/maltrail)
- **Discussion:** [1](https://github.com/stamparm/maltrail/issues/19138) · [2](https://github.com/stamparm/maltrail/issues/121)
- **Popularity:** 8,677 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Maltrail is designed for indicator-based network monitoring.” “A multithreaded Rust sensor using libpcap, with optional Linux PACKET_FANOUT capture workers.” [source](https://github.com/stamparm/maltrail)
- **Discussions that name it:** [1](https://github.com/stamparm/maltrail/issues/16710) · [2](https://github.com/stamparm/maltrail/issues/19297) · [3](https://github.com/stamparm/maltrail/issues/19272) · [4](https://github.com/stamparm/maltrail/issues/10)

### nDPI

**library** · by ntop · memory need unknown · runs on cpu · licence: LGPL-3.0 core; some dissectors dual-licensed (commercial licence needed for for-profit use of those) · released 2015-04 · active

- **What it does:** An open-source deep packet inspection library that identifies protocols and applications and scores flow risks such as a suspicious DGA-looking domain, self-signed or expired TLS certificates, large DNS packets and obfuscated traffic.
- **Good at:** Embeds in tools such as ntopng and NFStream; the flow-risk list gives cheap, explainable signals.
- **Weak at:** Risk flags are suspicions not verdicts; the docs say a DGA flag is not certain; app signatures lag new apps.
- **What people say:** Long-running issues ask for VPN-app detection and complain that Facebook traffic from iOS and Android apps is not identified; an ML-based DGA detector pull request (a C4.5 decision tree) was closed unmerged in 2021 after reviewers raised licensing and feature-extraction concerns.
- **Links:** [Repo](https://github.com/ntop/nDPI)
- **Discussion:** [1](https://github.com/ntop/nDPI/issues/1610) · [2](https://github.com/ntop/nDPI/issues/300) · [3](https://github.com/ntop/nDPI/pull/1086)
- **Popularity:** 4,686 GitHub stars · licence on record: LGPL-3.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “While we do our best to detect network protocols, we cannot guarantee that our software is error free and 100% accurate in protocol detection.” [source](https://github.com/ntop/nDPI)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46405411)

### NetMamba

**neural-model** · by wangtz19 · small unidirectional Mamba params · memory need unknown · runs on nvidia · licence: none declared · released 2024-05 · maintained

- **What it does:** Pre-trains a unidirectional Mamba state-space model on network traffic for classification, as a lighter alternative to transformers.
- **Good at:** Efficient on long sequences in principle.
- **Weak at:** Needs the mamba CUDA kernels; no licence; dataset availability questions.
- **What people say:** Issues ask for the raw pcap datasets, report a Mamba init-argument TypeError and question differences between the NetMamba and NetMamba+ results.
- **Links:** [Repo](https://github.com/wangtz19/NetMamba)
- **Discussion:** [1](https://github.com/wangtz19/NetMamba/issues/8) · [2](https://github.com/wangtz19/NetMamba/issues/27)
- **Popularity:** 190 GitHub stars
- **Discussions that name it:** [1](https://github.com/wangtz19/NetMamba/issues/21) · [2](https://github.com/wangtz19/NetMamba/issues/14) · [3](https://github.com/wangtz19/NetMamba/issues/12)

### NFStream

**library** · by NFStream project · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released 2019-10 · maintained

- **What it does:** A Python framework that turns pcaps or live interfaces into flow records with dozens of statistical features, early-flow packet sequences and nDPI application and TLS/SSH/DHCP/HTTP fingerprints, so you can train and run your own ML flow classifier on the same feature code.
- **Good at:** The usual feature-extraction layer for flow-based ML; supports plugins that run a trained model on live traffic.
- **Weak at:** Performance questions are common; threads about CPU affinity and slow pcap-to-dataframe conversion.
- **What people say:** The most-discussed issues are performance tests, CPU affinity not taking effect, packet bytes being truncated and slow pcap-to-dataframe loading.
- **Links:** [Repo](https://github.com/nfstream/nfstream)
- **Discussion:** [1](https://github.com/nfstream/nfstream/issues/37) · [2](https://github.com/nfstream/nfstream/issues/159) · [3](https://github.com/nfstream/nfstream/issues/9)
- **Popularity:** 1,224 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=21891319) · [2](https://news.ycombinator.com/item?id=22504794)

### nPrint and nPrintML

**library** · by nprint project · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-08 · maintained

- **What it does:** A standard bit-level packet representation that feeds straight into ML, and nPrintML, which builds full AutoML traffic-analysis pipelines on top of it.
- **Good at:** Skips hand-made features; reusable for several tasks.
- **Weak at:** nPrintML was last pushed in early 2024.
- **Links:** [Repo](https://github.com/nprint/nprint)
- **Popularity:** 123 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/nprint/nprint/issues/27) · [2](https://github.com/nprint/nprint/issues/34) · [3](https://github.com/nprint/nprint/issues/30)

### RITA (Real Intelligence Threat Analytics)

**tool-app** · by Active Countermeasures · memory need unknown · runs on cpu · licence: GPL-3.0 · released 2024 (v5 repo) · active

- **What it does:** Reads Zeek logs and finds beaconing, long connections, DNS tunnelling and threat-intel feed hits; runs in Docker Compose.
- **Good at:** Purpose-built for command-and-control hunting on Zeek data with statistics rather than a neural net.
- **Weak at:** Batch analysis of imported logs; users reported it not picking up new logs after the first import in v5.
- **What people say:** Issues are about v5 not detecting new logs after the first import (two reports) and install-experience changes; the project nudges users toward the paid AC-Hunter for automation.
- **Links:** [Repo](https://github.com/activecm/rita)
- **Discussion:** [1](https://github.com/activecm/rita/issues/13) · [2](https://github.com/activecm/rita/issues/34)
- **Popularity:** 684 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “RITA is an open source framework for network traffic analysis.” [source](https://github.com/activecm/rita)

### Security Onion

**tool-app** · by Security Onion Solutions · memory need unknown · runs on cpu · licence: Elastic License 2.0 (source-available, not OSI open source) · released 2018-02 · active

- **What it does:** A free platform that bundles Suricata, Zeek, full packet capture, Elastic-based search and its own web interface for threat hunting and log management.
- **Good at:** One install gives a complete network security monitoring stack with case management and detections.
- **Weak at:** Heavy; it is a distribution you dedicate a machine to, not a library; licence is Elastic License 2.0.
- **What people say:** Recent discussion titles are about operating a cluster (nodes detaching during state updates, index lifecycle policies, low PCAP retention), upgrading from 2.4 to 3.x and managing detection overrides rather than about ML.
- **Links:** [Repo](https://github.com/Security-Onion-Solutions/securityonion)
- **Discussion:** [1](https://github.com/Security-Onion-Solutions/securityonion/discussions/16363) · [2](https://github.com/Security-Onion-Solutions/securityonion/discussions/16309)
- **Popularity:** 5,024 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Security Onion is a free and open Linux distribution for threat hunting, enterprise security monitoring, and log management.” [source](https://github.com/Security-Onion-Solutions/securityonion)
- **Discussions that name it:** [1](https://github.com/Security-Onion-Solutions/securityonion/issues/1825) · [2](https://github.com/Security-Onion-Solutions/securityonion/issues/14653)

### Slips (Stratosphere Linux IPS)

**tool-app** · by Stratosphere Laboratory, CTU Prague · n/a (several small ML modules) params · needs about 8 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 2012 · active

- **What it does:** A free behavioural IDS/IPS in Python that reads Zeek, Suricata or Argus flows or live traffic and combines ML modules (a linear flow model, an online model, an RNN command-and-control detector), more than 40 threat-intelligence feeds and heuristics into evidence-based alerts.
- **Good at:** Behaviour over time per host rather than single-packet signatures; actively released (v1.1.24 in the README).
- **Weak at:** Slow on big captures; its Docker example caps memory at 8 GB; needs Zeek and Redis; Linux for blocking.
- **What people say:** A user processing a CIC-IDS-2017 day found even 800 MB of pcap taking over 12 hours and later about an hour for 50 MB; other threads are about evidence latency and DNS manipulation detection.
- **Links:** [Repo](https://github.com/stratosphereips/StratosphereLinuxIPS) · [Home](https://slips.stratosphereips.org/)
- **Discussion:** [1](https://github.com/stratosphereips/StratosphereLinuxIPS/issues/986) · [2](https://github.com/stratosphereips/StratosphereLinuxIPS/issues/1848)
- **Popularity:** 912 GitHub stars · licence on record: GPL-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Slips is a powerful endpoint behavioral intrusion prevention and detection system that uses machine learning to detect malicious behaviors in network traffic.” “Slips threat detection is based on a combination of machine learning models trained to detect malicious behaviors, 40+ threat intelligence feeds, and expert heuristics.” “Slips gathers evidence of malicious behavior and uses extensively trained thresholds to trigger alerts when enough evidence is accumulated.” [source](https://github.com/stratosphereips/StratosphereLinuxIPS)
- **Discussions that name it:** [1](https://github.com/stratosphereips/StratosphereLinuxIPS/pull/2141) · [2](https://github.com/stratosphereips/StratosphereLinuxIPS/pull/591) · [3](https://github.com/stratosphereips/StratosphereLinuxIPS/pull/524) · [4](https://github.com/stratosphereips/StratosphereLinuxIPS/pull/1073) · [5](https://github.com/stratosphereips/StratosphereLinuxIPS/pull/1251)

### Snort 3

**tool-app** · by Cisco Talos · memory need unknown · runs on cpu · licence: GPL-2.0 · released 2014-12 · maintained

- **What it does:** The rewrite of Snort (Snort++) with multiple packet-processing threads, a simpler scriptable configuration, sticky buffers in rules, service autodetection and a tool, snort2lua, to convert old Snort 2 configs and rules.
- **Good at:** Mature rule language and large installed base; multi-threaded unlike Snort 2.
- **Weak at:** The biggest GitHub issues are crashes (SIGSEGV in the TCP reassembler and elsewhere) reported across several 3.x versions.
- **What people say:** The top issues on the repo are long crash reports: a segfault in the TCP reassembler with 69 comments and 'snort3 crashes regularly with SIGSEGV' with 59, across several 3.x releases and FreeBSD; others ask for configuration checks for IPS mode.
- **Links:** [Repo](https://github.com/snort3/snort3)
- **Discussion:** [1](https://github.com/snort3/snort3/issues/263) · [2](https://github.com/snort3/snort3/issues/215) · [3](https://github.com/snort3/snort3/issues/277)
- **Popularity:** 3,495 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9806032) · [2](https://github.com/snort3/snort3/issues/187) · [3](https://github.com/snort3/snort3/issues/139)

### Suricata

**tool-app** · by OISF · memory need unknown · runs on cpu, nvidia · licence: GPL-2.0 · released 2009 · active

- **What it does:** Open-source network IDS/IPS and security-monitoring engine that matches traffic against rule signatures and writes alerts and protocol logs as EVE JSON; the update tool suricata-update (GPL-2.0) fetches rulesets such as ET Open.
- **Good at:** The default signature engine; multi-threaded, huge rule ecosystem, runs on ARM64 and is tested there according to a maintainer.
- **Weak at:** Needs a mirror port or inline placement; tuning for speed and memory is a recurring topic; it is a signature engine, not an ML detector.
- **What people say:** A forum user building an ML pipeline on a Raspberry Pi 5 with 16 GB was told by maintainers to use Suricata 8 because 7 reaches end of life in July 2026; other busy threads are about DPDK CPU affinity, AF_XDP and AF_PACKET tuning, memory staying high after rule reloads and getting ET Open rules into air-gapped networks.
- **Links:** [Repo](https://github.com/OISF/suricata) · [Home](https://suricata.io/)
- **Discussion:** [1](https://forum.suricata.io/t/choosing-the-best-suricata-version-for-ai-driven-ids-on-rpi-5-16gb-ram/6242) · [2](https://forum.suricata.io/t/suricata-8-dpdk-cpu-affinity-too-blind-to-see/6136) · [3](https://forum.suricata.io/t/update-et-open-rules-in-air-gapped-environment/6273)
- **Popularity:** 6,965 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9035225) · [2](https://news.ycombinator.com/item?id=9055050)

### Zeek

**tool-app** · by Zeek Project (ICSI / LBNL origins) · memory need unknown · runs on cpu · licence: BSD-3-Clause (UC Regents licence text) · released 2012 · active

- **What it does:** A network analysis framework that turns traffic into rich structured logs (connections, DNS, HTTP, TLS) with a scripting language for custom detection; most ML tools in this category, including Slips and RITA, read Zeek logs.
- **Good at:** The best source of ML-ready network metadata; strong scripting and package ecosystem.
- **Weak at:** Not an alerting engine by itself; large networks need PF_RING or similar and careful memory limits.
- **What people say:** The Zeek community forum's busiest threads are about memory limits, packet loss with PF_RING at multi-gigabit rates, systemd deployment, a 'Zeek 9 stumbles and thoughts' post and whether anyone still maintains the Kafka plugin; there is no ML-specific thread among the top ones.
- **Links:** [Repo](https://github.com/zeek/zeek) · [Home](https://zeek.org/)
- **Discussion:** [1](https://community.zeek.org/t/zeek-memory-limit/7936) · [2](https://community.zeek.org/t/zeek-9-stumbles-and-thoughts/8072) · [3](https://community.zeek.org/t/is-there-anyone-maintain-the-kafka-plugin/7910)
- **Popularity:** 8,317 GitHub stars
- **Discussions that name it:** [1](https://github.com/zeek/zeek/pull/4163) · [2](https://github.com/zeek/zeek/pull/2273)

### Deep Packet

**neural-model** · by munhouiani · small CNN / stacked autoencoder params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020 · stale

- **What it does:** A PyTorch implementation of the Deep Packet paper that classifies encrypted traffic with a 1D-CNN or stacked autoencoder on raw packet bytes.
- **Good at:** Small, readable reference implementation.
- **Weak at:** Last pushed in 2023; the pretrained model errored for some users.
- **What people say:** Issues ask about missing dataset categories, errors loading the pretrained model and how to make a prediction.
- **Links:** [Repo](https://github.com/munhouiani/Deep-Packet)
- **Discussion:** [1](https://github.com/munhouiani/Deep-Packet/issues/27) · [2](https://github.com/munhouiani/Deep-Packet/issues/8)
- **Popularity:** 252 GitHub stars · licence on record: MIT

### Kitsune (Kitsune-py, KitNET)

**neural-model** · by Yisroel Mirsky et al. · ensemble of tiny autoencoders params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018-07 · stale

- **What it does:** An online unsupervised NIDS: AfterImage tracks damped statistics per network channel and an ensemble of small autoencoders (KitNET) learns to reconstruct normal traffic, flagging what it cannot.
- **Good at:** Designed to be light enough to train and run on a gateway-class device and needs no labels.
- **Weak at:** Research prototype; the example was hard to run for some, the dataset link went dead, and the repo is mostly unchanged since 2018-2019.
- **What people say:** Issues include 'not able to run example', a report that the Google Drive dataset is empty, and questions about continuous training and the FMgrace parameter.
- **Links:** [Repo](https://github.com/ymirsky/Kitsune-py)
- **Discussion:** [1](https://github.com/ymirsky/Kitsune-py/issues/4) · [2](https://github.com/ymirsky/Kitsune-py/issues/28) · [3](https://github.com/ymirsky/Kitsune-py/issues/24)
- **Popularity:** 403 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “In this repository you will find a Python implementation of Kitsune; an online network intrusion detection system, based on an ensemble of autoencoders.” “Kitsune is a novel ANN-based NIDS which is online, unsupervised, and efficient.” [source](https://github.com/ymirsky/Kitsune-py)

## Where to watch

- Suricata forum and OISF releases
- Zeek community and package list
- Stratosphere Lab (Slips, Stratosphere-ML-trained-models)
- stamparm/maltrail and crowdsecurity hub
- r/netsec, r/homelab, r/opnsense for home IDS setups
- arXiv cs.CR encrypted-traffic classification
