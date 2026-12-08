# Contextual bandits and online learning (Vowpal Wabbit, River)

*Family: [Time series, tabular & classic ML](README.md) · 12 entries · maturity: mature · researched 2026-12-02*

Learns one example at a time from a stream, and in the bandit case also decides which option to show next, balancing exploring new choices against exploiting what already works.

**Uses:** choosing which headline, product or notification to show; adaptive A/B testing; online ranking and recommendation; streaming classification with drift; learning from logged decisions (off-policy evaluation)

## State of play

Vowpal Wabbit (cb_explore_adf and related reductions) remains the main open-source engine for production contextual bandits, and River is the main Python library for general online machine learning, including a bandit module. Microsoft retired the hosted Azure AI Personalizer service on 25 August 2026, leaving self-hosted VW or River as the practical route; the cloud service itself is out of scope here. Open Bandit Pipeline (OBP) offers off-policy evaluation tooling but its repository has been quiet since mid-2024 and carries open correctness questions. MOA (Java) and CapyMOA (Python) cover stream mining with drift. Scikit-multiflow was merged into River and is superseded. All of this runs on CPU in well under a gigabyte.

## What's still missing

Hosted personalisation services (Azure Personalizer, retired 25 August 2026) are out of scope; no turnkey open-source replacement with a UI exists, so teams assemble VW or River by hand.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CapyMOA](#capymoa) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [Coba](#coba) | library | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [FTRL-Proximal and Hoeffding trees (online learners)](#ftrl-proximal-and-hoeffding-trees-online-learners) | classical-method | 0.1 GB | ≤16 GB | cpu, mcu | n/a (algorithms, implemented in VW, River and MOA) | active |
| [LinUCB, Thompson sampling and epsilon-greedy (bandit policies)](#linucb-thompson-sampling-and-epsilon-greedy-bandit-policies) | classical-method | 0.1 GB | ≤16 GB | cpu, mcu | n/a (algorithms) | active |
| [Mab2Rec](#mab2rec) | library | 0.5 GB | ≤16 GB | cpu | see repo (licence not detected by GitHub) | maintained |
| [MABWiser](#mabwiser) | library | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [MOA (Massive Online Analysis)](#moa-massive-online-analysis) | library | 1 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [River](#river) | library | 0.3 GB | ≤16 GB | cpu, mcu | BSD-3-Clause | active |
| [SMPyBandits](#smpybandits) | library | 0.5 GB | ≤16 GB | cpu | MIT | maintained |
| [Vowpal Wabbit (contextual bandits)](#vowpal-wabbit-contextual-bandits) | library | 0.5 GB | ≤16 GB | cpu, browser | BSD-3-Clause | maintained |
| [Open Bandit Pipeline (OBP)](#open-bandit-pipeline-obp) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [scikit-multiflow](#scikit-multiflow) | library | 0.3 GB | ≤16 GB | cpu | BSD-3-Clause | superseded |

## Entries

### CapyMOA

**library** · by University of Waikato and collaborators · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2023 · active

- **What it does:** A Python toolbox that wraps MOA and adds native learners for efficient stream classification, regression and drift detection.
- **Good at:** Using MOA's algorithm set from Python with fast evaluators.
- **Weak at:** Young project with a Java runtime requirement behind it.
- **What people say:** A recent CapyMOA pull request fixes anomaly detectors so the resolved random seed reaches the MOA component instead of being dropped.
- **Links:** [Repo](https://github.com/adaptive-machine-learning/CapyMOA)
- **Discussion:** [1](https://github.com/adaptive-machine-learning/CapyMOA/pull/466)
- **Popularity:** 154 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “CapyMOA does efficient machine learning for data streams in Python.” [source](https://github.com/adaptive-machine-learning/CapyMOA)
- **Discussions that name it:** [1](https://github.com/adaptive-machine-learning/CapyMOA/pull/455) · [2](https://github.com/adaptive-machine-learning/CapyMOA/pull/432) · [3](https://github.com/adaptive-machine-learning/CapyMOA/pull/142)

### Coba

**library** · by Vowpal Wabbit team · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2020 · maintained

- **What it does:** A benchmarking framework for contextual bandit algorithms across many datasets and learners including VW.
- **Good at:** Fair comparison of bandit algorithms.
- **Weak at:** Small community.
- **What people say:** A user of its evaluation tooling reports that the variance of the IPS estimator is so high they doubt decisions made from it when comparing VW models with non-VW baselines.
- **Links:** [Repo](https://github.com/VowpalWabbit/coba)
- **Discussion:** [1](https://github.com/VowpalWabbit/coba/issues/38)
- **Popularity:** 53 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/VowpalWabbit/coba/pull/32)

### FTRL-Proximal and Hoeffding trees (online learners)

**classical-method** · by Google (FTRL); Domingos and Hulten (Hoeffding) · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu · licence: n/a (algorithms, implemented in VW, River and MOA) · released 2000 · active

- **What it does:** FTRL-Proximal is a sparse online linear learner used for ad click prediction; Hoeffding trees grow a decision tree incrementally from a stream using statistical bounds.
- **Good at:** Constant memory and one pass over unbounded streams.
- **Weak at:** Accuracy trails batch-trained boosted trees on stationary data.
- **What people say:** River contributors ported the skmultiflow tree algorithms to River's dictionary-based API, and a separate pull request adds Stochastic Gradient Trees, which it contrasts with Hoeffding trees.
- **Links:** [Repo](https://github.com/online-ml/river)
- **Discussion:** [1](https://github.com/online-ml/river/pull/362) · [2](https://github.com/online-ml/river/pull/458)
- **Popularity:** 6,164 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/online-ml/river/pull/1131)

### LinUCB, Thompson sampling and epsilon-greedy (bandit policies)

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu · licence: n/a (algorithms) · released 2010 · active

- **What it does:** The three families people actually deploy: LinUCB uses a linear model per arm with an optimism bonus, Thompson sampling draws from a posterior, epsilon-greedy explores at random a fixed fraction of the time.
- **Good at:** Simple, interpretable exploration with a few lines of code.
- **Weak at:** Linear assumptions (LinUCB) and sensitivity to reward delay and logging mistakes.
- **Research note (no link, unverified):** Typical advice is to start with Thompson sampling or epsilon-greedy and only add context once the baseline is logging properly. (General view; not a sampled thread.)
- **Links:** [Repo](https://github.com/fidelity/mabwiser)
- **Popularity:** 300 GitHub stars · licence on record: Apache-2.0

### Mab2Rec

**library** · by Fidelity Investments · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: see repo (licence not detected by GitHub) · released 2022 · maintained

- **What it does:** Builds recommender systems from multi-armed bandits on top of MABWiser, with training, scoring and evaluation tools.
- **Good at:** Bandit-based recommenders with cold-start handling.
- **Weak at:** Small project; licence not clearly flagged in repo metadata.
- **Research note (no link, unverified):** Not sampled in this sweep.
- **Links:** [Repo](https://github.com/fidelity/mab2rec)
- **Popularity:** 162 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Mab2Rec (AAAI'24) is a Python framework for building bandit-based recommendation algorithms.” [source](https://github.com/fidelity/mab2rec)
- **Discussions that name it:** [1](https://github.com/fidelity/mab2rec/issues/16) · [2](https://github.com/fidelity/mab2rec/issues/11) · [3](https://github.com/fidelity/mab2rec/issues/14)

### MABWiser

**library** · by Fidelity Investments · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019 · maintained

- **What it does:** A Python library of parallel multi-armed and contextual bandits (UCB, Thompson sampling, LinUCB, epsilon-greedy and more) with a scikit-learn-style fit and predict interface.
- **Good at:** A friendly API for classic bandit policies with simulators and tests.
- **Weak at:** No pushes since September 2024; not a streaming engine.
- **Research note (no link, unverified):** Not sampled in this sweep.
- **Links:** [Repo](https://github.com/fidelity/mabwiser)
- **Popularity:** 300 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It supports context-free, parametric and non-parametric contextual bandit models and provides built-in parallelization for both training and testing components.” [source](https://github.com/fidelity/mabwiser)

### MOA (Massive Online Analysis)

**library** · by University of Waikato · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2007 · active

- **What it does:** A Java framework for data-stream mining with classifiers, regressors, clustering, outlier detection and concept-drift detectors, and tooling for stream evaluation.
- **Good at:** Established stream-mining algorithms and evaluation protocols.
- **Weak at:** Java-centric workflow.
- **What people say:** The Experimenter tab has a bug: clicking Browse to pick a results directory throws a NullPointerException.
- **Links:** [Repo](https://github.com/Waikato/moa)
- **Discussion:** [1](https://github.com/Waikato/moa/issues/180)
- **Popularity:** 671 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/Waikato/moa/issues/227)

### River

**library** · by community (Max Halford and contributors) · needs about 0.3 GB of memory (estimate) · runs on cpu, mcu · licence: BSD-3-Clause · released 2019 · active

- **What it does:** Online machine learning in Python: incremental classifiers, regressors, clustering, anomaly detectors, drift detectors, feature pipelines and bandit policies, all updated one sample at a time.
- **Good at:** Learning from streams with constant memory, handling concept drift, and combining a model with preprocessing in one pipeline.
- **Weak at:** Slower per-sample than compiled engines; fewer models than scikit-learn; some correctness bugs still being found by audits.
- **What people say:** The open issue list (57) shows an active drift-module roadmap and a Rust speed-up exploration, alongside bug reports such as Hoeffding trees crashing on string values in 0.27.0.
- **Links:** [Repo](https://github.com/online-ml/river)
- **Discussion:** [1](https://github.com/online-ml/river/issues/1914) · [2](https://github.com/online-ml/river/issues/2108)
- **Popularity:** 6,164 GitHub stars · licence on record: BSD-3-Clause

### SMPyBandits

**library** · by community (Lilian Besson) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2016 · maintained

- **What it does:** A research framework for single- and multi-player multi-armed bandit algorithms with many policies and simulation tools.
- **Good at:** Reproducing and comparing academic bandit algorithms.
- **Weak at:** Research code rather than a production library.
- **What people say:** Open issues and pull requests propose newer bandit methods for the library, including SparseUCB, rotting arms and an adaptive tracker for distribution changes.
- **Links:** [Repo](https://github.com/SMPyBandits/SMPyBandits)
- **Discussion:** [1](https://github.com/SMPyBandits/SMPyBandits/pull/206) · [2](https://github.com/SMPyBandits/SMPyBandits/issues/146) · [3](https://github.com/SMPyBandits/SMPyBandits/issues/73)
- **Popularity:** 427 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “Classical MAB have a lot of applications, from clinical trials, A/B testing, game tree exploration, and online content recommendation (my framework does *not* implement contextual bandit - yet).” [source](https://github.com/SMPyBandits/SMPyBandits)

### Vowpal Wabbit (contextual bandits)

**library** · by Microsoft Research / community · needs about 0.5 GB of memory (estimate) · runs on cpu, browser · licence: BSD-3-Clause · released 2007 · maintained

- **What it does:** Provides contextual bandit learners with epsilon-greedy, bagging, cover and softmax exploration, action-dependent features, offline policy evaluation and bindings for Python, Java, C# and WebAssembly.
- **Good at:** Production-style decision services that must learn continuously with tiny memory; the engine behind the former Personalizer service.
- **Weak at:** Hard to learn; documentation and wheels have lagged; counterfactual evaluation needs discipline.
- **What people say:** The repository currently shows no open issues, and recent releases (9.11.x in 2026) show the project is still maintained, though it is described by users as powerful but terse. Microsoft's own Personalizer docs page announces the managed service's retirement on 25 August 2026.
- **Links:** [Repo](https://github.com/VowpalWabbit/vowpal_wabbit)
- **Discussion:** [1](https://learn.microsoft.com/en-us/azure/ai-services/personalizer/)
- **Popularity:** 8,750 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9351940) · [2](https://news.ycombinator.com/item?id=9351927) · [3](https://github.com/VowpalWabbit/vowpal_wabbit/pull/2493)

### Open Bandit Pipeline (OBP)

**library** · by ZOZO Research · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020 · stale

- **What it does:** A Python toolkit for bandit simulation and off-policy evaluation with the public Open Bandit Dataset from ZOZOTOWN.
- **Good at:** Comparing off-policy estimators (IPW, doubly robust and others) on realistic logged data.
- **Weak at:** No commits since mid-2024; open issues question estimator correctness and note vulnerable pinned dependencies.
- **What people say:** Open issues ask whether the self-normalised estimator is wrong (#187), whether code trains on the test set (#202), and flag vulnerabilities in torch, pandas and Pillow (#206).
- **Links:** [Repo](https://github.com/st-tech/zr-obp)
- **Discussion:** [1](https://github.com/st-tech/zr-obp/issues/187) · [2](https://github.com/st-tech/zr-obp/issues/202) · [3](https://github.com/st-tech/zr-obp/issues/206)
- **Popularity:** 722 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/st-tech/zr-obp/pull/146) · [2](https://github.com/st-tech/zr-obp/pull/177)

### scikit-multiflow

**library** · by community · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2017 · superseded

- **What it does:** An earlier Python streaming-ML package whose maintainers merged it with creme to form River.
- **Good at:** Historical tutorials and papers.
- **Weak at:** No pushes since late 2023.
- **Research note (no link, unverified):** Its own repo describes it as one of the two ancestors of River, so new work goes to River. (From the repo description.)
- **Links:** [Repo](https://github.com/scikit-multiflow/scikit-multiflow)
- **Popularity:** 801 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/scikit-multiflow/scikit-multiflow/pull/149) · [2](https://github.com/scikit-multiflow/scikit-multiflow/pull/222) · [3](https://github.com/scikit-multiflow/scikit-multiflow/pull/122) · [4](https://github.com/scikit-multiflow/scikit-multiflow/pull/145)

## Where to watch

- VowpalWabbit/vowpal_wabbit and coba
- online-ml/river
- Waikato MOA and CapyMOA
- r/MachineLearning
- RecSys and ICML bandit workshops
