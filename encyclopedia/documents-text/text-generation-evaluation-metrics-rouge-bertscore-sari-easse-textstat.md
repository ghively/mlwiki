# Text-generation evaluation metrics (ROUGE, BERTScore, SARI, EASSE, textstat)

*Family: [Documents & text](README.md) · 12 entries · maturity: mature · researched 2026-12-02*

Compute automatic scores comparing generated text to references or to the source (n-gram overlap, embedding similarity, simplification edits, consistency) so systems can be compared without human raters.

**Uses:** Score summaries, translations and simplifications in a test harness; Regression-test a prompt or fine-tune change; Check factual consistency of a summary against its source; Use a small open judge model for rubric grading

## State of play

The reference-overlap metrics (BLEU, chrF, ROUGE) and BERTScore are old, small and run on CPU, so they stay everywhere despite known weaknesses. Reproducibility is the persistent problem: SacreBLEU exists because BLEU scores swung with tokenization, and BERTScore asks you to report a hash of model, layer and library version. Packaging has aged: the Google rouge-score package last released in 2022, EASSE needs Python 3.6 or 3.7, and BERTScore issues ask for newer backbones. Learned metrics (BLEURT, BARTScore, MoverScore, UniEval, AlignScore) exist but are slowly maintained. Hugging Face Evaluate wraps many of them but now points LLM users to LightEval. For readability and simplification scoring see textstat in the readability category; EASSE bundles FKGL and SARI.

## What's still missing

No maintained, signature-based reproducibility story for embedding metrics (BERTScore and its successors), and no small modern replacement for BERTScore that supports current embedding models. Many learned metrics are unmaintained research code. Entries on AlignScore, UniEval, BARTScore and Prometheus were drawn from repo metadata and general knowledge, with no model card or thread read.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BERTScore](#bertscore) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [Hugging Face Evaluate](#hugging-face-evaluate) | library | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Prometheus-Eval (open judge models)](#prometheus-eval-open-judge-models) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 (code) | maintained |
| [SacreBLEU](#sacrebleu) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [TorchMetrics text metrics](#torchmetrics-text-metrics) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [AlignScore](#alignscore) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [BARTScore](#bartscore) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [BLEURT](#bleurt) | neural-model | 3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (code); Hugging Face ports by third parties | stale |
| [EASSE](#easse) | library | 0.5 GB | ≤16 GB | cpu | GPL-3.0 | stale |
| [MoverScore](#moverscore) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [rouge-score](#rouge-score) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [UniEval](#unieval) | neural-model | 3 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### BERTScore

**neural-model** · by community (Cornell and ASAPP authors) · depends on backbone (RoBERTa-large default, about 0.36B) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2019-04 · maintained

- **What it does:** Matches tokens of candidate and reference by cosine similarity of contextual embeddings and reports precision, recall and F1. Optional baseline rescaling makes numbers easier to read.
- **Good at:** Paraphrase-tolerant overlap measure; works for more than 100 languages with multilingual BERT.
- **Weak at:** Truncates inputs over about 510 tokens; scores change with transformers version, tokenizer and layer; a GPU is usually needed for speed.
- **What people say:** Open issues ask for newer backbones (DeBERTa-v3, modern embedding models), report high scores for unrelated text, CLI-versus-API mismatches, and special-token matching; one reports that the Apple MPS backend works.
- **Links:** [Repo](https://github.com/Tiiiger/bert_score)
- **Discussion:** [1](https://github.com/Tiiiger/bert_score/issues) · [2](https://github.com/Tiiiger/bert_score/issues/198) · [3](https://github.com/Tiiiger/bert_score/issues/187)
- **Popularity:** 1,922 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37143996) · [2](https://news.ycombinator.com/item?id=45970680) · [3](https://github.com/Tiiiger/bert_score/issues/111) · [4](https://github.com/Tiiiger/bert_score/issues/3)

### Hugging Face Evaluate

**library** · by Hugging Face · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2022-03 · maintained

- **What it does:** Loader and registry for dozens of metrics (the usual route to ROUGE, BLEU, BERTScore, SARI and METEOR in Python) plus shareable evaluation modules on the Hub.
- **Good at:** One API for many metrics; works offline once modules are cached.
- **Weak at:** Wrapper layer: you inherit each metric's quirks; the README recommends LightEval as the newer, better-maintained option for LLM evaluation.
- **What people say:** Named in a comment listing publicly shared evaluation resources, alongside OpenAI Evals and Anthropic's evals.
- **Links:** [Repo](https://github.com/huggingface/evaluate)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37165024)
- **Popularity:** 2,498 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/huggingface/evaluate/pull/262) · [2](https://github.com/huggingface/evaluate/pull/179) · [3](https://github.com/huggingface/evaluate/pull/232) · [4](https://github.com/huggingface/evaluate/pull/279)

### Prometheus-Eval (open judge models)

**neural-model** · by KAIST and community · 7B and 8x7B judge models params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 (code) · released 2024-04 · maintained

- **What it does:** Open language-model judges and a library for rubric-based grading of responses with custom criteria; the 7B size is the one that fits a small GPU when quantized.
- **Good at:** Local LLM-as-judge with user-written rubrics and no API.
- **Weak at:** Not read in depth for this catalog; the larger mixture model does not fit in 16 GB; last repo activity in 2025.
- **What people say:** Users report that the example code needed fixes for the reference-answers argument name and the rubric prompt templates. Others ask about slow scoring on large pairwise sets, about reproducibility at different temperatures, and about how robust the model is to custom rubrics.
- **Links:** [Repo](https://github.com/prometheus-eval/prometheus-eval)
- **Discussion:** [1](https://github.com/prometheus-eval/prometheus-eval/issues/11) · [2](https://github.com/prometheus-eval/prometheus-eval/issues/25) · [3](https://github.com/prometheus-eval/prometheus-eval/issues/76) · [4](https://github.com/prometheus-eval/prometheus-eval/pull/18)
- **Popularity:** 1,126 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/prometheus-eval/prometheus-eval/issues/32)

### SacreBLEU

**library** · by community (Matt Post and contributors) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2017-09 · active

- **What it does:** Standardised BLEU, chrF/chrF++ and TER with a printed signature that records tokenization and settings, bootstrap confidence intervals, and automatic download of WMT test sets.
- **Good at:** Reproducible reporting; language-specific tokenizers for Chinese, Japanese and Korean.
- **Weak at:** You must choose the right tokenizer for zh/ja/ko output yourself; surface n-gram overlap misses meaning.
- **What people say:** Open issues concern CJK tokenization ranges, a 100 BLEU score on a mismatched corpus, inconsistent results between loop and batch scoring, and missing confidence intervals when the mean is zero.
- **Links:** [Repo](https://github.com/mjpost/sacrebleu)
- **Discussion:** [1](https://github.com/mjpost/sacrebleu/issues)
- **Popularity:** 1,266 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/mjpost/sacrebleu/issues/121)

### TorchMetrics text metrics

**library** · by Lightning AI · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2020-12 · active

- **What it does:** GPU-friendly implementations of text metrics (BLEU, chrF, ROUGE, TER, perplexity, BERTScore and others) that can be computed batch by batch inside a training loop.
- **Good at:** Fits PyTorch and Lightning training loops; actively released.
- **Weak at:** Some metrics wrap other packages or differ slightly from the reference tools.
- **What people say:** Contributors have added text metrics such as Extended Edit Distance (EED) to the library through pull requests.
- **Links:** [Repo](https://github.com/Lightning-AI/torchmetrics)
- **Discussion:** [1](https://github.com/Lightning-AI/torchmetrics/pull/668)
- **Popularity:** 2,486 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TorchMetrics is a collection of 100+ PyTorch metrics implementations and an easy-to-use API to create custom metrics.” [source](https://github.com/Lightning-AI/torchmetrics)

### AlignScore

**neural-model** · by community (Yuheng Zha et al.) · RoBERTa-base and large params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-05 · stale

- **What it does:** Factual-consistency metric that checks whether a claim or summary is supported by its source, using a model trained on a unified alignment task.
- **Good at:** Small model for hallucination and faithfulness checks in summarisation and RAG tests.
- **Weak at:** Repo last updated in early 2024; chunking is needed for long sources.
- **Links:** [Repo](https://github.com/yuh-zha/AlignScore)
- **Popularity:** 179 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/yuh-zha/AlignScore/issues/12) · [2](https://github.com/yuh-zha/AlignScore/issues/23) · [3](https://github.com/yuh-zha/AlignScore/issues/8) · [4](https://github.com/yuh-zha/AlignScore/issues/17) · [5](https://github.com/yuh-zha/AlignScore/issues/15)

### BARTScore

**neural-model** · by community (NeuLab, Carnegie Mellon) · BART-large (0.4B) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021-06 · stale

- **What it does:** Scores generated text as the likelihood of producing it with a BART model, usable with or without a reference.
- **Good at:** Reference-free scoring with a small model.
- **Weak at:** Repository untouched since 2022.
- **Links:** [Repo](https://github.com/neulab/BARTScore)
- **Popularity:** 371 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/neulab/BARTScore/issues/16) · [2](https://github.com/neulab/BARTScore/issues/3) · [3](https://github.com/neulab/BARTScore/issues/6) · [4](https://github.com/neulab/BARTScore/issues/43) · [5](https://github.com/neulab/BARTScore/issues/26)

### BLEURT

**neural-model** · by Google Research · tiny to about 0.6B (BLEURT-20) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (code); Hugging Face ports by third parties · released 2020-04 · stale

- **What it does:** BERT-based learned regression metric for NLG that compares a candidate to a reference. Tiny and base checkpoints and PyTorch ports (lucadiliello, Elron) exist.
- **Good at:** A learned metric that captures meaning better than n-gram overlap.
- **Weak at:** Original TensorFlow code last updated in 2023; needs a reference; superseded by COMET and MetricX for translation.
- **Research note (no link, unverified):** The tiny Elron port is downloaded far more than the original.
- **Links:** [Hugging Face](https://huggingface.co/lucadiliello/BLEURT-20) · [Repo](https://github.com/google-research/bleurt)
- **Popularity:** 791 GitHub stars · 6 Hugging Face likes · 3,556 recent downloads · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google-research/bleurt/issues/9) · [2](https://github.com/google-research/bleurt/issues/1) · [3](https://github.com/google-research/bleurt/issues/35) · [4](https://github.com/google-research/bleurt/issues/8) · [5](https://github.com/google-research/bleurt/issues/7)

### EASSE

**library** · by community (Fernando Alva-Manchego et al.) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2019-03 · stale

- **What it does:** Sentence-simplification evaluation toolkit: SARI, BLEU, SAMSA and FKGL, standard test sets (TurkCorpus, PWKP, HSplit), word-level edit analysis and an HTML report.
- **Good at:** Standardised simplification evaluation with SARI implemented consistently.
- **Weak at:** Requires Python 3.6 or 3.7 and a git-clone install; copyleft licence; its SARI differs from the original implementation (normalises the source, fixes an overflow); SAMSA is off by default for speed.
- **Research note (no link, unverified):** The README itself documents the SARI differences.
- **Links:** [Repo](https://github.com/feralvam/easse)
- **Popularity:** 168 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/feralvam/easse/issues/73) · [2](https://github.com/feralvam/easse/issues/81) · [3](https://github.com/feralvam/easse/issues/80)

### MoverScore

**neural-model** · by community (AIPHES) · BERT-base size params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019-08 · stale

- **What it does:** Word Mover's Distance over contextual embeddings as a soft overlap metric for summaries and translations.
- **Good at:** Embedding-based similarity without a trained regressor.
- **Weak at:** Last commit in 2023; slower than BERTScore; little tooling.
- **Links:** [Repo](https://github.com/AIPHES/emnlp19-moverscore)
- **Popularity:** 213 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/AIPHES/emnlp19-moverscore/issues/1) · [2](https://github.com/AIPHES/emnlp19-moverscore/issues/16) · [3](https://github.com/AIPHES/emnlp19-moverscore/issues/5) · [4](https://github.com/AIPHES/emnlp19-moverscore/issues/17)

### rouge-score

**library** · by Google Research · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019 · stale

- **What it does:** Pure-Python ROUGE-1, ROUGE-2 and ROUGE-L (sentence and summary level) designed to match the original Perl package, with optional Porter stemming.
- **Good at:** The de facto ROUGE implementation used by Hugging Face Evaluate and most papers.
- **Weak at:** Latest release 0.1.2 is from July 2022; no stopword removal; summary-level ROUGE-L depends on newline sentence splits; English stemming only; stemmed scores differ from the Perl tool.
- **What people say:** The tracker shows install failures, a report that the LCS scorer and rougeL disagree, a note that stemmed results differ from Perl ROUGE, and a recent report that file-based scoring can pair target and prediction files wrongly after sorting.
- **Links:** [Home](https://pypi.org/project/rouge-score/)
- **Discussion:** [1](https://github.com/google-research/google-research/issues?q=rouge_score) · [2](https://github.com/google-research/google-research/issues/239) · [3](https://github.com/google-research/google-research/issues/3436)

### UniEval

**neural-model** · by community (Ming Zhong et al.) · T5-large (0.77B) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-10 · stale

- **What it does:** Evaluator that casts NLG scoring as yes/no question answering to rate several dimensions (coherence, consistency, fluency, relevance) for summaries and dialogue.
- **Good at:** Multi-dimension scoring from a single small model.
- **Weak at:** Training formulation tied to specific tasks; repo not updated since early 2024.
- **Links:** [Repo](https://github.com/maszhongming/UniEval)
- **Popularity:** 216 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “We convert all evaluation tasks of different dimensions into Boolean QA problems and utilize the model to answer with “Yes” or “No”.” [source](https://github.com/maszhongming/UniEval)
- **Discussions that name it:** [1](https://github.com/maszhongming/UniEval/issues/5) · [2](https://github.com/maszhongming/UniEval/issues/3) · [3](https://github.com/maszhongming/UniEval/issues/2)

## Where to watch

- github.com/mjpost/sacrebleu
- github.com/huggingface/evaluate and LightEval
- WMT metrics shared task pages
- github.com/Tiiiger/bert_score/issues
