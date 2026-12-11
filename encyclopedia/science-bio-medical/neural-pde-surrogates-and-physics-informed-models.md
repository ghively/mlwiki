# Neural PDE surrogates and physics-informed models

*Family: [Science, bio & medical](README.md) · 9 entries · maturity: research-only · researched 2026-12-02*

Learn a fast approximation of a physics simulation (fluid flow, heat, waves) from data or from the equations, so new cases can be predicted in milliseconds instead of running a full solver.

**Uses:** fast surrogates for fluid and heat simulation; solving a PDE with a physics-informed network; operator learning across parameters and boundary conditions; inverse problems and parameter estimation; pretrained PDE foundation models that fine-tune to new equations

## State of play

The standard approaches are Fourier neural operators (FNO) and relatives, DeepONet-style operator networks and physics-informed neural networks (PINNs). Libraries (neuraloperator, DeepXDE, NVIDIA PhysicsNeMo, NeuroMANCER) make them easy to try, and datasets and baselines such as PDEBench and The Well support comparison. Foundation-style models such as Poseidon (ETH Zurich) are pretrained on many PDEs and fine-tune to new ones, but are non-commercial. In practice classical solvers (finite element, finite difference, spectral) are still the reference, and neural surrogates are mostly a research and rapid-prototyping tool; PINNs in particular are known in the research literature to be tricky to train and to need careful loss weighting. Models are generally small, so memory is rarely the limit; training data generation is.

## What's still missing

Few pretrained PDE surrogates under permissive licences that a non-specialist can run on new problems; most releases are libraries and datasets, not ready-to-use models.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Classical PDE solvers (FEniCSx, scikit-fem, SciPy and finite-difference code)](#classical-pde-solvers-fenicsx-scikit-fem-scipy-and-finite-difference-code) | classical-method | 2 GB | ≤16 GB | cpu, nvidia | FEniCSx LGPL-3.0; scikit-fem BSD-3-Clause; SciPy BSD-3-Clause | active |
| [DeepXDE (PINNs and DeepONet)](#deepxde-pinns-and-deeponet) | library | 2 GB | ≤16 GB | cpu, nvidia | LGPL-2.1 | active |
| [neuraloperator (FNO, TFNO, UNO, GINO and more)](#neuraloperator-fno-tfno-uno-gino-and-more) | library | 4 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [NeuroMANCER](#neuromancer) | library | 2 GB | ≤16 GB | cpu, nvidia | see repo (BSD-style, no SPDX shown) | active |
| [NVIDIA PhysicsNeMo (formerly Modulus)](#nvidia-physicsnemo-formerly-modulus) | library | 8 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [PDEBench](#pdebench) | library | 4 GB | ≤16 GB | nvidia, cpu | see repo (code and data terms differ) | maintained |
| [Poseidon (T, B, L)](#poseidon-t-b-l) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | CC BY-NC 4.0 (non-commercial) | maintained |
| [The Well (Polymathic AI)](#the-well-polymathic-ai) | library | 8 GB | ≤16 GB | nvidia, cpu | BSD-3-Clause | active |
| [Transolver](#transolver) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | maintained |

## Entries

### Classical PDE solvers (FEniCSx, scikit-fem, SciPy and finite-difference code)

**classical-method** · by community · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: FEniCSx LGPL-3.0; scikit-fem BSD-3-Clause; SciPy BSD-3-Clause · released 2000 · active

- **What it does:** Finite element, finite difference and spectral solvers that compute PDE solutions directly with known error control; they generate training data for neural surrogates and remain the reference.
- **Good at:** Reliable, verifiable and often fast enough for single runs; no training data needed.
- **Weak at:** Each new geometry or parameter needs a new solve, which is what surrogates try to avoid.
- **Research note (no link, unverified):** neural-surrogate papers use classical solvers as ground truth.
- **Links:** [Home](https://fenicsproject.org/)

### DeepXDE (PINNs and DeepONet)

**library** · by Lu Lu and community (Yale) · small MLPs (thousands to millions) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: LGPL-2.1 · released 2019-02 · active

- **What it does:** Library for physics-informed neural networks and operator learning with multiple backends (TensorFlow, PyTorch, JAX, Paddle), supporting PDEs, integro-differential equations and inverse problems.
- **Good at:** Broad coverage of PDE types and geometries; many examples; CPU is enough for small problems.
- **Weak at:** Boundary and geometry set-up is a frequent stumbling block; PINN training can be finicky.
- **What people say:** The most commented issues are people asking how to apply different boundary conditions on different parts of a geometry and how to fit general functions, pointing to boundary-condition set-up as the main friction.
- **Links:** [Repo](https://github.com/lululxvi/deepxde)
- **Discussion:** [1](https://github.com/lululxvi/deepxde/issues/22) · [2](https://github.com/lululxvi/deepxde/issues/59)
- **Popularity:** 4,516 GitHub stars · licence on record: LGPL-2.1
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43079933)

### neuraloperator (FNO, TFNO, UNO, GINO and more)

**library** · by Anandkumar Lab (Caltech) and NVIDIA / community · from under 1M to tens of millions params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2020-10 · active

- **What it does:** PyTorch library of neural operators including the Fourier Neural Operator, with training utilities, datasets and example scripts for Darcy flow, Navier-Stokes and more.
- **Good at:** Standard reference implementations; maintained; small models that train on one GPU.
- **Weak at:** Dataset downloads are large; 3D time-dependent problems are slow and memory-hungry.
- **What people say:** An early issue reported over 100 seconds per epoch for the 3D Navier-Stokes example on a 16 GB V100, much slower than expected; the community often asks about datasets and benchmark reproduction.
- **Links:** [Repo](https://github.com/neuraloperator/neuraloperator) · [Home](https://github.com/zongyi-li/fourier_neural_operator)
- **Discussion:** [1](https://github.com/neuraloperator/neuraloperator/issues/57)
- **Popularity:** 4,008 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/neuraloperator/neuraloperator/pull/636) · [2](https://github.com/neuraloperator/neuraloperator/pull/436) · [3](https://github.com/neuraloperator/neuraloperator/pull/685)

### NeuroMANCER

**library** · by Pacific Northwest National Laboratory · small networks params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: see repo (BSD-style, no SPDX shown) · released 2020-10 · active

- **What it does:** PyTorch framework for differentiable programming and physics-informed system identification, constrained optimisation and control.
- **Good at:** Mixes learning with constraints and control problems; examples for dynamical systems.
- **Weak at:** Niche; narrower community than DeepXDE.
- **Links:** [Repo](https://github.com/pnnl/neuromancer)
- **Popularity:** 1,401 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Neuromancer allows you to formulate and solve a broad class of parametric optimization problems, leveraging machine learning to learn the solutions to such problems.” [source](https://github.com/pnnl/neuromancer)
- **Discussions that name it:** [1](https://github.com/pnnl/neuromancer/pull/265)

### NVIDIA PhysicsNeMo (formerly Modulus)

**library** · by NVIDIA · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2023-01 · active

- **What it does:** Framework with ready-made neural operators (FNO and others), graph-network surrogates and training utilities for physics-ML; the older symbolic PINN package physicsnemo-sym is now archived.
- **Good at:** Tuned for NVIDIA GPUs; many reference examples; Apache licence.
- **Weak at:** NVIDIA-only; heavier than single-purpose libraries; the symbolic PINN add-on is archived.
- **Links:** [Repo](https://github.com/NVIDIA/physicsnemo)
- **Popularity:** 3,503 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49222329) · [2](https://github.com/NVIDIA/physicsnemo/pull/1401) · [3](https://github.com/NVIDIA/physicsnemo/pull/1186) · [4](https://github.com/NVIDIA/physicsnemo/pull/1690) · [5](https://github.com/NVIDIA/physicsnemo/pull/1149)

### PDEBench

**library** · by University of Stuttgart / NEC and collaborators · baseline models (FNO, U-Net, PINN) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: see repo (code and data terms differ) · released 2022-06 · maintained

- **What it does:** Benchmark suite of PDE simulation datasets (Burgers, Navier-Stokes, Darcy and more) with baseline implementations for comparing surrogate models.
- **Good at:** Common datasets and baselines for fair comparison.
- **Weak at:** Large downloads; a benchmark, not a deployable model.
- **Links:** [Repo](https://github.com/pdebench/PDEBench)
- **Popularity:** 1,243 GitHub stars
- **Discussions that name it:** [1](https://github.com/pdebench/PDEBench/issues/45) · [2](https://github.com/pdebench/PDEBench/issues/8)

### Poseidon (T, B, L)

**neural-model** · by CAMLab, ETH Zurich · T 21M; B 158M; L 629M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: CC BY-NC 4.0 (non-commercial) · released 2024-04 · maintained

- **What it does:** Pretrained foundation model for PDEs (scalable operator transformer) trained on many fluid-dynamics equations, then fine-tuned to new equations with little data.
- **Good at:** Pretrained start for new PDE problems; three sizes up to a size that fits a 16 GB GPU for fine-tuning.
- **Weak at:** Non-commercial licence; limited to the PDE families it saw; code not updated since 2025-04.
- **What people say:** A fine-tuning user reported that the best model checkpoints were deleted at the end of the run because of a bug in transformers 4.29.2, leaving no trace of the saved models.
- **Links:** [Hugging Face](https://huggingface.co/camlab-ethz/Poseidon-B) · [Repo](https://github.com/camlab-ethz/poseidon)
- **Discussion:** [1](https://github.com/camlab-ethz/poseidon/issues/4)
- **Popularity:** 201 GitHub stars · 1 Hugging Face likes · 5,041 recent downloads · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://github.com/camlab-ethz/poseidon/issues/18)

### The Well (Polymathic AI)

**library** · by Polymathic AI and Flatiron Institute · baseline FNO and U-Net models params · needs about 8 GB of memory (estimate) · runs on nvidia, cpu · licence: BSD-3-Clause · released 2024-12 · active

- **What it does:** A 15 TB collection of physics simulation datasets (fluids, plasma, astrophysics, biology) in one format with baseline models and a training library.
- **Good at:** Breadth of physics and a uniform loader; BSD-3 code.
- **Weak at:** Very large downloads (though subsets can be fetched); data not models.
- **Links:** [Repo](https://github.com/PolymathicAI/the_well)
- **Popularity:** 4,616 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/PolymathicAI/the_well/issues/49) · [2](https://github.com/PolymathicAI/the_well/issues/41)

### Transolver

**neural-model** · by Tsinghua University (THUML) · a few million to tens of millions params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-05 · maintained

- **What it does:** Transformer solver for PDEs on irregular meshes and general geometries that groups points into physics-aware slices to keep attention cheap.
- **Good at:** Handles unstructured meshes such as airfoils and car shapes; MIT licence.
- **Weak at:** Research code; large 3D cases need a big GPU.
- **What people say:** Users reproducing the results report that the paper's equations and the code do not line up, that the adaptive temperature in Transolver++ seems unstable, and that the benchmark output is hard to interpret. Some ask for released weight files.
- **Links:** [Repo](https://github.com/thuml/Transolver)
- **Discussion:** [1](https://github.com/thuml/Transolver/issues/10) · [2](https://github.com/thuml/Transolver/issues/13) · [3](https://github.com/thuml/Transolver/issues/7) · [4](https://github.com/thuml/Transolver/issues/2)
- **Popularity:** 441 GitHub stars · licence on record: MIT

## Where to watch

- github.com/neuraloperator
- github.com/lululxvi/deepxde
- huggingface.co/camlab-ethz
- github.com/PolymathicAI
- r/MachineLearning (scientific ML threads)
- arXiv physics.comp-ph and cs.LG
