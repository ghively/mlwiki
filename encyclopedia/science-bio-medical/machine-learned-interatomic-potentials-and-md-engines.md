# Machine-learned interatomic potentials and MD engines

*Family: [Science, bio & medical](README.md) · 21 entries · maturity: moving-fast · researched 2026-12-02*

Neural network force fields that approximate quantum-chemistry energies and forces fast enough for molecular dynamics and geometry optimisation, plus the engines and semiempirical methods that run them.

**Uses:** Relaxing and simulating crystals and molecules; Replacing DFT in long MD runs; Conformer search and reaction path scans; Free-energy and binding simulations with ML corrections

## State of play

Universal potentials (MACE-MP, UMA, ORB, SevenNet, MatterSim, CHGNet, MatGL) now cover most of the periodic table out of the box and run on a single consumer GPU. UMA from Meta FAIR is the most visible new release but its weights are gated under a custom licence. MACE-OFF and AIMNet2 cover organic molecules. OpenMM with OpenMM-ML, ASE and TorchSim are the engines most users drive them with. Semiempirical xtb and tblite remain the cheap baseline. Open problems include long-range electrostatics, stability over long MD and reliable reaction barriers.

## What's still missing

UMA is gated. Benchmark claims were excluded, so comparisons between potentials are not reported here. Long-range electrostatics and reliable barriers remain open.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AIMNet2](#aimnet2) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [ASE](#ase) | library | 1 GB | ≤16 GB | cpu | LGPL-2.1+ | active |
| [CHGNet](#chgnet) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | BSD-style (see repo) | maintained |
| [CREST](#crest) | tool-app | 1 GB | ≤16 GB | cpu | LGPL-3.0 | active |
| [DeePMD-kit](#deepmd-kit) | library | 4 GB | ≤16 GB | cpu, nvidia | LGPL-3.0 | active |
| [Egret-1](#egret-1) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Espaloma](#espaloma) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [MACE](#mace) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [MatGL (M3GNet and others)](#matgl-m3gnet-and-others) | neural-model | 3 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | active |
| [MatterSim](#mattersim) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [NequIP and Allegro](#nequip-and-allegro) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [OpenMM](#openmm) | library | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT and LGPL parts | active |
| [OpenMM-ML](#openmm-ml) | library | 2 GB | ≤16 GB | cpu, nvidia | see repo (not SPDX-detected) | active |
| [ORB (orb-models)](#orb-orb-models) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [PET-MAD / UPET](#pet-mad--upet) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | active |
| [SevenNet](#sevennet) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [tblite](#tblite) | classical-method | 1 GB | ≤16 GB | cpu | LGPL-3.0 | active |
| [TorchANI (ANI-2x)](#torchani-ani-2x) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [TorchSim](#torchsim) | library | 4 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [UMA (Universal Model for Atoms)](#uma-universal-model-for-atoms) | neural-model | 8 GB | ≤16 GB | nvidia | FAIR Chemistry custom licence (gated, manual approval) | active |
| [xtb (GFN2-xTB, GFN-FF)](#xtb-gfn2-xtb-gfn-ff) | classical-method | 1 GB | ≤16 GB | cpu | LGPL-3.0 | active |

## Entries

### AIMNet2

**neural-model** · by Isayev lab (CMU) · not stated params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · maintained

- **What it does:** Neural potential for organic and organometallic molecules with charge handling and 14 elements.
- **Good at:** Fast drug-like molecule energies with charge states
- **Weak at:** Users report Hessian, D3 and charge issues; repo archived
- **What people say:** Tracker notes energies independent of set charge and a missing D3 correction in the ASE wrapper.
- **Links:** [Hugging Face](https://huggingface.co/isayevlab/aimnet2-2025) · [Repo](https://github.com/isayevlab/AIMNet2)
- **Discussion:** [1](https://github.com/isayevlab/AIMNet2/issues/52) · [2](https://github.com/isayevlab/AIMNet2/issues/27)
- **Popularity:** 170 GitHub stars · 116 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “AIMNet2 is a neural network interatomic potential for fast and accurate molecular simulations.” [source](https://huggingface.co/isayevlab/aimnet2-2025)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Recommended for systems where intermolecular interactions are important (clusters, solvation, crystal packing).” [source](https://huggingface.co/isayevlab/aimnet2-2025)

### ASE

**library** · by Atomic Simulation Environment community · needs about 1 GB of memory (estimate) · runs on cpu · licence: LGPL-2.1+ · released 2002 · active

- **What it does:** Python toolkit that most MLIPs expose a calculator for.
- **Good at:** Glue between potentials, optimisers and MD
- **Weak at:** No GPU engine of its own
- **Research note (no link, unverified):** Everything above ships an ASE calculator.
- **Links:** [Home](https://wiki.fysik.dtu.dk/ase/)

### CHGNet

**neural-model** · by Ceder group (Berkeley) · ~0.4M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-style (see repo) · released 2023 · maintained

- **What it does:** Small GNN potential that also predicts magnetic moments for charge-informed materials.
- **Good at:** Very small and fast; charge state awareness
- **Weak at:** Less accurate than newer foundation models
- **What people say:** Tracker discussion centres on a LAMMPS interface and NumPy 2 support.
- **Links:** [Repo](https://github.com/CederGroupHub/chgnet)
- **Discussion:** [1](https://github.com/CederGroupHub/chgnet/issues/57)
- **Popularity:** 414 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “CHGNet can perform fast structure optimization and provide site-wise magnetic moments.” [source](https://github.com/CederGroupHub/chgnet)

### CREST

**tool-app** · by Grimme group · needs about 1 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released 2019 · active

- **What it does:** Conformer and rotamer ensemble search driven by xtb metadynamics.
- **Good at:** Conformer ensembles
- **Weak at:** CPU time grows with size
- **Research note (no link, unverified):** Standard front end for xtb conformer search.
- **Links:** [Repo](https://github.com/crest-lab/crest)
- **Popularity:** 371 GitHub stars · licence on record: LGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “CREST (abbreviated from *C*onformer-*R*otamer *E*nsemble *S*ampling *T*ool) is a program for the automated exploration of the low-energy molecular chemical space.” [source](https://github.com/crest-lab/crest)
- **Discussions that name it:** [1](https://github.com/crest-lab/crest/issues/285) · [2](https://github.com/crest-lab/crest/issues/73) · [3](https://github.com/crest-lab/crest/issues/357)

### DeePMD-kit

**library** · by DP Technology / community · small params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: LGPL-3.0 · released 2018 · active

- **What it does:** Deep potential training and inference with LAMMPS, GROMACS and ASE interfaces.
- **Good at:** Mature training pipeline and large user base
- **Weak at:** Older architectures than MACE
- **Research note (no link, unverified):** Very active repo.
- **Links:** [Repo](https://github.com/deepmodeling/deepmd-kit)
- **Popularity:** 2,097 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=33206863) · [2](https://news.ycombinator.com/item?id=33204512) · [3](https://github.com/deepmodeling/deepmd-kit/pull/4216) · [4](https://github.com/deepmodeling/deepmd-kit/pull/4157) · [5](https://github.com/deepmodeling/deepmd-kit/pull/4227) · [6](https://github.com/deepmodeling/deepmd-kit/pull/4169)

### Egret-1

**neural-model** · by Rowan · small params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2025 · maintained

- **What it does:** Open organic-molecule potentials built on MACE for drug-like systems.
- **Good at:** Organic molecule energies
- **Weak at:** Narrow domain
- **What people say:** One GitHub report says calling get_descriptors through the MACECalculator interface raises NotImplementedError, and asks whether that feature is planned.
- **Links:** [Repo](https://github.com/rowansci/egret-public)
- **Discussion:** [1](https://github.com/rowansci/egret-public/issues/3)
- **Popularity:** 82 GitHub stars · licence on record: MIT

### Espaloma

**neural-model** · by Chodera lab · small params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020 · maintained

- **What it does:** Graph network that assigns classical force-field parameters to molecules.
- **Good at:** Machine-learned classical force field parameters
- **Weak at:** Less general than ML potentials
- **Research note (no link, unverified):** Used with OpenMM.
- **Links:** [Repo](https://github.com/choderalab/espaloma)
- **Popularity:** 283 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Here, we propose an alternative approach that uses _graph neural networks_ to perceive chemical environments, producing continuous atom embeddings from which valence and nonbonded parameters can be predicted using invariance-preserving layers.” “Since all stages are built from smooth neural functions, the entire process---spanning chemical perception to parameter assignment---is modular and end-to-end differentiable with respect to model parameters, allowing new force fields to be easily constructed, extended, and applied to arbitrary molecules.” [source](https://github.com/choderalab/espaloma)

### MACE

**neural-model** · by Csanyi group (Cambridge) / ACEsuit · ~1M to ~50M by model params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · active

- **What it does:** Equivariant message-passing architecture with foundation models: MACE-MP-0 for materials, MACE-OFF for organics, MACE-Polar with electrostatics.
- **Good at:** Accurate foundation models, fine-tuning, LAMMPS and ASE integration
- **Weak at:** LAMMPS/Kokkos GPU issues reported; heavier than simpler models
- **What people say:** The most discussed tracker thread is an illegal memory access in LAMMPS-MACE with Kokkos.
- **Links:** [Repo](https://github.com/ACEsuit/mace)
- **Discussion:** [1](https://github.com/ACEsuit/mace/issues/321)
- **Popularity:** 1,440 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “MACE provides fast and accurate machine learning interatomic potentials with higher order equivariant message passing.” “MACE layers for constructing higher order equivariant graph neural networks for arbitrary 3D point clouds.” [source](https://github.com/ACEsuit/mace)

### MatGL (M3GNet and others)

**neural-model** · by Ong group · small params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2022 · active

- **What it does:** Graph-network library hosting M3GNet, CHGNet-PyG and other pretrained potentials.
- **Good at:** Easy pretrained materials potentials
- **Weak at:** Older models lag newer ones
- **What people say:** A pull request adds a CHGNet implementation to matgl with two released pretrained checkpoints.
- **Links:** [Repo](https://github.com/materialyzeai/matgl)
- **Discussion:** [1](https://github.com/materialyzeai/matgl/pull/242)
- **Popularity:** 580 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “MatGL (Materials Graph Library) is a graph deep learning library for materials science.” [source](https://github.com/materialyzeai/matgl)
- **Discussions that name it:** [1](https://github.com/materialyzeai/matgl/issues/264) · [2](https://github.com/materialyzeai/matgl/issues/116)

### MatterSim

**neural-model** · by Microsoft Research · 1M and 5M params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024 · active

- **What it does:** Universal potential for materials across temperature and pressure.
- **Good at:** Finite-temperature and pressure materials simulation
- **Weak at:** Materials only
- **What people say:** A pull request adds a batched graph construction pipeline with GPU support to the converter, along with general cleanup of the code.
- **Links:** [Repo](https://github.com/microsoft/mattersim)
- **Discussion:** [1](https://github.com/microsoft/mattersim/pull/138)
- **Popularity:** 615 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “MatterSim-v1 is designed specifically for atomistic simulations of bulk materials.” [source](https://github.com/microsoft/mattersim)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “For instance, when using the model for simulations involving surfaces, interfaces, or properties influenced by long-range interactions, the results may be qualitatively accurate but are not suitable for quantitative analysis.” [source](https://github.com/microsoft/mattersim)
- **Discussions that name it:** [1](https://github.com/microsoft/mattersim/pull/154) · [2](https://github.com/microsoft/mattersim/pull/84)

### NequIP and Allegro

**neural-model** · by Kozinsky group (Harvard) · small params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021 · active

- **What it does:** Equivariant potential frameworks designed for training custom, accurate potentials; Allegro scales to large systems.
- **Good at:** Custom potentials with high accuracy per data point
- **Weak at:** Needs you to train your own
- **What people say:** A GitHub feature request asks for an OpenMM integration, saying LAMMPS is hard to use and that NequIP should run inside OpenMM.
- **Links:** [Repo](https://github.com/mir-group/nequip)
- **Discussion:** [1](https://github.com/mir-group/nequip/issues/288)
- **Popularity:** 975 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/mir-group/nequip/pull/281) · [2](https://github.com/mir-group/nequip/pull/529) · [3](https://github.com/mir-group/nequip/pull/227)

### OpenMM

**library** · by Pande / Eastman group, community · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT and LGPL parts · released 2009 · active

- **What it does:** GPU molecular dynamics toolkit with a Python API.
- **Good at:** Scriptable GPU MD on nearly any hardware
- **Weak at:** Not itself a neural potential
- **Research note (no link, unverified):** Updated daily; the usual base for ML-corrected simulation.
- **Links:** [Repo](https://github.com/openmm/openmm)
- **Popularity:** 2,057 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenMM is a toolkit for molecular simulation.” [source](https://github.com/openmm/openmm)
- **Discussions that name it:** [1](https://github.com/openmm/openmm/issues/2489) · [2](https://github.com/openmm/openmm/issues/1362)

### OpenMM-ML

**library** · by OpenMM team · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: see repo (not SPDX-detected) · released 2021 · active

- **What it does:** Adds ML potentials such as ANI, MACE and NequIP to OpenMM.
- **Good at:** Run an ML potential inside OpenMM or as ML/MM
- **Weak at:** Mixed ML/MM systems can be unstable; tests failing with NNPOps
- **What people say:** Issues describe unstable dynamics in mixed-system setups.
- **Links:** [Repo](https://github.com/openmm/openmm-ml)
- **Discussion:** [1](https://github.com/openmm/openmm-ml/issues/36)
- **Popularity:** 190 GitHub stars
- **Discussions that name it:** [1](https://github.com/openmm/openmm-ml/issues/142) · [2](https://github.com/openmm/openmm-ml/issues/25) · [3](https://github.com/openmm/openmm-ml/pull/60)

### ORB (orb-models)

**neural-model** · by Orbital Materials · not stated params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024 · active

- **What it does:** Fast universal potentials for materials with a permissive licence.
- **Good at:** Speed and permissive licence
- **Weak at:** Smaller community than MACE
- **What people say:** A pull request in orb-models adds OrbMol-v2, which extends the OrbMol architecture with learnable per-atom electrostatics and a Coulomb term for long-range energy.
- **Links:** [Repo](https://github.com/orbital-materials/orb-models)
- **Discussion:** [1](https://github.com/orbital-materials/orb-models/pull/162)
- **Popularity:** 631 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/orbital-materials/orb-models/issues/71) · [2](https://github.com/orbital-materials/orb-models/issues/95) · [3](https://github.com/orbital-materials/orb-models/issues/127)

### PET-MAD / UPET

**neural-model** · by COSMO lab (EPFL) · small to medium params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2025 · active

- **What it does:** Universal potentials from the metatensor ecosystem designed for stable MD.
- **Good at:** Universal coverage with a lightweight dataset
- **Weak at:** Newer; smaller community
- **What people say:** Repo activity covers using the PET-MAD featurizer in chemiscope to explore datasets, a PET-MAD-DOS model for predicting density of states, and fixed-coefficient weighted-sum heads added to multi-head checkpoints without retraining.
- **Links:** [Repo](https://github.com/lab-cosmo/upet)
- **Discussion:** [1](https://github.com/lab-cosmo/upet/pull/19) · [2](https://github.com/lab-cosmo/upet/pull/38) · [3](https://github.com/lab-cosmo/upet/pull/157)
- **Popularity:** 254 GitHub stars · licence on record: BSD-3-Clause

### SevenNet

**neural-model** · by MDIL-SNU · not stated params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · active

- **What it does:** Equivariant potential with a parallel LAMMPS implementation and a universal checkpoint.
- **Good at:** Large-scale MD in LAMMPS
- **Weak at:** Mainly materials
- **What people say:** A GitHub user reports that parallel LAMMPS MD runs at 1500 to 3000 K crash soon after starting on multi-node CUDA-aware MPI, while the same runs in serial work without errors.
- **Links:** [Repo](https://github.com/MDIL-SNU/SevenNet)
- **Discussion:** [1](https://github.com/MDIL-SNU/SevenNet/issues/161)
- **Popularity:** 281 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “SevenNet (Scalable EquiVariance-Enabled Neural Network) is a graph neural network (GNN)-based interatomic potential package that supports parallel molecular dynamics simulations using LAMMPS.” [source](https://github.com/MDIL-SNU/SevenNet)

### tblite

**classical-method** · by Grimme group · needs about 1 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released 2021 · active

- **What it does:** Library version of xTB methods for embedding in other programs.
- **Good at:** Embeddable tight-binding
- **Weak at:** Library only
- **Research note (no link, unverified):** Actively maintained.
- **Links:** [Repo](https://github.com/tblite/tblite)
- **Popularity:** 230 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://github.com/tblite/tblite/pull/235) · [2](https://github.com/tblite/tblite/pull/224) · [3](https://github.com/tblite/tblite/pull/124) · [4](https://github.com/tblite/tblite/pull/333) · [5](https://github.com/tblite/tblite/pull/314)

### TorchANI (ANI-2x)

**neural-model** · by Roitberg group / aiqm · small params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2018 · maintained

- **What it does:** Original ANI neural potentials for organic molecules in PyTorch.
- **Good at:** Drug-like molecule energies, small and fast
- **Weak at:** Fewer elements than newer models
- **What people say:** A commenter who works with the TorchANI group says the public codebase predicts only molecular energies, and that they used hybrid DFT reference data with plans to move to higher-level methods. A GitHub pull request notes the original dataset loader used so much CPU memory on ani-1x that it was unusable on a normal PC, and adds a new dataset API that avoids padding the whole dataset.
- **Links:** [Repo](https://github.com/aiqm/torchani)
- **Discussion:** [1](https://news.ycombinator.com/item?id=23746166) · [2](https://github.com/aiqm/torchani/pull/284)
- **Popularity:** 568 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/aiqm/torchani/pull/516) · [2](https://github.com/aiqm/torchani/pull/554) · [3](https://github.com/aiqm/torchani/pull/303) · [4](https://github.com/aiqm/torchani/pull/571)

### TorchSim

**library** · by Radical AI · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2025 · active

- **What it does:** Batched GPU atomistic simulation engine that runs many MLIP systems in parallel.
- **Good at:** High-throughput MLIP relaxations and MD
- **Weak at:** New
- **Research note (no link, unverified):** Active.
- **Links:** [Repo](https://github.com/TorchSim/torch-sim)
- **Popularity:** 510 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/TorchSim/torch-sim/pull/294) · [2](https://github.com/TorchSim/torch-sim/pull/427) · [3](https://github.com/TorchSim/torch-sim/pull/264) · [4](https://github.com/TorchSim/torch-sim/pull/320) · [5](https://github.com/TorchSim/torch-sim/pull/124)

### UMA (Universal Model for Atoms)

**neural-model** · by Meta FAIR Chemistry · small (S) 6M active of ~150M, medium (M) about 50M active of ~1.4B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: FAIR Chemistry custom licence (gated, manual approval) · released 2025-05 · active

- **What it does:** Mixture-of-linear-experts universal potential for molecules, materials and catalysts, with a fast 'Nitro' inference mode.
- **Good at:** One model spanning molecules, crystals and surfaces; fast on Ampere+ GPUs
- **Weak at:** Gated weights under a custom licence; Nitro mode needs Ampere or newer
- **Research note (no link, unverified):** The README advertises Nitro speedups for MD and relaxation on a single GPU.
- **Links:** [Hugging Face](https://huggingface.co/facebook/UMA) · [Repo](https://github.com/facebookresearch/fairchem)
- **Popularity:** 2,378 GitHub stars · 710 Hugging Face likes · 222 recent downloads · licence on record: other

### xtb (GFN2-xTB, GFN-FF)

**classical-method** · by Grimme group · needs about 1 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released 2017 · active

- **What it does:** Semiempirical tight-binding quantum chemistry for fast geometry, energy and frequency calculations on large molecules.
- **Good at:** Fast and robust baseline; conformer search with CREST
- **Weak at:** Less accurate than DFT or good MLIPs
- **Research note (no link, unverified):** Active, with open work on speed-ups.
- **Links:** [Repo](https://github.com/grimme-lab/xtb)
- **Popularity:** 893 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://github.com/grimme-lab/xtb/pull/1381) · [2](https://github.com/grimme-lab/xtb/issues/1315) · [3](https://github.com/grimme-lab/xtb/pull/1178)

## Where to watch

- github.com/ACEsuit/mace
- github.com/facebookresearch/fairchem
- github.com/openmm
- r/comp_chem
- matbench-discovery
