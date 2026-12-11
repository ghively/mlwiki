# Ensembles, voting and mixture-of-agents with small models

*Family: [Agents & safety](README.md) · 10 entries · maturity: moving-fast · researched 2026-12-05*

Combine the outputs of several weak models, or many samples from one model, to get a better answer than a single pass: rank candidates with a small judge, vote, debate, aggregate in layers, or merge weights.

**Uses:** Pick the best of N sampled answers with a small reward model; Majority voting for math and multiple choice; Layered aggregation of several local models; Combining specialist fine-tunes by search or merging

## State of play

The best-supported local recipes are cheap ones: sample several times from one small model and vote (self-consistency), or rank samples with a small judge such as PairRM or a 0.6B to 1B Skywork reward model. Hugging Face's search-and-learn packages best-of-N and tree search with a process reward model. Mixture-of-Agents and debate have open reference code, but the official repos call hosted APIs; only a few small community projects run them on local models. A later paper (Self-MoA) reports that mixing different models often lowers average quality compared with aggregating samples from the single best one, which weakens the case for teams of unlike weak models. Weight merging (mergekit, already in the catalog) is the zero-runtime-cost alternative; Model Swarms adds search over merges.

## What's still missing

Almost none of the open code was tested with generators under 4B and a reward model of similar size on laptop-class hardware. The Hugging Face cookbook pairs a 1B generator with an 8B reward model on an A100. The research found a paper claiming a 1B model can beat a much larger one with test-time scaling (arXiv 2502.06703) and a Hugging Face blog claim for a 3B vs 70B on math, but those are from the method authors, on math with verifiers, and the research found no independent replication that a team of small models beats one larger model on general tasks. The research found no practitioner threads on this either.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [LLM-Blender (PairRanker and GenFuser)](#llm-blender-pairranker-and-genfuser) | library | 8 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Mixture-of-Agents (MoA) reference code](#mixture-of-agents-moa-reference-code) | library | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [MoA-MLC-Chat](#moa-mlc-chat) | tool-app | 8 GB | ≤16 GB | cpu, nvidia, amd, apple | unknown |  |
| [Model Swarms](#model-swarms) | library | 18 GB | 32 GB class | nvidia | Apache-2.0 | maintained |
| [PairRM](#pairrm) | neural-model | 1.6 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [search-and-learn](#search-and-learn) | library | ? | ? | nvidia | Apache-2.0 | maintained |
| [Self-consistency (majority voting over sampled answers)](#self-consistency-majority-voting-over-sampled-answers) | classical-method | ? | ? | cpu, nvidia, amd, apple, phone | unknown (method, no code in the paper page opened) | active |
| [Skywork-Reward-V2 (0.6B and 1B models)](#skywork-reward-v2-06b-and-1b-models) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple, amd | Llama 3.2 community licence for the 1B model; Apache-2.0 for the Qwen3-0.6B model | active |
| [AgentForest (More Agents Is All You Need)](#agentforest-more-agents-is-all-you-need) | library | ? | ? | nvidia | unknown | stale |
| [llm_multiagent_debate and LLM-Agora](#llm_multiagent_debate-and-llm-agora) | library | ? | ? | nvidia | unknown | stale |

## Entries

### LLM-Blender (PairRanker and GenFuser)

**library** · by Dongfu Jiang, Xiang Ren, Bill Yuchen Lin · 0.4B ranker plus 3B fuser params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023-06 · maintained

- **What it does:** An ensembling framework in two steps: PairRanker ranks candidate answers from several models by pairwise comparison, then GenFuser (a Flan-T5-XL model, about 3B) merges the top answers into one. Installs with pip install llm-blender.
- **Good at:** Combining outputs of several different open models without retraining them; rank-only mode is light.
- **Weak at:** Needs every member model to be run separately first, so total cost is the sum of all members. The GenFuser model page on Hugging Face has no model card, so its licence and size are not confirmed there; the footprint is an estimate from the 3B size reported in the repo.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/llm-blender/gen_fuser_3b) · [Repo](https://github.com/yuchenlin/LLM-Blender) · [Paper](https://arxiv.org/abs/2306.02561)

### Mixture-of-Agents (MoA) reference code

**library** · by Together AI · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-06 · maintained

- **What it does:** Layered scheme: several models each answer, later layers read those answers and rewrite them, and a final aggregator model writes the output. The official scripts call the Together API with an API key, so they are not local as shipped.
- **Good at:** A clear reference for the method; the layers and members can be pointed at any open model if you rewrite the model-calling part.
- **Weak at:** Default scripts need a hosted API key and the evaluation needs an OpenAI key; no local-serving path is documented on the repo page opened. Release month is taken from the paper citation year and arXiv number (2024-06), not from a repo date.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/togethercomputer/MoA) · [Paper](https://arxiv.org/abs/2406.04692)

### MoA-MLC-Chat

**tool-app** · by severian42 (community) · 0.5B to 8B (example config) params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: unknown · released 2024-06

- **What it does:** Gradio chat app that runs a Mixture-of-Agents setup on local models through MLC. The example config uses small reference models (Qwen2 0.5B and 1.5B, Phi-3 mini) and an 8B aggregator; rounds and models are set in a .env file.
- **Good at:** A ready local MoA demo that mixes small reference models with one aggregator.
- **Weak at:** Tiny project (5 commits, 6 stars when read). Licence is only stated as 'the terms of the original MoA repository'. Supported hardware and latest commit date are not given on the page. Footprint is an estimate for the example config.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/severian42/MoA-MLC-Chat) · [Paper](https://arxiv.org/abs/2406.04692)

### Model Swarms

**library** · by Shangbin Feng and collaborators · 7B experts (Gemma-7B LoRA adapters) params · needs about 18 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-10 · maintained

- **What it does:** Treats several fine-tuned versions of a model as particles in a swarm and moves their weights toward better ones using a small dataset, producing an adapted expert. It is model merging by search, not by running a team at answer time.
- **Good at:** Tuning-free adaptation from as few as 200 examples, according to the paper summary read.
- **Weak at:** Starter experts are 7B and the default setup uses five GPUs (a reduced config is given); no test with sub-4B models documented. Repo points to a newer implementation called MoCo. Footprint is a rough estimate.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/BunsenFeng/model_swarm) · [Paper](https://arxiv.org/abs/2410.11163)

### PairRM

**neural-model** · by Yuchen Lin, Dongfu Jiang and collaborators (LLM-Blender project) · 0.4B params · needs about 1.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-11 · maintained

- **What it does:** A small pairwise ranker built on DeBERTa-v3-Large. It reads an instruction and two candidate answers and says which is better, so it can pick the best of several answers from other models.
- **Good at:** Cheap best-of-N reranking of candidate answers; usable as a light evaluator or as a preference signal for RLHF tooling; runs on a laptop.
- **Weak at:** Total context is only 2048 tokens (about 1224 for the prompt and 412 per candidate), so long answers get cut. Model card has no dedicated limitations section.
- **What people say:** Users ask how PairRM differs from the pair-ranker model, and a reply says the architecture is the same while the training data and context length differ. Other questions cover running the model directly with transformers instead of the llm-blender library, which a reply says is hard because of custom layers, and whether the pairwise training data will be released, with a pointer to an existing processed dataset.
- **Links:** [Hugging Face](https://huggingface.co/llm-blender/PairRM) · [Repo](https://github.com/yuchenlin/LLM-Blender) · [Paper](https://arxiv.org/abs/2306.02561)
- **Discussion:** [1](https://huggingface.co/llm-blender/PairRM/discussions/3) · [2](https://huggingface.co/llm-blender/PairRM/discussions/2) · [3](https://huggingface.co/llm-blender/PairRM/discussions/4)
- **When to use it, from the project's page** (picked by a model, not rewritten): “PairRM can be used to (re-)rank a list of candidate outputs and thus can be used an LLM evaluator to efficiently assess the quality of LLMs in local environment.” [source](https://huggingface.co/llm-blender/PairRM)

### search-and-learn

**library** · by Hugging Face · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024-12 · maintained

- **What it does:** Recipes to spend more compute at answer time with open models: best-of-N, beam search and diverse verifier tree search, scored by a process reward model. Built on vLLM, configured by YAML recipes.
- **Good at:** The most complete open code for test-time scaling with a small generator (the cookbook example uses Llama-3.2-1B-Instruct); aimed at verifiable math and code.
- **Weak at:** The cookbook example pairs the 1B generator with an 8B process reward model and is meant for an A100 on Colab, so it is not a light laptop setup. The 1B generator is a gated model needing a login. Math-focused; hardware needs not stated on the repo page.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/huggingface/search-and-learn) · [Home](https://huggingface.co/learn/cookbook/search_and_learn)

### Self-consistency (majority voting over sampled answers)

**classical-method** · by Wang et al. · memory need unknown · runs on cpu, nvidia, amd, apple, phone · licence: unknown (method, no code in the paper page opened) · released 2022-03 · active

- **What it does:** Sample several reasoning paths at non-zero temperature from the same model and take the most common final answer. Needs nothing but your own inference server and a few lines of code.
- **Good at:** The simplest way for a small model to trade time for accuracy on questions with a short checkable answer.
- **Weak at:** Needs answers that can be compared exactly (numbers, choices); costs N times the tokens; does not help open-ended writing without a variant.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2203.11171)

### Skywork-Reward-V2 (0.6B and 1B models)

**neural-model** · by Skywork AI · 0.6B and 1B (also 1.7B to 8B in the series) params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Llama 3.2 community licence for the 1B model; Apache-2.0 for the Qwen3-0.6B model · released 2025-07 · active

- **What it does:** Small reward models that score a conversation with a single number, trained on 26 million preference pairs. Used to choose the best of N sampled answers or to filter data.
- **Good at:** Best-of-N selection with a model small enough for a laptop; the 0.6B and 1B sizes suit pairing with a 1B to 4B generator.
- **Weak at:** The 1B card says it is weaker than the larger models in the series. Trained for up to 16,384 tokens; the card says not to use system prompts with the chat template. Judges overall preference, not step-by-step math correctness.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.2-1B) · [Repo](https://github.com/SkyworkAI/Skywork-Reward-V2) · [Paper](https://arxiv.org/abs/2507.01352)
- **Family** (as declared on Hugging Face): fine-tuned from [Llama 3.2 1B Instruct](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#llama-32-1b-instruct)

### AgentForest (More Agents Is All You Need)

**library** · by Junyou Li et al. · memory need unknown · runs on nvidia · licence: unknown · released 2024-02 · stale

- **What it does:** Code for sampling many agent answers and voting, tested on math, grade-school math, MMLU, chess and HumanEval. Models are reached over remote endpoints via environment variables (a hosted GPT endpoint or an address for your own deployed open model).
- **Good at:** A reference for the many-samples-then-vote idea with a run.sh experiment script.
- **Weak at:** Two commits, no licence shown on the page, no local-run guide; basically a paper-reproduction repo.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/MoreAgentsIsAllYouNeed/AgentForest) · [Paper](https://arxiv.org/abs/2402.05120)

### llm_multiagent_debate and LLM-Agora

**library** · by Du et al. and gauss5930 (community) · memory need unknown · runs on nvidia · licence: unknown · released 2023-05 · stale

- **What it does:** Multi-agent debate: several model instances each answer, read the others' answers and revise over rounds. The official repo is a preliminary paper implementation on math, grade-school math, biography and MMLU. LLM-Agora adapts it to open models (7B to 13B GPTQ in its list).
- **Good at:** Studying how debate works; LLM-Agora gives an open-model starting point.
- **Weak at:** Neither page states a licence. The official repo does not describe local models. LLM-Agora uses gpt-3.5-turbo as the summariser (not open), was deployed on hosted Hugging Face endpoints, and lists no models under 7B.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/composable-models/llm_multiagent_debate) · [Paper](https://arxiv.org/abs/2305.14325) · [Home](https://github.com/gauss5930/LLM-Agora)

## Where to watch

- <https://github.com/huggingface/search-and-learn>
- <https://github.com/togethercomputer/MoA>
- <https://github.com/yuchenlin/LLM-Blender>
- <https://github.com/SkyworkAI/Skywork-Reward-V2>
