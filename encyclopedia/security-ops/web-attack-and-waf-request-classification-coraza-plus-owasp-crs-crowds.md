# Web attack and WAF request classification (Coraza plus OWASP CRS, CrowdSec AppSec)

*Family: [Security & ops](README.md) · 11 entries · maturity: mature · researched 2026-12-02*

Inspects HTTP requests and decides whether they are attacks (SQL injection, XSS, path traversal, bots), using rule sets with anomaly scoring or, increasingly, small learned classifiers.

**Uses:** Self-hosted reverse-proxy protection; API gateway filtering; Blocking scrapers and exploit scanners; Testing WAF coverage

## State of play

The workhorse is rules: ModSecurity-compatible engines (libmodsecurity, Coraza) running the OWASP Core Rule Set with paranoia levels and anomaly scoring. Coraza, a Go library with Caddy, Envoy and other connectors, is the main living engine since Trustwave ended ModSecurity sponsorship in July 2024, and CrowdSec's AppSec component runs on Coraza with the CRS unchanged plus its own rules. ML-flavoured open options include open-appsec (supervised plus unsupervised models, advanced model under a separate licence) and a wave of small Hugging Face classifiers from individuals that are mostly untested. Tuning false positives is the main labour cost; CRS docs say higher paranoia levels can take weeks of exclusions.

## What's still missing

No well-validated open learned WAF model; the Hub classifiers are individual projects with self-reported results. Web search was exhausted, so WAF-A-MoLE (the URL I tried returned 404) and Naxsi were not verified.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Coraza](#coraza) | library | 0.3 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [CrowdSec AppSec](#crowdsec-appsec) | tool-app | 0.3 GB | ≤16 GB | cpu | MIT | active |
| [Decision-WAF (0.1B and 0.8B)](#decision-waf-01b-and-08b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [GoTestWAF](#gotestwaf) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [IronJean ModernBERT WAF (v1 and v2)](#ironjean-modernbert-waf-v1-and-v2) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [ModSec-Learn](#modsec-learn) | classical-method | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [ModSecurity (libmodsecurity v3)](#modsecurity-libmodsecurity-v3) | library | 0.3 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [open-appsec](#open-appsec) | tool-app | 2 GB | ≤16 GB | cpu | Apache-2.0 for code and basic model; advanced model under a separate Machine Learning Model licence | active |
| [OWASP Core Rule Set (CRS)](#owasp-core-rule-set-crs) | classical-method | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [SafeLine](#safeline) | tool-app | 2 GB | ≤16 GB | cpu | GPL-3.0 (a paid PRO edition is also advertised) | active |
| [mobilebert-sql-injection-detect](#mobilebert-sql-injection-detect) | neural-model | 0.5 GB | ≤16 GB | cpu, phone | Apache-2.0 | stale |

## Entries

### Coraza

**library** · by OWASP Coraza · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021 · active

- **What it does:** Go WAF library compatible with ModSecurity SecLang and, per its README, fully compatible with CRS v4. Connectors include Caddy, Proxy-WASM (Envoy), Traefik WASM, HAProxy SPOE and libcoraza for nginx, with the latter three experimental.
- **Good at:** Embeddable, single static Go build; the engine behind CrowdSec AppSec.
- **Weak at:** Memory heavy with CRS in reported cases (a 1 MiB random-body POST allocating about 1,300 times its size, issue open as high priority); several SecLang parsing gaps.
- **What people say:** GitHub issues show high memory use (four concurrent 1 MiB POSTs reportedly OOM a 1 GiB container), per-request cost from ctl:ruleRemove, and several SecLang compatibility bugs.
- **Links:** [Repo](https://github.com/corazawaf/coraza)
- **Discussion:** [1](https://github.com/corazawaf/coraza/issues/1856) · [2](https://github.com/corazawaf/coraza/issues/1848)
- **Popularity:** 4,076 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “CRS protects from many common attack categories including: SQL Injection (SQLi), Cross Site Scripting (XSS), PHP & Java Code Injection, HTTPoxy, Shellshock, Scripting/Scanner/Bot Detection & Metadata & Error Leakages.” [source](https://github.com/corazawaf/coraza)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50553804) · [2](https://news.ycombinator.com/item?id=43805706) · [3](https://news.ycombinator.com/item?id=43411420)

### CrowdSec AppSec

**tool-app** · by CrowdSec · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023 · active

- **What it does:** WAF component of CrowdSec built on Coraza that loads SecLang and CRS unchanged, adds a YAML rule format, rate limiting (v1.8.2), request body decompression (v1.8.3 RC) and a JavaScript proof-of-work or fingerprinting challenge for bots.
- **Good at:** Combines WAF with IP reputation decisions in one agent; rules distributed through the hub.
- **Weak at:** Inherits Coraza memory and compatibility limits; ties into the CrowdSec ecosystem.
- **What people say:** See Coraza issues; HN commenters on CrowdSec in general raised third-party sharing concerns.
- **Links:** [Repo](https://github.com/crowdsecurity/crowdsec)
- **Discussion:** [1](https://news.ycombinator.com/item?id=24826792)
- **Popularity:** 15,900 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “It detects bad behaviors by analyzing log sources and HTTP requests, and allows active remediation thanks to the Remediation Components.” “Crowdsec is designed for modern infrastructures, with its "*Detect Here, Remedy There*" approach, letting you analyze logs coming from several sources in one place and block threats at various levels (applicative, system, infrastructural) of your stack.” [source](https://github.com/crowdsecurity/crowdsec)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46172835) · [2](https://news.ycombinator.com/item?id=42343802)

### Decision-WAF (0.1B and 0.8B)

**neural-model** · by 0xBrandon (community) · 149M (V1 0.1B); 0.8B for V1.1 params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Small causal-LM-based classifier that scores method, path, query and headers (no bodies) against eight categories (benign, auth abuse, file access, injection, SSRF, XSS and others); attack score is 1 minus benign probability.
- **Good at:** Tunable threshold and a small family; GGUF builds exist for the 0.8B model.
- **Weak at:** The 0.1B card says it misses header-borne Log4Shell and Shellshock, has weak generalisation, and recommends a larger variant for production; bodies are out of scope; about 2.5 seconds per request on Apple MPS.
- **Research note (no link, unverified):** The card itself warns it is defence in depth, not sole protection.
- **Links:** [Hugging Face](https://huggingface.co/0xBrandon/Decision-WAF-V1-0.1B)
- **Family** (as declared on Hugging Face): fine-tuned from [AxiomicLabs/GPT-X3-150M](https://huggingface.co/AxiomicLabs/GPT-X3-150M)
- **Popularity:** 2 Hugging Face likes · 111 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It is not an exploit detector or a substitute for patching.” [source](https://huggingface.co/0xBrandon/Decision-WAF-V1-0.1B)

### GoTestWAF

**tool-app** · by Wallarm · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020 · active

- **What it does:** Go tool that fires encoded attack payloads and benign requests at a WAF or API gateway across REST, GraphQL, gRPC and other protocols and reports blocked versus passed, with false-positive checks.
- **Good at:** Repeatable WAF coverage tests; OpenAPI mode.
- **Weak at:** Score depends on the test sets you choose.
- **Research note (no link, unverified):** 1.8k stars; used as an external suite in at least one Hugging Face WAF model card.
- **Links:** [Repo](https://github.com/wallarm/gotestwaf)
- **Popularity:** 1,825 GitHub stars · licence on record: MIT

### IronJean ModernBERT WAF (v1 and v2)

**neural-model** · by Metabaron6 (community) · about 0.1B (ModernBERT-base) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** ModernBERT-base classifier that labels a normalised full HTTP request (method, URI, headers, body) as SAFE or ATTACK; card claims 22 attack families and ships FP32, FP16 and INT8 ONNX builds (about 254 MB INT8).
- **Good at:** Covers bodies and many protocols (REST, GraphQL, SOAP, SAML) with an 8,192-token context; ONNX for CPU serving.
- **Weak at:** All benchmarks are self-reported on synthetic data; needs the bundled normaliser and trust_remote_code; author itself advises shadow-mode testing and calibration.
- **Research note (no link, unverified):** Hub downloads are modest (about 400 to 480). The card's own caveats say internal test data comes from the same generator as training, so treat its near-perfect numbers cautiously.
- **Links:** [Hugging Face](https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF)
- **Family** (as declared on Hugging Face): quantized from [ModernBERT (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#modernbert-base-large)
- **Popularity:** 2 Hugging Face likes · 434 recent downloads · licence on record: apache-2.0

### ModSec-Learn

**classical-method** · by PRALab (University of Cagliari) and collaborators · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2025 · maintained

- **What it does:** Research code for combining ModSecurity CRS rule hits with machine learning classifiers, using pymodsecurity and CRS v4.0.0, with adversarial-ML experiments.
- **Good at:** Documents how to layer learning on top of CRS without replacing it.
- **Weak at:** Research repository (10 stars); needs a pymodsecurity fork built from source.
- **Research note (no link, unverified):** No community discussion found.
- **Links:** [Repo](https://github.com/pralab/modsec-learn)
- **Popularity:** 10 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/pralab/modsec-learn/issues/3)

### ModSecurity (libmodsecurity v3)

**library** · by OWASP ModSecurity · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2002 · maintained

- **What it does:** Original open WAF engine; v3 is a C++17 rewrite independent of Apache with separate connectors (for example ModSecurity-nginx); v2 remains available.
- **Good at:** Most widely deployed rule engine and reference for SecLang.
- **Weak at:** Trustwave sponsorship ended 2024-07-01; momentum has shifted to Coraza.
- **Research note (no link, unverified):** The README itself notes the end of Trustwave sponsorship.
- **Links:** [Repo](https://github.com/owasp-modsecurity/ModSecurity)
- **Popularity:** 9,906 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/owasp-modsecurity/ModSecurity/issues/582) · [2](https://github.com/owasp-modsecurity/ModSecurity/issues/2465) · [3](https://github.com/owasp-modsecurity/ModSecurity/pull/3363) · [4](https://github.com/owasp-modsecurity/ModSecurity/pull/3483)

### open-appsec

**tool-app** · by Check Point open-appsec project · ML engine, count not stated params · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 for code and basic model; advanced model under a separate Machine Learning Model licence · released 2022 · active

- **What it does:** Preemptive ML WAF: a supervised model screens each request and suspicious ones go to an unsupervised model trained on the protected environment's own traffic to give a confidence score. Works with NGINX, Kong, APISIX, Envoy, Kubernetes via Helm.
- **Good at:** Reduces rule maintenance because the model adapts to your traffic; open basic model.
- **Weak at:** Advanced production model comes from the vendor portal under a different licence; resource needs not documented in the repo page I read.
- **Links:** [Repo](https://github.com/openappsec/openappsec)
- **Popularity:** 1,762 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46172835) · [2](https://news.ycombinator.com/item?id=38791116) · [3](https://github.com/openappsec/openappsec/issues/19) · [4](https://github.com/openappsec/openappsec/issues/332)

### OWASP Core Rule Set (CRS)

**classical-method** · by OWASP / CRS project · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2006 · active

- **What it does:** Generic attack-detection rules for ModSecurity, Coraza and compatible WAFs with anomaly scoring and four paranoia levels.
- **Good at:** Broad baseline coverage of the OWASP Top Ten; paranoia level 1 rarely causes false alarms.
- **Weak at:** Higher paranoia levels bring many false positives that need exclusions, which the docs say can take weeks; a poorly tuned deployment may get switched off.
- **Research note (no link, unverified):** The project asks users to open GitHub issues for false positives and evasions, and its docs suggest running a higher executing paranoia level than blocking level to tune in log-only mode.
- **Links:** [Repo](https://github.com/coreruleset/coreruleset) · [Home](https://coreruleset.org/docs/2-how-crs-works/2-2-paranoia_levels/)
- **Popularity:** 3,385 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The OWASP CRS is a set of generic attack detection rules for use with OWASP ModSecurity, OWASP Coraza, or other compatible web application firewalls.” [source](https://github.com/coreruleset/coreruleset)
- **Discussions that name it:** [1](https://github.com/coreruleset/coreruleset/pull/3735) · [2](https://github.com/coreruleset/coreruleset/pull/2149) · [3](https://github.com/coreruleset/coreruleset/pull/1986)

### SafeLine

**tool-app** · by Chaitin · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 (a paid PRO edition is also advertised) · released 2023 · active

- **What it does:** Self-hosted WAF and reverse proxy blocking SQL injection, XSS and SSRF with rate limiting, anti-bot challenges and dynamic HTML and JS encryption.
- **Good at:** Large community (23.5k stars) and easy install.
- **Weak at:** Detection method not described on the repo page; the README's comparison with ModSecurity and Cloudflare is the project's own and not independently verified; users in mainland China are told international builds may fail to reach cloud services.
- **Research note (no link, unverified):** Popular in self-hosting circles, but I did not read threads for this sweep.
- **Links:** [Repo](https://github.com/chaitin/SafeLine)
- **Popularity:** 23,528 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SafeLine is a self-hosted WAF(Web Application Firewall) to protect your web apps from attacks and exploits.” [source](https://github.com/chaitin/SafeLine)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Defend your web apps against DoS attacks, bruteforce attempts, traffic surges, and other types of abuse by throttling traffic that exceeds defined limits.” [source](https://github.com/chaitin/SafeLine)
- **Discussions that name it:** [1](https://github.com/chaitin/SafeLine/issues/739) · [2](https://github.com/chaitin/SafeLine/issues/995)

### mobilebert-sql-injection-detect

**neural-model** · by cssupport (community) · MobileBERT (about 100 MB per card) params · needs about 0.5 GB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2023-08 · stale

- **What it does:** MobileBERT classifier for whether a string contains SQL injection, trained on a Kaggle dataset.
- **Good at:** Tiny and the most downloaded SQLi model found on the Hub (341 downloads).
- **Weak at:** Card has unfilled risk sections and example code that compares a class index to 0.7, so its detection logic is wrong as written.
- **Research note (no link, unverified):** Included mainly as an example of how thin the Hub coverage is.
- **Links:** [Hugging Face](https://huggingface.co/cssupport/mobilebert-sql-injection-detect)
- **Popularity:** 11 Hugging Face likes · 346 recent downloads · licence on record: apache-2.0

## Where to watch

- github.com/corazawaf
- github.com/coreruleset
- CrowdSec hub
- Hugging Face search 'waf'
- r/selfhosted, r/netsec
