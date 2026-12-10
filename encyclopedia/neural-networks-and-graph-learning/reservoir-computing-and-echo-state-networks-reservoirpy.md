# Reservoir computing and echo state networks (reservoirpy)

*Family: [Neural networks and graph learning](README.md) · 7 entries · maturity: mature · researched 2026-12-10*

Trains recurrent dynamical systems in which a large fixed random recurrent layer (the reservoir) turns an input sequence into rich internal states, and only a linear readout is fitted, usually by ridge regression or another closed-form solver. Used for time-series forecasting, classification of sequences, control signals and chaotic-system modelling.

**Uses:** Forecasting chaotic or noisy time series on a laptop CPU; Sequence classification and signal labelling with a small trained readout; Learning models of dynamical systems from measured data; Online or incremental readout training on streaming signals; Teaching and prototyping recurrent-network ideas without backpropagation through time

## State of play

Echo state networks date from 2001 and liquid state machines from 2002, so the core ideas are long established. Reservoir computing is now a settled method family with several open Python and Julia libraries; the most actively released one in this list is reservoirpy, whose latest PyPI release is from November 2026. Recent work pushes the same idea into next-generation reservoir computing, where the reservoir is replaced by explicit nonlinear feature maps of time-delayed inputs, which removes most of the random hyperparameters. Physical reservoirs built from photonic, spintronic, mechanical or other material substrates are an active research area with review literature, but this survey did not find an open, locally installable toolkit for them. Pure software reservoirs remain the practical option on ordinary hardware.

## What's still missing

No open toolkit was verified for building physical or hardware reservoirs from a lab substrate, and most libraries do not run on dedicated neuromorphic hardware. Benchmark comparisons between reservoir readouts and gated recurrent networks on large real datasets are scarce in the libraries' own documentation. Maintenance is uneven: several packages were last released years ago.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Echo state networks (Jaeger, 2001)](#echo-state-networks-jaeger-2001) | classical-method | 0.1 GB | ≤16 GB | cpu | none (published method) | active |
| [Liquid state machines (Maass, 2002)](#liquid-state-machines-maass-2002) | classical-method | 0.1 GB | ≤16 GB | cpu | none (published method) | active |
| [Next-generation reservoir computing (Gauthier et al., 2021)](#next-generation-reservoir-computing-gauthier-et-al-2021) | classical-method | 0.1 GB | ≤16 GB | cpu | none (published method) | active |
| [PyRCN](#pyrcn) | library | 0.1 GB | ≤16 GB | cpu | BSD | active |
| [ReservoirComputing.jl](#reservoircomputingjl) | library | 0.1 GB | ≤16 GB | cpu | unknown | active |
| [reservoirpy](#reservoirpy) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [EchoTorch](#echotorch) | library | 0.1 GB | ≤16 GB | cpu | GPLv3 | stale |

## Entries

### Echo state networks (Jaeger, 2001)

**classical-method** · by Herbert Jaeger, GMD (German National Research Center for Information Technology) · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: none (published method) · released 2001 · active

- **What it does:** The original echo state approach: a fixed random recurrent network with a spectral radius condition provides the echo property, and only the linear readout from reservoir states to outputs is trained. The method reduces recurrent network training to a linear regression problem.
- **Good at:** Fast training of recurrent models for time series, since the recurrent weights are never trained, and the training cost is a single linear solve.
- **Weak at:** Performance depends on reservoir size, spectral radius and input scaling, which usually have to be tuned for each task. Memory of the reservoir is limited for very long dependencies.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://www.ai.rug.nl/minds/uploads/EchoStatesTechRep.pdf)

### Liquid state machines (Maass, 2002)

**classical-method** · by Wolfgang Maass, Graz University of Technology · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: none (published method) · released 2002 · active

- **What it does:** A spiking-neuron counterpart of the reservoir idea: a randomly connected recurrent network of spiking units transforms input spike trains into a high-dimensional state, and simple readout units are trained on that state. It was proposed as a model of real-time computation in cortical microcircuits.
- **Good at:** Processing of spike-based or event-based inputs, and a clear link to computational neuroscience models.
- **Weak at:** Simulating spiking reservoirs is slower than rate-based echo state networks on conventional hardware. Practical software support is thinner than for echo state networks.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://www.igi.tugraz.at/maass/publications.html)

### Next-generation reservoir computing (Gauthier et al., 2021)

**classical-method** · by Daniel J. Gauthier, Erik Bollt, Aaron Griffith and co-authors (arXiv author list) · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: none (published method) · released 2021-06 · active

- **What it does:** Replaces the random high-dimensional reservoir with explicit nonlinear features built from a short window of time-delayed inputs, fitted with linear regression. It is aimed mainly at forecasting dynamical systems from measured data.
- **Good at:** Small, interpretable models for forecasting dynamical systems with little training data.
- **Weak at:** Feature construction grows quickly with the number of inputs and the delay length, so it suits low-dimensional signals better than large multivariate ones.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2106.07688) · [Home](https://www.nature.com/articles/s41467-021-25801-2)

### PyRCN

**library** · by Peter Steiner (PyPI contact address; repository under PlasmaControl on GitHub) · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD · released 2020-07 · active

- **What it does:** Python framework for reservoir computing with a scikit-learn compatible API, covering echo state networks and related reservoir architectures that can be used in scikit-learn pipelines.
- **Good at:** Fitting reservoir models inside familiar scikit-learn workflows, such as cross-validation and pipelines.
- **Weak at:** Depends on PyTorch, so the install is heavier than the pure NumPy and SciPy libraries in this list.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/PlasmaControl/PyRCN/) · [Home](https://pyrcn.readthedocs.io/)

### ReservoirComputing.jl

**library** · by SciML (Julia Scientific Machine Learning group) · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: unknown · released unknown · active

- **What it does:** Julia package for reservoir computing models, including echo state networks, reservoir layers that compose into chains, and readout layers. Its documentation includes tutorials on chaos forecasting, conceptors and continuous-time reservoirs.
- **Good at:** Composable building blocks that fit into the wider Julia SciML ecosystem, including continuous-time reservoirs defined through a SciML problem.
- **Weak at:** Requires a Julia installation, and the package has a migration guide to a new major version, so older tutorials may not run unchanged.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://docs.sciml.ai/ReservoirComputing/stable/)

### reservoirpy

**library** · by Xavier Hinaut and contributors (PyPI author field lists INRIA address) · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021-01 · active

- **What it does:** Python library for building echo state networks and other reservoir computing architectures, with reservoir and readout nodes that can be combined into graphs. Includes readout training, and optional extras add hyperparameter search and JAX support.
- **Good at:** Quick construction of echo state networks for time-series forecasting and classification, with a readable graph-of-nodes API.
- **Weak at:** Focused on echo state networks, so it is not a general deep learning framework. Optional extras such as hyperparameter search and JAX support need separate installation.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/reservoirpy/reservoirpy) · [Home](https://reservoirpy.readthedocs.io/en/latest/index.html)

### EchoTorch

**library** · by Nils Schaetti (PyPI author field) · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPLv3 · released 2018-05 · stale

- **What it does:** PyTorch-based toolkit for reservoir computing and echo state network experiments, including reservoir layers and readout training on tensors.
- **Good at:** Experiments that need reservoirs inside a PyTorch training loop.
- **Weak at:** The latest PyPI release is from May 2018 and the documentation is from 2021, so compatibility with current PyTorch versions is not confirmed. The GPLv3 licence also limits reuse in closed projects.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://echotorch.readthedocs.io/en/latest/)

## Where to watch

- <https://reservoirpy.readthedocs.io/en/latest/index.html>
- <https://pypi.org/project/reservoirpy/>
- <https://docs.sciml.ai/ReservoirComputing/stable/>
- <https://pyrcn.readthedocs.io/>
- <https://arxiv.org/abs/2106.07688>
- <https://arxiv.org/abs/1808.04962>
