# Host intrusion detection and file integrity monitoring (Wazuh, OSSEC, fail2ban, OpenSnitch)

*Family: [Security & ops](README.md) · 10 entries · maturity: mature · researched 2026-12-02*

Watches a machine's logs, files, processes and outbound connections for tampering or abuse and raises alerts or blocks offenders, mostly with rules rather than learned models.

**Uses:** Detecting changed system files; Banning IPs after repeated failed logins; Seeing which app is making an unexpected outbound connection; Hardening audits and compliance checks

## State of play

The tools are rule engines, log regexes and hash databases, not neural models, and they run in well under a gigabyte on the host. Wazuh (a fork of OSSEC) is the dominant open platform with FIM, rootcheck, configuration assessment, vulnerability detection and active response, and has a large manager and indexer stack; OSSEC itself is still maintained at v4.5. fail2ban remains the standard log-driven blocker, with CrowdSec as a Go competitor that shares a community blocklist. OpenSnitch brings Little-Snitch-style outbound prompts to Linux with eBPF process tracking. Small local LLMs for alert triage are beginning to appear on top of Wazuh but are experimental.

## What's still missing

Almost no learned, open host-intrusion models exist; the useful tools are rules and hashes. Local-LLM triage on top of Wazuh is only experimental. Web search was exhausted, so Samhain, auditd and rkhunter were not verified.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AIDE](#aide) | tool-app | 0.1 GB | ≤16 GB | cpu | GPL-2.0 | maintained |
| [CrowdSec Security Engine](#crowdsec-security-engine) | tool-app | 0.3 GB | ≤16 GB | cpu, phone | MIT | active |
| [Elkeid](#elkeid) | tool-app | 2 GB | ≤16 GB | cpu | driver GPL-2.0; agent, RASP and server Apache-2.0; console and HUB under a custom Elkeid licence | maintained |
| [fail2ban](#fail2ban) | tool-app | 0.1 GB | ≤16 GB | cpu, phone | GPL-2.0 or later | active |
| [kezekshi-l1 (local Wazuh alert triage)](#kezekshi-l1-local-wazuh-alert-triage) | neural-model | 8 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [Lynis](#lynis) | tool-app | 50 MB | ≤16 GB | cpu | GPL-3.0 | active |
| [OpenSnitch](#opensnitch) | tool-app | 0.2 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [osquery](#osquery) | tool-app | 0.3 GB | ≤16 GB | cpu, apple | Apache-2.0 or GPL-2.0 | active |
| [OSSEC](#ossec) | tool-app | 0.5 GB | ≤16 GB | cpu | GPL-2.0 | maintained |
| [Wazuh](#wazuh) | tool-app | 4 GB | ≤16 GB | cpu | GPL-2.0 for most code; engine under AGPL-3.0 or later; some libraries dual-licensed | active |

## Entries

### AIDE

**tool-app** · by AIDE project · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 1999 · maintained

- **What it does:** File integrity checker that stores hashes and attributes (permissions, ownership, size, timestamps) and reports differences; README calls it a simple free Tripwire alternative.
- **Good at:** Small and predictable; runs from cron.
- **Weak at:** No real-time alerts or UI; database management is manual.
- **Research note (no link, unverified):** Long-standing default FIM on Linux distributions; 774 stars.
- **Links:** [Repo](https://github.com/aide/aide)
- **Popularity:** 774 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://github.com/aide/aide/issues/182) · [2](https://github.com/aide/aide/issues/229) · [3](https://github.com/aide/aide/issues/124)

### CrowdSec Security Engine

**tool-app** · by CrowdSec · needs about 0.3 GB of memory (estimate) · runs on cpu, phone · licence: MIT · released 2020 · active

- **What it does:** Go engine that parses logs with scenarios, issues decisions through bouncers (firewall, reverse proxy, CDN) and offers a shared community blocklist; v1.8.2 added WAF rate limiting.
- **Good at:** Single binary, Windows and macOS support, faster log processing than a Python parser according to the vendor, shared reputation list.
- **Weak at:** Third-party sharing worries some users; a 2026 source-code exposure incident was reported on HN.
- **What people say:** On HN some wanted to avoid communication with a third party and feared blocklist poisoning; others liked the single Go binary. A later HN thread covered a source-code leak statement.
- **Links:** [Repo](https://github.com/crowdsecurity/crowdsec)
- **Discussion:** [1](https://news.ycombinator.com/item?id=24826792)
- **Popularity:** 15,900 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “It detects bad behaviors by analyzing log sources and HTTP requests, and allows active remediation thanks to the Remediation Components.” “Crowdsec is designed for modern infrastructures, with its "*Detect Here, Remedy There*" approach, letting you analyze logs coming from several sources in one place and block threats at various levels (applicative, system, infrastructural) of your stack.” [source](https://github.com/crowdsecurity/crowdsec)
- **Discussions that name it:** [1](https://github.com/crowdsecurity/crowdsec/issues/4464) · [2](https://github.com/crowdsecurity/crowdsec/issues/4160)

### Elkeid

**tool-app** · by ByteDance · needs about 2 GB of memory (estimate) · runs on cpu · licence: driver GPL-2.0; agent, RASP and server Apache-2.0; console and HUB under a custom Elkeid licence · released 2021 · maintained

- **What it does:** Cloud workload protection platform with a Linux kernel-level agent and driver, runtime application self-protection probes for Python, Go, JVM, Node and PHP, and Kubernetes audit analysis.
- **Good at:** Kernel-level host telemetry and RASP in one open stack.
- **Weak at:** Community edition has fewer detections than the enterprise edition (several features are limited or enterprise-only); mixed licences.
- **Research note (no link, unverified):** 2.7k stars.
- **Links:** [Repo](https://github.com/bytedance/Elkeid)
- **Popularity:** 2,707 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Elkeid not only has the traditional HIDS (Host Intrusion Detection System) ability for host layer intrusion detection and malicious file identification, but also can well identify malicious behaviors in containers.” [source](https://github.com/bytedance/Elkeid)
- **Discussions that name it:** [1](https://github.com/bytedance/Elkeid/issues/535) · [2](https://github.com/bytedance/Elkeid/issues/343) · [3](https://github.com/bytedance/Elkeid/issues/229) · [4](https://github.com/bytedance/Elkeid/issues/124) · [5](https://github.com/bytedance/Elkeid/issues/392)

### fail2ban

**tool-app** · by fail2ban project · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: GPL-2.0 or later · released 2004 · active

- **What it does:** Python daemon that scans log files for repeated failures and bans the source IP by updating firewall rules for a set time.
- **Good at:** Reduces SSH and web brute-force noise on small servers; configurable jails for almost any log.
- **Weak at:** Python log parsing costs CPU on busy hosts; misconfiguration can lock you out; weak on IPv6 according to a commenter; no shared intelligence.
- **What people say:** HN commenters call it a godsend on small servers, but several say key-only SSH makes it unnecessary and one needed an emergency shell after banning their own IP.
- **Links:** [Repo](https://github.com/fail2ban/fail2ban)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37795100)
- **Popularity:** 19,166 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9943493) · [2](https://news.ycombinator.com/item?id=9944186) · [3](https://news.ycombinator.com/item?id=9945269)

### kezekshi-l1 (local Wazuh alert triage)

**neural-model** · by oleg-vdv (community) · Gemma 4 E2B fine-tune (count not stated) params · needs about 8 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026 · active

- **What it does:** Deterministic noise filter plus a LoRA-fine-tuned Gemma 4 E2B (GGUF Q8_0, about 4.9 GB) that writes verdict cards for Wazuh alerts, run through Ollama on a laptop with 8 GB VRAM.
- **Good at:** Keeps alert data local and cuts noise (about 98 percent of a lab alert stream closed deterministically).
- **Weak at:** Author says recall on real attacks is unmeasured, sample sizes are small, training data is unpublished, and it is not validated as an autonomous escalation decider.
- **What people say:** Posted as a Show HN with 2 points; the author is candid about its limits.
- **Links:** [Repo](https://github.com/oleg-vdv/kezekshi-l1)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50391894)
- **Popularity:** 1 GitHub stars · licence on record: Apache-2.0

### Lynis

**tool-app** · by CISOfy · needs about 50 MB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2007 · active

- **What it does:** Agentless local security auditor that checks defences, configuration issues and vulnerable packages and compares against standards such as ISO 27001, PCI DSS and HIPAA; commercial enterprise edition also exists.
- **Good at:** One shell script, no install needed; useful hardening hints.
- **Weak at:** Point-in-time audit rather than monitoring.
- **Research note (no link, unverified):** 16.9k stars.
- **Links:** [Repo](https://github.com/CISOfy/lynis)
- **Popularity:** 16,868 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Lynis is a security auditing tool for systems based on UNIX like Linux, macOS, BSD, and others.” “It performs an in-depth security scan and runs on the system itself.” [source](https://github.com/CISOfy/lynis)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Lynis was commonly used by system administrators and auditors to assess the security defenses of their systems.” [source](https://github.com/CISOfy/lynis)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9449193) · [2](https://github.com/CISOfy/lynis/issues/264) · [3](https://github.com/CISOfy/lynis/issues/1342) · [4](https://github.com/CISOfy/lynis/issues/1338)

### OpenSnitch

**tool-app** · by evilsocket and community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2017 · active

- **What it does:** Linux interactive application firewall: a daemon with optional eBPF process tracking, a GUI that asks you to allow or deny each outbound connection, nftables system rules and domain blocklists.
- **Good at:** Makes unexpected outbound connections visible; rules can use wildcards and expire.
- **Weak at:** Prompt fatigue in the first days; eBPF module compatibility on custom kernels; GUI crashes and tray problems on Plasma 6 Wayland; allowing generic tools such as curl can be abused.
- **What people say:** HN users say rules are mostly pre-configured and prompts settle down, but one wrote that they want to work, not manage their workstation. Open issues cover eBPF on hardened kernels, a large memory leak and GUI crashes.
- **Links:** [Repo](https://github.com/evilsocket/opensnitch) · [Home](https://www.opensnitch.io)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41209688) · [2](https://github.com/evilsocket/opensnitch/issues/774) · [3](https://github.com/evilsocket/opensnitch/issues/1690)
- **Popularity:** 14,365 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenSnitch is a GNU/Linux application firewall.” [source](https://github.com/evilsocket/opensnitch)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50416803) · [2](https://news.ycombinator.com/item?id=50308808) · [3](https://news.ycombinator.com/item?id=50035232) · [4](https://github.com/evilsocket/opensnitch/issues/454) · [5](https://github.com/evilsocket/opensnitch/issues/647) · [6](https://github.com/evilsocket/opensnitch/issues/413)

### osquery

**tool-app** · by osquery project (Linux Foundation) · needs about 0.3 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 or GPL-2.0 · released 2014 · active

- **What it does:** Exposes the operating system as SQL tables for scheduled queries and monitoring on Linux, macOS and Windows.
- **Good at:** Flexible endpoint visibility with a common query language.
- **Weak at:** FIM and rules need fleet tooling around it (the project does not endorse specific managers).
- **Research note (no link, unverified):** 23.8k stars.
- **Links:** [Repo](https://github.com/osquery/osquery)
- **Popularity:** 23,821 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9755455) · [2](https://news.ycombinator.com/item?id=9753738) · [3](https://news.ycombinator.com/item?id=9514980) · [4](https://github.com/osquery/osquery/pull/2181)

### OSSEC

**tool-app** · by OSSEC project · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 2004 · maintained

- **What it does:** Original open HIDS with log analysis, FIM, policy monitoring, rootkit detection, real-time alerting and active response; current version listed as 4.5.0.
- **Good at:** Lightweight and simple compared with Wazuh; good fit for a handful of servers.
- **Weak at:** No built-in dashboard comparable to Wazuh; a Wazuh fork has most of the development momentum.
- **What people say:** In the Wazuh thread commenters described OSSEC as largely abandoned, though the repo still shows commits and CI.
- **Links:** [Repo](https://github.com/ossec/ossec-hids)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41967127)
- **Popularity:** 5,076 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=957723) · [2](https://news.ycombinator.com/item?id=957542) · [3](https://github.com/ossec/ossec-hids/issues/1145) · [4](https://github.com/ossec/ossec-hids/issues/1663) · [5](https://github.com/ossec/ossec-hids/issues/2020)

### Wazuh

**tool-app** · by Wazuh Inc. · needs about 4 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 for most code; engine under AGPL-3.0 or later; some libraries dual-licensed · released 2015 · active

- **What it does:** Agent plus manager plus indexer platform covering FIM, malware and rootkit checks, configuration assessment, vulnerability detection, log analysis and active response. Latest stable release seen is v4.14.11 (25 Nov) with a v4.14.12 release candidate on 2 Dec.
- **Good at:** A free SIEM and HIDS with FIM and active response in one package; frequent releases; huge rule and decoder set.
- **Weak at:** Heavy server stack; upgrades and index problems frustrate some admins; mandatory agent is a deal-breaker for others; needs rule tuning.
- **What people say:** In a 59-comment HN thread some said things constantly break and they rebuild rather than upgrade, others reported about two hours a month on the Docker setup; praise went to FIM, active response and its value as a free SIEM, and critics called the EDR half-baked and the Docker image stale.
- **Links:** [Repo](https://github.com/wazuh/wazuh) · [Home](https://wazuh.com/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41967127)
- **Popularity:** 18,041 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Wazuh is a free and open source platform used for threat prevention, detection, and response.” “Wazuh solution consists of an endpoint security agent, deployed to the monitored systems, and a management server, which collects and analyzes data gathered by the agents.” “Wazuh agents read operating system and application logs, and securely forward them to a central manager for rule-based analysis and storage.” [source](https://github.com/wazuh/wazuh)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Wazuh agents scan the monitored systems looking for malware, rootkits and suspicious anomalies.” “Wazuh monitors the file system, identifying changes in content, permissions, ownership, and attributes of files that you need to keep an eye on.” “Wazuh agents pull software inventory data and send this information to the server, where it is correlated with continuously updated CVE (Common Vulnerabilities and Exposure) databases, in order to identify well-known vulnerable software.” [source](https://github.com/wazuh/wazuh)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50663336) · [2](https://news.ycombinator.com/item?id=50662655) · [3](https://news.ycombinator.com/item?id=50397091)

## Where to watch

- github.com/wazuh
- r/Wazuh, r/homelab, r/selfhosted
- github.com/evilsocket/opensnitch
- crowdsec hub
