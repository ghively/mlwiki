# Model routers

*Family: [Agents & safety](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-02*

Small models and rule systems that look at a request and decide which model, agent, tool or cost tier should handle it.

**Uses:** Send easy prompts to a small local model and hard ones to a bigger one; Pick the right specialist agent in a multi-agent system; Route by user-written policy ('contract analysis goes here'); Add safety and PII signals in the same hop as routing; Cut spend by skipping expensive models for simple requests

## State of play

Routing splits into three styles. Preference or policy routers (Katanemo's Arch-Router 1.5B and Plano-Orchestrator 4B, Tencent's TCAndon-Router 4B) let you describe routes in plain language and swap models by editing a config, with no retraining. Learned cost-quality routers (RouteLLM's matrix-factorisation and BERT routers, the UIUC LLMRouter library with its KNN, SVM, MLP and Elo variants, Not Diamond's random-forest RoRF, NVIDIA's DeBERTa prompt classifier) predict whether a strong model is needed. Signal-driven gateways (vLLM Semantic Router, aurelio-labs semantic-router, ClawRouter) combine embeddings, small classifiers and rules; the 2026 vLLM Semantic Router now runs mmBERT-32K signals for intent, jailbreak, PII and fact-checking. Practitioners are split: some deprecated their own router after finding query difficulty hard to know in advance, and one insider argued labs will absorb routing, while others value routers for fail-over, compliance and local-versus-cloud placement. NVIDIA deprecated its LLM Router blueprint in favour of a Switchyard library, and a 'decision model' wave (GLiNER2.5-Decide, Kev, Liquid d1) is increasingly used as the router head.

## What's still missing

There is no open router that reliably predicts query difficulty across domains, and most published routers were trained against 2024-era model pairs and must be retrained for any current local model lineup.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Arch-Router 1.5B](#arch-router-15b) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple, amd | Katanemo Arch-Router licence (listed as 'other'; check card) | maintained |
| [ClawRouter](#clawrouter) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [Cost-aware router sceptic view](#cost-aware-router-sceptic-view) | classical-method | <1 MB | ≤16 GB | cpu | n/a | active |
| [Decision-model routers (GLiNER2.5-Decide, Kev, d1, Jeff)](#decision-model-routers-gliner25-decide-kev-d1-jeff) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | mostly Apache-2.0 | active |
| [Horizon-Labs and Tamarillo prompt-complexity routers](#horizon-labs-and-tamarillo-prompt-complexity-routers) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [LFM2.5-Encoder-350M-Prompt-Router](#lfm25-encoder-350m-prompt-router) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia, apple | LFM 1.0 (Liquid AI custom licence, open weights) | active |
| [LLMRouter](#llmrouter) | library | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [NVIDIA prompt-task-and-complexity-classifier](#nvidia-prompt-task-and-complexity-classifier) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | NVIDIA Open Model License | maintained |
| [Plano and Plano-Orchestrator (4B)](#plano-and-plano-orchestrator-4b) | tool-app | 3 GB | ≤16 GB | cpu, nvidia, apple | Plano proxy Apache-2.0; Plano-Orchestrator weights under a Katanemo licence ('other') | active |
| [RouteLLM](#routellm) | library | 0.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [semantic-router (aurelio-labs)](#semantic-router-aurelio-labs) | library | 0.3 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [TCAndon-Router](#tcandon-router) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [vLLM Semantic Router](#vllm-semantic-router) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [kNN router and RoRF (embedding plus nearest neighbours or random forest)](#knn-router-and-rorf-embedding-plus-nearest-neighbours-or-random-forest) | classical-method | 0.3 GB | ≤16 GB | cpu | Apache-2.0 (Pulze kNN router); RoRF licence not stated | stale |

## Entries

### Arch-Router 1.5B

**neural-model** · by Katanemo · 1.5B params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Katanemo Arch-Router licence (listed as 'other'; check card) · released 2025-05 · maintained

- **What it does:** A Qwen2.5-1.5B fine-tune that maps a conversation to one of your plain-language routing policies (domain plus action), so you route by preference rather than benchmark score and can add models without retraining.
- **Good at:** Policy-style routing with multi-turn context; runs on CPU or a modest GPU; GGUF and MLX builds on the Hub.
- **Weak at:** Not a difficulty estimator; a developer found it much worse than Qwen2.5-Coder-7B at rating coding-task difficulty; non-standard licence.
- **What people say:** HN readers asked how it compares to RouteLLM and OpenRouter and whether it can be quantised; one tried it as a difficulty rater and was disappointed. The model has well over a hundred thousand downloads.
- **Links:** [Hugging Face](https://huggingface.co/katanemo/Arch-Router-1.5B) · [Paper](https://arxiv.org/abs/2506.16655)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44436031) · [2](https://huggingface.co/katanemo/Arch-Router-1.5B/discussions/2)
- **Popularity:** 287 Hugging Face likes · 183,892 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce a preference-aligned routing framework that guides model selection by matching queries to user-defined domains (e.g., travel) or action types (e.g., image editing) -- offering a practical mechanism to encode preferences in routing decisions.” “Specifically, we introduce Arch-Router, a compact 1.5B model that learns to map queries to domain-action preferences for model routing decisions.” [source](https://huggingface.co/katanemo/Arch-Router-1.5B)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44437364) · [2](https://news.ycombinator.com/item?id=44601319)

### ClawRouter

**tool-app** · by BlockRun · n/a (14-dimension rule scoring, no model) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-02 · active

- **What it does:** A local rule-based router that scores each request on weighted dimensions and forwards it to the cheapest suitable model from many providers; the router itself is a lightweight local process.
- **Good at:** Zero-model router with sub-millisecond logic; MIT.
- **Weak at:** Aimed at paying hosted APIs by crypto wallet or card; useful here mainly as a reference for rule-based scoring.
- **What people say:** The author said they built it after spending a lot on API calls for simple requests.
- **Links:** [Repo](https://github.com/BlockRunAI/ClawRouter)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46899642)
- **Popularity:** 6,677 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46899650)

### Cost-aware router sceptic view

**classical-method** · by community · needs about <1 MB of memory (estimate) · runs on cpu · licence: n/a · released 2026-07 · active

- **What it does:** A viewpoint more than a tool: some teams that built and then deprecated LLM routers argue difficulty is hard to predict, and prefer fixed task-to-model rules, cascades with escalation, or provider-side routing.
- **Good at:** Reminds you to measure whether routing beats a simple cascade before building one.
- **Weak at:** Based on a few production stories, not a controlled comparison.
- **What people say:** The Manifest post 'Everyone is building LLM routers, we deprecated ours' drew a long thread, with replies that routing still matters for fail-over and regulated data residency.
- **Links:** [Home](https://manifest.build/blog/why-we-deprecated-our-llm-router/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49126630)

### Decision-model routers (GLiNER2.5-Decide, Kev, d1, Jeff)

**neural-model** · by Fastino / community / Liquid AI · 0.3B to 9B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: mostly Apache-2.0 · released 2026-09 · active

- **What it does:** Models that read a state plus a list of named options and return calibrated probabilities in one forward pass, increasingly used as the head of a router; see the Decision encoders category for the full list.
- **Good at:** Calibrated confidence and abstention make 'escalate when unsure' routing simple.
- **Weak at:** A young ecosystem; accuracy varies a lot between releases.
- **What people say:** HN threads on these models debate whether they just repackage classification; one engineer said a plain embeddings-plus-logistic-regression model reached high accuracy with a few examples.
- **Links:** [Hugging Face](https://huggingface.co/fastino/GLiNER2.5-Decide) · [Repo](https://github.com/jaredpalmer/kev)
- **Family** (as declared on Hugging Face): fine-tuned from [GLiNER2 (first generation)](../documents-text/named-entity-and-relation-extraction.md#gliner2-first-generation)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49783999) · [2](https://news.ycombinator.com/item?id=49923692)
- **Popularity:** 10,207 GitHub stars · 446 Hugging Face likes · 25,347 recent downloads · licence on record: apache-2.0

### Horizon-Labs and Tamarillo prompt-complexity routers

**neural-model** · by Horizon-Labs / Tamarillo · tiny to base encoders (about 30M to 300M) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Small encoders that classify a prompt's task and difficulty so a gateway can pick a model tier, including a multilingual pair from Horizon-Labs.
- **Good at:** Permissive licence and multiple sizes for CPU budgets.
- **Weak at:** Weeks old with no independent evaluation.
- **Research note (no link, unverified):** Download counts are in the low hundreds.
- **Links:** [Hugging Face](https://huggingface.co/Horizon-Labs/multilingual-prompt-task-complexity-base)
- **Family** (as declared on Hugging Face): quantized from [mmBERT (small, base)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#mmbert-small-base)
- **Popularity:** 93 recent downloads · licence on record: apache-2.0

### LFM2.5-Encoder-350M-Prompt-Router

**neural-model** · by Liquid AI · 350M params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: LFM 1.0 (Liquid AI custom licence, open weights) · released 2026-07 · active

- **What it does:** A bidirectional encoder fine-tuned from LFM2.5-Encoder-350M that scores one prompt against a list of user-defined routing lanes in a single pass, so a caller can pick a route without a generative model.
- **Good at:** Zero-shot routing with lane names written as free text, in one forward pass on a CPU.
- **Weak at:** Routing quality depends on how the lanes are worded; it is a router, not a general classifier, and its custom licence has terms to read before commercial use.
- **What people say:** One thread asks for a GGUF build of the model, and a second commenter agrees.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-Prompt-Router) · [Home](https://docs.liquid.ai/lfm/getting-started/welcome)
- **Discussion:** [1](https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-Prompt-Router/discussions/2)

### LLMRouter

**library** · by UIUC U-Lab · KNN, SVM, MLP, matrix factorisation, Elo and other small routers params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2025-12 · active

- **What it does:** An open library implementing more than 16 router methods (KNN, SVM, MLP, matrix factorisation, Elo, GraphRouter, Hybrid LLM, AutoMix, Router-R1 and more) in single-round, multi-round, personalised and agentic styles.
- **Good at:** Lets you train and compare classical routers on your own data; MIT licence.
- **Weak at:** Needs API keys for inference mode; Router-R1 needs a GPU and pinned old vLLM; no unified size guidance.
- **What people say:** The HN thread asked how task complexity is determined and complained about the emoji-heavy README and per-provider key handling.
- **Links:** [Repo](https://github.com/ulab-uiuc/LLMRouter)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46443861)
- **Popularity:** 3,106 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “LLMRouter is an intelligent routing system designed to optimize LLM inference by dynamically selecting the most suitable model for each query.” “LLMRouter formulates routing as a unified sequential decision process spanning single-turn, multi-turn, and personalized scenarios, and provides a modular framework with 16+ representative routing methods.” [source](https://github.com/ulab-uiuc/LLMRouter)
- **Discussions that name it:** [1](https://github.com/ulab-uiuc/LLMRouter/issues/164) · [2](https://github.com/ulab-uiuc/LLMRouter/pull/195) · [3](https://github.com/ulab-uiuc/LLMRouter/pull/194)

### NVIDIA prompt-task-and-complexity-classifier

**neural-model** · by NVIDIA · 184M (DeBERTa-v3-base) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: NVIDIA Open Model License · released 2024-12 · maintained

- **What it does:** A multi-headed DeBERTa model that labels a prompt with one of 11 task types and scores complexity along six dimensions, originally built for data curation and used by NVIDIA's LLM Router blueprint.
- **Good at:** Interpretable output (task plus complexity) from one small CPU-sized model.
- **Weak at:** English only; the routing blueprint it fed is deprecated in favour of a new Switchyard library.
- **What people say:** One GitHub user called the NVIDIA LLM Router good work but saw its hardcoded, fixed task types as a severe limitation, and asked how to define custom task types programmatically. The Hacker News comment is a general account of routing experiments and does not discuss this model.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/prompt-task-and-complexity-classifier) · [Repo](https://github.com/NVIDIA-AI-Blueprints/llm-router)
- **Discussion:** [1](https://github.com/NVIDIA-AI-Blueprints/llm-router/issues/3)
- **Popularity:** 361 GitHub stars · 99 Hugging Face likes · 23,247 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “This is a multi-headed model which classifies English text prompts across task types and complexity dimensions.” [source](https://huggingface.co/nvidia/prompt-task-and-complexity-classifier)

### Plano and Plano-Orchestrator (4B)

**tool-app** · by Katanemo · 4B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Plano proxy Apache-2.0; Plano-Orchestrator weights under a Katanemo licence ('other') · released 2025-12 · active

- **What it does:** An AI-native proxy and data plane for agents; its orchestrator model picks which agents or LLMs should handle a request and in what order, using intent and conversation context.
- **Good at:** Agent-to-agent routing declared in YAML, OpenTelemetry tracing, guardrail filter chains.
- **Weak at:** Hosted free routing is demo-only; for production you must run the models yourself; orchestrator model documentation is thin.
- **What people say:** Contributors added Anthropic messages API support so that Claude Code can route through it, and an earlier change added function calling with a small bolt model.
- **Links:** [Hugging Face](https://huggingface.co/katanemo/Plano-Orchestrator-4B) · [Repo](https://github.com/katanemo/plano)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-4B-Instruct-2507](../documents-text/summarization.md#qwen3-4b-instruct-2507)
- **Discussion:** [1](https://github.com/katanemo/plano/pull/558) · [2](https://github.com/katanemo/plano/pull/35)
- **Popularity:** 7,132 GitHub stars · 15 Hugging Face likes · 53 recent downloads · licence on record: other

### RouteLLM

**library** · by LMSYS · BERT-base or matrix-factorisation scorer params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-06 · maintained

- **What it does:** A framework for serving and evaluating routers that send easy queries to a cheap model and hard ones to a strong one, with four trained routers (matrix factorisation, similarity-weighted Elo, BERT classifier, causal-LLM classifier) trained on Chatbot Arena preference data.
- **Good at:** Clear framework and published routers; the BERT router has the most Hub downloads.
- **Weak at:** Pre-trained routers target one old strong-weak pair (GPT-4 versus Mixtral); only two-model routing; many open issues and PRs.
- **What people say:** The launch thread asked who these are really for, noted the router needs to be smart to judge difficulty, and wanted more than two models.
- **Links:** [Hugging Face](https://huggingface.co/routellm/bert_gpt4_augmented) · [Repo](https://github.com/lm-sys/RouteLLM)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40922739)
- **Popularity:** 5,747 GitHub stars · 3 Hugging Face likes · 116,175 recent downloads · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce a router that looks at queries and routes simpler queries to smaller, cheaper models, saving costs while maintaining quality.” [source](https://github.com/lm-sys/RouteLLM)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49806503) · [2](https://news.ycombinator.com/item?id=48873813) · [3](https://news.ycombinator.com/item?id=48490034) · [4](https://github.com/lm-sys/RouteLLM/issues/4) · [5](https://github.com/lm-sys/RouteLLM/issues/24) · [6](https://github.com/lm-sys/RouteLLM/issues/20)

### semantic-router (aurelio-labs)

**library** · by Aurelio AI · embedding model plus route definitions params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-10 · active

- **What it does:** A Python decision layer that compares a request with example utterances for each route in embedding space (or asks a small decision model) and returns the matching route in milliseconds.
- **Good at:** Simple, dependency-light, works with local embedding models; used for tool-use and intent gating.
- **Weak at:** Quality depends on the example utterances you write; multi-turn context is limited.
- **What people say:** One commenter says they had come across this library before and that it seems built on the same fundamentals as the vLLM Semantic Router. Another asks how it compares with that project.
- **Links:** [Repo](https://github.com/aurelio-labs/semantic-router)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49298435) · [2](https://news.ycombinator.com/item?id=48691497)
- **Popularity:** 4,060 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Rather than waiting for slow LLM generations to make tool-use decisions, it decides in milliseconds: it compares the _semantic_ meaning of a request against your routes in vector space, or asks a small decision model in a single fast call.” [source](https://github.com/aurelio-labs/semantic-router)

### TCAndon-Router

**neural-model** · by Tencent · 4B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-01 · maintained

- **What it does:** A reasoning-centred router for multi-agent systems that can pick several agents for one query, and supports onboarding new agents dynamically; also usable for intent and skill selection.
- **Good at:** Multi-intent routing where one request needs more than one agent; Apache-2.0.
- **Weak at:** Reasoning makes it slower than classifier routers; small community so far.
- **Research note (no link, unverified):** Only a few thousand downloads.
- **Links:** [Hugging Face](https://huggingface.co/tencent/TCAndon-Router)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-4B-Instruct-2507](../documents-text/summarization.md#qwen3-4b-instruct-2507)
- **Popularity:** 12 Hugging Face likes · 2,024 recent downloads · licence on record: apache-2.0

### vLLM Semantic Router

**tool-app** · by vLLM project (Red Hat and community) · mmBERT-32K signals (about 307M each) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** An open 'decision layer' that sits in front of model backends as an Envoy filter and runs small ONNX classifiers (intent, jailbreak, PII, fact-check, complexity) plus rules to choose a model, add safety plugins and keep traffic in approved locations.
- **Good at:** Combines routing and guardrail signals in one process on CPU; very active, with new model collections every few weeks.
- **Weak at:** Many moving parts and a lot of open issues; hardware needs are not documented plainly.
- **What people say:** It is one of the fastest-growing routing repos with thousands of stars and hundreds of open issues, which shows both adoption and churn.
- **Links:** [Repo](https://github.com/vllm-project/semantic-router) · [Paper](https://arxiv.org/pdf/2510.08731) · [Home](https://next.redhat.com/2025/11/11/intelligent-inference-request-routing-for-large-language-models)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49201431)
- **Popularity:** 6,616 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48692260) · [2](https://news.ycombinator.com/item?id=49476057) · [3](https://news.ycombinator.com/item?id=48691497)

### kNN router and RoRF (embedding plus nearest neighbours or random forest)

**classical-method** · by Pulze / Not Diamond · n/a (embedding model + kNN or random forest) params · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (Pulze kNN router); RoRF licence not stated · released 2024-04 · stale

- **What it does:** Classical routers that embed a query, find its nearest labelled examples (or run a random forest on the embedding) and pick the model that did best on those neighbours.
- **Good at:** Train in seconds, run in microseconds after embedding, easy to retrain when models change.
- **Weak at:** Needs labelled per-model outcome data; neither project has been updated since 2024.
- **What people say:** An HN commenter wanted an example mixing code and general models to see whether it picks the specialist.
- **Links:** [Hugging Face](https://huggingface.co/notdiamond/rorf-jina-gpt4o-gpt4omini) · [Repo](https://github.com/pulzeai-oss/knn-router)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40291780)
- **Popularity:** 117 GitHub stars · 12 recent downloads · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “KNN-router can be used within a larger system to route natural language queries to the right system, with minimal latency.” [source](https://github.com/pulzeai-oss/knn-router)

## Where to watch

- huggingface.co/katanemo
- github.com/vllm-project/semantic-router
- huggingface.co/llm-semantic-router
- github.com/ulab-uiuc/LLMRouter
- NVIDIA Switchyard
- Hacker News 'LLM router' threads
