# Network and runtime intrusion detection

*Family: [Security & ops](README.md) · 2 entries · maturity: mature · researched 2026-12-02*

Watches network traffic or kernel events and raises alerts when they match rules or look abnormal.

**Uses:** monitor a home or server network; detect odd container behaviour

## State of play

Rule-driven engines are the working standard: Suricata for network traffic and Falco for Linux syscalls and containers. Both run on modest hardware. Neural anomaly models exist but were not verified in this pass.

## What's still missing

No verified small learned anomaly model.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Falco](#falco) | tool-app | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Suricata](#suricata) | tool-app | 2 GB | ≤16 GB | cpu | GPL-2.0 | active |

## Entries

### Falco

**tool-app** · by Falco project (CNCF graduated, created by Sysdig) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** Kernel-level agent that checks Linux syscalls against rules and adds container and Kubernetes context.
- **Good at:** Runtime alerts for containers and hosts.
- **Weak at:** Linux only; rule noise needs tuning.
- **Research note (no link, unverified):** Not read from threads in this pass.
- **Links:** [Repo](https://github.com/falcosecurity/falco)
- **Popularity:** 9,644 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Falco is a cloud native runtime security tool for Linux operating systems.” “At its core, Falco is a kernel monitoring and detection agent that observes events, such as syscalls, based on custom rules.” [source](https://github.com/falcosecurity/falco)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is designed to detect and alert on abnormal behavior and potential security threats in real-time.” “The collected events can be analyzed off-host in SIEM or data lake systems.” [source](https://github.com/falcosecurity/falco)

### Suricata

**tool-app** · by OISF · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released unknown · active

- **What it does:** Network intrusion detection and prevention engine using signature rules and protocol logging.
- **Good at:** Inspecting traffic with large community rule sets.
- **Weak at:** Needs rule tuning; encrypted traffic limits visibility.
- **Research note (no link, unverified):** Not read from threads in this pass.
- **Links:** [Repo](https://github.com/OISF/suricata)
- **Popularity:** 6,965 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9035225) · [2](https://news.ycombinator.com/item?id=9055050) · [3](https://news.ycombinator.com/item?id=9033834)

## Where to watch

- falco.org
- suricata.io
