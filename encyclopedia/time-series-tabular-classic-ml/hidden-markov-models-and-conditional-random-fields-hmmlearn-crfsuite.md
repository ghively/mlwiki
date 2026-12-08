# Hidden Markov models and conditional random fields (hmmlearn, CRFsuite)

*Family: [Time series, tabular & classic ML](README.md) · 15 entries · maturity: mature · researched 2026-12-02*

Models a sequence as hidden states that emit observations (HMM) or as a labelled chain scored by features (CRF), then decodes the most likely state or label sequence.

**Uses:** named-entity and part-of-speech tagging with CRFs; regime detection in financial or sensor series; gesture and activity recognition; gene and protein sequence labelling; speech decoding in classic recognisers

## State of play

hmmlearn (scikit-learn-style HMMs) and python-crfsuite/sklearn-crfsuite are the stable, small choices, and both are slow-moving: hmmlearn's last push was October 2024 and has had an open call for maintainers since 2017, while sklearn-crfsuite has seen little change. pomegranate was rewritten on PyTorch in 1.0 with GPU support but dropped some HMM features (silent states and Viterbi were not yet implemented) and users report NaNs and API confusion. Dynamax (JAX) and the ssm package are the modern research options for state-space and HMM models. In NLP, neural taggers replaced CRFs as the main approach, though a linear-chain CRF layer on top of a neural encoder (pytorch-crf, NCRF++) is still standard for sequence labelling. Everything is CPU-light.

## What's still missing

No actively maintained GPU-ready HMM library with the stability of hmmlearn exists; hmmlearn's own maintainer call has been open since 2017.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [deeptime](#deeptime) | library | 1 GB | ≤16 GB | cpu, nvidia | LGPL-3.0 | active |
| [Dynamax](#dynamax) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [hmmlearn](#hmmlearn) | library | 0.2 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [pgmpy](#pgmpy) | library | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [pomegranate](#pomegranate) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [python-crfsuite](#python-crfsuite) | library | 0.2 GB | ≤16 GB | cpu | MIT | maintained |
| [sklearn-crfsuite](#sklearn-crfsuite) | library | 0.2 GB | ≤16 GB | cpu | MIT (per PyPI; GitHub does not detect a licence file) | maintained |
| [Viterbi, Baum-Welch and forward-backward (core HMM algorithms)](#viterbi-baum-welch-and-forward-backward-core-hmm-algorithms) | classical-method | 0.1 GB | ≤16 GB | cpu, mcu | n/a (algorithms) | active |
| [CRF++](#crf) | library | 0.2 GB | ≤16 GB | cpu | BSD or LGPL (your choice) | stale |
| [CRFsuite](#crfsuite) | library | 0.2 GB | ≤16 GB | cpu | BSD-3-Clause | stale |
| [NCRF++](#ncrf) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [pytorch-crf](#pytorch-crf) | library | 0.1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [pytorch-struct](#pytorch-struct) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [seqlearn](#seqlearn) | library | 0.1 GB | ≤16 GB | cpu | MIT | stale |
| [ssm (Bayesian state-space models)](#ssm-bayesian-state-space-models) | library | 1 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### deeptime

**library** · by community (Moritz Hoffmann et al.) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: LGPL-3.0 · released 2018 · active

- **What it does:** A time-series analysis library with Markov state models, hidden Markov models, dimensionality reduction (TICA, VAMPnets) and clustering, aimed at molecular dynamics.
- **Good at:** Markov modelling of dynamical systems.
- **Weak at:** Domain-specific API.
- **What people say:** A deeptime pull request drafts VAMPnets with PyTorch as an optional dependency, flagged as still subject to API change.
- **Links:** [Repo](https://github.com/deeptime-ml/deeptime)
- **Discussion:** [1](https://github.com/deeptime-ml/deeptime/pull/82)
- **Popularity:** 897 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://github.com/deeptime-ml/deeptime/pull/55)

### Dynamax

**library** · by Probabilistic ML group (Kevin Murphy et al.) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · active

- **What it does:** A JAX package for probabilistic state-space models including HMMs, linear dynamical systems and switching models, with parallel inference.
- **Good at:** Fast, differentiable, GPU-friendly HMM and state-space fitting.
- **Weak at:** JAX learning curve; less documentation than hmmlearn.
- **What people say:** A Dynamax pull request adds spherical, diagonal and tied covariance variants of the Gaussian HMM.
- **Links:** [Repo](https://github.com/probml/dynamax)
- **Discussion:** [1](https://github.com/probml/dynamax/pull/133)
- **Popularity:** 1,027 GitHub stars · licence on record: MIT

### hmmlearn

**library** · by community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2014 · maintained

- **What it does:** Gaussian, multinomial, Poisson and Gaussian-mixture hidden Markov models with a scikit-learn-like API: fit with Baum-Welch, decode with Viterbi.
- **Good at:** Quick regime and sequence models on small data; the standard Python HMM package.
- **Weak at:** Numerical issues and non-convergence on GMM-HMMs; no neural emissions; slow-moving upkeep.
- **What people say:** A 2017 issue titled 'Looking for maintainers' is still open, and users report non-convergence, NaN start probabilities and missing min_covar support in GMMHMM.
- **Links:** [Repo](https://github.com/hmmlearn/hmmlearn)
- **Discussion:** [1](https://github.com/hmmlearn/hmmlearn/issues/176) · [2](https://github.com/hmmlearn/hmmlearn/issues/365)
- **Popularity:** 3,454 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/hmmlearn/hmmlearn/pull/461) · [2](https://github.com/hmmlearn/hmmlearn/pull/426) · [3](https://github.com/hmmlearn/hmmlearn/pull/432) · [4](https://github.com/hmmlearn/hmmlearn/pull/437) · [5](https://github.com/hmmlearn/hmmlearn/pull/107)

### pgmpy

**library** · by community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2013 · active

- **What it does:** Python toolkit for probabilistic graphical models: Bayesian and Markov networks, dynamic Bayesian networks, structure learning and causal inference.
- **Good at:** Teaching and small-network inference and structure learning.
- **Weak at:** Not built for very large networks.
- **What people say:** A pgmpy pull request adds a base class for continuous nodes that discretizes them into discrete factors. A Clojure post lists pgmpy among the Python libraries it can reach through libpython-clj.
- **Links:** [Repo](https://github.com/pgmpy/pgmpy)
- **Discussion:** [1](https://github.com/pgmpy/pgmpy/pull/686) · [2](https://news.ycombinator.com/item?id=46417817)
- **Popularity:** 3,395 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “It implements data structures for a range of causal and graphical models such as DAGs, PDAGs, MAGs, PAGs, Bayesian Networks, Dynamic Bayesian Networks, and Structural Equation Models, along with algorithms for various tasks such as causal discovery, causal identification, causal and probabilistic inference, model validation, parameter estimation, simulations, and more.” [source](https://github.com/pgmpy/pgmpy)

### pomegranate

**library** · by community (Jacob Schreiber) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2014 · maintained

- **What it does:** Probabilistic models (HMMs, Bayesian networks, mixtures) written as PyTorch modules with GPU support; version 1.0 was a ground-up rewrite.
- **Good at:** Batched, GPU-capable probabilistic models inside a PyTorch workflow.
- **Weak at:** The rewrite changed the API and left silent states and Viterbi decoding unimplemented; users report NaNs and device errors.
- **What people say:** Issues ask for the 1.0 equivalent of from_samples (#1105), report NaNs training DenseHMM (#1119) and a NotImplementedError for a zero-inflated Poisson HMM (#1107).
- **Links:** [Repo](https://github.com/jmschrei/pomegranate)
- **Discussion:** [1](https://github.com/jmschrei/pomegranate/issues/1105) · [2](https://github.com/jmschrei/pomegranate/issues/1107) · [3](https://github.com/jmschrei/pomegranate/issues/1119)
- **Popularity:** 3,547 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/jmschrei/pomegranate/issues/414) · [2](https://github.com/jmschrei/pomegranate/issues/312) · [3](https://github.com/jmschrei/pomegranate/issues/1052)

### python-crfsuite

**library** · by Scrapinghub (Zyte) / community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2014 · maintained

- **What it does:** A Python binding for CRFsuite that trains and tags without needing to build the C library yourself.
- **Good at:** Easy CRF training from Python with feature dictionaries.
- **Weak at:** Linear-chain only; features are hand-crafted.
- **What people say:** Installation is the recurring pain point: no Windows wheels, build failures on Python 3.10 and older gcc, and an import error on Python 2.7. Pull requests have proposed CI wheel builds and a cibuildwheel publishing workflow.
- **Links:** [Repo](https://github.com/scrapinghub/python-crfsuite)
- **Discussion:** [1](https://github.com/scrapinghub/python-crfsuite/issues/29) · [2](https://github.com/scrapinghub/python-crfsuite/issues/130) · [3](https://github.com/scrapinghub/python-crfsuite/pull/45) · [4](https://github.com/scrapinghub/python-crfsuite/issues/23) · [5](https://github.com/scrapinghub/python-crfsuite/pull/53) · [6](https://github.com/scrapinghub/python-crfsuite/pull/144)
- **Popularity:** 774 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This package (python-crfsuite) wraps CRFsuite C++ API using Cython.” [source](https://github.com/scrapinghub/python-crfsuite)

### sklearn-crfsuite

**library** · by community (TeamHG-Memex) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT (per PyPI; GitHub does not detect a licence file) · released 2015 · maintained

- **What it does:** A scikit-learn-style wrapper around python-crfsuite for tagging with cross-validation and metrics.
- **Good at:** Dropping a CRF into a scikit-learn workflow.
- **Weak at:** Thin wrapper; documentation is basic.
- **What people say:** Users hit breaks after scikit-learn updates, such as a repr AttributeError and flat_classification_report failing once scikit-learn enforced keyword arguments. Questions also come up about duplicate feature keys and about runs that give different results on identical input.
- **Links:** [Repo](https://github.com/TeamHG-Memex/sklearn-crfsuite)
- **Discussion:** [1](https://github.com/TeamHG-Memex/sklearn-crfsuite/issues/60) · [2](https://github.com/TeamHG-Memex/sklearn-crfsuite/issues/66) · [3](https://github.com/TeamHG-Memex/sklearn-crfsuite/issues/23) · [4](https://github.com/TeamHG-Memex/sklearn-crfsuite/issues/9)
- **Popularity:** 441 GitHub stars

### Viterbi, Baum-Welch and forward-backward (core HMM algorithms)

**classical-method** · by community (textbook methods) · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu · licence: n/a (algorithms) · released 1967 · active

- **What it does:** Viterbi finds the single best hidden-state path, forward-backward gives per-step state probabilities, Baum-Welch learns parameters by expectation-maximisation.
- **Good at:** Small, transparent sequence models that run on microcontrollers.
- **Weak at:** Strong independence assumptions and local optima in training.
- **What people say:** Viterbi, forward-backward and Baum-Welch share the same dynamic programming and differ mainly in max versus sum. hmmlearn pull requests add scaled forward-backward for faster training and a memory fix for multi-sequence GMMHMM fits.
- **Links:** [Repo](https://github.com/hmmlearn/hmmlearn)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37891311) · [2](https://github.com/hmmlearn/hmmlearn/pull/426) · [3](https://github.com/hmmlearn/hmmlearn/pull/437)
- **Popularity:** 3,454 GitHub stars · licence on record: BSD-3-Clause

### CRF++

**library** · by Taku Kudo · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD or LGPL (your choice) · released 2005 · stale

- **What it does:** A classic C++ CRF toolkit that was the default for NER, chunking and Japanese segmentation before neural taggers.
- **Good at:** Template-based feature definitions and quick training.
- **Weak at:** Old codebase; most users moved to CRFsuite or neural layers.
- **Research note (no link, unverified):** Still seen in older NLP pipelines. (General view.)
- **Links:** [Repo](https://github.com/taku910/crfpp)
- **Popularity:** 512 GitHub stars
- **Discussions that name it:** [1](https://github.com/taku910/crfpp/pull/24) · [2](https://github.com/taku910/crfpp/issues/33) · [3](https://github.com/taku910/crfpp/issues/44) · [4](https://news.ycombinator.com/item?id=22202640)

### CRFsuite

**library** · by Naoaki Okazaki · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2007 · stale

- **What it does:** A fast C implementation of linear-chain conditional random fields with L-BFGS, SGD, averaged perceptron and other trainers.
- **Good at:** Fast, well-understood sequence labelling on hand-built features.
- **Weak at:** Linear-chain only; last push in 2024.
- **Research note (no link, unverified):** Not sampled in this sweep; it is the engine behind the Python wrappers.
- **Links:** [Repo](https://github.com/chokkan/crfsuite)
- **Popularity:** 675 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8407994) · [2](https://news.ycombinator.com/item?id=43160842) · [3](https://news.ycombinator.com/item?id=17085361) · [4](https://news.ycombinator.com/item?id=10350511) · [5](https://github.com/chokkan/crfsuite/issues/98) · [6](https://github.com/chokkan/crfsuite/issues/92)

### NCRF++

**library** · by community (Jie Yang, SUTD) · about 1M to 10M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2017 · stale

- **What it does:** A neural sequence-labelling toolkit (char LSTM/CNN, word LSTM/CNN plus CRF) driven by a config file.
- **Good at:** Reproducing BiLSTM-CRF NER and tagging systems.
- **Weak at:** Not updated since 2022; superseded by transformer taggers.
- **Research note (no link, unverified):** Not sampled in this sweep.
- **Links:** [Repo](https://github.com/jiesutd/NCRFpp)
- **Popularity:** 1,898 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “NCRF++ supports different structure combinations of on three levels: character sequence representation, word sequence representation and inference layer.” [source](https://github.com/jiesutd/NCRFpp)
- **Discussions that name it:** [1](https://github.com/jiesutd/NCRFpp/issues/104) · [2](https://github.com/jiesutd/NCRFpp/issues/82) · [3](https://github.com/jiesutd/NCRFpp/issues/131) · [4](https://github.com/jiesutd/NCRFpp/issues/60)

### pytorch-crf

**library** · by community (Kemal Kurniawan) · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2017 · stale

- **What it does:** A linear-chain CRF layer for PyTorch used on top of BiLSTM or transformer encoders for sequence labelling.
- **Good at:** Adding structured decoding to a neural tagger in a few lines.
- **Weak at:** No pushes since mid-2024.
- **Research note (no link, unverified):** Widely copied into NER tutorials. (General view.)
- **Links:** [Repo](https://github.com/kmkurn/pytorch-crf)
- **Popularity:** 978 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/kmkurn/pytorch-crf/pull/16) · [2](https://github.com/kmkurn/pytorch-crf/pull/54) · [3](https://github.com/kmkurn/pytorch-crf/issues/50)

### pytorch-struct

**library** · by Harvard NLP · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019 · stale

- **What it does:** Differentiable structured prediction (linear-chain CRF, HMM, trees, semi-Markov models) in PyTorch.
- **Good at:** Batched CRF and HMM inference inside neural models.
- **Weak at:** Research code, last pushed in 2022.
- **Research note (no link, unverified):** Not sampled in this sweep.
- **Links:** [Repo](https://github.com/harvardnlp/pytorch-struct)
- **Popularity:** 1,132 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A library of tested, GPU implementations of core structured prediction algorithms for deep learning applications.” [source](https://github.com/harvardnlp/pytorch-struct)
- **Discussions that name it:** [1](https://github.com/harvardnlp/pytorch-struct/issues/61) · [2](https://github.com/harvardnlp/pytorch-struct/issues/46) · [3](https://github.com/harvardnlp/pytorch-struct/pull/103) · [4](https://github.com/harvardnlp/pytorch-struct/issues/82) · [5](https://github.com/harvardnlp/pytorch-struct/pull/93)

### seqlearn

**library** · by community (Lars Buitinck) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2013 · stale

- **What it does:** A sequence classification toolkit with structured perceptron and HMM taggers using a scikit-learn-like interface.
- **Good at:** Small structured-perceptron baselines.
- **Weak at:** No pushes since 2023.
- **Research note (no link, unverified):** Not sampled in this sweep.
- **Links:** [Repo](https://github.com/larsmans/seqlearn)
- **Popularity:** 708 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/larsmans/seqlearn/pull/6) · [2](https://github.com/larsmans/seqlearn/pull/1) · [3](https://github.com/larsmans/seqlearn/pull/11) · [4](https://github.com/larsmans/seqlearn/pull/13)

### ssm (Bayesian state-space models)

**library** · by Linderman Lab (Stanford) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018 · stale

- **What it does:** Python package for HMMs, switching linear dynamical systems and recurrent variants used in neuroscience.
- **Good at:** Rich switching-state models for neural and behavioural time series.
- **Weak at:** Last push May 2025; Dynamax is the JAX successor path.
- **Research note (no link, unverified):** Not sampled in this sweep.
- **Links:** [Repo](https://github.com/lindermanlab/ssm)
- **Popularity:** 731 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/lindermanlab/ssm/issues/26) · [2](https://github.com/lindermanlab/ssm/issues/82)

## Where to watch

- hmmlearn and pomegranate issues
- probml/dynamax
- Zyte open source
- r/MachineLearning
- r/LanguageTechnology
