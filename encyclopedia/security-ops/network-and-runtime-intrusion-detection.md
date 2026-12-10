# Network and runtime intrusion detection

*Family: [Security & ops](README.md) · 13 entries · maturity: mature · researched 2026-12-10*

Tools that watch network traffic or system activity in real time, match it against rules or behaviour baselines, and raise alerts about possible intrusions or abuse.

**Uses:** Run signature detection on a mirrored network link or a home router's traffic; Record network metadata for later hunting with a scripting engine; Detect suspicious process, file or network behaviour on Linux hosts with eBPF probes; Query host state with SQL to spot unexpected listeners or users; Score network flows with a small autoencoder for unusual traffic (research-grade); Forward alerts from several sensors into a local dashboard; monitor a home or server network; detect odd container behaviour

## State of play

Signature engines (Suricata and Snort 3) and protocol analysers (Zeek) remain the standard for network sensing, and most local deployments pick one of the first two plus Zeek for logs. For hosts, eBPF-based runtime tools (Falco, Tetragon, Tracee) and query tools such as osquery cover behaviour. Wazuh and CrowdSec bring host monitoring, rule sets and community blocklists. Machine-learning intrusion detection is still mainly a research topic: Kitsune-style autoencoders and flow-feature tools (CICFlowMeter) are used to generate features or detect novelty, and they are rarely the sole alert source in practice.

## What's still missing

Rule sets need constant tuning, and most ML detectors are trained on old datasets that do not match current traffic, so false alarms are high. Encrypted traffic limits what signatures can see, which pushes users to metadata and host-side tools. Licence traps: Snort 3 and Suricata are GPL-2.0, Security Onion uses the Elastic License 2.0 (source-available, not OSI open source), and Wazuh mixes GPL and AGPL components. Some commercial rule feeds are separate from the open engine.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CICFlowMeter](#cicflowmeter) | classical-method | 0.3 GB | ≤16 GB | cpu | MIT | maintained |
| [CrowdSec Security Engine](#crowdsec-security-engine) | tool-app | 0.3 GB | ≤16 GB | cpu | MIT | active |
| [Falco](#falco) | tool-app | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Maltrail](#maltrail) | tool-app | 0.25 GB | ≤16 GB | cpu | MIT (engine); the static trails set has separate terms for commercial use | active |
| [osquery](#osquery) | tool-app | 0.3 GB | ≤16 GB | cpu, apple | Apache-2.0 or GPL-2.0 | active |
| [Security Onion](#security-onion) | tool-app | ? | ? | cpu | Elastic License 2.0 (source-available, not OSI open source) | active |
| [Snort 3](#snort-3) | tool-app | ? | ? | cpu | GPL-2.0 | maintained |
| [Suricata](#suricata) | tool-app | 2 GB | ≤16 GB | cpu | GPL-2.0 | active |
| [Tetragon](#tetragon) | tool-app | ? | ? | cpu | Apache-2.0 | active |
| [Tracee](#tracee) | tool-app | ? | ? | cpu | Apache-2.0 | active |
| [Wazuh](#wazuh) | tool-app | 4 GB | ≤16 GB | cpu | GPL-2.0 for most code; engine under AGPL-3.0 or later; some libraries dual-licensed | active |
| [Zeek](#zeek) | tool-app | 2 GB | ≤16 GB | cpu | BSD (per the project repository) | active |
| [Kitsune (Kitsune-py, KitNET)](#kitsune-kitsune-py-kitnet) | neural-model | 0.5 GB | ≤16 GB | cpu | MIT (per the Kitsune-py repository); the PyPI package kitsune lists GPL-3.0 | stale |

## Entries

### CICFlowMeter

**classical-method** · by community (Python port) · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020-11 · maintained

- **What it does:** A flow feature extractor that turns captured packets into per-flow statistics used as input to machine-learning intrusion models.
- **Good at:** Produces standard flow features for training and testing detectors.
- **Weak at:** Produces features only; the detector and labelling must be supplied, and feature definitions differ by port.
- **What people say:** Users report build and setup trouble: a Gradle build fails because the jnetpcap 1.4.1 dependency cannot be found, and a Ubuntu beginner cannot run the Python cicflowmeter package. Others ask how to read the output CSV in real time, and one reports that a correlation matrix fails because text columns such as the flow ID are not numeric.
- **Links:** [Home](https://pypi.org/project/cicflowmeter/)
- **Discussion:** [1](https://stackoverflow.com/questions/61939324) · [2](https://stackoverflow.com/questions/75538820) · [3](https://stackoverflow.com/questions/73354125) · [4](https://stackoverflow.com/questions/71636025)

### CrowdSec Security Engine

**tool-app** · by CrowdSec · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020 · active

- **What it does:** A log-driven detection engine that applies scenario rules to logs and shares decisions through a community blocklist.
- **Good at:** Lightweight, log-based detection with community-sourced blocks.
- **Weak at:** Detects only what its log sources show, and community blocklists need trust decisions.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/crowdsecurity/crowdsec) · [Home](https://www.crowdsec.net)
- **Popularity:** 15,900 GitHub stars · licence on record: MIT

### Falco

**tool-app** · by Falco project (CNCF graduated, created by Sysdig) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2016 · active

- **What it does:** Kernel-level agent that checks Linux syscalls against rules and adds container and Kubernetes context.
- **Good at:** Runtime alerts for containers and hosts.
- **Weak at:** Linux only; rule noise needs tuning.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/falcosecurity/falco)
- **Popularity:** 9,644 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Falco is a cloud native runtime security tool for Linux operating systems.” “At its core, Falco is a kernel monitoring and detection agent that observes events, such as syscalls, based on custom rules.” [source](https://github.com/falcosecurity/falco)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is designed to detect and alert on abnormal behavior and potential security threats in real-time.” “The collected events can be analyzed off-host in SIEM or data lake systems.” [source](https://github.com/falcosecurity/falco)

### Maltrail

**tool-app** · by stamparm (community) · needs about 0.25 GB of memory (estimate) · runs on cpu · licence: MIT (engine); the static trails set has separate terms for commercial use · released 2014-12 · active

- **What it does:** A malicious traffic detector that matches domains, addresses and user agents against blocklists and simple heuristics.
- **Good at:** Easy to run on a small sensor with a web view of alerts.
- **Weak at:** Blocklist-driven, so it finds known indicators rather than new behaviour.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/stamparm/maltrail) · [Home](https://maltrail.github.io)
- **Popularity:** 8,677 GitHub stars · licence on record: MIT

### osquery

**tool-app** · by osquery project (Linux Foundation) · needs about 0.3 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 or GPL-2.0 · released 2014 · active

- **What it does:** A host instrumentation layer that exposes operating system state as SQL tables for queries and scheduled checks.
- **Good at:** Simple way to ask questions such as which processes listen on which ports.
- **Weak at:** Query results are a snapshot model, so short-lived activity can be missed without event tables.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/osquery/osquery) · [Home](https://osquery.io)
- **Popularity:** 23,821 GitHub stars

### Security Onion

**tool-app** · by Security Onion Solutions · memory need unknown · runs on cpu · licence: Elastic License 2.0 (source-available, not OSI open source) · released 2018-02 · active

- **What it does:** A packaged distribution that bundles Suricata, Zeek, Elastic components and dashboards for network security monitoring.
- **Good at:** One install gives sensors, storage and hunt dashboards together.
- **Weak at:** Heavy for a single small machine; the licence limits offering it as a managed service.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Security-Onion-Solutions/securityonion) · [Home](https://www.securityonion.net)
- **Popularity:** 5,024 GitHub stars

### Snort 3

**tool-app** · by Cisco Talos · memory need unknown · runs on cpu · licence: GPL-2.0 · released 2014-12 · maintained

- **What it does:** A signature-based intrusion detection and prevention engine with a rule language and multi-threaded inspection.
- **Good at:** Widely used rule format and a mature detection engine.
- **Weak at:** Rule updates from the paid vendor feed are the best quality source; community rules need curation.
- **What people say:** Users ask what the R flag in a PCRE rule option means, since it is not a standard PCRE modifier. One beginner reports the error 'Could not find requested DAQ module: pcap' when testing the default configuration on Ubuntu 20.04, which was not fixed by installing tcpdump.
- **Links:** [Repo](https://github.com/snort3/snort3) · [Home](https://www.snort.org)
- **Discussion:** [1](https://stackoverflow.com/questions/57746710) · [2](https://stackoverflow.com/questions/66014641)
- **Popularity:** 3,495 GitHub stars

### Suricata

**tool-app** · by OISF · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 2010-07 · active

- **What it does:** Network intrusion detection and prevention engine using signature rules and protocol logging.
- **Good at:** Inspecting traffic with large community rule sets.
- **Weak at:** Needs rule tuning; encrypted traffic limits visibility.
- **Links:** [Repo](https://github.com/OISF/suricata)
- **Popularity:** 6,965 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9035225) · [2](https://news.ycombinator.com/item?id=9055050) · [3](https://news.ycombinator.com/item?id=9033834)

### Tetragon

**tool-app** · by Cilium project · memory need unknown · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** An eBPF observability and enforcement agent that applies policy in the kernel to filter events and block selected actions.
- **Good at:** Low overhead because filters run in the kernel, with Kubernetes-aware policies.
- **Weak at:** Kernel and cluster requirements are strict; most value is in Kubernetes-style deployments.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/cilium/tetragon) · [Home](https://tetragon.io)

### Tracee

**tool-app** · by Aqua Security · memory need unknown · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** A runtime security and forensics tool that traces system calls and other events with eBPF and matches them to behavioural signatures.
- **Good at:** Good for container and process behaviour, with signature-based rules.
- **Weak at:** Needs a reasonably recent Linux kernel, and rule coverage is narrower than Falco's ecosystem.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/aquasecurity/tracee) · [Home](https://aquasecurity.github.io/tracee/)

### Wazuh

**tool-app** · by Wazuh Inc. · needs about 4 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 for most code; engine under AGPL-3.0 or later; some libraries dual-licensed · released 2015 · active

- **What it does:** A host and log monitoring platform with intrusion-detection rules, file integrity checks and a dashboard.
- **Good at:** Combines host sensors, log analysis and rule-based alerts in one stack.
- **Weak at:** Several components and licences to track; the indexer and dashboard need sizable memory.
- **What people say:** One thread reports that the docker-compose file fails under Podman with a 'Link is not supported' error when bringing up the dashboard service.
- **Links:** [Repo](https://github.com/wazuh/wazuh) · [Home](https://wazuh.com)
- **Discussion:** [1](https://stackoverflow.com/questions/73359035)
- **Popularity:** 18,041 GitHub stars

### Zeek

**tool-app** · by Zeek project · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD (per the project repository) · released 1990s (as Bro) · active

- **What it does:** A network analysis framework that turns traffic into structured logs and runs scripts for detection and investigation.
- **Good at:** Rich protocol logs that support hunting even when no signature fires.
- **Weak at:** Writing detection logic needs its own scripting language and is not a turnkey alert engine.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/zeek/zeek) · [Home](https://zeek.org)
- **Popularity:** 8,317 GitHub stars

### Kitsune (Kitsune-py, KitNET)

**neural-model** · by Yisroel Mirsky et al. · ensemble of tiny autoencoders params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT (per the Kitsune-py repository); the PyPI package kitsune lists GPL-3.0 · released 2018-07 · stale

- **What it does:** An ensemble of small autoencoders that scores network packets for novelty without labelled attacks.
- **Good at:** Runs on a CPU and needs no attack labels for training.
- **Weak at:** Dated evaluation data and high false alarms on modern traffic; treat as a research baseline.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ymirsky/Kitsune-py) · [Home](https://pypi.org/project/kitsune/)
- **Popularity:** 403 GitHub stars · licence on record: MIT

## Where to watch

- <https://suricata.io/news/>
- <https://zeek.org>
- <https://falco.org/blog/>
- <https://crowdsec.net/blog>
- falco.org
- suricata.io
