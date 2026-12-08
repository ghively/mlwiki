# Phishing and spam email classification

*Family: [Documents & text](README.md) · 11 entries · maturity: mature · researched 2026-12-02*

Decides whether an email (or SMS or chat message) is phishing, scam, spam or legitimate from its text and, in mail servers, its headers, links and sender reputation.

**Uses:** Self-hosted mail filtering; Triage of reported phishing mail; SMS and chat scam screening; Pre-screening mail that AI agents will read; Moderation in forums and games

## State of play

Production mail filtering is still a layered rules-and-statistics job: Apache SpamAssassin and rspamd combine scored rules, DNS blocklists, authentication checks and Bayesian classifiers, and self-hosters report they get very good results once Bayes has learned from their own mail. Neural models are an added signal, not a replacement. On the Hub there are dozens of BERT and DistilBERT phishing or spam fine-tunes (mostly English, trained on public Kaggle-style corpora), a few recent multilingual models (Horizon-Labs on mmBERT, Bulwark for Turkish), and small fine-tuned LLMs. They all see only text, so they miss sender reputation, links, attachments and headers, and they tend to flag genuine automated notices as scams. rspamd (3.9+) has an optional GPT plugin that can call a local Ollama model, and hobby IMAP daemons use LLM reasoning for phishing. One paper comparing filters on a shared corpus found a plain Bayes filter rivalling DistilBERT while SpamAssassin defaults scored poorly, which matches the community advice to calibrate on your own mail. Open problems: calibration, drift as scam styles change, multilingual coverage, and no widely trusted open real-world benchmark.

## What's still missing

No open phishing-email model looks at headers, links, attachments and sender reputation together; open models are text-only fine-tunes on small public datasets, and there is no trusted open benchmark of recent real-world phishing.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Apache SpamAssassin](#apache-spamassassin) | tool-app | 0.3 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Authentication and blocklist checks (SPF, DKIM, DMARC, DNS blocklists)](#authentication-and-blocklist-checks-spf-dkim-dmarc-dns-blocklists) | classical-method | <1 MB | ≤16 GB | cpu, mcu | n/a (standards and DNS data) | active |
| [bert-finetuned-phishing](#bert-finetuned-phishing) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Community spam fine-tunes (dima806 DistilBERT/RoBERTa, RUSpam DeBERTa, mshenoda roberta-spam)](#community-spam-fine-tunes-dima806-distilbertroberta-ruspam-deberta-mshenoda-roberta-spam) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 or MIT (RUSpam spamNS_v1 is CC-BY-NC-4.0) | maintained |
| [Fine-tuned small LLMs for scam and phishing (Llama-3.1-8B GGUF, Qwen2.5-1.5B scam-detector, scamshield-0.5b)](#fine-tuned-small-llms-for-scam-and-phishing-llama-31-8b-gguf-qwen25-15b-scam-detector-scamshield-05b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 for the Qwen builds; Llama 3.1 community licence for the Llama build | active |
| [Horizon-Labs phishing-scam-detector-base](#horizon-labs-phishing-scam-detector-base) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | active |
| [Naive-Bayes mail filters (bogofilter, SpamBayes, SpamAssassin and rspamd Bayes)](#naive-bayes-mail-filters-bogofilter-spambayes-spamassassin-and-rspamd-bayes) | classical-method | 50 MB | ≤16 GB | cpu, mcu | GPL (bogofilter); varies by project | maintained |
| [phishing-email-detection-distilbert_v2.4.1](#phishing-email-detection-distilbert_v241) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | maintained |
| [rspamd](#rspamd) | tool-app | 0.3 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [urlbert-tiny-v4-phishing-classifier](#urlbert-tiny-v4-phishing-classifier) | neural-model | 50 MB | ≤16 GB | cpu, mcu, browser, phone | Apache-2.0 | maintained |
| [bert-tiny spam detectors (SMS and Enron)](#bert-tiny-spam-detectors-sms-and-enron) | neural-model | 50 MB | ≤16 GB | cpu, mcu, phone, browser | Apache-2.0 (Enron model); not declared on the SMS card | stale |

## Entries

### Apache SpamAssassin

**tool-app** · by Apache Software Foundation · n/a (rules, DNS lists, Bayes) params · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2001 · maintained

- **What it does:** A Perl mail filter that scores messages with plain-text rules, DNS blocklists, collaborative databases and a Bayesian classifier; version 4.0.2 (August 2025) added a Redirector plugin and Perl 5.42 support.
- **Good at:** Mature, explainable, editable rules; with Bayes trained on your own mail it gets very strong in self-hosted setups.
- **Weak at:** Out-of-the-box accuracy is weak on some modern corpora and needs ongoing sa-update and Bayes training; Perl and relatively heavy; no neural component.
- **What people say:** HN self-hosters say stock Postfix plus SpamAssassin plus Bayes gets very close to perfect once trained, though one 2023-era commenter reported a high false-negative rate and another called the accuracy on their setup terrible. A 2025 comparison paper found default SpamAssassin scored poorly next to a Bayes filter on one corpus.
- **Links:** [Repo](https://github.com/apache/spamassassin) · [Home](https://spamassassin.apache.org/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=5441542) · [2](https://news.ycombinator.com/item?id=35527299) · [3](https://arxiv.org/pdf/2605.11619)
- **Popularity:** 345 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35647475) · [2](https://news.ycombinator.com/item?id=28272921) · [3](https://news.ycombinator.com/item?id=24403391)

### Authentication and blocklist checks (SPF, DKIM, DMARC, DNS blocklists)

**classical-method** · by community (IETF standards) · needs about <1 MB of memory (estimate) · runs on cpu, mcu · licence: n/a (standards and DNS data) · released 2000s · active

- **What it does:** Deterministic sender checks that SpamAssassin and rspamd score alongside content; authentication results are strong evidence for or against spoofing.
- **Good at:** Catches spoofed brands and bulk sources that no text-only model can see.
- **Weak at:** Cannot judge message content; a properly authenticated sender can still send scams, as one HN thread on forged-looking mail shows.
- **What people say:** A practitioner HN thread notes that failing authentication does not trigger abuse feedback loops while user spam reports do.
- **Discussion:** [1](https://news.ycombinator.com/item?id=31591393)

### bert-finetuned-phishing

**neural-model** · by ealvaradob · 0.34B (bert-large-uncased) params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-12 · maintained

- **What it does:** A BERT-large classifier for phishing in URLs, emails, SMS and website content, trained on the author's public phishing dataset.
- **Good at:** Covers four channels in one model.
- **Weak at:** English only; ordinary false-positive rate means some legitimate messages get flagged; validation loss rose while accuracy improved, hinting at overfitting; larger than needed.
- **What people say:** Appears in write-ups on BERT phishing detection; one public GitHub project built on a BERT phishing classifier reported a very high false-positive rate in practice, so local calibration is advised.
- **Links:** [Hugging Face](https://huggingface.co/ealvaradob/bert-finetuned-phishing)
- **Family** (as declared on Hugging Face): fine-tuned from [google-bert/bert-large-uncased](https://huggingface.co/google-bert/bert-large-uncased)
- **Discussion:** [1](https://github.com/mr-deva/ai_phishing_detection) · [2](https://www.splunk.com/en_us/blog/security/deep-learning-in-security-text-based-phishing-email-detection-with-bert-model.html)
- **Popularity:** 36 Hugging Face likes · 3,298 recent downloads · licence on record: apache-2.0

### Community spam fine-tunes (dima806 DistilBERT/RoBERTa, RUSpam DeBERTa, mshenoda roberta-spam)

**neural-model** · by community · 66M-125M (RUSpam 82M) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 or MIT (RUSpam spamNS_v1 is CC-BY-NC-4.0) · released 2023-2024 · maintained

- **What it does:** A handful of English and Russian email or message spam classifiers; RUSpam targets Russian spam with a DeBERTa model.
- **Good at:** Quick starting points and language-specific coverage (Russian).
- **Weak at:** Little documentation of data or limits; English models trained on classic public corpora.
- **Research note (no link, unverified):** No threads found; usage visible only through downloads.
- **Links:** [Hugging Face](https://huggingface.co/RUSpam/spam_deberta_v4)
- **Popularity:** 9 Hugging Face likes · 394 recent downloads · licence on record: mit

### Fine-tuned small LLMs for scam and phishing (Llama-3.1-8B GGUF, Qwen2.5-1.5B scam-detector, scamshield-0.5b)

**neural-model** · by community · 0.5B-8B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 for the Qwen builds; Llama 3.1 community licence for the Llama build · released 2024-2026 · active

- **What it does:** Instruction-tuned small LLMs that classify messages or explain why they look like scams, distributed as GGUF for llama.cpp and Ollama.
- **Good at:** Can reason about context and explain; plug into Ollama and rspamd's GPT plugin.
- **Weak at:** Slower than encoder classifiers; little validation; scam styles change faster than the training data.
- **What people say:** A hobby HN project used LLM reasoning in an IMAP daemon to catch phishing; the rspamd docs warn the plugin's reason text is untrusted and may leak details to recipients.
- **Links:** [Hugging Face](https://huggingface.co/mradermacher/bsis-qwen2.5-1.5b-scam-detector-GGUF)
- **Family** (as declared on Hugging Face): quantized from [harshcasper/bsis-qwen2.5-1.5b-scam-detector](https://huggingface.co/harshcasper/bsis-qwen2.5-1.5b-scam-detector)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47116701) · [2](https://docs.rspamd.com/modules/gpt)
- **Popularity:** 1,775 recent downloads · licence on record: apache-2.0

### Horizon-Labs phishing-scam-detector-base

**neural-model** · by Horizon-Labs · 307M (mmBERT-base) params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A multilingual three-way classifier (fraud, spam, legitimate) for emails, SMS, chat and social messages in about 37 tagged languages, distilled from a larger LLM teacher; ONNX builds for CPU and Transformers.js.
- **Good at:** Multilingual, includes a spam-versus-fraud split; ships a threshold recipe and a sibling model for Turkish SMS (bulwark-scam-detector).
- **Weak at:** Text only; truncates emails at 384 tokens; flags genuine automated notifications as scams in a real Turkish inbox; trained on synthetic data; weaker on rare languages and new scam types.
- **Research note (no link, unverified):** No third-party threads yet; the card openly reports its false-positive behaviour on real notifications and advises raising the threshold.
- **Links:** [Hugging Face](https://huggingface.co/Horizon-Labs/phishing-scam-detector-base)
- **Family** (as declared on Hugging Face): quantized from [mmBERT (small, base)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#mmbert-small-base)
- **Popularity:** 1 Hugging Face likes · 999 recent downloads · licence on record: apache-2.0

### Naive-Bayes mail filters (bogofilter, SpamBayes, SpamAssassin and rspamd Bayes)

**classical-method** · by community · n/a (word-frequency statistics) params · needs about 50 MB of memory (estimate) · runs on cpu, mcu · licence: GPL (bogofilter); varies by project · released 2002 (Paul Graham's essay era) · maintained

- **What it does:** Per-user statistical filters trained on your own spam and ham, inspired by Graham's 'A Plan for Spam'; bogofilter is the standalone C implementation.
- **Good at:** Learns your mail; tiny and fast; hard to evade with generic campaigns.
- **Weak at:** Needs ongoing training; no knowledge of links or headers beyond tokens; weak on targeted phishing.
- **What people say:** An old HN thread traces Bayes filters back to Graham and bogofilter; a 2025 corpus comparison had a plain Bayes filter close to DistilBERT.
- **Links:** [Home](http://www.catb.org/~esr/bogofilter/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=19817445) · [2](https://arxiv.org/pdf/2605.11619)

### phishing-email-detection-distilbert_v2.4.1

**neural-model** · by cybersectony · 67M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2024-10 · maintained

- **What it does:** A DistilBERT fine-tune for emails and URLs on a roughly 200k-row custom dataset; there is a Transformers.js/ONNX conversion.
- **Good at:** Small and fast; one of the most downloaded phishing models on the Hub.
- **Weak at:** English only; label map is confusing (no 'phishing_email' label, two phishing URL labels); no limitations section; reported scores come with no evaluation detail.
- **What people say:** Heavily downloaded, but the card's own ambiguities are the main complaint; practitioners should treat headline scores on Kaggle-style data as optimistic.
- **Links:** [Hugging Face](https://huggingface.co/cybersectony/phishing-email-detection-distilbert_v2.4.1)
- **Family** (as declared on Hugging Face): fine-tuned from [DistilBERT and DistilRoBERTa](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#distilbert-and-distilroberta)
- **Discussion:** [1](https://github.com/mr-deva/ai_phishing_detection)
- **Popularity:** 32 Hugging Face likes · 311,079 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This model is based on DistilBERT and has been fine-tuned for multilabel classification of Emails and URLs as safe or potentially phishing.” [source](https://huggingface.co/cybersectony/phishing-email-detection-distilbert_v2.4.1)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is based on DistilBERT and has been fine-tuned for multilabel classification of Emails and URLs as safe or potentially phishing.” [source](https://huggingface.co/cybersectony/phishing-email-detection-distilbert_v2.4.1)

### rspamd

**tool-app** · by Vsevolod Stakhov / rspamd project · n/a (rules, OSBF-Bayes, fuzzy hashes, optional neural and GPT modules) params · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** A fast C mail-filtering daemon with scored rules, an OSBF-Bayes classifier using 5-gram input, a neural-network module, fuzzy hashing, fastText language detection and, since 3.9, a GPT plugin that can call OpenAI or a local Ollama model as one extra signal.
- **Good at:** Very light and fast in practice; non-blocking design; modern MTA integration; LLM signal can be fully local via Ollama.
- **Weak at:** Learning curve and configuration depth; the GPT plugin's default context search points to a third-party endpoint and its reason header is untrusted text; Redis is needed for caching and context.
- **What people say:** HN commenters call it very light and fast and say it works like a charm with Postfix and Dovecot; one said its Bayes is a very small part at large scale; head-to-head accuracy against SpamAssassin was described as similar years ago.
- **Links:** [Repo](https://github.com/rspamd/rspamd) · [Home](https://docs.rspamd.com/modules/gpt)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9545714)
- **Popularity:** 2,582 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Each message is analysed by Rspamd and given a verdict that might be used by MTA for further processing (e.g. to reject a message, or add a special header indicating spam) along with other information, such as possible DKIM signature or modifications suggested for a message.” “Rspamd can act as a Milter allowing direct interaction with popular MTA systems, such as Postfix or Sendmail.” [source](https://github.com/rspamd/rspamd)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9547574) · [2](https://news.ycombinator.com/item?id=9547513) · [3](https://news.ycombinator.com/item?id=9547307) · [4](https://github.com/rspamd/rspamd/issues/3956)

### urlbert-tiny-v4-phishing-classifier

**neural-model** · by CrabInHoney · 4M params · needs about 50 MB of memory (estimate) · runs on cpu, mcu, browser, phone · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** A tiny BERT that classifies a URL string as phishing or benign; see the separate Phishing URL detection category for the wider field.
- **Good at:** Link-level signal at almost no cost, which text-only email models lack.
- **Weak at:** Looks only at the URL string, not page content or reputation.
- **Research note (no link, unverified):** No discussion found.
- **Links:** [Hugging Face](https://huggingface.co/CrabInHoney/urlbert-tiny-v4-phishing-classifier)
- **Family** (as declared on Hugging Face): fine-tuned from [CrabInHoney/urlbert-tiny-base-v4](https://huggingface.co/CrabInHoney/urlbert-tiny-base-v4); superseded by [CrabInHoney/urlbert-tiny-v5](https://huggingface.co/CrabInHoney/urlbert-tiny-v5)
- **Popularity:** 3 Hugging Face likes · 1,855 recent downloads · licence on record: apache-2.0

### bert-tiny spam detectors (SMS and Enron)

**neural-model** · by mrm8488 · 4.4M params · needs about 50 MB of memory (estimate) · runs on cpu, mcu, phone, browser · licence: Apache-2.0 (Enron model); not declared on the SMS card · released 2022 · stale

- **What it does:** Tiny BERT fine-tunes for SMS spam and Enron email spam; among the smallest transformer spam filters.
- **Good at:** Runs anywhere; useful as a toy or a first-stage filter.
- **Weak at:** Old public corpora that do not reflect modern spam; short context.
- **Research note (no link, unverified):** Popular as a tutorial example; no discussion of real-world use found.
- **Links:** [Hugging Face](https://huggingface.co/mrm8488/bert-tiny-finetuned-sms-spam-detection)
- **Popularity:** 58 Hugging Face likes · 85,083 recent downloads

## Where to watch

- rspamd and spamassassin release notes
- Horizon-Labs and Bulwark scam detectors on the Hub
- HN threads on self-hosted mail filtering and LLM triage
- phishing corpora and comparison papers on arXiv
