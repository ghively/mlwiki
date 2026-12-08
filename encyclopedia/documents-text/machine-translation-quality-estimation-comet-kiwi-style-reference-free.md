# Machine-translation quality estimation (COMET-Kiwi style, reference-free)

*Family: [Documents & text](README.md) · 11 entries · maturity: mature · researched 2026-12-02*

Scores how good a machine translation is from the source sentence and the translation alone, with no human reference, and sometimes marks the error spans.

**Uses:** Filter or rank candidate translations before showing them to a user; Flag low-quality segments for human post-editing; Clean noisy parallel corpora and back-translated data; Pick the best of several local MT systems or sampling outputs (QE reranking, MBR)

## State of play

The working open tools are the Unbabel COMET family (CometKiwi, xCOMET) and Google's MetricX. Almost every strong open QE checkpoint carries a non-commercial licence, and the CometKiwi and xCOMET weights are gated behind a Hugging Face click-through; MetricX-24 under Apache-2.0 is the main permissive option. The small encoder models (about 0.3-0.6B) run on CPU or any small GPU, while the XL and XXL sizes (3.5B and 10.7B for CometKiwi/xCOMET) need a real GPU or heavy quantization. Older research stacks (OpenKiwi, TransQuest) still work but are no longer updated. A common lighter trick is to compare multilingual sentence embeddings of source and translation, which catches omissions and wrong-language output but not fluency. LLM-prompt judges such as GEMBA exist, but the reference repo needs a hosted GPT API, so it is not a local option.

## What's still missing

No small (under 1B) reference-free QE model that is both permissively licensed and ungated and also returns error spans. CometKiwi, xCOMET and BLASER are non-commercial; MetricX-24 is Apache-2.0 but score-only. Local LLM-as-judge setups (GEMBA-style) have no maintained open reference implementation, since the GEMBA repo requires a hosted GPT API.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BLASER 2.0 QE](#blaser-20-qe) | neural-model | ? | ? | cpu, nvidia | CC-BY-NC-4.0, non-commercial | maintained |
| [CometKiwi (wmt22-cometkiwi-da)](#cometkiwi-wmt22-cometkiwi-da) | neural-model | 3 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-SA-4.0, non-commercial, gated (accept terms on Hugging Face) | maintained |
| [CometKiwi XL / XXL (wmt23-cometkiwi-da)](#cometkiwi-xl--xxl-wmt23-cometkiwi-da) | neural-model | 8 GB | ≤16 GB | nvidia | CC-BY-NC-SA-4.0, non-commercial, gated | maintained |
| [LaBSE source-translation similarity](#labse-source-translation-similarity) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | maintained |
| [MetricX-24 Hybrid (Large / XL / XXL)](#metricx-24-hybrid-large--xl--xxl) | neural-model | 3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [xCOMET (XL / XXL)](#xcomet-xl--xxl) | neural-model | 8 GB | ≤16 GB | nvidia | CC-BY-NC-SA-4.0, non-commercial, gated | maintained |
| [xCOMET-lite](#xcomet-lite) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | not stated on the model card | maintained |
| [COMET-QE legacy (wmt20-comet-qe-da)](#comet-qe-legacy-wmt20-comet-qe-da) | neural-model | 3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | superseded |
| [MetricX-23-QE (Large / XL / XXL)](#metricx-23-qe-large--xl--xxl) | neural-model | 3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | superseded |
| [OpenKiwi](#openkiwi) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | AGPL-3.0 | stale |
| [TransQuest](#transquest) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |

## Entries

### BLASER 2.0 QE

**neural-model** · by Meta (FAIR) · small scorer on top of SONAR embeddings (size not stated on card) params · memory need unknown · runs on cpu, nvidia · licence: CC-BY-NC-4.0, non-commercial · released 2023 · maintained

- **What it does:** Takes SONAR sentence embeddings of the source and the translation and predicts a similarity score on the XSTS 1-5 scale. Text and speech embeddings are interchangeable, so it also scores speech translation.
- **Good at:** The one open QE option that works for speech translation as well as text; fast once embeddings are computed.
- **Weak at:** Needs the SONAR toolkit and its encoders; card does not list languages or size; non-commercial; embedding-based, so subtle fluency errors are easy to miss.
- **Research note (no link, unverified):** No threads found.
- **Links:** [Hugging Face](https://huggingface.co/facebook/blaser-2.0-qe)
- **Popularity:** 11 Hugging Face likes · licence on record: cc-by-nc-4.0

### CometKiwi (wmt22-cometkiwi-da)

**neural-model** · by Unbabel · about 0.6B (InfoXLM-large encoder) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-SA-4.0, non-commercial, gated (accept terms on Hugging Face) · released 2023-02 · maintained

- **What it does:** Regression model that reads a source sentence and its translation and returns a 0-1 quality score without any reference. It is the de facto reference-free baseline and runs through the unbabel-comet package.
- **Good at:** Cheap sentence-level ranking and filtering of translations across roughly 94 languages; easy CLI (comet-score) and Python API.
- **Weak at:** Unreliable for language pairs outside InfoXLM coverage; gives one score with no explanation of the error; non-commercial and gated weights; truncates long inputs.
- **What people say:** The HF discussion tab is mostly installation trouble: version mismatches with the COMET package, gated-access problems with read-only tokens, and dict-versus-object output errors. The COMET issue tracker shows the same pattern plus loading errors on larger variants and an Apple Silicon runtime error.
- **Links:** [Hugging Face](https://huggingface.co/Unbabel/wmt22-cometkiwi-da) · [Repo](https://github.com/Unbabel/COMET) · [Paper](https://aclanthology.org/2022.wmt-1.60/)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/infoxlm-large](https://huggingface.co/microsoft/infoxlm-large)
- **Discussion:** [1](https://huggingface.co/Unbabel/wmt22-cometkiwi-da/discussions) · [2](https://huggingface.co/Unbabel/wmt22-cometkiwi-da/discussions/3) · [3](https://github.com/Unbabel/COMET/issues?q=cometkiwi)
- **Popularity:** 792 GitHub stars · 138 Hugging Face likes · 3,641 recent downloads · licence on record: cc-by-nc-sa-4.0

### CometKiwi XL / XXL (wmt23-cometkiwi-da)

**neural-model** · by Unbabel · 3.5B (XL) and 10.7B (XXL) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-SA-4.0, non-commercial, gated · released 2023-07 · maintained

- **What it does:** Scaled-up CometKiwi from the 2023 WMT quality-estimation submission. The XL size fits a 16 GB GPU in half precision; XXL only fits with aggressive quantization.
- **Good at:** Closer agreement with human judgement than the base model, per the authors, on more language pairs.
- **Weak at:** Heavy for batch scoring on small GPUs; same licence and gating limits as the base model.
- **What people say:** COMET issues include a runtime error when loading the XL checkpoint and questions about its training data. XXL users hit out-of-memory errors even on a 40 GB card.
- **Links:** [Hugging Face](https://huggingface.co/Unbabel/wmt23-cometkiwi-da-xl) · [Repo](https://github.com/Unbabel/COMET) · [Paper](https://arxiv.org/pdf/2309.11925.pdf)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/xlm-roberta-xl](https://huggingface.co/facebook/xlm-roberta-xl)
- **Discussion:** [1](https://github.com/Unbabel/COMET/issues/202) · [2](https://github.com/Unbabel/COMET/issues/213)
- **Popularity:** 792 GitHub stars · 34 Hugging Face likes · licence on record: cc-by-nc-sa-4.0
- **Discussions that name it:** [1](https://github.com/Unbabel/COMET/issues/208)

### LaBSE source-translation similarity

**neural-model** · by Google (sentence-transformers port) · about 0.5B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2022-03 · maintained

- **What it does:** A language-agnostic sentence encoder for 109 languages. Cosine similarity between source and translation embeddings is a cheap adequacy proxy used for filtering parallel data.
- **Good at:** Fast, permissive, runs on CPU and in the browser; catches omissions, hallucinated content and wrong-language output.
- **Weak at:** Not a trained quality metric: blind to fluency and fine grammatical errors, and max input is 256 tokens.
- **Research note (no link, unverified):** No thread about this specific use was read; the model is widely downloaded as a general embedder.
- **Links:** [Hugging Face](https://huggingface.co/sentence-transformers/LaBSE)
- **Popularity:** 355 Hugging Face likes · 1,004,682 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It can be used to map 109 languages to a shared vector space.” [source](https://huggingface.co/sentence-transformers/LaBSE)

### MetricX-24 Hybrid (Large / XL / XXL)

**neural-model** · by Google · about 1.2B (Large), 3.7B (XL), 13B (XXL), mT5-based params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-11 · maintained

- **What it does:** One model that scores a translation with or without a reference, so the same checkpoint serves as a reference-free QE metric. Scores are clipped to a 0-25 range where lower is better; bfloat16 variants use half the memory.
- **Good at:** Permissive licence and ungated weights, which is rare for QE; the Large size is the speed pick, XL is the middle.
- **Weak at:** XXL does not fit in 16 GB without quantization; the card gives few usage details and sends you to the GitHub repo; score direction (lower is better) surprises people used to COMET.
- **What people say:** Very little public discussion: the Hugging Face discussion tab only holds automated safetensors-conversion pull requests. Downloads are high for the XL size, suggesting real use.
- **Links:** [Hugging Face](https://huggingface.co/google/metricx-24-hybrid-large-v2p6) · [Repo](https://github.com/google-research/metricx) · [Paper](https://aclanthology.org/2024.wmt-1.35/)
- **Discussion:** [1](https://huggingface.co/google/metricx-24-hybrid-large-v2p6/discussions)
- **Popularity:** 154 GitHub stars · 10 Hugging Face likes · 11,094 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/google-research/metricx/issues/6) · [2](https://github.com/google-research/metricx/issues/2) · [3](https://github.com/google-research/metricx/issues/12)

### xCOMET (XL / XXL)

**neural-model** · by Unbabel · 3.5B (XL) and 10.7B (XXL) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-SA-4.0, non-commercial, gated · released 2023-08 · maintained

- **What it does:** Explainable COMET: outputs a quality score and also marks error spans as minor, major or critical following the MQM scheme. It works with or without a reference translation.
- **Good at:** Telling you where a translation went wrong, not just how bad it is; can be paired with an LLM to write explanations.
- **Weak at:** Large; XXL needs a big GPU; non-commercial and gated; a COMET issue reports inconsistent scores between two package versions.
- **What people say:** Practitioners ask about memory (an XXL out-of-memory report on a 40 GB A100) and about score drift between COMET releases; both are tracked as open threads.
- **Links:** [Hugging Face](https://huggingface.co/Unbabel/XCOMET-XL) · [Repo](https://github.com/Unbabel/COMET) · [Paper](https://arxiv.org/pdf/2310.10482.pdf)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/xlm-roberta-xl](https://huggingface.co/facebook/xlm-roberta-xl)
- **Discussion:** [1](https://github.com/Unbabel/COMET/issues/213) · [2](https://github.com/Unbabel/COMET/issues/244)
- **Popularity:** 792 GitHub stars · 65 Hugging Face likes · licence on record: cc-by-nc-sa-4.0
- **Discussions that name it:** [1](https://github.com/Unbabel/COMET/issues/208) · [2](https://github.com/Unbabel/COMET/issues/18)

### xCOMET-lite

**neural-model** · by NL2G research group (academic) · 278M (mDeBERTa-v3-base) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: not stated on the model card · released 2024-11 · maintained

- **What it does:** A distilled student of xCOMET-XXL that gives an overall 0-1 quality score at a fraction of the size, from an EMNLP 2024 paper on compressing MT metrics.
- **Good at:** Fits comfortably on CPU or a small GPU for large-scale scoring.
- **Weak at:** Card is thin: no licence, no language list, no limitations section; the example passes a reference, so reference-free use is not clearly documented; usage needs a repo clone and a conda environment.
- **What people say:** One user reports that the xCOMET-lite quick-start example fails with a traceback in the encoder setup.
- **Links:** [Hugging Face](https://huggingface.co/myyycroft/XCOMET-lite) · [Repo](https://github.com/NL2G/xCOMET-lite) · [Paper](https://arxiv.org/abs/2406.14553)
- **Family** (as declared on Hugging Face): fine-tuned from [Unbabel/XCOMET-XXL](https://huggingface.co/Unbabel/XCOMET-XXL)
- **Discussion:** [1](https://github.com/NL2G/xCOMET-lite/issues/7)
- **Popularity:** 7 GitHub stars · 9 Hugging Face likes
- **How it works, from the project's page** (picked by a model, not rewritten): “XCOMET-lite is a distilled version of Unbabel/XCOMET-XXL — a machine translation evaluation model trained to provide an overall quality score between 0 and 1, where 1 represents a perfect translation.” [source](https://huggingface.co/myyycroft/XCOMET-lite)

### COMET-QE legacy (wmt20-comet-qe-da)

**neural-model** · by Unbabel · about 0.56B (XLM-R large) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-02 · superseded

- **What it does:** The 2020 reference-free COMET model, uploaded to Hugging Face in 2023. It is ungated and Apache-2.0, unlike the newer CometKiwi weights.
- **Good at:** A permissively licensed reference-free scorer when the non-commercial terms of CometKiwi are a problem.
- **Weak at:** Older training data and weaker than the 2022-23 models according to the COMET maintainers' own positioning; superseded.
- **Research note (no link, unverified):** No threads found.
- **Links:** [Hugging Face](https://huggingface.co/Unbabel/wmt20-comet-qe-da) · [Repo](https://github.com/Unbabel/COMET)
- **Popularity:** 792 GitHub stars · 14 Hugging Face likes · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/Unbabel/COMET/issues/208) · [2](https://github.com/Unbabel/COMET/issues/27) · [3](https://github.com/Unbabel/COMET/issues/18)

### MetricX-23-QE (Large / XL / XXL)

**neural-model** · by Google · about 1.2B / 3.7B / 13B, mT5-based params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023 · superseded

- **What it does:** Reference-free-only variants of the 2023 MetricX family. MetricX-24 Hybrid replaced them with a single model that handles both modes.
- **Good at:** Still usable as a permissive QE scorer if you already depend on it.
- **Weak at:** Superseded by MetricX-24; separate checkpoints for reference and QE use.
- **Research note (no link, unverified):** No threads found.
- **Links:** [Hugging Face](https://huggingface.co/google/metricx-23-qe-large-v2p0) · [Repo](https://github.com/google-research/metricx) · [Paper](https://aclanthology.org/2023.wmt-1.63/)
- **Popularity:** 154 GitHub stars · 11 Hugging Face likes · 203 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/google-research/metricx/issues/6) · [2](https://github.com/google-research/metricx/issues/2) · [3](https://github.com/google-research/metricx/pull/18)

### OpenKiwi

**neural-model** · by Unbabel · varies (NuQE, predictor-estimator, BERT/XLM-R estimators) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: AGPL-3.0 · released 2019-02 · stale

- **What it does:** The older open-source QE framework in PyTorch, covering word-level and sentence-level estimation and training your own models. Version 2 moved to Lightning and added Hugging Face encoders.
- **Good at:** Training a QE model on your own data with word-level labels.
- **Weak at:** No commits since mid-2022; strong copyleft (AGPL) licence; superseded in practice by COMET-based Kiwi models.
- **Research note (no link, unverified):** No threads found.
- **Links:** [Repo](https://github.com/Unbabel/OpenKiwi)
- **Popularity:** 236 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Framework for training QE models and using pre-trained models for evaluating MT.” [source](https://github.com/Unbabel/OpenKiwi)
- **Discussions that name it:** [1](https://github.com/Unbabel/OpenKiwi/issues/43) · [2](https://github.com/Unbabel/OpenKiwi/issues/18) · [3](https://github.com/Unbabel/OpenKiwi/issues/99)

### TransQuest

**neural-model** · by community (Tharindu Ranasinghe, academic) · XLM-R base/large encoders params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020-03 · stale

- **What it does:** Transformer QE framework from the 2020 WMT winner: MonoTransQuest and SiameseTransQuest for sentence-level scores, MicroTransQuest for word-level error tags. Pretrained models exist for about fifteen language pairs.
- **Good at:** Permissive licence and word-level QE output in an open package.
- **Weak at:** Last commit in 2023; per-language-pair models rather than one multilingual model; behind current COMET and MetricX models.
- **Research note (no link, unverified):** No threads found; the repo has almost no open issues.
- **Links:** [Hugging Face](https://huggingface.co/TransQuest/monotransquest-da-multilingual) · [Repo](https://github.com/TharinduDR/TransQuest)
- **Popularity:** 113 GitHub stars · 1 Hugging Face likes · 156 recent downloads · licence on record: apache-2.0

## Where to watch

- Unbabel on Hugging Face and GitHub (COMET releases)
- google-research/metricx
- WMT shared tasks on metrics and quality estimation (aclanthology.org WMT proceedings)
- github.com/Unbabel/COMET/issues
