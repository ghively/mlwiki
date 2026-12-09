# Phishing URL detection

*Family: [Security & ops](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-02*

Flags links and web pages that are trying to steal credentials, from the URL text alone or from how the page looks and behaves.

**Uses:** Chat and email link scanning; Browser extensions; Mail-gateway triage of unknown links; Brand-impersonation monitoring

## State of play

The newest small models are URL-only encoders: CrabInHoney's urlbert-tiny family (v4 classifiers at 3.7M parameters, and v6, a 2M-parameter ModernBERT encoder with ten classification heads trained on public datasets) are tiny enough for a browser or a router, though they are one-person projects. The most downloaded Hub models are older fine-tunes of large general models (a BERT-large phishing classifier, a DistilBERT URL classifier, a DistilBERT email classifier with ONNX copies for the browser); Hub discussions show they misfire on genuine bank links and are weak against LLM-written spear phishing. A separate, more robust research line looks at the rendered page: Phishpedia and PhishIntention (both CC0 repos) detect logos and credential forms in a screenshot and compare with a brand list. Everything else in practice is list-based (Phishing.Database, blocklists) and classical lexical features with gradient boosting. Open problems are distribution shift (models trained on one public dataset), lookalike domains, and pages that cloak from scanners.

## What's still missing

No open URL classifier whose reported behaviour is independent of its training dataset; the small models are trained and scored on the same public set, and nothing handles cloaked or time-limited phishing pages well.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Lexical URL features plus random forest or gradient boosting](#lexical-url-features-plus-random-forest-or-gradient-boosting) | classical-method | 0.1 GB | ≤16 GB | cpu | n/a (method) | active |
| [Lookyloo](#lookyloo) | tool-app | ? | ? | cpu | licence file in repo (GitHub: NOASSERTION) | active |
| [Phishing URL feeds (Phishing.Database, JPCERT/CC phishurl-list)](#phishing-url-feeds-phishingdatabase-jpcertcc-phishurl-list) | classical-method | 50 MB | ≤16 GB | cpu | MIT (Phishing.Database); none stated (JPCERT list) | active |
| [PhishIntention](#phishintention) | neural-model | ? | ? | cpu, nvidia | CC0-1.0 (repository) | maintained |
| [Phishpedia](#phishpedia) | neural-model | ? | ? | cpu, nvidia | CC0-1.0 (repository) | maintained |
| [protectai/codebert-base-Malicious_URLs-onnx](#protectaicodebert-base-malicious_urls-onnx) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, browser | not stated on the card | maintained |
| [urlbert-tiny-v4 malicious-URL classifier](#urlbert-tiny-v4-malicious-url-classifier) | neural-model | 50 MB | ≤16 GB | cpu, browser, phone | Apache-2.0 | maintained |
| [urlbert-tiny-v4 phishing classifier](#urlbert-tiny-v4-phishing-classifier) | neural-model | 50 MB | ≤16 GB | cpu, browser, phone, nvidia | Apache-2.0 | maintained |
| [urlbert-tiny-v6 (encoder with 10 classification heads)](#urlbert-tiny-v6-encoder-with-10-classification-heads) | neural-model | 20 MB | ≤16 GB | cpu, browser, phone, mcu | Apache-2.0 | active |
| [cybersectony phishing-email-detection-distilbert (and ONNX copies)](#cybersectony-phishing-email-detection-distilbert-and-onnx-copies) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | stale |
| [ealvaradob/bert-finetuned-phishing](#ealvaradobbert-finetuned-phishing) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | stale |
| [kmack/malicious-url-detection](#kmackmalicious-url-detection) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | stale |
| [URLNet](#urlnet) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [URLTran](#urltran) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | none declared | stale |

## Entries

### Lexical URL features plus random forest or gradient boosting

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: n/a (method) · released 2010s · active

- **What it does:** Hand-built features such as URL length, number of dots, digits, special characters, host age and TLD fed to scikit-learn trees; dozens of hobby repos do exactly this, usually in browser-extension demos.
- **Good at:** Microseconds, explainable, easy to retrain with your own data.
- **Weak at:** Easy to evade; the public datasets are small and unrepresentative.
- **Research note (no link, unverified):** Most phishing-URL repos on GitHub with a few dozen stars are this approach, which tells you how low the barrier is and how little production use there is.

### Lookyloo

**tool-app** · by Lookyloo project · memory need unknown · runs on cpu · licence: licence file in repo (GitHub: NOASSERTION) · released 2017-07 · active

- **What it does:** A web interface that captures a website in a headless browser and shows the tree of domains it calls, helping you see what a suspicious link actually loads.
- **Good at:** Safe inspection and evidence for analysts, active in 2026.
- **Weak at:** An analysis aid, not a classifier.
- **Links:** [Repo](https://github.com/Lookyloo/lookyloo)
- **Popularity:** 792 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Lookyloo is a web interface that allows you to capture and map the journey of a website page.” [source](https://github.com/Lookyloo/lookyloo)
- **Discussions that name it:** [1](https://github.com/Lookyloo/lookyloo/issues/1095) · [2](https://github.com/Lookyloo/lookyloo/issues/37)

### Phishing URL feeds (Phishing.Database, JPCERT/CC phishurl-list)

**classical-method** · by community; JPCERT/CC · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT (Phishing.Database); none stated (JPCERT list) · released 2018 · active

- **What it does:** Curated lists of known phishing domains and URLs, with Phishing.Database validating liveness using PyFunceble, usable as blocklists or training data.
- **Good at:** Fast, exact lookups for known bad links.
- **Weak at:** Lag behind new campaigns.
- **Links:** [Repo](https://github.com/Phishing-Database/Phishing.Database)
- **Popularity:** 1,650 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Phishing-Database/Phishing.Database/issues/1067) · [2](https://github.com/Phishing-Database/Phishing.Database/issues/969) · [3](https://github.com/Phishing-Database/Phishing.Database/issues/1091) · [4](https://github.com/Phishing-Database/Phishing.Database/issues/2325) · [5](https://github.com/Phishing-Database/Phishing.Database/issues/1125)

### PhishIntention

**neural-model** · by lindsey98 (research group; USENIX Security 2022) · layout detector, OCR Siamese logo matcher, credential classifier params · memory need unknown · runs on cpu, nvidia · licence: CC0-1.0 (repository) · released 2021-03 · maintained

- **What it does:** Extends Phishpedia: detects page elements, matches logos with OCR help, decides whether the page asks for credentials and can click login links to reach a credential page before ruling, so it reasons about both brand and credential-taking intent.
- **Good at:** Fewer false positives than brand-only matching, by design; handles pages where the login form is one click away.
- **Weak at:** Heavier pipeline with dynamic clicking; research code.
- **Links:** [Repo](https://github.com/lindsey98/PhishIntention)
- **Popularity:** 264 GitHub stars · licence on record: CC0-1.0
- **Discussions that name it:** [1](https://github.com/lindsey98/PhishIntention/issues/2) · [2](https://github.com/lindsey98/PhishIntention/issues/29) · [3](https://github.com/lindsey98/PhishIntention/issues/31) · [4](https://github.com/lindsey98/PhishIntention/issues/20) · [5](https://github.com/lindsey98/PhishIntention/issues/18)

### Phishpedia

**neural-model** · by lindsey98 (research group; USENIX Security 2021) · object detector plus Siamese logo matcher params · memory need unknown · runs on cpu, nvidia · licence: CC0-1.0 (repository) · released 2021-05 · maintained

- **What it does:** Looks at a page screenshot, detects logos and matches them against a reference brand list; if a known brand logo appears on a domain that is not that brand's, it says phishing and names the target brand.
- **Good at:** Interpretable (it tells you which brand is being imitated) and not tied to the URL string.
- **Weak at:** Needs a rendered screenshot and a brand reference list; pages without a logo slip through.
- **What people say:** Issues are mostly users asking how domain matching works, training and evaluation problems, how the logo classification task is set up, and a problem after loading the reference list.
- **Links:** [Repo](https://github.com/lindsey98/Phishpedia)
- **Discussion:** [1](https://github.com/lindsey98/Phishpedia/issues/16) · [2](https://github.com/lindsey98/Phishpedia/issues/18) · [3](https://github.com/lindsey98/Phishpedia/issues/31)
- **Popularity:** 360 GitHub stars · licence on record: CC0-1.0
- **Discussions that name it:** [1](https://github.com/lindsey98/Phishpedia/issues/2)

### protectai/codebert-base-Malicious_URLs-onnx

**neural-model** · by Protect AI (ONNX conversion of a community model) · about 125M (CodeBERT/RoBERTa) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: not stated on the card · released 2026-07 · maintained

- **What it does:** A quantized ONNX copy of DunnBC22's CodeBERT classifier for malicious URLs, for fast CPU inference.
- **Good at:** ONNX makes it easy to run without PyTorch.
- **Weak at:** No licence stated; derived from a community fine-tune on one dataset.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/protectai/codebert-base-Malicious_URLs-onnx)
- **Family** (as declared on Hugging Face): quantized from [DunnBC22/codebert-base-Malicious_URLs](https://huggingface.co/DunnBC22/codebert-base-Malicious_URLs)
- **Popularity:** 5 Hugging Face likes · 2,546 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “It's based on the CodeBERT architecture, tailored for the specific task of identifying URLs that may pose security threats.” [source](https://huggingface.co/protectai/codebert-base-Malicious_URLs-onnx)

### urlbert-tiny-v4 malicious-URL classifier

**neural-model** · by CrabInHoney (community) · 3.7M params · needs about 50 MB of memory (estimate) · runs on cpu, browser, phone · licence: Apache-2.0 · released 2026-01 · maintained

- **What it does:** The multi-class sibling of the phishing model: labels URLs as phishing, malware or defacement versus benign.
- **Good at:** Same tiny footprint, more than a yes/no answer.
- **Weak at:** Same single-source training caveats.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/CrabInHoney/urlbert-tiny-v4-malicious-url-classifier)
- **Family** (as declared on Hugging Face): fine-tuned from [CrabInHoney/urlbert-tiny-base-v4](https://huggingface.co/CrabInHoney/urlbert-tiny-base-v4); superseded by [CrabInHoney/urlbert-tiny-v5](https://huggingface.co/CrabInHoney/urlbert-tiny-v5)
- **Popularity:** 5 Hugging Face likes · 205 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This is a lightweight version of BERT, specifically fine-tuned for classifying URLs into four categories: benign, phishing, malware, and defacement.” [source](https://huggingface.co/CrabInHoney/urlbert-tiny-v4-malicious-url-classifier)

### urlbert-tiny-v4 phishing classifier

**neural-model** · by CrabInHoney (community) · 3.69M params · needs about 50 MB of memory (estimate) · runs on cpu, browser, phone, nvidia · licence: Apache-2.0 · released 2026-01 · maintained

- **What it does:** A very small BERT that labels a URL string as phishing or not; trained on the ealvaradob phishing dataset (URLs only); the card points to newer v5/v6 successors.
- **Good at:** Millisecond inference on CPU and fits in a few MB; easy to put into an extension or gateway.
- **Weak at:** Looks at the URL text only; self-reported scores on one dataset do not transfer; the author already has newer versions.
- **Research note (no link, unverified):** The repository has tens of thousands of downloads in total.
- **Links:** [Hugging Face](https://huggingface.co/CrabInHoney/urlbert-tiny-v4-phishing-classifier)
- **Family** (as declared on Hugging Face): fine-tuned from [CrabInHoney/urlbert-tiny-base-v4](https://huggingface.co/CrabInHoney/urlbert-tiny-base-v4); superseded by [CrabInHoney/urlbert-tiny-v5](https://huggingface.co/CrabInHoney/urlbert-tiny-v5)
- **Popularity:** 3 Hugging Face likes · 1,855 recent downloads · licence on record: apache-2.0

### urlbert-tiny-v6 (encoder with 10 classification heads)

**neural-model** · by CrabInHoney (community) · 2.03M params · needs about 20 MB of memory (estimate) · runs on cpu, browser, phone, mcu · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** A ModernBERT-based URL encoder (hidden size 128, 6 layers, 256-token context, about 7.8 MB in FP32) distilled from several teacher models, shipped with ten classification heads trained on public malicious-URL and phishing datasets; also produces URL embeddings.
- **Good at:** Smallest of the Hub URL models, usable for clustering and retrieval of similar URLs as well as classification; evaluated with site-aware folds to avoid leakage per its card.
- **Weak at:** URL strings only; brand-new; the benchmark on the card was run by the author.
- **Research note (no link, unverified):** A few hundred downloads.
- **Links:** [Hugging Face](https://huggingface.co/CrabInHoney/urlbert-tiny-v6)
- **Popularity:** 2 Hugging Face likes · 237 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “CrabInHoney/urlbert-tiny-v6 is a lightweight URL encoder based on the ModernBERT architecture, designed for malicious URL detection, phishing classification, and URL feature extraction.” [source](https://huggingface.co/CrabInHoney/urlbert-tiny-v6)

### cybersectony phishing-email-detection-distilbert (and ONNX copies)

**neural-model** · by cybersectony (community) · 67M (DistilBERT) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2024-10 · stale

- **What it does:** A DistilBERT classifier for phishing email text (the card lists email and URL classes); an onnx-community copy runs in the browser with transformers.js.
- **Good at:** Heavily used (millions of downloads) and browser-ready.
- **Weak at:** The saved config names its four outputs LABEL_0 to LABEL_3, so people have to guess the mapping; email-focused, not a URL scanner.
- **What people say:** A Hub discussion asks how others map the four unnamed outputs to classes in a mail-security workflow, and a second asks for help understanding the model.
- **Links:** [Hugging Face](https://huggingface.co/cybersectony/phishing-email-detection-distilbert_v2.4.1)
- **Family** (as declared on Hugging Face): fine-tuned from [DistilBERT and DistilRoBERTa](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#distilbert-and-distilroberta)
- **Discussion:** [1](https://huggingface.co/cybersectony/phishing-email-detection-distilbert_v2.4.1/discussions/2)
- **Popularity:** 32 Hugging Face likes · 311,079 recent downloads · licence on record: apache-2.0

### ealvaradob/bert-finetuned-phishing

**neural-model** · by ealvaradob (community) · BERT-large fine-tune (about 335M) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-02 · stale

- **What it does:** A bert-large-uncased fine-tune that classifies URLs, emails and SMS text as phishing or legitimate; widely used through the transformers pipeline and many Spaces.
- **Good at:** Convenient and popular (millions of downloads); the training dataset (ealvaradob/phishing-dataset) is public.
- **Weak at:** Large for the job; flags genuine banking URLs; extremely weak against LLM-generated spear-phishing in one independent test.
- **What people say:** A user reported genuine Indian bank login links flagged as phishing; the author replied that BERT is a language model that works better on emails and SMS than on URLs and advised combining it with threat-intelligence tools. Another researcher tested it against hundreds of LLM-written spear-phishing emails and said it flagged almost none.
- **Links:** [Hugging Face](https://huggingface.co/ealvaradob/bert-finetuned-phishing)
- **Family** (as declared on Hugging Face): fine-tuned from [google-bert/bert-large-uncased](https://huggingface.co/google-bert/bert-large-uncased)
- **Discussion:** [1](https://huggingface.co/ealvaradob/bert-finetuned-phishing/discussions/2) · [2](https://huggingface.co/ealvaradob/bert-finetuned-phishing/discussions/5)
- **Popularity:** 36 Hugging Face likes · 3,298 recent downloads · licence on record: apache-2.0

### kmack/malicious-url-detection

**neural-model** · by kmack (community) · 67M (DistilBERT) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-04 · stale

- **What it does:** A DistilBERT URL classifier trained on kmack/Phishing_urls, with a Gradio demo Space.
- **Good at:** Small, popular (millions of downloads), simple to deploy.
- **Weak at:** Single dataset; no evaluation beyond the card.
- **Research note (no link, unverified):** The only Hub thread is a question about how to deploy it.
- **Links:** [Hugging Face](https://huggingface.co/kmack/malicious-url-detection)
- **Popularity:** 3 Hugging Face likes · 4,577 recent downloads · licence on record: apache-2.0

### URLNet

**neural-model** · by Antimalweb · small char and word CNN params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2018-02 · stale

- **What it does:** Learns a URL representation with character-level and word-level CNNs for malicious-URL detection.
- **Good at:** Classic and widely cited baseline.
- **Weak at:** TensorFlow 1-era code, last pushed in 2021.
- **Links:** [Repo](https://github.com/Antimalweb/URLNet)
- **Popularity:** 175 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/Antimalweb/URLNet/issues/19) · [2](https://github.com/Antimalweb/URLNet/issues/9) · [3](https://github.com/Antimalweb/URLNet/issues/7) · [4](https://github.com/Antimalweb/URLNet/issues/16) · [5](https://github.com/Antimalweb/URLNet/issues/10)

### URLTran

**neural-model** · by bfilar · BERT-base scale params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: none declared · released 2022 · stale

- **What it does:** A PyTorch and Hugging Face implementation of URLTran: transformers for phishing URL detection.
- **Good at:** Shows the transformer approach end to end.
- **Weak at:** No licence, last pushed in 2022.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/bfilar/URLTran)
- **Popularity:** 37 GitHub stars

## Where to watch

- CrabInHoney on Hugging Face (urlbert)
- Hub dataset ealvaradob/phishing-dataset and pirocheto/phishing-url
- lindsey98 (Phishpedia, PhishIntention)
- Phishing-Database/Phishing.Database
- r/netsec, r/sysadmin and r/selfhosted for mail and DNS filtering practice
