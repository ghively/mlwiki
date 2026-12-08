# Mail spam filtering (in-server)

*Family: [Security & ops](README.md) · 7 entries · maturity: mature · researched 2026-12-02*

Scores incoming email as spam or ham inside the mail server using rules, reputation lookups, statistical learning and, optionally, small neural or language models.

**Uses:** self-hosted mail servers (Postfix, Stalwart, Mailcow-style stacks); per-user training from the Junk folder; catching phishing and bulk mail before delivery

## State of play

In practice mail spam is a scoring engine with many tests, and the learned part is a Bayes-style classifier trained on your own mail. Rspamd is the dominant modern engine: it has a statistical classifier on Redis, a neural module that has moved from symbol-pattern learning to FastText embeddings in 4.0, and an optional GPT plugin that can call OpenAI or a local Ollama. Apache SpamAssassin remains widely deployed and still gets steady maintenance work, and Bogofilter is the lightweight Bayesian option. Stalwart, the all-in-one Rust mail server, bundles a statistical filter that learns from Junk-folder moves; its LLM classifier requires an Enterprise licence. HF phishing and spam classifiers exist but practitioners show they fail on LLM-written spear phishing and flag legitimate banking links.

## What's still missing

No small open model that reads message content and beats Bayes on modern, LLM-written phishing; learned filters mostly run on your own mail. SpamBayes, DSPAM and CRM114-era tools are historic and were not re-verified.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Apache SpamAssassin](#apache-spamassassin) | tool-app | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Bogofilter](#bogofilter) | classical-method | 50 MB | ≤16 GB | cpu | GPL-2.0 (per the project; the homepage I read does not state it) | maintained |
| [phishing-email-detection-distilbert](#phishing-email-detection-distilbert) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | maintained |
| [Rspamd](#rspamd) | tool-app | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Stalwart spam and phishing filter](#stalwart-spam-and-phishing-filter) | tool-app | 0.5 GB | ≤16 GB | cpu | AGPL-3.0 (core); AI classifier requires Enterprise licence | active |
| [bert-finetuned-phishing](#bert-finetuned-phishing) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [bert-tiny-finetuned-enron-spam-detection](#bert-tiny-finetuned-enron-spam-detection) | neural-model | 0.1 GB | ≤16 GB | cpu, browser | not stated on the Hub | stale |

## Entries

### Apache SpamAssassin

**tool-app** · by Apache Software Foundation · n/a (rules plus Bayes) params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2001 · maintained

- **What it does:** Perl scoring framework with local and network tests, plugins, Bayesian learning and collaborative lists; the long-standing default filter on small mail servers.
- **Good at:** Huge installed base and documentation; rules updated centrally; plugs into almost any MTA.
- **Weak at:** Slower than Rspamd; Perl and heavy network tests; Bayes storage needs tuning.
- **Research note (no link, unverified):** Recent work on the project is HTML rendering optimisation and fixing MySQL Bayes deadlocks, which fits its reputation as stable and slow-moving.
- **Links:** [Repo](https://github.com/apache/spamassassin) · [Home](https://spamassassin.apache.org/)
- **Popularity:** 345 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35647475) · [2](https://news.ycombinator.com/item?id=28272921)

### Bogofilter

**classical-method** · by community · needs about 50 MB of memory (estimate) · runs on cpu · licence: GPL-2.0 (per the project; the homepage I read does not state it) · released 2002 · maintained

- **What it does:** Small C Bayesian filter that classifies messages as spam or ham from a learned word database and plugs into procmail, maildrop and desktop mail clients.
- **Good at:** Tiny, fast, scriptable; ideal for a single-user server.
- **Weak at:** No network tests or modern authentication checks; relies entirely on your training.
- **Research note (no link, unverified):** Homepage lists a 1.3.0 release candidate; I found no recent forum threads.
- **Links:** [Home](https://bogofilter.sourceforge.io/)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9051586) · [2](https://news.ycombinator.com/item?id=9053089) · [3](https://news.ycombinator.com/item?id=46091034) · [4](https://news.ycombinator.com/item?id=38076368)

### phishing-email-detection-distilbert

**neural-model** · by cybersectony · 67M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2024-10 · maintained

- **What it does:** A DistilBERT classifier with four output classes for phishing in email and URLs, very popular on the Hub with an ONNX port for browsers.
- **Good at:** Cheap first-pass triage of suspicious email text.
- **Weak at:** The saved config does not name the four labels, so users must map LABEL_0 to LABEL_3 themselves; not designed to replace server-side authentication checks.
- **What people say:** A Hub thread asks how people map the four unnamed outputs to email and URL classes in a real mail-security workflow.
- **Links:** [Hugging Face](https://huggingface.co/cybersectony/phishing-email-detection-distilbert_v2.4.1)
- **Family** (as declared on Hugging Face): fine-tuned from [DistilBERT and DistilRoBERTa](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#distilbert-and-distilroberta)
- **Discussion:** [1](https://huggingface.co/cybersectony/phishing-email-detection-distilbert_v2.4.1/discussions/2)
- **Popularity:** 32 Hugging Face likes · 311,079 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is based on DistilBERT and has been fine-tuned for multilabel classification of Emails and URLs as safe or potentially phishing.” [source](https://huggingface.co/cybersectony/phishing-email-detection-distilbert_v2.4.1)

### Rspamd

**tool-app** · by community (Vsevolod Stakhov and contributors) · n/a (Bayes, small neural net, optional FastText embeddings) params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2013-04 · active

- **What it does:** Event-driven C spam engine with regex and map rules, DNS lists, SPF/DKIM/DMARC, a multiclass Bayes classifier in Redis, a neural module (symbol-based, FastText embeddings from 4.0, or LLM embeddings) and an optional GPT plugin for OpenAI or Ollama.
- **Good at:** Throughput of hundreds of messages per second; learns from your traffic; local FastText and Ollama options keep data on the box.
- **Weak at:** Needs Redis; the default symbol-based neural mode does not read message content; quantized FastText models are 100 to 200 MB but full ones are several GB; confusing stale-profile log noise.
- **What people say:** Users report the neural module flooding logs with stale profile warnings after upgrades with no documented way to clear the untrained profile, and an old report that Bayes classified before enough training data existed was closed as wontfix for the SQLite backend.
- **Links:** [Repo](https://github.com/rspamd/rspamd) · [Home](https://rspamd.com/)
- **Discussion:** [1](https://github.com/rspamd/rspamd/issues/6135) · [2](https://github.com/rspamd/rspamd/issues/2251)
- **Popularity:** 2,582 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Each message is analysed by Rspamd and given a verdict that might be used by MTA for further processing (e.g. to reject a message, or add a special header indicating spam) along with other information, such as possible DKIM signature or modifications suggested for a message.” “Rspamd can act as a Milter allowing direct interaction with popular MTA systems, such as Postfix or Sendmail.” [source](https://github.com/rspamd/rspamd)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9547574) · [2](https://news.ycombinator.com/item?id=9547513) · [3](https://news.ycombinator.com/item?id=9547307) · [4](https://github.com/rspamd/rspamd/issues/3956)

### Stalwart spam and phishing filter

**tool-app** · by Stalwart Labs · n/a (statistical classifier, optional LLM) params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 (core); AI classifier requires Enterprise licence · released 2023-03 · active

- **What it does:** Built-in filter in the Rust mail server using rules, DNS lists, Pyzor digests, spam traps and a statistical classifier that learns from Junk-folder moves; an optional AI classifier talks to OpenAI-compatible, Anthropic, Gemini or Ollama models.
- **Good at:** No separate daemon to run; downloads its rule set on first start; per-server learning with address-book integration.
- **Weak at:** The statistical model needs at least 100 spam and 100 ham samples before it tags mail; the LLM classifier needs a paid Enterprise licence.
- **What people say:** A user thread about messages that cannot be moved out of the Junk folder shows the training loop depends on clients moving mail correctly; the maintainer suspected a client folder-mapping issue.
- **Links:** [Repo](https://github.com/stalwartlabs/stalwart) · [Home](https://stalw.art/docs/spamfilter/overview)
- **Discussion:** [1](https://github.com/stalwartlabs/stalwart/issues/670)
- **Popularity:** 16,731 GitHub stars

### bert-finetuned-phishing

**neural-model** · by ealvaradob · BERT-class (size not on the Hub) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-12 · stale

- **What it does:** A BERT classifier for phishing in URLs, emails, SMS and web pages.
- **Good at:** Broad input types in a single small checkpoint.
- **Weak at:** Weak on LLM-written spear phishing and flagged real banking sites as phishing in user tests; the author says it is weaker on URLs than on prose.
- **What people say:** A user ran 253 LLM-generated spear-phishing emails and found it flagged only a small share; another found genuine bank login URLs flagged, and the author replied that BERT is a language model and VirusTotal-style threat intelligence should be used alongside.
- **Links:** [Hugging Face](https://huggingface.co/ealvaradob/bert-finetuned-phishing)
- **Family** (as declared on Hugging Face): fine-tuned from [google-bert/bert-large-uncased](https://huggingface.co/google-bert/bert-large-uncased)
- **Discussion:** [1](https://huggingface.co/ealvaradob/bert-finetuned-phishing/discussions/2) · [2](https://huggingface.co/ealvaradob/bert-finetuned-phishing/discussions/5)
- **Popularity:** 36 Hugging Face likes · 3,298 recent downloads · licence on record: apache-2.0

### bert-tiny-finetuned-enron-spam-detection

**neural-model** · by mrm8488 · 4.4M params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: not stated on the Hub · released 2022-10 · stale

- **What it does:** A BERT-tiny fine-tuned on the old Enron email corpus for spam versus ham.
- **Good at:** Tiny baseline for teaching or quick experiments.
- **Weak at:** Enron-era mail is very different from modern spam and phishing.
- **Research note (no link, unverified):** Only automated maintenance threads; mostly used as a sibling of the better-known SMS model.
- **Links:** [Hugging Face](https://huggingface.co/mrm8488/bert-tiny-finetuned-enron-spam-detection)
- **Popularity:** 9 Hugging Face likes · 11,633 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is a fine-tuned version of google/bert_uncased_L-2_H-128_A-2 (aka BERT-Tiny) on an SetFit/enron_spam for Spam Dectection downstream task.” [source](https://huggingface.co/mrm8488/bert-tiny-finetuned-enron-spam-detection)

## Where to watch

- github.com/rspamd/rspamd releases
- spamassassin.apache.org announcements
- github.com/stalwartlabs/stalwart
- r/selfhosted and r/emailprivacy for mail-server filter reports
