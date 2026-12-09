# Coreference resolution

*Family: [Documents & text](README.md) · 8 entries · maturity: moving-fast · researched 2026-12-02*

Finds all the mentions in a text that refer to the same entity, such as linking he, the CEO and Smith to one person.

**Uses:** Resolving pronouns before relation extraction or summarisation; Cleaning chatbot context; Literary character tracking; Improving RAG chunk context

## State of play

fastcoref (FCoref, a distilled model, and LingMess, a Longformer model) is the practical Python choice, MIT licensed and fast on a single GPU or CPU. Maverick (ACL 2024) is the newer system with singleton prediction and dataset-specific models but a non-commercial licence. spaCy ships coreference only as an experimental component, and the older neuralcoref was archived (page says September 2026). Coreferee covers English, French, German and Polish with rules plus small networks. A new trend is fine-tuned small LLMs that rewrite text inline with resolved mentions (Qwen-based checkpoints on the Hub). Non-English open models are patchy.

## What's still missing

No small open multilingual coreference model that is both maintained and commercially licensed; most checkpoints are English newswire or non-commercial.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Coreferee](#coreferee) | library | 2 GB | ≤16 GB | cpu | MIT | maintained |
| [fastcoref (FCoref)](#fastcoref-fcoref) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Inline coreference Qwen fine-tunes (lattice-nlp)](#inline-coreference-qwen-fine-tunes-lattice-nlp) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-4.0 | active |
| [Language-specific coref checkpoints (Thai han-coref, Ukrainian coref-ua, literary coref)](#language-specific-coref-checkpoints-thai-han-coref-ukrainian-coref-ua-literary-coref) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (Thai); MIT (literary); Ukrainian unlisted | maintained |
| [LingMess coref](#lingmess-coref) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Maverick](#maverick) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-SA-4.0 in README text; badge says CC-BY-NC-4.0 (non-commercial either way) | maintained |
| [spacy-experimental coref (CoreferenceResolver + SpanResolver)](#spacy-experimental-coref-coreferenceresolver--spanresolver) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [neuralcoref](#neuralcoref) | neural-model | 0.5 GB | ≤16 GB | cpu | MIT | superseded |

## Entries

### Coreferee

**library** · by Explosion (originally msg systems) · five small networks per language plus rules params · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021 · maintained

- **What it does:** spaCy component for English, French, German and Polish that removes implausible antecedents with hand-written rules then ranks the rest with a small neural ensemble. Focuses on pronouns.
- **Good at:** Multilingual pronoun resolution inside spaCy; trainable for new languages with little data.
- **Weak at:** Mostly pronouns; accuracy depends on spaCy model size; limited Polish and French validation on recent spaCy; models are large downloads.
- **What people say:** One developer used Coreferee alongside spaCy and textacy in a news-analysis backend for coreference resolution. Another reported that adding it to a custom spaCy model variant failed with a model version error.
- **Links:** [Repo](https://github.com/explosion/coreferee)
- **Discussion:** [1](https://news.ycombinator.com/item?id=28847012) · [2](https://github.com/richardpaulhudson/coreferee/issues/13)
- **Popularity:** 138 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/richardpaulhudson/coreferee/issues/32)

### fastcoref (FCoref)

**neural-model** · by Bar-Ilan NLP (Otmazgin et al.) · distilled RoBERTa (about 90M, not stated on page) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · maintained

- **What it does:** Fast, compact coreference model distilled from LingMess, with a spaCy component and batched inference; the README quotes milliseconds per text after a compile warm-up.
- **Good at:** Throughput on many short documents; low memory (card reports about 4 GiB during benchmarks).
- **Weak at:** English only; open issues include spaCy integration, long texts, failing across sentence boundaries with periods and ungrammatical text when resolving pronouns by substitution.
- **What people say:** The issue tracker (20 open) shows users asking about Chinese and other languages, spaCy errors, batch failures and long inputs.
- **Links:** [Hugging Face](https://huggingface.co/biu-nlp/f-coref) · [Repo](https://github.com/shon-otmazgin/fastcoref)
- **Discussion:** [1](https://github.com/shon-otmazgin/fastcoref/issues)
- **Popularity:** 197 GitHub stars · 22 Hugging Face likes · 105,812 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41303804) · [2](https://github.com/shon-otmazgin/fastcoref/pull/6) · [3](https://github.com/shon-otmazgin/fastcoref/issues/1)

### Inline coreference Qwen fine-tunes (lattice-nlp)

**neural-model** · by lattice-nlp (community) · 0.8B, 4B and 27B variants params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-4.0 · released 2026 · active

- **What it does:** Qwen3.5 fine-tunes that rewrite text with coreferent mentions marked or resolved inline, so a generic LLM runtime does the task.
- **Good at:** No special library; small variants run in llama.cpp.
- **Weak at:** Little documentation read; low usage so far; hallucination risk like any generative approach.
- **Research note (no link, unverified):** Only dozens of downloads.
- **Links:** [Hugging Face](https://huggingface.co/lattice-nlp/Qwen3.5-0.8B_inline_coreference_resolution)
- **Family** (as declared on Hugging Face): adapter on [unsloth/Qwen3.5-0.8B](https://huggingface.co/unsloth/Qwen3.5-0.8B)
- **Popularity:** 67 recent downloads · licence on record: cc-by-4.0

### Language-specific coref checkpoints (Thai han-coref, Ukrainian coref-ua, literary coref)

**neural-model** · by community (PyThaiNLP, artemkramov, compnet-renard) · BERT-base class params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (Thai); MIT (literary); Ukrainian unlisted · released 2023 · maintained

- **What it does:** Hub checkpoints for Thai (han-coref-v1.0), Ukrainian (coref-ua) and English literary text (bert-base-cased-literary-coref).
- **Good at:** Languages and genres the English newswire models miss.
- **Weak at:** Low use and thin documentation.
- **Research note (no link, unverified):** Hundreds of downloads at most.
- **Links:** [Hugging Face](https://huggingface.co/pythainlp/han-coref-v1.0)
- **Popularity:** 1 Hugging Face likes · 983 recent downloads · licence on record: apache-2.0

### LingMess coref

**neural-model** · by Bar-Ilan NLP · Longformer-based (about 0.5B) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · maintained

- **What it does:** Larger, more accurate sibling of FCoref that uses linguistic-category specific scorers; loaded through fastcoref as LingMessCoref.
- **Good at:** Accuracy when speed matters less.
- **Weak at:** Slower than FCoref (the card says minutes versus seconds on OntoNotes); issue reports of failure on long texts.
- **What people say:** Issue #47 reports LingMessCoref cannot handle long texts.
- **Links:** [Hugging Face](https://huggingface.co/biu-nlp/lingmess-coref) · [Repo](https://github.com/shon-otmazgin/fastcoref)
- **Discussion:** [1](https://github.com/shon-otmazgin/fastcoref/issues)
- **Popularity:** 197 GitHub stars · 14 Hugging Face likes · 41,235 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/shon-otmazgin/fastcoref/pull/6) · [2](https://github.com/shon-otmazgin/fastcoref/issues/1)

### Maverick

**neural-model** · by SapienzaNLP · not stated on page params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-SA-4.0 in README text; badge says CC-BY-NC-4.0 (non-commercial either way) · released 2024 · maintained

- **What it does:** Coreference package with three Hub models (OntoNotes, LitBank, PreCo), optional singleton prediction, clustering from given mentions and speaker information.
- **Good at:** Choosing a model to match the annotation scheme (singletons or not); literary text via the LitBank model.
- **Weak at:** Non-commercial licence, inconsistent between README and badge; training needs licensed OntoNotes data; small community.
- **What people say:** Users ask whether the incremental mode works on long texts and whether non-English pretrained models exist. One user on a 2080 Ti ran out of memory with mdeberta-v3-base and had to cut the batch size, and another reports a Windows install failure.
- **Links:** [Repo](https://github.com/SapienzaNLP/maverick-coref)
- **Discussion:** [1](https://github.com/SapienzaNLP/maverick-coref/issues/6) · [2](https://github.com/SapienzaNLP/maverick-coref/issues/3) · [3](https://github.com/SapienzaNLP/maverick-coref/issues/12) · [4](https://github.com/SapienzaNLP/maverick-coref/issues/5)
- **Popularity:** 71 GitHub stars

### spacy-experimental coref (CoreferenceResolver + SpanResolver)

**neural-model** · by Explosion · depends on transformer backbone params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · maintained

- **What it does:** Experimental spaCy components for trainable coreference and span resolution, with an example pipeline in explosion/projects.
- **Good at:** Train your own coref on your data inside spaCy.
- **Weak at:** README says components may change or vanish in any release; no pretrained general model shipped.
- **Research note (no link, unverified):** The README warns users to pin versions.
- **Links:** [Repo](https://github.com/explosion/spacy-experimental)
- **Popularity:** 104 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/explosion/spacy-experimental/pull/17)

### neuralcoref

**neural-model** · by Hugging Face · small params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018 · superseded

- **What it does:** spaCy 2.x extension giving English coreference with a pretrained model.
- **Good at:** Historically easy to install for spaCy 2.
- **Weak at:** Archived; tied to old spaCy and Python; English only.
- **Research note (no link, unverified):** Repository is archived and read-only.
- **Links:** [Repo](https://github.com/huggingface/neuralcoref)
- **Popularity:** 2,889 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “NeuralCoref is a pipeline extension for spaCy 2.1+ which annotates and resolves coreference clusters using a neural network.” [source](https://github.com/huggingface/neuralcoref)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=16430016) · [2](https://news.ycombinator.com/item?id=16145914) · [3](https://github.com/huggingface/neuralcoref/issues/295) · [4](https://github.com/huggingface/neuralcoref/issues/197) · [5](https://github.com/huggingface/neuralcoref/issues/158) · [6](https://github.com/huggingface/neuralcoref/issues/260)

## Where to watch

- github.com/shon-otmazgin/fastcoref
- github.com/SapienzaNLP/maverick-coref
- CorefUD and CRAC shared task pages
- r/LanguageTechnology
