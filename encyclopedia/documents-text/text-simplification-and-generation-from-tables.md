# Text simplification and generation-from-tables

*Family: [Documents & text](README.md) · 14 entries · maturity: early · researched 2026-12-02*

Rewrites text at an easier reading level without losing meaning (simplification), and turns tables or structured records into fluent sentences (data-to-text).

**Uses:** plain-language versions of legal, medical and government text; lay summaries of scientific abstracts; graded text for language learners; turning table rows or database records into report sentences; accessibility rewrites

## State of play

There is no standard small open model for either task. Simplification research checkpoints (MUSS, ACCESS, Keep it Simple) date from 2019-2022 and are mostly non-commercial or archived; the instruction-tuned CoEdIT family (non-commercial) and a few community T5/BART fine-tunes are what people still pull from the Hub. Today the practical route is a small instruct LLM prompted with a target level, ideally followed by a mechanical readability check (Flesch-style statistics via textstat) and a fidelity check, because models either under-simplify or drop and invent facts. A 2026 control-token paper finds readability level is learnable but compression control is not, and a hands-on 2026 write-up of fine-tuning a Gemma model for A2-level English found that cheap, specific verifiers beat broad LLM judges. Data-to-text specialists (T5 or BART tuned on ToTTo, DART, WebNLG) have been frozen since about 2022; new work simply gives a table to an instruct LLM, with template/realiser engines such as SimpleNLG still used where wording must be deterministic. The open gaps are controllable simplification with guaranteed fidelity, and any maintained small table-to-text model.

## What's still missing

No maintained small open model for controllable text simplification with a fidelity guarantee, and no maintained small table-to-text specialist (the T5/BART checkpoints are 2021-2022 and benchmark-shaped).

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [LanguageTool](#languagetool) | tool-app | 0.5 GB | ≤16 GB | cpu | LGPL-2.1 | active |
| [long-t5-tglobal-base-sci-simplify](#long-t5-tglobal-base-sci-simplify) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [scientific_abstract_simplification](#scientific_abstract_simplification) | neural-model | 1.6 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [SimpleNLG (template and realiser NLG)](#simplenlg-template-and-realiser-nlg) | classical-method | 0.1 GB | ≤16 GB | cpu | See repo (not machine-detected) | maintained |
| [Small instruct LLM plus readability gate (recipe)](#small-instruct-llm-plus-readability-gate-recipe) | classical-method | 3 GB | ≤16 GB | cpu, nvidia, apple, phone | n/a (recipe; model licence applies) | active |
| [textstat](#textstat) | library | 0.1 GB | ≤16 GB | cpu, phone | MIT | maintained |
| [Vale](#vale) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [ACCESS (controllable sentence simplification)](#access-controllable-sentence-simplification) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Not machine-detected on the repo (research code; check before use) | superseded |
| [CoEdIT (large, xl, xxl)](#coedit-large-xl-xxl) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple, browser | CC-BY-NC-4.0 (non-commercial) | stale |
| [Keep it Simple (KiS)](#keep-it-simple-kis) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [MUSS (Multilingual Unsupervised Sentence Simplification)](#muss-multilingual-unsupervised-sentence-simplification) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | CC-BY-NC (non-commercial) | superseded |
| [MVP data-to-text](#mvp-data-to-text) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [T5 / BLOOM ToTTo table-to-text fine-tunes](#t5--bloom-totto-table-to-text-fine-tunes) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | Not stated on the cards | stale |
| [t5-small / bart-large text-simplification fine-tunes](#t5-small--bart-large-text-simplification-fine-tunes) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | stale |

## Entries

### LanguageTool

**tool-app** · by LanguageTool community (Daniel Naber, Marcin Miłkowski) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: LGPL-2.1 · released 2005 · active

- **What it does:** Rule-based multilingual grammar, style and spelling checker you can self-host as a local server (Java) and call from editors and scripts; a classical non-neural way to flag long sentences, passive voice and style problems that a simplifier should fix.
- **Good at:** Deterministic, auditable, fast style and grammar flags in 30+ languages; good as a gate beside a model that rewrites.
- **Weak at:** Does not rewrite for simplicity; the optional n-gram data and premium neural rules are separate downloads and the add-on premium service is paid.
- **What people say:** One user says they use LanguageTool regularly before publishing documents, and another suggests it as a better choice than aspell for spelling. A LibreOffice add-on nightly build was reported to consume nearly all of the memory on the machine.
- **Links:** [Repo](https://github.com/languagetool-org/languagetool) · [Home](https://languagetool.org)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9715472) · [2](https://github.com/languagetool-org/languagetool/issues/8012)
- **Popularity:** 15,322 GitHub stars · licence on record: LGPL-2.1
- **Discussions that name it:** [1](https://github.com/languagetool-org/languagetool/issues/6942)

### long-t5-tglobal-base-sci-simplify

**neural-model** · by pszemraj (community) · 248M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023-04 · maintained

- **What it does:** LongT5 fine-tuned to turn scientific text into plain-language summaries; handles long inputs.
- **Good at:** Lay summaries of scientific papers and abstracts on CPU.
- **Weak at:** Single domain (science); fidelity is not guaranteed.
- **Links:** [Hugging Face](https://huggingface.co/pszemraj/long-t5-tglobal-base-sci-simplify)
- **Family** (as declared on Hugging Face): quantized from [google/long-t5-tglobal-base](https://huggingface.co/google/long-t5-tglobal-base)
- **Popularity:** 10 Hugging Face likes · 227,025 recent downloads · licence on record: apache-2.0

### scientific_abstract_simplification

**neural-model** · by haining (community) · 783M params · needs about 1.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2022-12 · maintained

- **What it does:** T5-large fine-tuned to rewrite scientific abstracts in plainer language.
- **Good at:** Plain-language rewrites of research abstracts.
- **Weak at:** Domain-specific; may drop numbers and qualifiers.
- **Research note (no link, unverified):** No community discussion found.
- **Links:** [Hugging Face](https://huggingface.co/haining/scientific_abstract_simplification)
- **Popularity:** 24 Hugging Face likes · 123 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Scientific Abstract Simplification (SAS) is a tool designed to rewrite complex scientific abstracts into simpler, more comprehensible versions.” [source](https://huggingface.co/haining/scientific_abstract_simplification)

### SimpleNLG (template and realiser NLG)

**classical-method** · by Aberdeen / community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: See repo (not machine-detected) · released 2009 · maintained

- **What it does:** Java API that realises grammatically correct English sentences from structured specifications; with Jinja-style templates it is the classic deterministic way to generate text from tables.
- **Good at:** Zero hallucination and exact control over wording for reports built from tables or records.
- **Weak at:** You write the rules; no natural variety; English-centric.
- **What people say:** Users describe SimpleNLG as straightforward to get running from Java, though one found it simple rather than sophisticated and its results unimpressive next to other realisers. Its Javadoc link has been down for a long time.
- **Links:** [Repo](https://github.com/simplenlg/simplenlg)
- **Discussion:** [1](https://news.ycombinator.com/item?id=4877817) · [2](https://news.ycombinator.com/item?id=13450103) · [3](https://news.ycombinator.com/item?id=11752938) · [4](https://github.com/simplenlg/simplenlg/issues/91)
- **Popularity:** 834 GitHub stars
- **Discussions that name it:** [1](https://github.com/simplenlg/simplenlg/issues/21) · [2](https://github.com/simplenlg/simplenlg/issues/66)

### Small instruct LLM plus readability gate (recipe)

**classical-method** · by community · 1B-12B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: n/a (recipe; model licence applies) · released 2025 · active

- **What it does:** Prompt a Gemma 4 or Qwen3.5 class model with a target level, then reject outputs that miss a deterministic readability band (sentence and word statistics) or fail a fact-preservation check; one author used this as the reward for RL fine-tuning of a Gemma model for A2 English.
- **Good at:** The only approach that currently gives controllable levels with small open models; the mechanical checks are cheap.
- **Weak at:** Fidelity checks still need an LLM judge, which the author says is hard to get right; model may simplify by deleting facts.
- **What people say:** A hands-on write-up reports that broad LLM-judge rewards made the model worse and that fast, specific deterministic checks combined with one fidelity judge worked. A 2026 paper agrees readability is learnable while compression control is not.
- **Links:** [Paper](https://arxiv.org/abs/2604.01779)
- **Discussion:** [1](https://miguelconner.substack.com/p/engineer-two)

### textstat

**library** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: MIT · released 2014 · maintained

- **What it does:** Python library for readability statistics (Flesch reading ease, Flesch-Kincaid grade, SMOG, Gunning Fog and more) over paragraphs, sentences or whole articles.
- **Good at:** A deterministic target to check simplification output against, or to filter training data.
- **Weak at:** Surface statistics only; a text can score 'easy' while being unfaithful or awkward.
- **What people say:** One user reported inaccurate sentence counts on a news article sample, which would skew the readability scores computed from them.
- **Links:** [Repo](https://github.com/textstat/textstat)
- **Discussion:** [1](https://github.com/textstat/textstat/issues/77)
- **Popularity:** 1,395 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Textstat is an easy to use library to calculate statistics from text.” [source](https://github.com/textstat/textstat)
- **Discussions that name it:** [1](https://github.com/textstat/textstat/issues/118) · [2](https://github.com/textstat/textstat/issues/79)

### Vale

**tool-app** · by community (vale-cli) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2017 · active

- **What it does:** Markup-aware prose linter with style packages that flag long sentences, jargon and passive voice; usable as a rule-based plain-language checker in CI or an editor.
- **Good at:** Fast, deterministic style rules over Markdown, HTML and docs with no model.
- **Weak at:** Flags problems but does not rewrite text.
- **Research note (no link, unverified):** Widely used by documentation teams; not a simplification model.
- **Links:** [Repo](https://github.com/vale-cli/vale)
- **Popularity:** 6,470 GitHub stars · licence on record: MIT

### ACCESS (controllable sentence simplification)

**neural-model** · by Meta AI · about 100M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Not machine-detected on the repo (research code; check before use) · released 2019 · superseded

- **What it does:** Control-token approach: condition a seq2seq model on tokens for length ratio, replacement and word difficulty to dial simplification up or down.
- **Good at:** Historical reference for control-token simplification, which later LLM work reuses.
- **Weak at:** Archived since 2023; replaced by MUSS and LLM prompting.
- **Research note (no link, unverified):** No recent community discussion found.
- **Links:** [Repo](https://github.com/facebookresearch/access)
- **Popularity:** 104 GitHub stars
- **Discussions that name it:** [1](https://github.com/facebookresearch/access/issues/11) · [2](https://github.com/facebookresearch/access/issues/10)

### CoEdIT (large, xl, xxl)

**neural-model** · by Grammarly · 783M / 3B / 11B params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: CC-BY-NC-4.0 (non-commercial) · released 2023-05 · stale

- **What it does:** Flan-T5 fine-tuned on instruction-style text edits: fix grammar, simplify, paraphrase, make formal, neutralise, improve coherence. Community ONNX INT8 builds (about 780 MB) and a Candle/WASM browser demo exist.
- **Good at:** Sentence- and paragraph-level edits with a plain instruction such as 'Make this text simpler:' on a laptop CPU.
- **Weak at:** Non-commercial licence; short inputs only; not hosted by any inference provider so you run it yourself.
- **Research note (no link, unverified):** Used as a local grammar and rewrite engine in demos and browser ports; the licence is the usual complaint. No forum thread was read in detail.
- **Links:** [Hugging Face](https://huggingface.co/grammarly/coedit-large) · [Paper](https://arxiv.org/abs/2305.09857)
- **Popularity:** 163 Hugging Face likes · 2,530 recent downloads · licence on record: cc-by-nc-4.0

### Keep it Simple (KiS)

**neural-model** · by Laban et al. · about 124M (GPT-2) params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021 · stale

- **What it does:** Unsupervised paragraph-level simplification trained with reinforcement learning against fluency, simplicity and salience rewards; code, data and models released.
- **Good at:** Paragraph-level simplification without parallel data, and a clean example of reward-based training that the 2026 verifier-driven work echoes.
- **Weak at:** GPT-2 scale and 2021 recipe; no updates since 2023.
- **Research note (no link, unverified):** No recent community discussion found.
- **Links:** [Repo](https://github.com/tingofurro/keep_it_simple)
- **Popularity:** 39 GitHub stars · licence on record: Apache-2.0

### MUSS (Multilingual Unsupervised Sentence Simplification)

**neural-model** · by Meta AI · about 400M (BART-large) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC (non-commercial) · released 2020 · superseded

- **What it does:** Trains controllable sentence simplifiers from paraphrases mined from Common Crawl instead of human simplification pairs; released English, French, Spanish and Portuguese models.
- **Good at:** Controllable sentence-level simplification in four languages without labelled data.
- **Weak at:** Repo is archived, needs old Python (3.6-3.8) and is non-commercial.
- **Research note (no link, unverified):** Cited as the standard multilingual baseline in later work; setup friction on modern Python is the practical complaint.
- **Links:** [Repo](https://github.com/facebookresearch/muss) · [Paper](https://arxiv.org/abs/2005.00352)
- **Popularity:** 97 GitHub stars
- **Discussions that name it:** [1](https://github.com/facebookresearch/muss/issues/34) · [2](https://github.com/facebookresearch/muss/issues/20) · [3](https://github.com/facebookresearch/muss/issues/5)

### MVP data-to-text

**neural-model** · by RUCAIBox · about 400M (BART-large) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022 · stale

- **What it does:** BART-based multi-task pre-trained generator with a prompt set tuned for data-to-text benchmarks (table-to-text, graph-to-text).
- **Good at:** Fluent single-record verbalisation of structured data on small hardware.
- **Weak at:** Frozen in 2022 and tuned on academic benchmark formats, not real business tables.
- **Research note (no link, unverified):** No community discussion found.
- **Links:** [Hugging Face](https://huggingface.co/RUCAIBox/mvp-data-to-text) · [Repo](https://github.com/RUCAIBox/MVP)
- **Popularity:** 73 GitHub stars · 4 Hugging Face likes · 39 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/RUCAIBox/MVP/issues/7) · [2](https://github.com/RUCAIBox/MVP/issues/4)

### T5 / BLOOM ToTTo table-to-text fine-tunes

**neural-model** · by Narrativa (community) · 220M-560M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: Not stated on the cards · released 2021 · stale

- **What it does:** T5-base and BLOOM-560M fine-tuned on Google's ToTTo (controlled table-to-text) dataset; BLOOM version carries the Hub 'table-to-text' tag.
- **Good at:** Describing a highlighted cell set of a Wikipedia-style table as one sentence.
- **Weak at:** Learned on one benchmark; unlikely to transfer to business spreadsheets; unclear licence.
- **Research note (no link, unverified):** No community discussion found.
- **Links:** [Hugging Face](https://huggingface.co/Narrativa/t5-base-finetuned-totto-table-to-text)
- **Popularity:** 5 Hugging Face likes · 292 recent downloads

### t5-small / bart-large text-simplification fine-tunes

**neural-model** · by community (mrm8488, eilamc14) · 60M-406M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2022 · stale

- **What it does:** Small T5 and BART checkpoints fine-tuned on WikiLarge/Turk-style sentence simplification; there are also Portuguese and Chinese variants.
- **Good at:** Tiny CPU-only baselines for sentence-level simplification experiments.
- **Weak at:** Sentence-level, Wikipedia-style data; low download counts and no maintenance.
- **Research note (no link, unverified):** Used as quick baselines only.
- **Links:** [Hugging Face](https://huggingface.co/mrm8488/t5-small-finetuned-text-simplification)
- **Popularity:** 2 Hugging Face likes · 191 recent downloads · licence on record: apache-2.0

## Where to watch

- ACL/EMNLP text-simplification and TSAR workshop papers
- GEM and WebNLG shared tasks for data-to-text
- r/LanguageTechnology and r/LocalLLaMA for readability-controlled fine-tunes
- Grammarly and AI2 releases for editing models
- languagetool-org/languagetool
- Aion-class small instruct models with a rewriting tag (microsoft/Aion-1.0-Instruct-2.3B) as general rewriters
