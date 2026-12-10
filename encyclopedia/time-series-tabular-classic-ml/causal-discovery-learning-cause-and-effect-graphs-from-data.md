# Causal discovery: learning cause-and-effect graphs from data

*Family: [Time series, tabular & classic ML](README.md) · 10 entries · maturity: early · researched 2026-12-03*

Methods and tools that propose which variables influence which, from observational or time-series data.

**Uses:** Proposing a causal graph to review with domain experts; Root-cause analysis across metrics; Finding lagged influences between time series; Comparing discovery algorithms

## State of play

Several maintained Python, Java and R packages exist, alongside research code. Results depend heavily on assumptions such as no hidden common causes, so a discovered graph is a hypothesis to check, not a finding.

## What's still missing

No tool removes the need to check assumptions; results can change with sample size and preprocessing.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AVICI](#avici) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Causal Discovery Toolbox](#causal-discovery-toolbox) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [causal-ts](#causal-ts) | library | 2 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [causality-lab](#causality-lab) | library | 2 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [gCastle (trustworthyAI)](#gcastle-trustworthyai) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [NOTEARS](#notears) | library | 2 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [py-tetrad](#py-tetrad) | library | 2 GB | ≤16 GB | cpu | MIT | active |
| [Tetrad](#tetrad) | library | 2 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [YLearn](#ylearn) | library | 2 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [DAGMA](#dagma) | library | 2 GB | ≤16 GB | cpu | Apache-2.0 | stale |

## Entries

### AVICI

**library** · by Lorch et al. · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-10 · maintained

- **What it does:** AVICI is a Python/JAX package that trains a neural network on simulated data to predict the causal graph of a dataset, outputting a matrix of edge probabilities. It ships pretrained checkpoints and also lets you train new models on custom data-generating processes.
- **Good at:** Gives out-of-the-box predictions with a pretrained model (scm-v0) on real-valued data, covering linear and nonlinear mechanisms and several noise types, and optionally uses interventional data. It can encode domain prior knowledge through a simulator, which is hard to express as score functions or independence tests.
- **Weak at:** Predictions are only as good as the match between the simulator's training distribution and your data. The narrower neurips-* checkpoints are less suited as general tools, and the pretrained models were trained on graphs of up to 100 nodes, so larger problems or very different data may be unreliable.
- **Links:** [Repo](https://github.com/larslorch/avici) · [Home](https://arxiv.org/abs/2205.12934)
- **Popularity:** 84 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/larslorch/avici/issues/5)

### Causal Discovery Toolbox

**library** · by FenTech Solutions · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2017-05 · maintained

- **What it does:** A Python package for causal inference on graphs and on pairs of variables, covering graph structure recovery and dependency measures. It is built on Numpy, Scikit-learn, PyTorch and R, and represents graphs with networkx classes.
- **Good at:** It bundles many algorithms in one place, including PC, GES, LiNGAM, CGNN and pairwise methods like ANM and IGCI, and wraps R packages such as bnlearn and pcalg. It also offers skeleton recovery, synthetic data generators, benchmark loaders and graph metrics like SHD and SID, and it detects hardware settings such as GPUs automatically.
- **Weak at:** Many algorithms depend on an R installation with a long list of R packages, which makes full setup laborious. The neural methods need PyTorch and are best run on a GPU, and the project targets older Python versions, so it may not be well suited to newer environments.
- **What people say:** Users report an ImportError when launching the CAM algorithm and an error when running the CCDr algorithm, which one user tried to address by changing the temporary directory.
- **Links:** [Repo](https://github.com/FenTechSolutions/CausalDiscoveryToolbox) · [Home](https://fentechsolutions.github.io/CausalDiscoveryToolbox/html/index.html)
- **Discussion:** [1](https://stackoverflow.com/questions/75171319) · [2](https://stackoverflow.com/questions/76462128)
- **Popularity:** 1,243 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/FenTechSolutions/CausalDiscoveryToolbox/issues/70) · [2](https://github.com/FenTechSolutions/CausalDiscoveryToolbox/issues/64) · [3](https://github.com/FenTechSolutions/CausalDiscoveryToolbox/issues/82) · [4](https://github.com/FenTechSolutions/CausalDiscoveryToolbox/issues/44) · [5](https://github.com/FenTechSolutions/CausalDiscoveryToolbox/issues/120)

### causal-ts

**library** · by Bloomberg · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2026-06 · active

- **What it does:** A Python library that learns lagged and contemporaneous cause-and-effect graphs from stationary and nonstationary multivariate time series. It offers constraint-based, score-based and hybrid algorithms, a range of conditional-independence tests on CPU and GPU, and a command-line interface.
- **Good at:** Covers a wide set of methods (CDNOTS, CEDAR, GRACE/REAP, GES variants, Granger, VARLiNGAM) and many CI tests from linear to nonparametric. It also handles nonstationarity, latent-confounder correction, regime discovery, and missing or mixed data, and an inspect command recommends settings from the data.
- **Weak at:** The slower kernel and k-NN CI tests (kci, cmiknn) are costly on larger data, and the default parcorr-gpu test assumes linear relations. The GPL-3.0-or-later license may restrict use in proprietary software.
- **Links:** [Repo](https://github.com/bloomberg/causal-ts) · [Home](https://causal-ts.readthedocs.io/en/latest/)
- **Popularity:** 120 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/bloomberg/causal-ts/issues/45) · [2](https://github.com/bloomberg/causal-ts/issues/56) · [3](https://github.com/bloomberg/causal-ts/issues/182) · [4](https://github.com/bloomberg/causal-ts/pull/199) · [5](https://github.com/bloomberg/causal-ts/pull/217)

### causality-lab

**library** · by Intel Labs · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021-11 · active

- **What it does:** A Python research library from Intel Labs with causal discovery algorithms (PC, RAI, B-RAI, FCI, ICD, OrdICD, TS-ICD) and the CLEANN causal-explanation method for attention. It also offers building blocks for developing new algorithms: graph classes, conditional independence tests, synthetic data simulation and accuracy metrics.
- **Good at:** Covers both causal sufficiency and settings with latent confounders and selection bias, and supports time-series data. Its framework makes it easy to build and evaluate new structure-learning algorithms, with graph classes (DAG, CPDAG, PAG), a perfect d-separation oracle, CI-test counters and structural accuracy measures.
- **Weak at:** It is research code and baselines rather than a polished production package, and it is installed from GitHub rather than a package index. The learners reach the data only through the provided CI tests (conditional mutual information, partial correlation), so users needing other test types must implement them themselves.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/IntelLabs/causality-lab)
- **Popularity:** 256 GitHub stars · licence on record: Apache-2.0

### gCastle (trustworthyAI)

**library** · by Huawei Noah's Ark Lab · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020-03 · active

- **What it does:** gCastle is a causal structure learning toolchain from Huawei Noah's Ark Lab that offers causal discovery algorithms along with functionality for causal learning and evaluation. Most of its algorithms are gradient-based.
- **Good at:** It bundles many causal discovery algorithms, mostly gradient-based, in one toolbox together with evaluation functionality. The wider repository also supplies synthetic data generators and real-world datasets for testing.
- **Links:** [Repo](https://github.com/huawei-noah/trustworthyAI)
- **Popularity:** 1,154 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/huawei-noah/trustworthyAI/issues/180) · [2](https://github.com/huawei-noah/trustworthyAI/issues/179)

### NOTEARS

**library** · by Zheng et al. · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018-10 · maintained

- **What it does:** NOTEARS learns a directed acyclic graph (Bayesian network structure) from data by turning the acyclicity requirement into a smooth continuous constraint and solving it with standard numerical optimization. The repo includes a short linear version with L1 penalty (L2, logistic, Poisson losses) and a nonlinear version using MLPs or basis expansion.
- **Good at:** Runs on a single machine in a few seconds on small examples, with a very compact linear implementation. L1 regularization keeps estimates accurate with few samples, and the method works on both Erdos-Renyi and scale-free graph structures.
- **Weak at:** The acyclicity penalty is nonconvex, so results can depend on optimization and data scaling, and it scales poorly to graphs with many nodes. Recovered edges are not guaranteed to be truly causal, since that relies on identifiability assumptions; the authors point to their newer dagrad library for faster, more accurate methods.
- **Links:** [Repo](https://github.com/xunzheng/notears) · [Home](https://arxiv.org/abs/1803.01422)
- **Popularity:** 697 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/xunzheng/notears/issues/3) · [2](https://github.com/xunzheng/notears/issues/5) · [3](https://github.com/xunzheng/notears/issues/6) · [4](https://github.com/xunzheng/notears/issues/7) · [5](https://github.com/xunzheng/notears/issues/8)

### py-tetrad

**library** · by CMU · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023-02 · active

- **What it does:** py-tetrad lets Python code call the Java-based Tetrad causal discovery library through JPype, with tools to translate graphs and datasets between Python and Java. It also offers a TetradSearch class usable from both Python and R that hides the JPype details.
- **Good at:** Gives Python and R workflows access to Tetrad's algorithms, tests and scores, with example modules and documentation for exploring the full Tetrad codebase.
- **Weak at:** Requires a Java JDK 21+ and a recent Python (3.12+) alongside JPype, so setup is heavier than a pure-Python package. Some Tetrad classes may not be obvious to call from Python, and R access depends on the wrapper rather than direct JPype use.
- **Links:** [Repo](https://github.com/cmu-phil/py-tetrad)
- **Popularity:** 100 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/cmu-phil/py-tetrad/issues/16) · [2](https://github.com/cmu-phil/py-tetrad/issues/7) · [3](https://github.com/cmu-phil/py-tetrad/issues/22)

### Tetrad

**library** · by CMU · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2015-10 · active

- **What it does:** Tetrad is a Java project from Carnegie Mellon for causal discovery, offering a desktop GUI application and a library of search algorithms that learn cause-and-effect graphs from data. It can also be used from Python (py-tetrad), R (rpy-tetrad) and the command line (Causal Command).
- **Good at:** Offers several ways to work: a point-and-click GUI app, a Java library, Python and R wrappers, and a command-line tool for running arbitrary searches. It is a long-running academic project with documentation, Javadocs and an actively read issue tracker.
- **Weak at:** The Python and R bridges need a Java JDK and a nonstandard installation, which adds setup friction compared with pure Python causal libraries. The R support covers only some of the functionality.
- **Links:** [Repo](https://github.com/cmu-phil/tetrad)
- **Popularity:** 451 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/cmu-phil/tetrad/issues/1692) · [2](https://github.com/cmu-phil/tetrad/issues/106)

### YLearn

**library** · by DataCanvas · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2022-03 · maintained

- **What it does:** YLearn is a Python package for causal inference that covers causal discovery, causal graph representation, effect identification, effect estimation with machine learning models, policy selection and interpretation. Its components can be chained into one pipeline, which is also wrapped in a single `Why` API.
- **Good at:** It supports the whole causal workflow in one package: building causal graphs, identifying effects (backdoor, front-door, instrumental variables, and a general identification method), and estimating them from observational data. Its causal graphs can include latent confounding arcs.
- **Weak at:** Causal discovery is only the first stage of a broader pipeline, so a dedicated discovery library may offer more algorithm choices if graph learning is the only goal. Plotting graphs in notebooks also requires a separate Graphviz install.
- **Links:** [Repo](https://github.com/DataCanvasIO/YLearn) · [Home](https://ylearn.readthedocs.io)
- **Popularity:** 435 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/DataCanvasIO/YLearn/issues/31) · [2](https://github.com/DataCanvasIO/YLearn/issues/27) · [3](https://github.com/DataCanvasIO/YLearn/issues/32) · [4](https://github.com/DataCanvasIO/YLearn/issues/56) · [5](https://github.com/DataCanvasIO/YLearn/issues/44)

### DAGMA

**library** · by Bello et al. · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2022-10 · stale

- **What it does:** A Python package that learns DAGs (Bayesian networks) from observational data by optimizing a score under a differentiable log-determinant acyclicity constraint, solved with a path-following scheme and accelerated gradient descent.
- **Good at:** Handles continuous data with linear models (L2 or logistic loss, l1 regularization) and nonlinear MLP models, plus binary data via a logistic score. It is described as faster than NOTEARS and GOLEM, and its acyclicity function detects large cycles better and has better-behaved gradients.
- **Weak at:** The optimization is non-convex, so it finds a local solution and is not guaranteed to recover the true causal graph. Observational data alone can only identify a graph up to equivalence unless extra assumptions hold, and the nonlinear models require torch.
- **Links:** [Repo](https://github.com/kevinsbello/dagma) · [Home](https://dagma.readthedocs.io/en/latest/)
- **Popularity:** 147 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/kevinsbello/dagma/issues/4) · [2](https://github.com/kevinsbello/dagma/issues/1) · [3](https://github.com/kevinsbello/dagma/issues/3)

## Where to watch

- github.com/py-why/causal-learn
- github.com/cmu-phil/tetrad
- r/statistics
