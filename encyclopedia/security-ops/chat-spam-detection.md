# Chat spam detection

*Family: [Security & ops](README.md) · 11 entries · maturity: moving-fast · researched 2026-12-02*

Flags spam, scam and shilling messages in group chats and comments so a bot or moderator can delete them and ban the sender.

**Uses:** Telegram and Discord group moderation; Matrix community moderation; comment and form spam on small sites; triaging spam issues and pull requests on GitHub

## State of play

The practical stack is a rules-plus-learning bot rather than one model: tg-spam combines a Bayes classifier trained on your own spam and ham samples, similarity to known spam, stop words, emoji and link counts, a lookup in Combot's public list, and optionally an LLM through any OpenAI-compatible endpoint including a local Ollama. Small fine-tuned encoders on the Hub (bert-tiny SMS models, RoBERTa and DeBERTa classifiers, a Russian Telegram-spam set) are easy to run but are mostly trained on old SMS or email corpora and practitioners report them misfiring on modern scam text. A new pattern is distilling a hosted moderator into a small local classifier, as laya-telegram-spam does. Matrix has policy-list moderation bots rather than ML, and form-spam tools like mosparo and Antispam Bee use rules instead of proof-of-human puzzles. Adversaries move faster than datasets, with story-format spam, image-only spam and split pitches called out as hard.

## What's still missing

No small open model trained on current Telegram, Discord and Matrix scam text in English; most checkpoints are SMS or email derivatives. No open benchmark for split-message and image-only spam.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [anti-slop](#anti-slop) | tool-app | 50 MB | ≤16 GB | cpu | AGPL-3.0 | active |
| [Antispam Bee](#antispam-bee) | tool-app | 50 MB | ≤16 GB | cpu | GPL-2.0 | active |
| [laya-telegram-spam](#laya-telegram-spam) | neural-model | 1.3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Mjolnir and Draupnir](#mjolnir-and-draupnir) | tool-app | 0.2 GB | ≤16 GB | cpu | Mjolnir Apache-2.0; Draupnir licence not stated in GitHub metadata (check the repo) | active |
| [mosparo](#mosparo) | tool-app | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [roberta-spam](#roberta-spam) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [spam_deberta_v4 and alt-gnome spam-detector](#spam_deberta_v4-and-alt-gnome-spam-detector) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [TF-IDF with Naive Bayes or logistic regression (scikit-learn)](#tf-idf-with-naive-bayes-or-logistic-regression-scikit-learn) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, browser | BSD (scikit-learn) | maintained |
| [tg-spam](#tg-spam) | tool-app | 0.1 GB | ≤16 GB | cpu, phone | MIT | active |
| [bert-tiny-finetuned-sms-spam-detection](#bert-tiny-finetuned-sms-spam-detection) | neural-model | 0.1 GB | ≤16 GB | cpu, browser, phone | not stated on the Hub | stale |
| [spam-usernames-classifier](#spam-usernames-classifier) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |

## Entries

### anti-slop

**tool-app** · by peakoss · needs about 50 MB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2026-02 · active

- **What it does:** GitHub Action that applies configurable checks to pull requests and automatically closes low-quality or AI-generated slop submissions.
- **Good at:** Cheap, deterministic defence for open-source maintainers against drive-by AI pull requests.
- **Weak at:** Rule-based so determined spammers adapt; AGPL licence.
- **Research note (no link, unverified):** It is one of several 2026 repos responding to a wave of AI-generated contributions.
- **Links:** [Repo](https://github.com/peakoss/anti-slop)
- **Popularity:** 893 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/peakoss/anti-slop/issues/23) · [2](https://github.com/peakoss/anti-slop/issues/16) · [3](https://github.com/peakoss/anti-slop/issues/7)

### Antispam Bee

**tool-app** · by pluginkollektiv · needs about 50 MB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 2015-06 · active

- **What it does:** WordPress plugin that filters comment and pingback spam locally with rules, reputation checks and optional country filtering, without sending comments to a third party.
- **Good at:** Privacy-friendly, no account needed, long track record.
- **Weak at:** Rule based; WordPress only.
- **Research note (no link, unverified):** The project quotes a WordPress co-founder as praise.
- **Links:** [Repo](https://github.com/pluginkollektiv/antispam-bee)
- **Popularity:** 179 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://github.com/pluginkollektiv/antispam-bee/pull/115) · [2](https://github.com/pluginkollektiv/antispam-bee/pull/344) · [3](https://github.com/pluginkollektiv/antispam-bee/pull/306) · [4](https://github.com/pluginkollektiv/antispam-bee/pull/445)

### laya-telegram-spam

**neural-model** · by borodutchlabs · 322M params · needs about 1.3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A multilingual classifier distilled from a hosted moderation model that answers whether a Telegram message should be deleted and whether each of the author's last ten messages belongs to the same spam pitch. It now powers a free anti-spam bot.
- **Good at:** Catches shilling, wallet-drainer, DM-me funnels and split multi-message pitches; a single forward pass, no text generation.
- **Weak at:** Brand new with almost no usage; depends on the laya runtime package; teacher is a hosted model so errors are inherited.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/borodutchlabs/laya-telegram-spam)
- **Family** (as declared on Hugging Face): fine-tuned from [convaiinnovations/laya-multilingual](https://huggingface.co/convaiinnovations/laya-multilingual)
- **Popularity:** 32 recent downloads · licence on record: apache-2.0

### Mjolnir and Draupnir

**tool-app** · by Matrix.org; Draupnir project · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Mjolnir Apache-2.0; Draupnir licence not stated in GitHub metadata (check the repo) · released 2019-09 · active

- **What it does:** Matrix moderation bots that apply shared ban lists and policy rooms to rooms and users; Draupnir is the community-driven continuation with more features.
- **Good at:** Coordinated blocking of known abusers across rooms and servers.
- **Weak at:** List-based rather than content-based; does not learn.
- **Research note (no link, unverified):** Included as the standard non-ML answer on Matrix.
- **Links:** [Repo](https://github.com/the-draupnir-project/Draupnir)
- **Popularity:** 255 GitHub stars
- **Discussions that name it:** [1](https://github.com/the-draupnir-project/Draupnir/pull/1070) · [2](https://github.com/the-draupnir-project/Draupnir/pull/150)

### mosparo

**tool-app** · by community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021-06 · active

- **What it does:** Self-hosted form spam protection that checks submitted text against rules instead of showing a captcha, similar to how an email filter works.
- **Good at:** No tracking and no puzzle for visitors; flexible rules.
- **Weak at:** Rules need tending; no learned model.
- **Links:** [Repo](https://github.com/mosparo/mosparo)
- **Popularity:** 319 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The protection method is simple: mosparo blocks spam based on rules matching the form's data.” [source](https://github.com/mosparo/mosparo)
- **Discussions that name it:** [1](https://github.com/mosparo/mosparo/issues/348) · [2](https://github.com/mosparo/mosparo/issues/127) · [3](https://github.com/mosparo/mosparo/issues/393)

### roberta-spam

**neural-model** · by mshenoda · 125M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-06 · maintained

- **What it does:** A RoBERTa-base spam classifier for short messages, one of the better-liked general spam checkpoints on the Hub.
- **Good at:** Reasonable general English baseline for fine-tuning.
- **Weak at:** Out-of-distribution text, especially non-US transactional messages, gets scored spam with very high confidence.
- **What people say:** A user tested a batch of real SMS from India (bank debits, travel offers) and said it labelled nearly all of them spam with near-certain confidence.
- **Links:** [Hugging Face](https://huggingface.co/mshenoda/roberta-spam)
- **Discussion:** [1](https://huggingface.co/mshenoda/roberta-spam/discussions/3)
- **Popularity:** 33 Hugging Face likes · 1,119 recent downloads · licence on record: mit

### spam_deberta_v4 and alt-gnome spam-detector

**neural-model** · by RUSpam; GNOME community · 82M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-07 · maintained

- **What it does:** Russian-language DeBERTa spam classifiers; the GNOME community fine-tune (v0.2, Oct 2025) is trained on a Telegram spam dataset.
- **Good at:** One of the few open spam classifiers aimed at Russian chat spam.
- **Weak at:** Language-specific; small user base; training sets are community collected.
- **Research note (no link, unverified):** The GNOME one is a downstream fine-tune of the RUSpam model, showing the community reuse chain.
- **Links:** [Hugging Face](https://huggingface.co/RUSpam/spam_deberta_v4)
- **Popularity:** 9 Hugging Face likes · 394 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Это модель определения спама, основанная на архитектуре Deberta, дообученная на русскоязычных данных о спаме. Она классифицирует текст как спам или не спам.” [source](https://huggingface.co/RUSpam/spam_deberta_v4)

### TF-IDF with Naive Bayes or logistic regression (scikit-learn)

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: BSD (scikit-learn) · released unknown · maintained

- **What it does:** The classic bag-of-words spam model: count or TF-IDF features into Naive Bayes or logistic regression, retrained on your own labelled chat.
- **Good at:** Trains in seconds on your own data; interpretable; the right baseline before any transformer.
- **Weak at:** Misses paraphrase and obfuscation; needs constant retraining to follow spam trends.
- **Research note (no link, unverified):** Many GitHub Telegram and Discord spam bots are exactly this, and tg-spam's core detector is the same idea with an admin feedback loop.
- **Links:** [Home](https://scikit-learn.org/stable/)

### tg-spam

**tool-app** · by community (umputun) · n/a (Bayes classifier) params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: MIT · released 2023-11 · active

- **What it does:** Self-hosted Telegram anti-spam bot and HTTP server that mixes a Bayes classifier trained on your samples, message similarity, stop words, meta checks, the CAS list, Lua plugins and optional LLM voting (OpenAI, Gemini or any OpenAI-compatible local server). Admins reply with spam to teach it.
- **Good at:** Learns from admin corrections on the fly; runs on a Raspberry Pi; can use a local Ollama model for the LLM check.
- **Weak at:** Story-format and image-only spam slipped past it in a user report; small LLMs sometimes return invalid JSON that breaks the LLM veto.
- **What people say:** One user reported a new kind of Telegram story spam that was not filtered even after reporting; the maintainer asked for examples and suggested the image-only check. Another found OpenAI-style classification failing with unmarshal errors on some models, which the maintainer attributed to weaker models returning bad JSON and added retries.
- **Links:** [Repo](https://github.com/umputun/tg-spam)
- **Discussion:** [1](https://github.com/umputun/tg-spam/issues/160) · [2](https://github.com/umputun/tg-spam/issues/138)
- **Popularity:** 464 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “TG-Spam keeps an eye on messages in Telegram groups, looking out for spam.” [source](https://github.com/umputun/tg-spam)
- **When to use it, from the project's page** (picked by a model, not rewritten): “TG-Spam can also run as a server, providing a simple HTTP API to check messages for spam.” [source](https://github.com/umputun/tg-spam)
- **Discussions that name it:** [1](https://github.com/umputun/tg-spam/pull/212) · [2](https://github.com/umputun/tg-spam/issues/17) · [3](https://github.com/umputun/tg-spam/issues/246) · [4](https://github.com/umputun/tg-spam/pull/386)

### bert-tiny-finetuned-sms-spam-detection

**neural-model** · by mrm8488 · 4.4M params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser, phone · licence: not stated on the Hub · released 2022-03 · stale

- **What it does:** A BERT-tiny classifier fine-tuned on the classic SMS spam collection, with ONNX ports for browsers.
- **Good at:** Absurdly cheap to run; a handy baseline.
- **Weak at:** Trained on a small, old SMS set; shipping or delivery notices and bank-style messages can score as spam.
- **What people say:** A Hub thread reports it skews toward labelling normal notices as spam and that the labels are confusing; users post benign delivery and call-centre messages scoring high.
- **Links:** [Hugging Face](https://huggingface.co/mrm8488/bert-tiny-finetuned-sms-spam-detection)
- **Discussion:** [1](https://huggingface.co/mrm8488/bert-tiny-finetuned-sms-spam-detection/discussions/3)
- **Popularity:** 58 Hugging Face likes · 85,083 recent downloads

### spam-usernames-classifier

**neural-model** · by lokas · 178M params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-03 · stale

- **What it does:** Classifies account names as spammy or normal, useful as a cheap signal at signup or first message.
- **Good at:** Username screening that complements message-level checks.
- **Weak at:** Narrow input; trained on one platform's patterns; aging.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/lokas/spam-usernames-classifier)
- **Popularity:** 6 Hugging Face likes · 2,228 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This is a machine learning model that can classify usernames into two categories: spam and non-spam.” “The input to the model is a string representing a username, and the output is a probability distribution over the two categories.” [source](https://huggingface.co/lokas/spam-usernames-classifier)

## Where to watch

- github.com/umputun/tg-spam
- r/Telegram and r/selfhosted for bot reports
- Hugging Face text-classification search for spam
- Matrix moderation rooms (Draupnir)
