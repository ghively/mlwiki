# Bot and scraper defence

*Family: [Security & ops](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-02*

Tells people from crawlers, scrapers and automation, then blocks, slows or challenges the bots before they hit your origin.

**Uses:** protecting small git forges, wikis and blogs from AI crawlers; login and signup abuse scoring; form and comment captcha replacement; tarpitting scrapers that ignore robots.txt

## State of play

The 2025 wave of AI crawlers hammering small sites produced a new generation of self-hosted gates, led by Anubis (proof-of-work page for suspicious clients), plus go-away, Pingoo and proof-of-work captchas like Altcha and Cap. CrowdSec, fail2ban and WAF stacks (Coraza with OWASP CRS, BunkerWeb) remain the behaviour and signature layer, and FingerprintJS BotD detects automation in the browser. Almost none of this is machine learning; it is challenges, rules and shared blocklists, and the open ML options are thin. The arguments in the issue trackers are about accessibility (no-JavaScript users, text browsers), false blocks of real people, and whether proof-of-work really costs scrapers anything. Meanwhile local vision-language captcha solvers are appearing on the Hub, so defences that rely on puzzles are weakening.

## What's still missing

No open, small, maintained ML classifier that separates humans from bots from request and interaction features; open defences are challenges, rules and blocklists. Open vision captcha solvers exist, which erodes puzzle-based defence.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ai.robots.txt](#airobotstxt) | library | 10 MB | ≤16 GB | cpu | MIT | active |
| [Altcha and Cap (proof-of-work captchas)](#altcha-and-cap-proof-of-work-captchas) | tool-app | 0.1 GB | ≤16 GB | cpu, browser | Altcha MIT; Cap Apache-2.0 per its LICENSE file | active |
| [Anubis](#anubis) | tool-app | 0.1 GB | ≤16 GB | cpu, phone | MIT | active |
| [BunkerWeb](#bunkerweb) | tool-app | 0.5 GB | ≤16 GB | cpu | AGPL-3.0 | active |
| [Coraza with OWASP Core Rule Set](#coraza-with-owasp-core-rule-set) | classical-method | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [CrowdSec](#crowdsec) | tool-app | 0.3 GB | ≤16 GB | cpu | MIT | active |
| [fail2ban](#fail2ban) | classical-method | 50 MB | ≤16 GB | cpu | GPL-2.0-or-later (GitHub shows no single SPDX id) | maintained |
| [FingerprintJS BotD](#fingerprintjs-botd) | library | 10 MB | ≤16 GB | browser | MIT | maintained |
| [go-away](#go-away) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [Nepenthes-style tarpits (nepenthes-py, Sarracenia)](#nepenthes-style-tarpits-nepenthes-py-sarracenia) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [Pingoo](#pingoo) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [tirreno](#tirreno) | tool-app | 0.5 GB | ≤16 GB | cpu | AGPL-3.0 | active |
| [mCaptcha](#mcaptcha) | tool-app | 0.2 GB | ≤16 GB | cpu | AGPL-3.0 | stale |

## Entries

### ai.robots.txt

**library** · by community · needs about 10 MB of memory (estimate) · runs on cpu · licence: MIT · released 2024-03 · active

- **What it does:** A maintained list of AI crawler user agents with generated robots.txt, nginx, Apache and Caddy rules.
- **Good at:** Cheap first layer for well-behaved crawlers; a shared source of truth.
- **Weak at:** Dishonest crawlers ignore it or fake agents.
- **Research note (no link, unverified):** Referenced by Anubis, go-away and other tools as their list source.
- **Links:** [Repo](https://github.com/ai-robots-txt/ai.robots.txt)
- **Popularity:** 4,283 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46266737) · [2](https://news.ycombinator.com/item?id=44590444) · [3](https://news.ycombinator.com/item?id=44304587) · [4](https://github.com/ai-robots-txt/ai.robots.txt/pull/110)

### Altcha and Cap (proof-of-work captchas)

**tool-app** · by Altcha; Cap (tiagozip) · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: Altcha MIT; Cap Apache-2.0 per its LICENSE file · released 2023-11 · active

- **What it does:** Self-hosted captcha replacements that make the browser solve a small computational challenge instead of identifying images, with no tracking.
- **Good at:** Privacy and accessibility; easy self-hosting; no third-party cookies.
- **Weak at:** Proof-of-work does not prove humanity; determined bots with compute pass.
- **Research note (no link, unverified):** Frequently suggested on self-hosting forums as a reCAPTCHA replacement.
- **Links:** [Repo](https://github.com/altcha-org/altcha)
- **Popularity:** 2,932 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43993883) · [2](https://news.ycombinator.com/item?id=48072029) · [3](https://github.com/altcha-org/altcha/issues/28) · [4](https://github.com/altcha-org/altcha/issues/7) · [5](https://github.com/altcha-org/altcha/issues/33) · [6](https://github.com/altcha-org/altcha/issues/114)

### Anubis

**tool-app** · by Techaro (Xe Iaso) · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: MIT · released 2025-03 · active

- **What it does:** A Go reverse-proxy middleware that weighs each request and, for suspicious ones, serves a SHA-256 proof-of-work page before passing traffic to your site, with policy rules to allow or deny known crawlers.
- **Good at:** Fast to deploy in front of Gitea, wikis and blogs; cuts scraper load cheaply; widely adopted by open-source infrastructure.
- **Weak at:** Requires JavaScript, which breaks text browsers and privacy setups; SHA-256 is not GPU-proof; the author calls proof-of-work a good-enough placeholder.
- **What people say:** Issues ask for a stronger, GPU-resistant proof-of-work and for non-JS support, with the author worrying that a no-JS bypass would just become the bot route. Visitors have also reported being blocked incorrectly, and a WebAssembly challenge pull request stalled over maintainer burnout and privacy-community pushback.
- **Links:** [Repo](https://github.com/TecharoHQ/anubis)
- **Discussion:** [1](https://github.com/TecharoHQ/anubis/issues/94) · [2](https://github.com/TecharoHQ/anubis/issues/95) · [3](https://github.com/TecharoHQ/anubis/issues/1037) · [4](https://github.com/TecharoHQ/anubis/issues/1684)
- **Popularity:** 24,582 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Anubis is a Web AI Firewall Utility that weighs the soul of your connection using one or more challenges in order to protect upstream resources from scraper bots.” [source](https://github.com/TecharoHQ/anubis)
- **Discussions that name it:** [1](https://github.com/TecharoHQ/anubis/pull/1684)

### BunkerWeb

**tool-app** · by Bunkerity · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2019-08 · active

- **What it does:** NGINX-based WAF platform with ModSecurity and CRS, an anti-bot challenge, rate limits and a UI.
- **Good at:** All-in-one hardening for small self-hosters.
- **Weak at:** Heavier than a single middleware; AGPL.
- **What people say:** One commenter has run it for about 1.5 years as the reverse proxy in front of a self-hosted Synapse server. Another finds it harder to configure than SafeLine, saying it needs much more time for tuning.
- **Links:** [Repo](https://github.com/bunkerity/bunkerweb)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46110665) · [2](https://news.ycombinator.com/item?id=44491326)
- **Popularity:** 11,351 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “BunkerWeb is a next-generation, open-source Web Application Firewall (WAF).” “BunkerWeb contains primary security features as part of the core but can be easily extended with additional ones thanks to a plugin system.” [source](https://github.com/bunkerity/bunkerweb)
- **Discussions that name it:** [1](https://github.com/bunkerity/bunkerweb/issues/2041)

### Coraza with OWASP Core Rule Set

**classical-method** · by OWASP · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-05 · active

- **What it does:** ModSecurity-compatible Go WAF engine running the OWASP Core Rule Set to block injection attacks and many scanner patterns.
- **Good at:** Standard, auditable signatures; embeds in Caddy, Traefik and others.
- **Weak at:** Tuning for false positives is work; not aimed at scrapers specifically.
- **Links:** [Repo](https://github.com/corazawaf/coraza)
- **Popularity:** 4,076 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/corazawaf/coraza/pull/1534) · [2](https://github.com/corazawaf/coraza/pull/1089) · [3](https://github.com/corazawaf/coraza/pull/1780)

### CrowdSec

**tool-app** · by CrowdSec · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020-05 · active

- **What it does:** Reads logs, detects abusive behaviour through scenarios, and pushes bans through bouncers to firewalls and proxies, with an AppSec WAF component and an optional crowd-sourced IP blocklist.
- **Good at:** Works for many services (ssh, nginx, apps) and shares reputations across users.
- **Weak at:** The community blocklist needs enrolment with the vendor's service; AppSec can mis-handle large uploads; upgrades have changed CPU use.
- **What people say:** Users reported CPU roughly doubling after an upgrade (maintainers said a decisions-stream change trades CPU for memory) and large Immich uploads blocked by AppSec until limits were raised.
- **Links:** [Repo](https://github.com/crowdsecurity/crowdsec)
- **Discussion:** [1](https://github.com/crowdsecurity/crowdsec/issues/4464) · [2](https://github.com/crowdsecurity/crowdsec/issues/3837)
- **Popularity:** 15,900 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “It detects bad behaviors by analyzing log sources and HTTP requests, and allows active remediation thanks to the Remediation Components.” “Crowdsec is designed for modern infrastructures, with its "*Detect Here, Remedy There*" approach, letting you analyze logs coming from several sources in one place and block threats at various levels (applicative, system, infrastructural) of your stack.” [source](https://github.com/crowdsecurity/crowdsec)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50662655) · [2](https://news.ycombinator.com/item?id=50195936)

### fail2ban

**classical-method** · by community · needs about 50 MB of memory (estimate) · runs on cpu · licence: GPL-2.0-or-later (GitHub shows no single SPDX id) · released 2011-09 · maintained

- **What it does:** Watches logs for repeated failures with regex filters and bans offending addresses via the firewall.
- **Good at:** Simple and dependable for ssh and web login abuse.
- **Weak at:** Reactive and per-IP; weak against distributed crawlers.
- **Research note (no link, unverified):** Usually mentioned as the baseline CrowdSec is compared to.
- **Links:** [Repo](https://github.com/fail2ban/fail2ban)
- **Popularity:** 19,166 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9944186) · [2](https://news.ycombinator.com/item?id=9945269) · [3](https://news.ycombinator.com/item?id=9943493)

### FingerprintJS BotD

**library** · by Fingerprint · needs about 10 MB of memory (estimate) · runs on browser · licence: MIT · released 2021-03 · maintained

- **What it does:** Browser-side library that detects automation frameworks and headless browsers without a server.
- **Good at:** Cheap signal for scripted traffic; one JavaScript include.
- **Weak at:** Stealth browsers are built specifically to defeat it; the company's paid product covers more.
- **Research note (no link, unverified):** The project README positions it as the free tier.
- **Links:** [Repo](https://github.com/fingerprintjs/BotD)
- **Popularity:** 1,508 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “BotD is an open source library that we created to make it easy for every developer to detect basic bots in their web apps.” [source](https://github.com/fingerprintjs/BotD)
- **Discussions that name it:** [1](https://github.com/fingerprintjs/BotD/pull/67) · [2](https://github.com/fingerprintjs/BotD/pull/115) · [3](https://github.com/fingerprintjs/BotD/pull/144) · [4](https://github.com/fingerprintjs/BotD/pull/134)

### go-away

**tool-app** · by community (WeebDataHoarder) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2025-04 · active

- **What it does:** Self-hosted abuse and scraper filter that matches requests with rich rules and applies actions or challenges that can be transparent, non-JavaScript (checking common browser properties) or custom JavaScript and WASM proof-of-work, fingerprinting or captcha.
- **Good at:** Non-JavaScript challenges and surgical rules per endpoint to limit impact on real users.
- **Weak at:** Documentation says it is still in active development; smaller user base than Anubis.
- **Research note (no link, unverified):** Presented as a more flexible alternative to blanket proof-of-work.
- **Links:** [Repo](https://github.com/WeebDataHoarder/go-away)
- **Popularity:** 225 GitHub stars · licence on record: MIT

### Nepenthes-style tarpits (nepenthes-py, Sarracenia)

**tool-app** · by community · n/a (Markov text) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-03 · active

- **What it does:** Serve an endless maze of generated pages to crawlers that ignore robots.txt, wasting their time and poisoning scraped text with Markov babble.
- **Good at:** Turns scraper traffic into a cost for the scraper; almost no CPU.
- **Weak at:** Can trap legitimate crawlers if not isolated; poisoning is contested.
- **Research note (no link, unverified):** Repos describe themselves as anti-AI tarpits inspired by the original Nepenthes; Codeberg's own notice tells scrapers they may receive garbage.
- **Links:** [Repo](https://github.com/NEPENTHESWEB/nepenthes-py)
- **Popularity:** 65 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/NEPENTHESWEB/nepenthes-py/issues/4)

### Pingoo

**tool-app** · by Pingoo · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2025-09 · active

- **What it does:** Rust load balancer and reverse proxy with built-in WAF, GeoIP and bot protection features.
- **Good at:** One small binary instead of proxy plus WAF plus bot plugin.
- **Weak at:** Newer and less battle-tested.
- **Links:** [Repo](https://github.com/pingooio/pingoo)
- **Popularity:** 1,044 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45746210) · [2](https://news.ycombinator.com/item?id=45614186) · [3](https://news.ycombinator.com/item?id=45491837) · [4](https://news.ycombinator.com/item?id=45423352) · [5](https://github.com/pingooio/pingoo/issues/13) · [6](https://github.com/pingooio/pingoo/issues/2)

### tirreno

**tool-app** · by Tirreno Technologies · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2024-12 · active

- **What it does:** PHP and PostgreSQL application that ingests product events and scores accounts for abuse and risk, with a per-user behaviour view.
- **Good at:** Account-level fraud and abuse visibility inside your own product.
- **Weak at:** You must send events from your app; AGPL.
- **Links:** [Repo](https://github.com/tirrenotechnologies/tirreno)
- **Popularity:** 1,582 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48422374) · [2](https://news.ycombinator.com/item?id=50418198)

### mCaptcha

**tool-app** · by mCaptcha · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2021-03 · stale

- **What it does:** Rust proof-of-work captcha backend with difficulty that scales with traffic.
- **Good at:** Adaptive difficulty under attack.
- **Weak at:** Last pushed late 2025; AGPL.
- **What people say:** Commenters are sceptical. One says mCaptcha is mostly out of the picture in favour of newer proof-of-work options such as Private Captcha, and another describes it as a login captcha, unlike Cloudflare or Anubis, which intercept all access.
- **Links:** [Repo](https://github.com/mCaptcha/mCaptcha)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47874124) · [2](https://news.ycombinator.com/item?id=47744521) · [3](https://news.ycombinator.com/item?id=43867908)
- **Popularity:** 2,499 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/mCaptcha/mCaptcha/issues/37) · [2](https://github.com/mCaptcha/mCaptcha/issues/53)

## Where to watch

- github.com/TecharoHQ/anubis issues
- github.com/crowdsecurity/crowdsec
- r/selfhosted and r/sysadmin threads about AI crawlers
- Hacker News threads about Anubis and crawler blocking
