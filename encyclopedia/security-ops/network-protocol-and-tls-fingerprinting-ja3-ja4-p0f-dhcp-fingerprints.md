# Network protocol and TLS fingerprinting (JA3/JA4+, p0f, DHCP fingerprints)

*Family: [Security & ops](README.md) · 8 entries · maturity: mature · researched 2026-12-02*

Reduces the visible handshake or packet quirks of a client or server (TLS hello, TCP options, DHCP options) to a short signature that identifies the software, OS or device behind a connection.

**Uses:** Bot and scraper detection at a reverse proxy; Flagging malware C2 with known client fingerprints; Identifying device types on a LAN via DHCP; Passive OS detection without scanning

## State of play

JA3 (an MD5 over the TLS ClientHello) became the default but was weakened in 2023 when Chromium began randomising extension order; Salesforce archived the repo in May 2025. JA4 from FoxIO fixes that by sorting extensions and ciphers, and the base JA4 is BSD-3 licensed while the wider JA4+ family (JA4S, JA4H, JA4T, JA4X and others) is under the FoxIO License 1.1, which permits internal and academic use but needs an OEM licence to monetise. Cisco's Mercury carries the maintained lineage of the older Joy project. Passive OS fingerprinting still leans on p0f, which is old and in beta, and DHCP fingerprint knowledge is held mostly in Akamai's Fingerbank database. The adversary side is active, with Chrome-impersonating HTTP clients that copy JA3, JA4 and JA4_R.

## What's still missing

No fully open, community-curated JA4+ and DHCP fingerprint database under a permissive licence; JA4+ licence split blocks some open-source use. Web search was exhausted, so Wireshark, Suricata and ja4db details were not verified.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Cisco Mercury](#cisco-mercury) | tool-app | 0.2 GB | ≤16 GB | cpu, apple | see COPYING and LICENSE in the repo (not stated on the README page) | active |
| [Fingerbank](#fingerbank) | tool-app | ? | ? | cpu | service with API; a free-access tier exists under a fair-usage policy (details not confirmed here); not clearly open source | active |
| [httpmorph](#httpmorph) | library | 0.1 GB | ≤16 GB | cpu | see repo | active |
| [JA4 and JA4+](#ja4-and-ja4) | classical-method | 50 MB | ≤16 GB | cpu | JA4 (TLS client): BSD-3-Clause; other JA4+ fingerprints: FoxIO License 1.1, patent-pending, monetisation needs an OEM licence | active |
| [nDPI TLS and fingerprint risks](#ndpi-tls-and-fingerprint-risks) | library | 0.1 GB | ≤16 GB | cpu | LGPL-3.0 historically; release 6.0 notes mention updated terms for for-profit versus not-for-profit use | active |
| [JA3 and JA3S](#ja3-and-ja3s) | classical-method | 50 MB | ≤16 GB | cpu | BSD-3-Clause | superseded |
| [Joy](#joy) | tool-app | 0.2 GB | ≤16 GB | cpu | BSD | superseded |
| [p0f v3](#p0f-v3) | classical-method | 50 MB | ≤16 GB | cpu | not stated on the unofficial git mirror | stale |

## Entries

### Cisco Mercury

**tool-app** · by Cisco · needs about 0.2 GB of memory (estimate) · runs on cpu, apple · licence: see COPYING and LICENSE in the repo (not stated on the README page) · released 2019 · active

- **What it does:** Network metadata capture that outputs JSON or PCAP with fingerprints for TLS, DTLS, SSH, HTTP, TCP and QUIC; ships as a standalone binary and as a Python package (pmercury).
- **Good at:** Throughput (README says it scales to 40 Gbps on server hardware); fingerprints for many protocols; Joy points to it as the maintained successor.
- **Weak at:** README calls it beta; macOS and Apple Silicon support is experimental and single-threaded.
- **Research note (no link, unverified):** Referenced in the archived Joy repo as the place new fingerprinting work happens; I found no forum threads.
- **Links:** [Repo](https://github.com/cisco/mercury)
- **Popularity:** 524 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “This package contains two programs for fingerprinting network traffic and capturing and analyzing packet metadata: mercury, a standalone application for Linux and macOS, and pmercury, a portable python application.” “Mercury reads network packets, identifies metadata of interest, and writes out the metadata in JSON format.” “Mercury can scale up to high data rates (40Gbps on server-class hardware); it uses zero-copy ring buffers to acquire packets, and packets are processed by independent worker threads.” [source](https://github.com/cisco/mercury)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=36950708) · [2](https://github.com/cisco/mercury/issues/13) · [3](https://github.com/cisco/mercury/issues/11)

### Fingerbank

**tool-app** · by Akamai · memory need unknown · runs on cpu · licence: service with API; a free-access tier exists under a fair-usage policy (details not confirmed here); not clearly open source · released 2013 · active

- **What it does:** Device profiling database and API (DHCP fingerprints plus other network and web signals) that returns device types; Akamai says it holds over 6 million fingerprints covering 110 thousand devices.
- **Good at:** The largest shared DHCP and device fingerprint corpus; integrated by NAC products.
- **Weak at:** Cloud API model, so a pure local install is unclear; the public GitHub organisation shows only an old JavaScript client.
- **Research note (no link, unverified):** I found no forum threads; treat it as a lookup service rather than a model you run.
- **Links:** [Repo](https://github.com/fingerbank) · [Home](https://fingerbank.org/)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=36950708)

### httpmorph

**library** · by arman-bd (community) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: see repo · released 2025-11 · active

- **What it does:** HTTP client that mimics Chrome 142 so its JA3N, JA4 and JA4_R fingerprints match a real browser; the adversary view of what fingerprint defences must handle.
- **Good at:** Passing Cloudflare-protected sites in its author's tests.
- **Weak at:** Needs updating with every Chrome major; author calls it a learning project and says much of it was LLM-assisted.
- **What people say:** On Hacker News a commenter noted that similar tools like curl-impersonate are rarely updated, and the author said they will track Chrome majors because their own work depends on it.
- **Links:** [Repo](https://github.com/arman-bd/httpmorph)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45857312)
- **Popularity:** 157 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A Python HTTP client focused on mimicking browser fingerprints.” [source](https://github.com/arman-bd/httpmorph)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47523183) · [2](https://github.com/arman-bd/httpmorph/issues/7)

### JA4 and JA4+

**classical-method** · by FoxIO · needs about 50 MB of memory (estimate) · runs on cpu · licence: JA4 (TLS client): BSD-3-Clause; other JA4+ fingerprints: FoxIO License 1.1, patent-pending, monetisation needs an OEM licence · released 2023-09 · active

- **What it does:** Readable fingerprint family: JA4 (TLS client, QUIC-aware), JA4S, JA4H (HTTP), JA4L (latency), JA4X (certificate), JA4SSH, JA4T and JA4TS (TCP), JA4D (DHCP) and others, with a Wireshark plugin and Zeek package. Third-party support includes Arkime, NGINX, F5 and Cloudflare (JA4 only).
- **Good at:** Resistant to extension randomisation because it sorts values; a broad set of protocol layers; wide vendor support.
- **Weak at:** Mixed licence confuses adopters; fingerprints still shift roughly yearly with TLS library updates; collisions exist.
- **What people say:** Open issues show Zeek integration is the main pain (no JA4 fields in logs, empty ALPN bug), a request for licence clarification is the most active thread, someone reported SoftEther VPN overlapping a default nginx JA4S, and the downloadable database contained invalid entries.
- **Links:** [Repo](https://github.com/FoxIO-LLC/ja4)
- **Discussion:** [1](https://github.com/FoxIO-LLC/ja4/issues/311) · [2](https://github.com/FoxIO-LLC/ja4/issues/272) · [3](https://github.com/FoxIO-LLC/ja4/issues/93) · [4](https://github.com/FoxIO-LLC/ja4/issues/286)
- **Popularity:** 2,194 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49507478) · [2](https://github.com/FoxIO-LLC/ja4/issues/86) · [3](https://github.com/FoxIO-LLC/ja4/issues/52)

### nDPI TLS and fingerprint risks

**library** · by ntop · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 historically; release 6.0 notes mention updated terms for for-profit versus not-for-profit use · released 2011 · active

- **What it does:** Flags TLS oddities as flow risks (self-signed, expired or mismatched certificate, obsolete version, weak cipher, missing SNI, suspicious extension, ALPN and SNI mismatch) and a MALICIOUS_FINGERPRINT risk, with configurable nDPI fingerprints.
- **Good at:** Fingerprint-adjacent hygiene checks bundled with DPI.
- **Weak at:** Not a general fingerprint database; the malicious-fingerprint lists need feeding.
- **Research note (no link, unverified):** Users file mainly misclassification and integration issues, not fingerprint complaints.
- **Links:** [Repo](https://github.com/ntop/nDPI)
- **Popularity:** 4,686 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://github.com/ntop/nDPI/issues/1610)

### JA3 and JA3S

**classical-method** · by Salesforce · needs about 50 MB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2017 · superseded

- **What it does:** Hashes decimal values of the TLS ClientHello version, ciphers, extensions, curves and point formats into a 32-character MD5; JA3S does the same for the server reply. Repo includes Zeek and Python scripts.
- **Good at:** Ubiquitous in threat-intel feeds and tooling; trivial to compute.
- **Weak at:** Broken by Chromium extension-order randomisation; TLS ClientHello only; repo archived read-only on 2025-05-01.
- **What people say:** FoxIO's README and Cloudflare's JA4 post both describe JA3 hashes varying per connection after 2023 and customers blocking new fingerprints that turned out to be browser releases.
- **Links:** [Repo](https://github.com/salesforce/ja3)
- **Discussion:** [1](https://blog.cloudflare.com/ja4-signals)
- **Popularity:** 3,096 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46016404) · [2](https://news.ycombinator.com/item?id=45459471) · [3](https://news.ycombinator.com/item?id=41749728) · [4](https://news.ycombinator.com/item?id=44670307) · [5](https://news.ycombinator.com/item?id=46033506) · [6](https://news.ycombinator.com/item?id=46016578)

### Joy

**tool-app** · by Cisco · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD · released 2016 · superseded

- **What it does:** libpcap package that exports flow and intra-flow data as JSON (packet length and time sequences, byte entropy, TLS, DNS, HTTP metadata) and ships a TLS fingerprint database.
- **Good at:** Rich per-flow features for ML research; was the data source for many encrypted-traffic papers.
- **Weak at:** Repo is archived and read-only; the README calls it alpha or beta and not suitable for production.
- **Research note (no link, unverified):** The archive notice itself directs users to Mercury.
- **Links:** [Repo](https://github.com/cisco/joy)
- **Popularity:** 1,366 GitHub stars

### p0f v3

**classical-method** · by Michal Zalewski · needs about 50 MB of memory (estimate) · runs on cpu · licence: not stated on the unofficial git mirror · released 2012 · stale

- **What it does:** Passive TCP/IP fingerprinting that identifies OS and software from a single SYN or SYN+ACK by looking at option order, window size, timestamps and header quirks, and also estimates uptime and NAT.
- **Good at:** Works with zero probing and almost no resources.
- **Weak at:** Still labelled beta; signature database is old; cannot fingerprint RST or ACK-only packets; output is advisory and can be spoofed.
- **Research note (no link, unverified):** The mirror has 524 stars and shows long gaps between commits; newer fingerprinting work has moved to JA4T and JA4TS.
- **Links:** [Repo](https://github.com/p0f/p0f)
- **Popularity:** 524 GitHub stars
- **Discussions that name it:** [1](https://github.com/p0f/p0f/pull/1) · [2](https://github.com/p0f/p0f/issues/16) · [3](https://github.com/p0f/p0f/issues/8)

## Where to watch

- github.com/FoxIO-LLC/ja4
- Cloudflare and bunny.net blogs on JA4
- github.com/cisco/mercury
- r/netsec
- tlsinfo.me for checking your own fingerprint
