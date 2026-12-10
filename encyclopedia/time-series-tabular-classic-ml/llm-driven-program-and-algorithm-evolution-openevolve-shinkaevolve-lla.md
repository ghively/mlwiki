# LLM-driven program and algorithm evolution (OpenEvolve, ShinkaEvolve, LLaMEA)

*Family: [Time series, tabular & classic ML](README.md) · 7 entries · maturity: moving-fast · researched 2026-12-02*

Frameworks that ask a language model to mutate code or prompts, score each candidate with a program you supply, and keep the best across generations.

**Uses:** discovering faster algorithms or kernels; tuning heuristics for routing and packing; optimisation-heuristic design; evolving prompts or agent configurations; math constructions such as circle packing

## State of play

OpenEvolve is the open implementation of the AlphaEvolve idea, with about 7.9k GitHub stars; ShinkaEvolve (Sakana AI, ICLR 2026) adds islands and an archive, and LLaMEA (Leiden University) focuses on optimisation heuristics, with its BLADE benchmarking companion. EoH and ReEvo are research codebases for evolving combinatorial heuristics with LLMs, GEPA evolves text artifacts with reflection, and OpenELM is an older quality-diversity library. The frameworks themselves are light Python; what you run locally is the mutation model, usually served through an OpenAI-compatible endpoint (Ollama, LM Studio, llama.cpp), so 8-14B quantized coder models fit in 16 GB. Many default configs target hosted models, and issues cover evaluator safety, token budgets and crashed candidates scoring as best. Open questions are cost, reproducibility and safe sandboxing of generated code.

## What's still missing

No small local model has been shown to be the right mutation engine; frameworks assume strong code models, and safe sandboxing of evaluated code is still an open concern.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [EoH (Evolution of Heuristics)](#eoh-evolution-of-heuristics) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [GEPA](#gepa) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [LLaMEA](#llamea) | library | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [OpenEvolve](#openevolve) | library | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [ReEvo](#reevo) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [ShinkaEvolve](#shinkaevolve) | library | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [OpenELM](#openelm) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### EoH (Evolution of Heuristics)

**library** · by FeiLiu36 and collaborators · n/a (uses any LLM) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024 · maintained

- **What it does:** Co-evolves natural-language thoughts and code with an LLM to design heuristics, with 33 example tasks including TSP construction and bin packing. A local mode lets you point at your own inference server.
- **Good at:** Automatic heuristic design for classic combinatorial problems.
- **Weak at:** Remote OpenAI-compatible APIs are the recommended path; the local server must follow a specific POST format.
- **Research note (no link, unverified):** News in the README mentions an ICML 2024 oral and a 2026 competition result.
- **Links:** [Repo](https://github.com/FeiLiu36/EoH)
- **Popularity:** 384 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “EOH introduces a novel paradigm that leverages the synergy between Large Language Models (LLMs) and Evolutionary Computation (EC) for Automatic Heuristic Design (AHD).” [source](https://github.com/FeiLiu36/EoH)
- **Discussions that name it:** [1](https://github.com/FeiLiu36/EoH/issues/3) · [2](https://github.com/FeiLiu36/EoH/issues/13) · [3](https://github.com/FeiLiu36/EoH/issues/1) · [4](https://github.com/FeiLiu36/EoH/issues/17)

### GEPA

**library** · by gepa-ai · n/a (uses any LLM) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2025 · active

- **What it does:** Genetic-Pareto reflective evolution of any text artifact (prompts, code, agent architectures) using an LLM to read execution traces and propose improvements, with an optimize_anything API.
- **Good at:** Prompt and config optimisation with few evaluations; also ships as an agent skill.
- **Weak at:** No dedicated local-model guide on the repo page; mostly shown with API models and some open models in case studies.
- **Research note (no link, unverified):** About 7.7k stars with active Discord and Slack communities.
- **Links:** [Repo](https://github.com/gepa-ai/gepa)
- **Popularity:** 7,680 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “GEPA (Genetic-Pareto) is a framework for optimizing any system with textual parameters against any evaluation metric.” “Unlike RL or gradient-based methods that collapse execution traces into a single scalar reward, GEPA uses LLMs to *read* full execution traces — error messages, profiling data, reasoning logs — to diagnose *why* a candidate failed and propose targeted fixes.” [source](https://github.com/gepa-ai/gepa)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50721601) · [2](https://news.ycombinator.com/item?id=50279544) · [3](https://news.ycombinator.com/item?id=50602301)

### LLaMEA

**library** · by XAI group, Leiden University (LIACS) · n/a (uses any LLM) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024 · active

- **What it does:** LLM-driven evolution of optimisation algorithms: the model writes candidates, your evaluator scores them, and errors are fed back for repair. Supports hosted providers plus local models through Ollama, LM Studio and MLX; v1.6.0 was listed in November 2026.
- **Good at:** Designing metaheuristics and optimisation code, with variants for hyperparameter tuning, Bayesian optimisation and multi-objective search. Companion BLADE benchmarks it against EoH, ReEvo and FunSearch.
- **Weak at:** Aimed at optimisation research; needs Python 3.11.5 or newer and a capable code model.
- **What people say:** Won a silver Humies award and a GECCO 2025 competition per the README; the issue tracker is small and research-oriented.
- **Links:** [Repo](https://github.com/XAI-liacs/LLaMEA)
- **Discussion:** [1](https://github.com/XAI-liacs/LLaMEA/issues)
- **Popularity:** 137 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/XAI-liacs/LLaMEA/pull/93)

### OpenEvolve

**library** · by algorithmicsuperintelligence (community) · n/a (uses any LLM) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025 · active

- **What it does:** An open-source evolutionary coding agent based on AlphaEvolve ideas: MAP-Elites quality-diversity, island populations, artifact feedback from the evaluator, and evolve-block markers in your code. Works with any OpenAI-compatible API, so local servers can be pointed at.
- **Good at:** Evolving a program against a scoring function, with examples for circle packing, symbolic regression, Metal GPU kernels, Rust sorting and prompt optimisation.
- **Weak at:** Quality depends on the model behind it; footprint shown excludes the LLM. Issues report crashed candidates scoring as best and concerns about running evaluator code in-process.
- **What people say:** Open issues cover run-level token budgets, a crashed-candidate fitness bug, hardcoded path problems on macOS and Windows, and security concerns about evaluator execution and the visualiser. Few issues concern local models specifically.
- **Links:** [Repo](https://github.com/algorithmicsuperintelligence/openevolve)
- **Discussion:** [1](https://github.com/algorithmicsuperintelligence/openevolve/issues)
- **Popularity:** 7,924 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It uses LLMs to mutate programs and evolves them with MAP-Elites and island populations, so you can point it at any problem you can score.” [source](https://github.com/algorithmicsuperintelligence/openevolve)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Good fits are performance optimization, algorithm discovery, scientific computing, competitive programming and multi-objective problems.” [source](https://github.com/algorithmicsuperintelligence/openevolve)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48958865) · [2](https://news.ycombinator.com/item?id=48464442) · [3](https://news.ycombinator.com/item?id=48057956) · [4](https://news.ycombinator.com/item?id=48057368) · [5](https://news.ycombinator.com/item?id=47945421) · [6](https://github.com/algorithmicsuperintelligence/openevolve/issues/106)

### ReEvo

**library** · by AI4CO community · n/a (uses any LLM) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-09 · maintained

- **What it does:** Reflective Evolution: an LLM-based hyper-heuristic that evolves heuristics for problems like TSP, CVRP, orienteering, bin packing and decap placement by reflecting on results. Accepted at NeurIPS 2024.
- **Good at:** Generating heuristics for guided local search, ant colony optimisation and neural CO; multiple providers through LiteLLM.
- **Weak at:** Research codebase; the last news items are from 2024.
- **Links:** [Repo](https://github.com/ai4co/reevo) · [Paper](https://arxiv.org/abs/2402.01145)
- **Popularity:** 312 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce Language Hyper-Heuristics (LHHs), an emerging variant of Hyper-Heuristics (HHs) that leverages LLMs for heuristic generation, featuring minimal manual intervention and open-ended heuristic spaces.” [source](https://github.com/ai4co/reevo)
- **Discussions that name it:** [1](https://github.com/ai4co/reevo/issues/15) · [2](https://github.com/ai4co/reevo/issues/17) · [3](https://github.com/ai4co/reevo/issues/5) · [4](https://github.com/ai4co/reevo/issues/16)

### ShinkaEvolve

**library** · by Sakana AI · n/a (uses any LLM) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025 · active

- **What it does:** An LLM plus evolutionary search framework for scientific discovery with an ensemble of mutation models, island populations, archive-driven knowledge transfer, parallel evaluation locally or on Slurm, and a web UI for genealogy.
- **Good at:** Sample-efficient program evolution with an interactive monitor and agent skills for coding agents.
- **Weak at:** Defaults point at hosted models and a hosted embedding model; local OpenAI-compatible embedding servers are supported but local mutation setups need configuration.
- **What people say:** The repo shows no open issues at the time of reading. Accepted at ICLR 2026 per the README.
- **Links:** [Repo](https://github.com/SakanaAI/ShinkaEvolve)
- **Discussion:** [1](https://github.com/SakanaAI/ShinkaEvolve/issues)
- **Popularity:** 1,567 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “By leveraging the creative capabilities of LLMs and the optimization power of evolutionary search, shinka enables automated exploration and improvement of scientific code.” “The system is inspired by the AI Scientist, AlphaEvolve and the Darwin Goedel Machine: It maintains a population of programs that evolve over generations, with an ensemble of LLMs acting as intelligent mutation operators that suggest code improvements.” [source](https://github.com/SakanaAI/ShinkaEvolve)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It maintains an archive of successful solutions, enabling knowledge transfer between different evolutionary islands. shinka is particularly well-suited for scientific tasks where there is a verifier available and the goal is to optimize performance metrics while maintaining code correctness and readability.” [source](https://github.com/SakanaAI/ShinkaEvolve)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48416916) · [2](https://news.ycombinator.com/item?id=46212868)

### OpenELM

**library** · by CarperAI · n/a (uses any LLM) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-12 · stale

- **What it does:** Evolution Through Large Models: quality-diversity search (MAP-Elites variants) with LLM mutation and crossover for code and text, with local Hugging Face Transformers support.
- **Good at:** Reference implementation of LLM-mutation quality-diversity ideas.
- **Weak at:** Small, quiet repo (about 124 commits, no releases) compared with newer AlphaEvolve-style frameworks.
- **Research note (no link, unverified):** Superseded in practice by newer frameworks.
- **Links:** [Repo](https://github.com/CarperAI/OpenELM)
- **Popularity:** 748 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/CarperAI/OpenELM/pull/12) · [2](https://github.com/CarperAI/OpenELM/pull/43)

## Where to watch

- github.com/algorithmicsuperintelligence/openevolve
- github.com/SakanaAI/ShinkaEvolve
- github.com/XAI-liacs
- github.com/ai4co
- r/LocalLLaMA
