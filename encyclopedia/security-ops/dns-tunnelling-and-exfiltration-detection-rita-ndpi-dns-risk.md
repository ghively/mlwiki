# DNS tunnelling and exfiltration detection (RITA, nDPI DNS risk)

*Family: [Security & ops](README.md) · 10 entries · maturity: mature · researched 2026-12-02*

Flags DNS traffic that smuggles data or command-and-control, using query volume, label length, entropy, record types and timing.

**Uses:** Finding C2 and exfiltration over DNS; Hunting from Zeek dns.log; Router or resolver-level protection; Red-team test traffic generation

## State of play

In practice detection is statistical or heuristic: count distinct subdomains per parent domain, look for long or high-entropy labels, odd record types, large or fragmented UDP replies and regular polling. RITA v5 (now built around a new codebase, with the older MongoDB-based version archived) is the best known open analytic, and nDPI raises flow risks for suspicious DNS traffic. Academic papers add small CNNs, xLSTM and sequence models, but few come with packaged code. Most GitHub projects tagged for DNS tunnelling detection are small student or thesis repos.

## What's still missing

No maintained, pre-trained open DNS tunnelling classifier; the Hugging Face Hub search for dns and tunnel returned nothing relevant. Web search was exhausted, so Zeek DNS packages and Suricata DNS rules were not verified.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [DNS-HyXNet (paper)](#dns-hyxnet-paper) | neural-model | ? | ? | cpu | unknown | active |
| [nDPI DNS flow risks](#ndpi-dns-flow-risks) | library | 0.1 GB | ≤16 GB | cpu, mcu | LGPL-3.0 historically; release 6.0 notes mention updated terms for for-profit versus not-for-profit use | active |
| [panoptes](#panoptes) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [RITA](#rita) | tool-app | 8 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [deep-lookup](#deep-lookup) | neural-model | 1 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [dnscat2](#dnscat2) | tool-app | 50 MB | ≤16 GB | cpu | BSD-3-Clause | stale |
| [dnstun](#dnstun) | library | 0.5 GB | ≤16 GB | cpu | not shown | stale |
| [DTW-based DNS exfiltration detection](#dtw-based-dns-exfiltration-detection) | classical-method | 0.5 GB | ≤16 GB | cpu | not shown | stale |
| [netrack dnscnn](#netrack-dnscnn) | neural-model | 0.5 GB | ≤16 GB | cpu | not shown | stale |
| [RITA legacy](#rita-legacy) | tool-app | 8 GB | ≤16 GB | cpu | GPL-3.0 | superseded |

## Entries

### DNS-HyXNet (paper)

**neural-model** · by academic · small xLSTM params · memory need unknown · runs on cpu · licence: unknown · released 2025-12 · active

- **What it does:** Lightweight xLSTM sequence model that detects DNS tunnels from packet sequences without building graphs.
- **Good at:** Paper claims low latency and deployability.
- **Weak at:** The research did not find a repository link; research only.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2512.09565)

### nDPI DNS flow risks

**library** · by ntop · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu · licence: LGPL-3.0 historically; release 6.0 notes mention updated terms for for-profit versus not-for-profit use · released 2011 · active

- **What it does:** Raises DNS flow risks for suspicious traffic (obsolete record types, very long host names), DGA-looking names, malformed packets, UDP packets over 512 bytes, fragmented DNS, invalid characters, punycode and hostnames never resolved through DNS. There is no risk literally named tunnelling or exfiltration.
- **Good at:** Cheap inline checks next to protocol detection.
- **Weak at:** Hints rather than verdicts (the docs say DGA is a possibility from the name only); no volume-per-domain analysis.
- **What people say:** Open nDPI issues include a DNS dissector bug on CNAME and an mDNS metadata request.
- **Links:** [Repo](https://github.com/ntop/nDPI)
- **Discussion:** [1](https://github.com/ntop/nDPI/issues/2575)
- **Popularity:** 4,686 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://github.com/ntop/nDPI/pull/1028) · [2](https://github.com/ntop/nDPI/issues/223)

### panoptes

**tool-app** · by njuj (community) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026 · active

- **What it does:** Zero-dependency Python tool that shows each DNS lookup, TLS handshake and outbound connection with the process behind it, and flags DNS exfiltration (long hex, base32 or base64 labels, high entropy, many encoded subdomains), DGA, beacons and default RAT certificates. It can also sinkhole names and analyse pcap or Zeek logs.
- **Good at:** Easy to read heuristics; works on pcaps anywhere Python runs.
- **Weak at:** Live watch mode is Windows only; dictionary-word DGAs are not caught; author says results are leads, not verdicts.
- **Research note (no link, unverified):** Small project (42 stars).
- **Links:** [Repo](https://github.com/njuj/panoptes)
- **Popularity:** 42 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=5274138) · [2](https://news.ycombinator.com/item?id=47874919) · [3](https://news.ycombinator.com/item?id=46451934) · [4](https://news.ycombinator.com/item?id=43505822) · [5](https://news.ycombinator.com/item?id=32906632) · [6](https://news.ycombinator.com/item?id=32904015)

### RITA

**tool-app** · by Active Countermeasures (sponsored by BHIS) · needs about 8 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2017 · active

- **What it does:** Analyses Zeek logs for command-and-control signs: beaconing, long connections, DNS tunnelling and threat-intel matches, with a terminal UI and CSV output. Stable release seen is v5.1.2 (v5.1.3 pre-release).
- **Good at:** Free hunting over existing Zeek logs; rolling imports for ongoing data.
- **Weak at:** Needs Docker plus Zeek installed separately and Rocky, RHEL 9 or Ubuntu 22.04 or 24.04 on amd64; the release notes read do not describe the DNS tunnelling method.
- **Research note (no link, unverified):** 684 stars on the rewritten repo and 2.5k on the archived legacy one, suggesting wide use of the original tool.
- **Links:** [Repo](https://github.com/activecm/rita)
- **Popularity:** 684 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “RITA is an open source framework for network traffic analysis.” [source](https://github.com/activecm/rita)
- **Discussions that name it:** [1](https://github.com/activecm/rita/issues/13)

### deep-lookup

**neural-model** · by ybubnov (community) · small TensorFlow models (HDF5) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020 · stale

- **What it does:** A DNS resolver wrapper that checks each name with a trained network and answers NXDOMAIN for names that look generated or tunnelled, with models trained through a TFX pipeline and a DGTA-BENCH dataset.
- **Good at:** Shows a working inline resolver pattern.
- **Weak at:** Last tagged update shown is January 2022; TensorFlow stack.
- **Research note (no link, unverified):** 20 stars; used mostly as an example.
- **Links:** [Repo](https://github.com/ybubnov/deep-lookup)
- **Popularity:** 20 GitHub stars · licence on record: Apache-2.0

### dnscat2

**tool-app** · by iagox86 (Ron Bowes) · needs about 50 MB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2015 · stale

- **What it does:** Open DNS tunnelling C2 tool (C client, Ruby server); useful as a test-traffic generator for detectors, since it uses TXT, CNAME and MX queries with long hex labels.
- **Good at:** Realistic test traffic for tuning detection.
- **Weak at:** It is an attack tool, not a detector; unclear maintenance.
- **Research note (no link, unverified):** 4k stars; 87 open issues.
- **Links:** [Repo](https://github.com/iagox86/dnscat2)
- **Popularity:** 3,993 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46527650) · [2](https://github.com/iagox86/dnscat2/issues/8) · [3](https://github.com/iagox86/dnscat2/issues/94)

### dnstun

**library** · by netrack (community) · small model params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: not shown · released 2020 · stale

- **What it does:** CoreDNS plugin for detecting DNS tunnelling inline.
- **Good at:** Runs inside an existing resolver.
- **Weak at:** Last updated March 2020; 5 stars.
- **Research note (no link, unverified):** Barely discussed.
- **Links:** [Repo](https://github.com/netrack/dnstun)
- **Popularity:** 5 GitHub stars · licence on record: MIT

### DTW-based DNS exfiltration detection

**classical-method** · by EMCL research ITSec lab · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: not shown · released 2024 · stale

- **What it does:** Uses dynamic time warping on DNS timing sequences to find tunnelling and exfiltration, accompanying a CSNet 2024 paper.
- **Good at:** No training data needed.
- **Weak at:** 2 stars; academic code.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/EMCL-Research-ITSecLab/csnet24-dtw-dns-exfiltration)
- **Popularity:** 2 GitHub stars

### netrack dnscnn

**neural-model** · by netrack (community) · small CNN params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: not shown · released 2021 · stale

- **What it does:** Convolutional network for detecting DNS tunnelling from query names.
- **Good at:** Lexical detection with a small model.
- **Weak at:** Little documentation; last updated March 2021.
- **Research note (no link, unverified):** Zero stars on the topic listing.
- **Links:** [Repo](https://github.com/netrack/dnscnn)
- **Popularity:** licence on record: MIT

### RITA legacy

**tool-app** · by Active Countermeasures · needs about 8 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2017 · superseded

- **What it does:** Original Go and MongoDB version of RITA; the show-exploded-dns command surfaces DNS-based covert channels.
- **Good at:** Mature, widely documented workflows.
- **Weak at:** Archived and unmaintained; MongoDB dependency.
- **Research note (no link, unverified):** The repo has 2.5k stars and a notice that it was rewritten and moved to the new repository.
- **Links:** [Repo](https://github.com/activecm/rita-legacy)
- **Popularity:** 2,508 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/activecm/rita-legacy/pull/654) · [2](https://github.com/activecm/rita-legacy/pull/604) · [3](https://github.com/activecm/rita-legacy/pull/76)

## Where to watch

- github.com/activecm
- Zeek dns.log packages
- arXiv cs.CR DNS tunnelling
- r/netsec
