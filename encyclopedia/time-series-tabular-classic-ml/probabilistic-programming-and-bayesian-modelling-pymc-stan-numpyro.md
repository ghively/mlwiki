# Probabilistic programming and Bayesian modelling (PyMC, Stan, NumPyro)

*Family: [Time series, tabular & classic ML](README.md) · 18 entries · maturity: mature · researched 2026-12-02*

Lets you write a statistical model as code (priors, likelihood, hierarchy) and then draws samples or approximates the posterior automatically, giving full uncertainty on every parameter.

**Uses:** hierarchical and multilevel regression; A/B testing and marketing mix models; small-data science with honest uncertainty; epidemiology and ecology models; forecasting with uncertainty

## State of play

Stan, PyMC and NumPyro are the three engines most people choose between. Stan's NUTS sampler is regarded as the gold standard for medium-sized hierarchical models and it has interfaces for R, Python and Julia; PyMC is the most approachable Python library and moved to a Numba-default backend with nutpie sampling in v6; NumPyro runs on JAX and is the pick for GPU and speed-focused work. Around them sit specialist layers: Bambi and brms for formula-style models, ArviZ for diagnostics, PyMC-Marketing for marketing models, BlackJAX for composable samplers, and simulation-based inference tools (sbi, BayesFlow) when the likelihood is unavailable. All run on CPU on a laptop; GPUs help only for very large models. Open problems are scaling MCMC to big data and the learning curve of diagnosing a sampler.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ArviZ](#arviz) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Bambi](#bambi) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [BayesFlow](#bayesflow) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [BlackJAX](#blackjax) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [brms](#brms) | library | 1 GB | ≤16 GB | cpu | GPL-2.0 | active |
| [CmdStanPy](#cmdstanpy) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [emcee](#emcee) | library | 0.2 GB | ≤16 GB | cpu | MIT | maintained |
| [Gen.jl](#genjl) | library | 2 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [NIMBLE](#nimble) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [NumPyro](#numpyro) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [nutpie](#nutpie) | library | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [PyMC](#pymc) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [PyMC-Marketing](#pymc-marketing) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Pyro](#pyro) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [sbi](#sbi) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Stan](#stan) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [TensorFlow Probability](#tensorflow-probability) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Turing.jl](#turingjl) | library | 2 GB | ≤16 GB | cpu | MIT | active |

## Entries

### ArviZ

**library** · by community (ArviZ devs) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2015 · active

- **What it does:** Diagnostics, plots and model comparison for Bayesian inference results from PyMC, Stan, NumPyro and others.
- **Good at:** A common data format and diagnostics across engines.
- **Weak at:** Not a modelling tool on its own.
- **What people say:** A user who represents posterior and posterior predictive distributions with it says the API is sane and easy to get around. Another says it works well with xarray for Bayesian modelling.
- **Links:** [Repo](https://github.com/arviz-devs/arviz)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43998014) · [2](https://news.ycombinator.com/item?id=43999287)
- **Popularity:** 1,874 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ArviZ (pronounced "AR-_vees_") is a Python package for exploratory analysis of Bayesian models.” [source](https://github.com/arviz-devs/arviz)

### Bambi

**library** · by community · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2016 · active

- **What it does:** A formula-based interface on top of PyMC for generalised linear mixed models, like brms for Python.
- **Good at:** Quick hierarchical regression from a one-line formula.
- **Weak at:** Limited to the model families it wraps.
- **Links:** [Repo](https://github.com/bambinos/bambi)
- **Popularity:** 1,310 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Bambi is a high-level Bayesian model-building interface written in Python.” “It's built on top of the PyMC probabilistic programming framework, and is designed to make it extremely easy to fit mixed-effects models common in biology, social sciences, and other disciplines using a Bayesian approach.” [source](https://github.com/bambinos/bambi)
- **Discussions that name it:** [1](https://github.com/bambinos/bambi/pull/967) · [2](https://github.com/bambinos/bambi/pull/440)

### BayesFlow

**library** · by community (BayesFlow org) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019 · active

- **What it does:** Amortised Bayesian inference with neural networks: train once, then get posteriors for new data almost instantly.
- **Good at:** Repeated inference for many datasets from one trained model.
- **Weak at:** Up-front training cost and validation burden.
- **Links:** [Repo](https://github.com/bayesflow-org/bayesflow)
- **Popularity:** 791 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=17762290) · [2](https://github.com/bayesflow-org/bayesflow/pull/510) · [3](https://github.com/bayesflow-org/bayesflow/pull/698) · [4](https://github.com/bayesflow-org/bayesflow/pull/486) · [5](https://github.com/bayesflow-org/bayesflow/pull/281) · [6](https://github.com/bayesflow-org/bayesflow/pull/408)

### BlackJAX

**library** · by community (BlackJAX devs) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020 · active

- **What it does:** A library of composable JAX samplers (NUTS, HMC, SMC, variational) that works on any log-density function.
- **Good at:** Research and custom inference algorithms on GPU.
- **Weak at:** No modelling language of its own.
- **What people say:** A commenter notes that JAX-based NUTS samplers such as BlackJAX, like numpyro, can run chains on a GPU and are efficient for fitting Bayesian models from PyMC.
- **Links:** [Repo](https://github.com/blackjax-devs/blackjax)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50640391)
- **Popularity:** 1,146 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39880088)

### brms

**library** · by community (Paul Buerkner) · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 2015 · active

- **What it does:** An R package that fits Bayesian generalised multilevel models through Stan using lme4-style formulas.
- **Good at:** The easiest way for R users to get Stan-quality multilevel models.
- **Weak at:** R only; needs a C++ toolchain.
- **What people say:** Users ask how to extract posterior predictive distributions from a brms logistic model, and what the bf() helper does in cumulative ordinal models.
- **Links:** [Repo](https://github.com/paul-buerkner/brms)
- **Discussion:** [1](https://stackoverflow.com/questions/47020150) · [2](https://stackoverflow.com/questions/71490829)
- **Popularity:** 1,444 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47603281)

### CmdStanPy

**library** · by Stan Development Team · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2019 · active

- **What it does:** A lightweight Python interface to Stan that compiles and runs Stan programs through CmdStan and loads the draws into Python.
- **Good at:** Running Stan from Python without the heavier PyStan layer.
- **Weak at:** Requires a working C++ toolchain.
- **What people say:** Users of Prophet, which runs on cmdstanpy, report unexpected crashes in cloud deployments because they have little control over the backend. Others say cmdstanpy errors and output can crash or hang PyCharm when run from the IDE, and a cmdstanpy pull request addressed reports of hung subprocesses.
- **Links:** [Repo](https://github.com/stan-dev/cmdstanpy)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37690081) · [2](https://news.ycombinator.com/item?id=26041972) · [3](https://github.com/stan-dev/cmdstanpy/pull/461)
- **Popularity:** 198 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “CmdStanPy is a lightweight pure-Python interface to CmdStan which provides access to the Stan compiler and all inference algorithms.” [source](https://github.com/stan-dev/cmdstanpy)

### emcee

**library** · by community (Dan Foreman-Mackey) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2011 · maintained

- **What it does:** An affine-invariant ensemble MCMC sampler for low-dimensional posteriors, popular in astronomy.
- **Good at:** Simple, gradient-free sampling of small problems.
- **Weak at:** Struggles in high dimensions.
- **What people say:** Scientists recommend it as a simple sampler for estimating parameter uncertainty in continuous models, since it needs no proposal distribution. One user calls it their favourite because of its strong parallelism support.
- **Links:** [Repo](https://github.com/dfm/emcee)
- **Discussion:** [1](https://news.ycombinator.com/item?id=8081465) · [2](https://news.ycombinator.com/item?id=9332700) · [3](https://news.ycombinator.com/item?id=9638607)
- **Popularity:** 1,609 GitHub stars · licence on record: MIT

### Gen.jl

**library** · by MIT Probabilistic Computing Project · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018 · maintained

- **What it does:** A general-purpose probabilistic programming system in Julia with programmable inference for structured and vision-style models.
- **Good at:** Custom inference programs and generative models with structure.
- **Weak at:** Research flavour; small community.
- **What people say:** Commenters point to it as a niche Julia option for online inference and non-linear filtering, and mention a talk on using it to clean messy tabular data.
- **Links:** [Repo](https://github.com/probcomp/Gen.jl)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45521311) · [2](https://news.ycombinator.com/item?id=36973299) · [3](https://news.ycombinator.com/item?id=27533173)
- **Popularity:** 1,856 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A general-purpose probabilistic programming system with programmable inference, embedded in Julia.” [source](https://github.com/probcomp/Gen.jl)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=23902642) · [2](https://github.com/probcomp/Gen.jl/pull/216)

### NIMBLE

**library** · by community (UC Berkeley and others) · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2014 · maintained

- **What it does:** An R system that extends the BUGS/JAGS modelling language with compiled MCMC and custom algorithms.
- **Good at:** Ecology and BUGS-style models with discrete parameters.
- **Weak at:** R only; smaller community than Stan.
- **Links:** [Repo](https://github.com/nimble-dev/nimble)
- **Popularity:** 201 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/nimble-dev/nimble/issues/214)

### NumPyro

**library** · by Pyro team (originally Uber AI, now community) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2019 · active

- **What it does:** A Pyro-style probabilistic programming library on JAX with fast NUTS, SVI and JIT compilation for CPU, GPU and TPU.
- **Good at:** Speed and GPU use, and composing inference with other JAX code.
- **Weak at:** Lower-level than PyMC; fewer beginner tutorials.
- **What people say:** One practitioner reported good results with NumPyro; another commenter said both Pyro and NumPyro lean more towards variational inference than Stan does.
- **Links:** [Repo](https://github.com/pyro-ppl/numpyro) · [Home](https://num.pyro.ai/)
- **Discussion:** [1](https://hn.svelte.dev/item/41828771)
- **Popularity:** 2,788 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48191010) · [2](https://news.ycombinator.com/item?id=50640391)

### nutpie

**library** · by PyMC developers · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020 · active

- **What it does:** A fast Rust NUTS sampler (nuts-rs) with a Python wrapper that can sample PyMC and Stan models.
- **Good at:** Faster sampling than the default PyMC NUTS in many cases.
- **Weak at:** Only NUTS.
- **Links:** [Repo](https://github.com/pymc-devs/nutpie)
- **Popularity:** 214 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The nutpie package provides a fast NUTS sampler for PyMC and Stan models.” [source](https://github.com/pymc-devs/nutpie)
- **Discussions that name it:** [1](https://github.com/pymc-devs/nutpie/issues/2) · [2](https://github.com/pymc-devs/nutpie/issues/150)

### PyMC

**library** · by PyMC Labs / community · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2009 · active

- **What it does:** A Python library for building Bayesian models with a readable API on a PyTensor backend (Numba by default in v6), fitted by NUTS, ADVI or external samplers such as nutpie, NumPyro and BlackJAX.
- **Good at:** Approachable model building for Python users; strong learning material; flexible model graph.
- **Weak at:** Compilation overhead and occasional sampler tuning; Stan can be better for some hierarchical models.
- **What people say:** One commenter called PyMC and its accompanying book game-changing for writing hierarchical models in a few lines on pandas data, and a Stan forum thread points to a notebook translating between PyMC and Stan.
- **Links:** [Repo](https://github.com/pymc-devs/pymc) · [Paper](https://peerj.com:443/articles/cs-1516) · [Home](https://www.pymc.io/)
- **Discussion:** [1](https://hn.svelte.dev/item/41828771) · [2](https://discourse.mc-stan.org/t/how-to-translate-between-pymc-and-stan/38574)
- **Popularity:** 9,868 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9932228) · [2](https://news.ycombinator.com/item?id=9908331) · [3](https://news.ycombinator.com/item?id=9901073) · [4](https://news.ycombinator.com/item?id=9809759)

### PyMC-Marketing

**library** · by PyMC Labs · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2022 · active

- **What it does:** Bayesian marketing models on PyMC: media mix modelling, customer lifetime value and buy-till-you-die models.
- **Good at:** Ready-made, uncertainty-aware marketing analytics.
- **Weak at:** Narrow domain.
- **What people say:** One 2025 question reports that PyMC, PyMC-Marketing and NumPyro need conflicting JAX versions when used in one script.
- **Links:** [Repo](https://github.com/pymc-labs/pymc-marketing)
- **Discussion:** [1](https://stackoverflow.com/questions/79721564)
- **Popularity:** 1,317 GitHub stars · licence on record: Apache-2.0

### Pyro

**library** · by Uber AI / community · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2017 · maintained

- **What it does:** Deep probabilistic programming on PyTorch with stochastic variational inference and MCMC.
- **Good at:** Combining neural networks with probabilistic models in PyTorch.
- **Weak at:** Slower than NumPyro for MCMC; momentum has shifted to JAX.
- **What people say:** One commenter said Pyro was used in production for demand forecasting with uncertainty.
- **Links:** [Repo](https://github.com/pyro-ppl/pyro)
- **Discussion:** [1](https://hn.svelte.dev/item/41828771)
- **Popularity:** 9,084 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Pyro is a flexible, scalable deep probabilistic programming library built on PyTorch.” [source](https://github.com/pyro-ppl/pyro)
- **Discussions that name it:** [1](https://github.com/pyro-ppl/pyro/pull/61) · [2](https://github.com/pyro-ppl/pyro/pull/1746)

### sbi

**library** · by community (sbi-dev) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020 · active

- **What it does:** Simulation-based inference with neural density estimators: trains a small network on simulator runs to approximate the posterior when no likelihood is available.
- **Good at:** Fitting complex simulators in neuroscience, physics and biology.
- **Weak at:** Needs many simulations; network training is separate from classical MCMC.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/sbi-dev/sbi)
- **Popularity:** 894 GitHub stars · licence on record: Apache-2.0

### Stan

**library** · by Stan Development Team (NumFOCUS) · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2012 · active

- **What it does:** A probabilistic programming language with a compiled C++ backend, the NUTS Hamiltonian Monte Carlo sampler and variational methods, accessed from R, Python and Julia.
- **Good at:** Reliable, well-diagnosed sampling for hierarchical models; huge documentation and case-study base.
- **Weak at:** Stan is its own language and needs a C++ compile step; no discrete parameters; less flexible than JAX-based tools for custom algorithms.
- **What people say:** Commenters call Stan's NUTS implementation excellent and easier to debug than Pyro or NumPyro for medium multilevel models, though less expressive; it also powers Prophet underneath.
- **Links:** [Repo](https://github.com/stan-dev/stan) · [Home](https://mc-stan.org/)
- **Discussion:** [1](https://hn.svelte.dev/item/41828771) · [2](https://discourse.mc-stan.org/t/how-to-translate-between-pymc-and-stan/38574)
- **Popularity:** 2,791 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/stan-dev/stan/pull/2498) · [2](https://github.com/stan-dev/stan/pull/3123)

### TensorFlow Probability

**library** · by Google · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2017 · maintained

- **What it does:** Distributions, bijectors, MCMC and structural time series on TensorFlow, with a JAX substrate.
- **Good at:** Building blocks for custom Bayesian layers and structural time-series models.
- **Weak at:** Less approachable for end-user modelling; momentum is low next to PyMC and NumPyro.
- **What people say:** Some practitioners point to its time-series package and its distribution abstractions for Monte Carlo work as useful. Others say it was hard to get running and that few people now use it, since the deep learning community has moved to PyTorch and the stats community to Stan or JAX-based tools.
- **Links:** [Repo](https://github.com/tensorflow/probability)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46408872) · [2](https://news.ycombinator.com/item?id=41059553) · [3](https://news.ycombinator.com/item?id=39871647) · [4](https://news.ycombinator.com/item?id=33448326)
- **Popularity:** 4,449 GitHub stars · licence on record: Apache-2.0

### Turing.jl

**library** · by TuringLang community · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2016 · active

- **What it does:** General-purpose probabilistic programming in Julia with pluggable samplers.
- **Good at:** Julia users who want flexible models and fast samplers without leaving the language.
- **Weak at:** Julia compile latency and a smaller community.
- **What people say:** Commenters describe Turing.jl as one of the main reasons to use Julia for Bayesian statistics, calling it hard to match in Python. One team reported it outperforming PyMC and Dynesty on their comparison.
- **Links:** [Repo](https://github.com/TuringLang/Turing.jl)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46426925) · [2](https://news.ycombinator.com/item?id=42158456) · [3](https://news.ycombinator.com/item?id=35864060)
- **Popularity:** 2,264 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46428391)

## Where to watch

- Stan Discourse (discourse.mc-stan.org)
- PyMC Discourse and pymc-devs
- NumPyro and BlackJAX releases
- Andrew Gelman's blog
- r/statistics
- r/bayesian
