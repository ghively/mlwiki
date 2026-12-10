# Small-model cascades and escalation (answer cheaply, escalate on low confidence)

*Family: [Agents & safety](README.md) · 5 entries · maturity: research-only · researched 2026-12-05*

Run a small model first, check its answer with a confidence signal (token probabilities, stated confidence, self-check, a test or a verifier) and pass the query to a bigger local model only when the check fails. Unlike a router, which picks a model before answering, a cascade looks at the answer first.

**Uses:** Answer easy questions on a 1B-4B model and keep a 7B-14B model for the hard ones; Cut energy and latency on a laptop or phone by skipping the big model most of the time; Keep private data on the device and escalate to a larger model on the same machine; Add a second opinion step before a small model's answer is trusted

## State of play

Cascades are well described in papers (FrugalGPT, AutoMix, cascade routing, speculative cascades, Inter-Cascade) but the research found few ready-to-run open tools. The usable code opened is AutoMix and the ETH cascade-routing library, and both are research code whose examples use 8B to 70B models, often through hosted APIs. Several 2026 preprints seen in search results study confidence-driven escalation. The research opened two: one uses verbalized confidence and finds that how well the small model's confidence separates right from wrong answers is the bottleneck (some small models give near-constant confidence and cannot be cascaded at any threshold); the other proposes confidence-based selection starting from the smallest model. Neither page lists code. The research found no off-the-shelf Ollama or llama.cpp tool that escalates on token-probability thresholds. In practice people write a small wrapper. The Hazy Research Minions protocol pairs a small local model with a cloud model, so it is outside this encyclopedia's local-only rule, but its blog says local models below 3B are not effective for it. Existing routers (RouteLLM, Arch-Router and others) are already in the Model routers category.

## What's still missing

Almost no open cascade tooling is tested with models of 4B or less as the first stage. Calibration of tiny models' confidence is weak and workload-specific, and there is no packaged local escalation tool. On the question of whether teams of small models beat one bigger model: the research found no head-to-head evidence for sub-4B teams in the pages opened. The only related statement read is the Minions blog saying models under 3B are not effective for its small-plus-cloud protocol, and the AutoMix and cascade-routing repos only demonstrate 8B-70B pairs. Treat the claim as untested at this size.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AutoMix](#automix) | library | ? | ? | cpu, nvidia | Apache-2.0 | maintained |
| [Cascade routing (eth-sri/cascade-routing)](#cascade-routing-eth-sricascade-routing) | library | ? | ? | cpu | Apache-2.0 | maintained |
| [Faster cascades via speculative decoding](#faster-cascades-via-speculative-decoding) | classical-method | ? | ? |  | unknown | maintained |
| [FrugalGPT](#frugalgpt) | classical-method | ? | ? |  | unknown | maintained |
| [Inter-Cascade (interactive LLM cascade)](#inter-cascade-interactive-llm-cascade) | classical-method | ? | ? |  | unknown | active |

## Entries

### AutoMix

**library** · by CMU, Google and collaborators (automix-llm) · model-agnostic; repo data uses Llama-2 13B and 70B params · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-10 · maintained

- **What it does:** Small model answers, the same small model checks its own answer (self-verification), and a small meta-verifier decides whether to send the query to a larger model. Repo has notebooks for each step and is on PyPI as automix-llm.
- **Good at:** A concrete, readable pipeline for escalate-on-doubt with a verifier that needs no extra trained judge model.
- **Weak at:** Repo examples use 13B and 70B models on long-context QA sets, not sub-4B models. Input data is hosted on Google Drive. Last commit date not shown on the page.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/automix-llm/automix) · [Paper](https://arxiv.org/pdf/2310.12963)

### Cascade routing (eth-sri/cascade-routing)

**library** · by ETH Zurich SRI Lab (Dekoninck, Baader, Vechev) · model-agnostic; examples use Llama-3.1 8B and 70B params · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2024-10 · maintained

- **What it does:** Python library that combines routing (pick one model up front) and cascading (try models in order) in one framework. You supply quality and cost estimators, fit a CascadeRouter on logged answers of your candidate models, then call predict on new queries.
- **Good at:** Lets you test cascade, route or both on your own logged model answers. Accepted at ICML 2025.
- **Weak at:** The README examples query models through the Together API and the full experiments need many CPU cores and days; no sub-4B model is shown. No releases published.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/eth-sri/cascade-routing) · [Paper](https://arxiv.org/abs/2410.10347) · [Home](https://proceedings.mlr.press/v267/dekoninck25a.html)

### Faster cascades via speculative decoding

**classical-method** · by Google Research · T5 and Gemma family in the paper params · memory need unknown · licence: unknown · released 2024-05 · maintained

- **What it does:** Method where the small model drafts tokens and the large model checks them in parallel, with a cascade deferral rule (such as confidence thresholds) built into the speculative step. Aims to get cascade savings and speculative-decoding speed together.
- **Good at:** A principled way to merge the two tricks; ICLR 2025 oral.
- **Weak at:** No official code was found. Only the paper and proceedings pages are available.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/html/2405.19261v2) · [Home](https://research.google/pubs/faster-cascades-via-speculative-decoding/)

### FrugalGPT

**classical-method** · by Stanford (Chen, Zaharia, Zou) · model-agnostic params · memory need unknown · licence: unknown · released 2023-05 · maintained

- **What it does:** The original paper on LLM cascades: query a cheap model first, score the answer, and only pass the query to a pricier model when the score is low. It also covers prompt adaptation and LLM approximation as other cost cuts.
- **Good at:** A clear description of the cascade idea and the learned choice of which models to chain.
- **Weak at:** The arXiv page links no code, so there is no official implementation to run. It was written around paid commercial APIs, not local small models.
- **What people say:** One commenter summarises it as a simple but flexible LLM cascade that learns which model combinations to use for different queries, and says its experiments show it can match the best individual model while reducing cost.
- **Links:** [Paper](https://arxiv.org/abs/2305.05176)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35912402)

### Inter-Cascade (interactive LLM cascade)

**classical-method** · by Yu Wu, Shuo Wu, Ye Tao, Yansong Li, Anand D. Sarwate · model-agnostic params · memory need unknown · licence: unknown · released 2025-09 · active

- **What it does:** Cascade where the strong model, after solving a hard query, writes a reusable strategy that is stored and injected into the weak model's context on later similar queries, so the weak model needs fewer escalations over time without fine-tuning.
- **Good at:** Treats escalation as teaching, not just deferral; no weight updates needed.
- **Weak at:** The authors say the code is open source, but the repository URL was not found, so the research lists no repo.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/html/2509.22984v2)

## Where to watch

- <https://github.com/automix-llm/automix>
- <https://github.com/eth-sri/cascade-routing>
- <https://arxiv.org/abs/2604.19781>
- <https://arxiv.org/abs/2602.22090>
