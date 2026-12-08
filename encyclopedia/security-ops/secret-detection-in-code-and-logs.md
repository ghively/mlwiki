# Secret detection in code and logs

*Family: [Security & ops](README.md) · 16 entries · maturity: moving-fast · researched 2026-12-02*

Finds passwords, API keys, tokens and private keys that were committed to code, config, tickets or logs, using patterns, entropy, context rules and increasingly a small classifier.

**Uses:** pre-commit and CI gates that block leaked keys; sweeping a whole git history after an incident; redacting agent transcripts and logs before sharing them; checking whether a leaked key is still live

## State of play

Regex plus entropy scanners are the workhorses and run on any laptop: Gitleaks, TruffleHog, detect-secrets and git-secrets are the long-standing set, and a newer wave (Betterleaks, Kingfisher, Titus, Prowl) adds live validation of whether a found key still works, plus blast-radius mapping. The Gitleaks author has publicly said he is putting his time into Betterleaks instead of a Gitleaks v9, so expect the centre of gravity to shift there; Nosey Parker is archived and Titus reuses its rules. The genuinely neural part is small: Samsung's CredSweeper uses a classifier to prune false positives, and 2026 brought tiny token-classification models (17M to 32M parameters, plus a Gemma-embedding PII-and-secrets tagger) that read context instead of prefixes. Practitioners complain mostly about false positives on variable names, placeholders and look-alike strings, and about confidence scores from the small models that are not safe to threshold. Tools that call a vendor API to decide (for example ggshield) were left out as not fully local.

## What's still missing

No open, widely trusted small model beats rules on structured keys; the neural options are new (2026), thinly evaluated and not yet integrated into the mainstream scanners. No shared open benchmark with permissive terms that covers logs and chat rather than just code.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Betterleaks](#betterleaks) | classical-method | 0.1 GB | ≤16 GB | cpu, apple, nvidia, amd | MIT | active |
| [cbx-secrets-detector (17M and 32M)](#cbx-secrets-detector-17m-and-32m) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [CredSweeper](#credsweeper) | classical-method | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [egemma-pii-secrets](#egemma-pii-secrets) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Gitleaks](#gitleaks) | classical-method | 0.1 GB | ≤16 GB | cpu, apple, nvidia, amd | MIT | maintained |
| [Kingfisher](#kingfisher) | classical-method | 0.2 GB | ≤16 GB | cpu, apple, nvidia, amd | Apache-2.0 | active |
| [Prowl](#prowl) | classical-method | 0.5 GB | ≤16 GB | cpu | PolyForm Noncommercial 1.0.0 (non-commercial) | active |
| [ripsecrets](#ripsecrets) | classical-method | 50 MB | ≤16 GB | cpu, apple | MIT | maintained |
| [secretlint](#secretlint) | classical-method | 0.2 GB | ≤16 GB | cpu, apple, browser | MIT | active |
| [secrets-patterns-db](#secrets-patterns-db) | library | 10 MB | ≤16 GB | cpu | CC-BY-SA-4.0 | maintained |
| [Titus](#titus) | classical-method | 0.2 GB | ≤16 GB | cpu, apple, nvidia, amd | Apache-2.0 | active |
| [TruffleHog](#trufflehog) | classical-method | 0.2 GB | ≤16 GB | cpu, apple, nvidia, amd | AGPL-3.0 | active |
| [DeepSecrets](#deepsecrets) | classical-method | 0.2 GB | ≤16 GB | cpu | MIT | stale |
| [detect-secrets](#detect-secrets) | classical-method | 0.1 GB | ≤16 GB | cpu, apple, nvidia, amd | Apache-2.0 | stale |
| [git-secrets](#git-secrets) | classical-method | 50 MB | ≤16 GB | cpu, apple | Apache-2.0 | stale |
| [Nosey Parker](#nosey-parker) | classical-method | 0.2 GB | ≤16 GB | cpu, apple, nvidia, amd | Apache-2.0 | superseded |

## Entries

### Betterleaks

**classical-method** · by community (Gitleaks maintainers, supported by Aikido) · needs about 0.1 GB of memory (estimate) · runs on cpu, apple, nvidia, amd · licence: MIT · released 2026-02 · active

- **What it does:** A successor-style scanner from the Gitleaks team that adds CEL-expression rule filters, BPE-tokenisation filtering of natural-language false positives, live secret validation, analysis and optional revocation, plus sources such as GitHub, GitLab, Hugging Face, S3 and container images.
- **Good at:** Much higher scan throughput than Gitleaks by its own account; context filters that cut false positives; validation written inside the rule file.
- **Weak at:** Young project with a fast-moving rule format; migration path from Gitleaks configs is still settling; validation makes outbound calls to providers.
- **What people say:** The Gitleaks maintainer points users here on the v9 wishlist and false-positive threads, saying v9 work will likely move to its v2-dev branch. Little independent practitioner feedback yet.
- **Links:** [Repo](https://github.com/betterleaks/betterleaks)
- **Discussion:** [1](https://github.com/gitleaks/gitleaks/issues/1274) · [2](https://github.com/gitleaks/gitleaks/issues/2182)
- **Popularity:** 3,187 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Betterleaks is a configurable, fast, and thorough secrets scanner.” [source](https://github.com/betterleaks/betterleaks)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48086774) · [2](https://github.com/betterleaks/betterleaks/pull/373)

### cbx-secrets-detector (17M and 32M)

**neural-model** · by CobuildX-AI · 17M and 32M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Tiny token-classification encoders (fine-tuned from Ettin) that tag the exact span of a secret in code, config, logs, tickets and chat using 12 labels such as PASSWORD, API_KEY, JWT_TOKEN and PRIVATE_KEY, while skipping placeholders and variable references.
- **Good at:** Finding secrets with no recognisable prefix; runs on a CPU; position-accurate output.
- **Weak at:** First release (v0.1); English-centred; as a learned model it can miss or invent spans and should sit behind rules and review.
- **Research note (no link, unverified):** No threads yet. The card claims it leaves obvious fakes, hashes and ${VAR} references alone, which is the main thing practitioners want from a context model.
- **Links:** [Hugging Face](https://huggingface.co/CobuildX-AI/cbx-secrets-detector-17M)
- **Family** (as declared on Hugging Face): fine-tuned from [jhu-clsp/ettin-encoder-17m](https://huggingface.co/jhu-clsp/ettin-encoder-17m)
- **Popularity:** 4 Hugging Face likes · 1,476 recent downloads · licence on record: apache-2.0

### CredSweeper

**classical-method** · by Samsung · small ML validator (size not stated) params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021-10 · active

- **What it does:** Python scanner that combines patterns with a machine-learning stage to validate candidates and cut false positives, with a documented way to retrain the model.
- **Good at:** One of the few open scanners with a trainable ML filter on top of rules; low-resource CPU use.
- **Weak at:** Smaller community than Gitleaks or TruffleHog; fewer provider-specific rules and no live verification.
- **Research note (no link, unverified):** Little public forum discussion found; activity is mostly maintainer pull requests (new patterns and ML model updates).
- **Links:** [Repo](https://github.com/Samsung/CredSweeper) · [Home](https://credsweeper.readthedocs.io/en/latest/)
- **Popularity:** 239 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Samsung/CredSweeper/issues/195) · [2](https://github.com/Samsung/CredSweeper/pull/207) · [3](https://github.com/Samsung/CredSweeper/pull/600)

### egemma-pii-secrets

**neural-model** · by nekomimi-llc · text half of EmbeddingGemma-2 (about 1 GB fp32 encoder) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Token classifier with 13 labels covering PII and secrets, shipped with regex rules, a base64-decoding check and a veto for public-looking shapes, built to redact agent transcripts before exporting them for training. An int8 ONNX build is included.
- **Good at:** Redacting transcripts and logs locally on CPU, Apple Metal or CUDA with a rules-plus-model design.
- **Weak at:** Its own card says it misses some secrets and PII, its confidence scores are not reliable for thresholding, long forms are its weakest case, and it is not a compliance tool.
- **Research note (no link, unverified):** The model card itself is unusually frank: raising the threshold loses real secrets about as fast as it removes false flags, and output must be previewed before sharing.
- **Links:** [Hugging Face](https://huggingface.co/nekomimi-llc/egemma-pii-secrets)
- **Family** (as declared on Hugging Face): quantized from [embeddinggemma-2](../ecosystems-hubs-catalogs/ollama-library.md#embeddinggemma-2)
- **Popularity:** 1 Hugging Face likes · 642 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Tagging personal data and secrets in text so they can be redacted before the text is shared, such as agent transcripts, tool outputs, logs, configs, support tickets, and chat.” [source](https://huggingface.co/nekomimi-llc/egemma-pii-secrets)

### Gitleaks

**classical-method** · by community (Zach Rice and contributors) · needs about 0.1 GB of memory (estimate) · runs on cpu, apple, nvidia, amd · licence: MIT · released 2018-01 · maintained

- **What it does:** A single Go binary that scans git history, directories and stdin with a TOML rule set of regexes, keywords and entropy checks. The most widely used open secret scanner in pre-commit hooks and GitHub Actions.
- **Good at:** Fast, dependency-free scanning of repos and history; easy custom rules and allowlists; widely supported in CI templates.
- **Weak at:** Generic rules flag variable names and type annotations; no live verification of a found key; the author is no longer planning a v9.
- **What people say:** Users file false positives such as a Swift variable named privateKey being flagged, and the usual fix is a regex allowlist in the config. The author wrote on the v9 wishlist thread that he is not working on v9 and is focusing on Betterleaks instead.
- **Links:** [Repo](https://github.com/gitleaks/gitleaks)
- **Discussion:** [1](https://github.com/gitleaks/gitleaks/issues/1274) · [2](https://github.com/gitleaks/gitleaks/issues/2182)
- **Popularity:** 31,516 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50411440) · [2](https://news.ycombinator.com/item?id=50429446)

### Kingfisher

**classical-method** · by MongoDB · needs about 0.2 GB of memory (estimate) · runs on cpu, apple, nvidia, amd · licence: Apache-2.0 · released 2025-05 · active

- **What it does:** Rust scanner covering code, git history, cloud storage and container images that detects secrets, validates which are live, maps access for supported credential types and can revoke them. Also embeddable from Python and Node.
- **Good at:** Detect-validate-map-revoke workflow in one permissively licensed tool; very fast.
- **Weak at:** Revocation and access mapping only for supported providers; validation needs network.
- **Research note (no link, unverified):** No forum threads read; presented by MongoDB as a free tool and its rules are reused by Titus.
- **Links:** [Repo](https://github.com/mongodb/kingfisher) · [Home](https://mongodb.github.io/kingfisher/)
- **Popularity:** 1,331 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Kingfisher is a fast, free, open-source secret scanner and credential response tool built in Rust.” “Kingfisher is an embeddable secret scanner that also runs as a standalone CLI.” [source](https://github.com/mongodb/kingfisher)

### Prowl

**classical-method** · by community (Lercas) · ML stage size not stated params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: PolyForm Noncommercial 1.0.0 (non-commercial) · released 2026-06 · active

- **What it does:** Go scanner that cascades regex and checksum precision on structured tokens with an ML stage for multilingual free-text passwords, covering code, git, tickets, logs, container images and web apps, with optional live verification.
- **Good at:** Finding passwords written in ordinary prose that prefix-based tools miss.
- **Weak at:** Non-commercial licence blocks company use; the author admits a tuned prefix scanner such as Gitleaks can be quieter on pure code.
- **Research note (no link, unverified):** Its own README is candid that it trades some noise for wider coverage. No independent threads yet.
- **Links:** [Repo](https://github.com/Lercas/prowl)
- **Popularity:** 31 GitHub stars

### ripsecrets

**classical-method** · by community (sirwart) · needs about 50 MB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2022-04 · maintained

- **What it does:** Rust pre-commit scanner tuned for speed and a low false-positive rate using randomness probability rather than plain entropy.
- **Good at:** Very fast hook on large repos; few false alarms.
- **Weak at:** Fewer rules than the big scanners; no verification.
- **Research note (no link, unverified):** No forum threads read; last pushed December 2025.
- **Links:** [Repo](https://github.com/sirwart/ripsecrets)
- **Popularity:** 914 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/sirwart/ripsecrets/issues/66) · [2](https://github.com/sirwart/ripsecrets/issues/68)

### secretlint

**classical-method** · by community · needs about 0.2 GB of memory (estimate) · runs on cpu, apple, browser · licence: MIT · released 2020-02 · active

- **What it does:** Pluggable linter-style secret scanner for JavaScript and TypeScript toolchains, with rule packages and editor integration.
- **Good at:** Fits npm-based projects and editors; modular rules.
- **Weak at:** Needs Node; less coverage of exotic providers than TruffleHog.
- **Research note (no link, unverified):** No forum threads read; actively updated.
- **Links:** [Repo](https://github.com/secretlint/secretlint)
- **Popularity:** 1,513 GitHub stars · licence on record: MIT

### secrets-patterns-db

**library** · by community (mazen160) · needs about 10 MB of memory (estimate) · runs on cpu · licence: CC-BY-SA-4.0 · released 2023-02 · maintained

- **What it does:** A shared database of secret-detection regexes that other scanners and scripts import.
- **Good at:** Quick way to bootstrap a custom scanner or compare rule coverage.
- **Weak at:** Rules without validation or context filtering are noisy; ShareAlike licence can complicate reuse in proprietary rule sets.
- **Links:** [Repo](https://github.com/mazen160/secrets-patterns-db)
- **Popularity:** 1,632 GitHub stars · licence on record: CC-BY-SA-4.0
- **Discussions that name it:** [1](https://github.com/mazen160/secrets-patterns-db/pull/23) · [2](https://github.com/mazen160/secrets-patterns-db/pull/10) · [3](https://github.com/mazen160/secrets-patterns-db/issues/3)

### Titus

**classical-method** · by Praetorian · needs about 0.2 GB of memory (estimate) · runs on cpu, apple, nvidia, amd · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** A Go secrets scanner with about 487 rules drawn from Nosey Parker and Kingfisher, Hyperscan/Vectorscan-accelerated matching, live credential validation, and a Go library, Burp extension and Chrome extension sharing one engine.
- **Good at:** Speed; reuse of well-tested rules; embeddable as a library and in browser tooling.
- **Weak at:** Very new; rule set is inherited rather than independently curated; validation contacts providers.
- **Research note (no link, unverified):** No independent threads found yet; it positions itself as the successor to the archived Nosey Parker.
- **Links:** [Repo](https://github.com/praetorian-inc/titus)
- **Popularity:** 791 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Titus is a high-performance secrets scanner that detects credentials, API keys, and tokens in source code, files, and git history.” “Built for security engineers, penetration testers, and DevSecOps teams, Titus combines Hyperscan/Vectorscan-accelerated regex matching with live credential validation to find and verify leaked secrets across your entire codebase.” [source](https://github.com/praetorian-inc/titus)

### TruffleHog

**classical-method** · by Truffle Security · needs about 0.2 GB of memory (estimate) · runs on cpu, apple, nvidia, amd · licence: AGPL-3.0 · released 2016-12 · active

- **What it does:** Detector-per-service scanner that finds credentials in git, filesystems, buckets and chat exports, then verifies them by calling the provider, so results are labelled verified or unverified.
- **Good at:** Hundreds of provider-specific detectors; verified/unverified triage; scans many source types.
- **Weak at:** Verification sends found secrets to third-party APIs, which some teams cannot allow; AGPL licence matters if you embed it; individual detectors still produce false positives.
- **What people say:** The most-commented issues are individual detectors over-matching (GitHub zipball URLs read as tokens, GitLab detector hitting Docker arguments, a PagerDuty key detector) and verifiers reporting a Teams webhook as verified when it is not.
- **Links:** [Repo](https://github.com/trufflesecurity/trufflehog)
- **Discussion:** [1](https://github.com/trufflesecurity/trufflehog/issues/4364) · [2](https://github.com/trufflesecurity/trufflehog/issues/4756) · [3](https://github.com/trufflesecurity/trufflehog/issues/2693)
- **Popularity:** 29,861 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47584910) · [2](https://news.ycombinator.com/item?id=47537011) · [3](https://news.ycombinator.com/item?id=47537054)

### DeepSecrets

**classical-method** · by Avito · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023-04 · stale

- **What it does:** Python scanner that tokenises code and reads its structure so it can catch secrets without fixed prefixes, instead of pure regex.
- **Good at:** Context-aware detection of generic secrets in code.
- **Weak at:** Not updated since late 2023; slower and less polished than newer tools.
- **Research note (no link, unverified):** Prowl's README describes it as an example of an ML or semantic tool that reads prose but struggles on structured keys.
- **Links:** [Repo](https://github.com/avito-tech/deepsecrets)
- **Popularity:** 193 GitHub stars · licence on record: MIT

### detect-secrets

**classical-method** · by Yelp · needs about 0.1 GB of memory (estimate) · runs on cpu, apple, nvidia, amd · licence: Apache-2.0 · released 2017-12 · stale

- **What it does:** Python plugin-based scanner built around a baseline file, so teams can adopt it on a messy repo and block only new secrets.
- **Good at:** Baseline-and-audit workflow; pre-commit friendly; extensible plugin model.
- **Weak at:** Slow release cadence (last tagged release is from 2024); fewer detectors than newer tools; no live validation.
- **What people say:** A long-running thread asks what the future of the project is after its original maintainers left Yelp, and points at IBM's fork as a maintained alternative.
- **Links:** [Repo](https://github.com/Yelp/detect-secrets)
- **Discussion:** [1](https://github.com/Yelp/detect-secrets/issues/473)
- **Popularity:** 4,687 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47324127) · [2](https://news.ycombinator.com/item?id=45814590)

### git-secrets

**classical-method** · by AWS Labs · needs about 50 MB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 · released 2015-07 · stale

- **What it does:** Shell tool of git hooks that rejects commits matching a pattern list, with AWS key patterns built in.
- **Good at:** Dead simple to install as a hook; no runtime dependencies.
- **Weak at:** Limited rule set beyond AWS; no entropy or history scanning sophistication; little recent activity.
- **Research note (no link, unverified):** No recent threads read; commonly cited in older comparisons as the minimal option.
- **Links:** [Repo](https://github.com/awslabs/git-secrets)
- **Popularity:** 13,452 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50408962) · [2](https://news.ycombinator.com/item?id=46405640)

### Nosey Parker

**classical-method** · by Praetorian · needs about 0.2 GB of memory (estimate) · runs on cpu, apple, nvidia, amd · licence: Apache-2.0 · released 2022-11 · superseded

- **What it does:** Rust scanner for text and git history with a triage-oriented report and a well-regarded rule set; the repository is now archived.
- **Good at:** Fast scanning with a human-friendly review workflow.
- **Weak at:** No longer developed; last tagged release is from 2025-05.
- **Research note (no link, unverified):** Praetorian's follow-up, Titus, states that its rules come from Nosey Parker and Kingfisher, which is how most people now encounter it.
- **Links:** [Repo](https://github.com/praetorian-inc/noseyparker)
- **Popularity:** 2,344 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Nosey Parker is a CLI tool that finds secrets and sensitive information in textual data.” “Nosey Parker is a rule-based system that uses regular expressions.” [source](https://github.com/praetorian-inc/noseyparker)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41333641) · [2](https://news.ycombinator.com/item?id=40584289)

## Where to watch

- github.com/gitleaks/gitleaks and github.com/betterleaks/betterleaks
- github.com/trufflesecurity/trufflehog
- github.com/mongodb/kingfisher and github.com/praetorian-inc/titus
- Hugging Face search for secret-detection token classifiers
- r/netsec and r/devsecops
