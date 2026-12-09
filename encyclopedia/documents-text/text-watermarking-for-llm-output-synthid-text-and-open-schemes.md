# Text watermarking for LLM output (SynthID-Text and open schemes)

*Family: [Documents & text](README.md) · 7 entries · maturity: early · researched 2026-12-02*

Biases or seeds an LLM's token sampling so the generated text carries a statistical signal that a key holder can later detect, without visibly changing the text.

**Uses:** Mark text produced by a model you serve so you can later test whether a passage came from it; Research on robustness to paraphrase, translation and editing; Provenance experiments for local generation pipelines; Benchmarking new watermark schemes against attacks

## State of play

Google DeepMind open-sourced SynthID-Text in October 2024 (code under Apache-2.0, a Nature paper, and an integration in Hugging Face Transformers). The repo calls itself a reference, not for production, and its random number generator is not a vetted cryptographic primitive. Older academic schemes are still the reference points: Kirchenbauer et al.'s green-list (KGW) watermark with a z-score detector, Unigram-Watermark, and the robust distortion-free schemes. MarkLLM bundles about two dozen algorithms with attacks and quality tests, and MarkMyWords provides a benchmark. Detection needs the generator's settings and key, SynthID's Bayesian detector must be trained per key, and all schemes weaken when text is heavily paraphrased or translated or when the output is low-entropy (for example factual answers or code).

## What's still missing

No vetted, production-grade open watermark: SynthID's own repo says it is not for production, and every open scheme loses signal under heavy paraphrase or translation. Public verifiability (anyone can detect without the key) is an open request and unsolved.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [KGW green-list watermark (lm-watermarking)](#kgw-green-list-watermark-lm-watermarking) | library | ? | ? | cpu, nvidia | Apache-2.0 | maintained |
| [MarkLLM](#markllm) | library | 3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [SynthID Text (google-deepmind/synthid-text)](#synthid-text-google-deepmindsynthid-text) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (code); CC-BY-4.0 (other materials) | active |
| [SynthID Text in Hugging Face Transformers](#synthid-text-in-hugging-face-transformers) | library | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (Transformers library) | active |
| [MarkMyWords](#markmywords) | library | ? | ? | nvidia, cpu | Apache-2.0 | stale |
| [Robust distortion-free watermark (Kuditipudi et al.)](#robust-distortion-free-watermark-kuditipudi-et-al) | library | ? | ? | cpu, nvidia, browser | not stated in the repo | stale |
| [Unigram-Watermark](#unigram-watermark) | library | ? | ? | cpu, nvidia | MIT | stale |

## Entries

### KGW green-list watermark (lm-watermarking)

**library** · by University of Maryland (Kirchenbauer, Geiping et al.) · n/a (logits processor for any HF causal or seq2seq model) params · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-01 · maintained

- **What it does:** A LogitsProcessor that seeds a green/red vocabulary split from the previous tokens and boosts green tokens; detection is a z-score test on the green-token count. Includes the reliability-paper variants and a Gradio demo.
- **Good at:** Simple, well-understood baseline; model-agnostic; extended processor with recommended self-hash seeding.
- **Weak at:** Large bias hurts text quality; repeated n-grams distort p-values; detection must match gamma, seeding scheme and RNG device; the default key is public; legacy experiments code is stale.
- **Research note (no link, unverified):** The README documents these caveats itself; the issue tracker is empty and the hosted Space was down for lack of hardware when checked.
- **Links:** [Hugging Face](https://huggingface.co/spaces/tomg-group-umd/lm-watermarking) · [Repo](https://github.com/jwkirchenbauer/lm-watermarking)
- **Popularity:** 714 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/jwkirchenbauer/lm-watermarking/issues/30) · [2](https://github.com/jwkirchenbauer/lm-watermarking/issues/40)

### MarkLLM

**library** · by Tsinghua University (THU-BPM) · n/a (toolkit; examples use OPT-1.3B) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-05 · active

- **What it does:** Open toolkit with a unified interface to many watermark algorithms (KGW, Unigram, SWEET, SIR, DiPmark, SynthID-Text, EXP, SemStamp and others), visualisation, attacks such as paraphrasers and synonym substitution, and detection and text-quality evaluation pipelines.
- **Good at:** Comparing schemes side by side on the same model and data; installable with pip.
- **Weak at:** Some schemes need pre-trained helper models and a Cython build; the README gives inconsistent algorithm counts; larger models need more memory than a small laptop GPU.
- **What people say:** A GitHub issue reports that the visualizer uses Pillow's getsize() and textsize() methods, which were removed in Pillow 9.0, and needs switching to getbbox().
- **Links:** [Repo](https://github.com/THU-BPM/MarkLLM)
- **Discussion:** [1](https://github.com/THU-BPM/MarkLLM/issues/46)
- **Popularity:** 1,096 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Implementation Framework: MarkLLM provides a unified and extensible platform for the implementation of various LLM watermarking algorithms.” [source](https://github.com/THU-BPM/MarkLLM)
- **Discussions that name it:** [1](https://github.com/THU-BPM/MarkLLM/issues/24) · [2](https://github.com/THU-BPM/MarkLLM/issues/5) · [3](https://github.com/THU-BPM/MarkLLM/issues/38)

### SynthID Text (google-deepmind/synthid-text)

**library** · by Google DeepMind · n/a (works with a model; tested with Gemma 3 270M IT and GPT-2) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (code); CC-BY-4.0 (other materials) · released 2024-10 · active

- **What it does:** Reference implementation of tournament sampling watermarking, dual-key speculative decoding, a training-free frequentist detector (exact p-value) and a Bayesian detector trained per key. Generation needs sampling enabled with top-k of at least 2.
- **Good at:** The most heavily studied and production-tested scheme; robust to cropping and light edits; mixins for Gemma and GPT-2 through transformers.
- **Weak at:** Marked not for production use; Bayesian detector needs your own training data per key; the first n-gram tokens are not watermarked; weak on factual text and drops sharply under heavy rewriting or translation; limited to supported model classes.
- **What people say:** The issue tracker asks for Qwen support, for a reproducible detector calibration and robustness benchmark, for publicly verifiable detection, and reports dependency failures in the free Colab notebook. A Hugging Face blog commenter asked how to turn the detector's probability into a yes-or-no decision.
- **Links:** [Hugging Face](https://huggingface.co/blog/synthid-text) · [Repo](https://github.com/google-deepmind/synthid-text)
- **Discussion:** [1](https://github.com/google-deepmind/synthid-text/issues) · [2](https://github.com/google-deepmind/synthid-text/issues/25) · [3](https://github.com/google-deepmind/synthid-text/issues/48) · [4](https://huggingface.co/blog/synthid-text)
- **Popularity:** 1,269 GitHub stars · licence on record: Apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “No guarantees of cryptographic security are provided.” [source](https://github.com/google-deepmind/synthid-text)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50321944) · [2](https://github.com/google-deepmind/synthid-text/issues/12) · [3](https://github.com/google-deepmind/synthid-text/issues/7)

### SynthID Text in Hugging Face Transformers

**library** · by Hugging Face and Google DeepMind · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (Transformers library) · released 2024-10 · active

- **What it does:** SynthIDTextWatermarkingConfig passed to generate() as a watermarking config with 20-30 secret integer keys and an n-gram length; works as a logits processor with any causal LLM. A Bayesian detector class and training example ship in the research projects.
- **Good at:** Turns on watermarking in one argument for any supported LLM.
- **Weak at:** Each configuration needs its own trained detector; the blog warns of weaker effect on factual responses and reduced detection under rewriting or translation; keep the config private.
- **What people say:** A blog comment asks how to threshold the detector, which the post does not answer.
- **Links:** [Home](https://huggingface.co/blog/synthid-text)
- **Discussion:** [1](https://huggingface.co/blog/synthid-text)

### MarkMyWords

**library** · by UC Berkeley (Wagner group) · memory need unknown · runs on nvidia, cpu · licence: Apache-2.0 · released 2023-11 · stale

- **What it does:** Benchmark for LLM watermark schemes: JSON-configured schemes, vLLM or Hugging Face backends, token-level detection with p-values, and paraphrase and misspelling attacks.
- **Good at:** A reproducible way to test your own scheme.
- **Weak at:** Small repo, last activity mid-2024.
- **Links:** [Repo](https://github.com/wagner-group/MarkMyWords) · [Paper](https://arxiv.org/abs/2312.00273)
- **Popularity:** 32 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/wagner-group/MarkMyWords/issues/1)

### Robust distortion-free watermark (Kuditipudi et al.)

**library** · by Stanford (Kuditipudi, Thickstun, Hashimoto, Liang) · memory need unknown · runs on cpu, nvidia, browser · licence: not stated in the repo · released 2023-07 · stale

- **What it does:** Code for watermarks that do not change the output distribution and detect with a key and tokenizer but no model access, with a JavaScript in-browser detector.
- **Good at:** Distortion-free text, so output quality is unchanged on average; detection works without the generator.
- **Weak at:** Needs transformers 4.30.1 or older; no licence file; a research prototype.
- **Links:** [Repo](https://github.com/jthickstun/watermark) · [Paper](https://arxiv.org/abs/2307.15593)
- **Popularity:** 88 GitHub stars
- **Discussions that name it:** [1](https://github.com/jthickstun/watermark/issues/6) · [2](https://github.com/jthickstun/watermark/issues/5) · [3](https://github.com/jthickstun/watermark/issues/8)

### Unigram-Watermark

**library** · by UCSB and collaborators (Xuandong Zhao et al.) · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2023-06 · stale

- **What it does:** Official code for a fixed green-list watermark with provable robustness (ICLR 2024), with generate and detect scripts and a Hugging Face demo.
- **Good at:** Stronger robustness to edits than context-dependent green lists, per the paper.
- **Weak at:** Small repo, last activity in 2023, easier to learn the fixed list.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/XuandongZhao/Unigram-Watermark)
- **Popularity:** 39 GitHub stars · licence on record: MIT

## Where to watch

- github.com/google-deepmind/synthid-text
- github.com/THU-BPM/MarkLLM
- Hugging Face Transformers release notes (watermarking)
- arXiv cs.CL and cs.CR watermarking papers
