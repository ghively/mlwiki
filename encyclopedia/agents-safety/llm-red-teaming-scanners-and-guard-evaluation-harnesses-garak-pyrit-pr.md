# LLM red-teaming scanners and guard evaluation harnesses (garak, PyRIT, promptfoo)

*Family: [Agents & safety](README.md) · 15 entries · maturity: moving-fast · researched 2026-12-02*

Open tools that fire large batteries of attack prompts (jailbreaks, prompt injection, data leakage, toxicity) at a model or app and score the responses, so you can measure how well a model or guardrail holds up.

**Uses:** Scan a locally hosted model before putting it behind an agent; Regression-test a guard model or system prompt in CI; Automated multi-turn attacks against a chatbot; Benchmark prompt-injection defences for agents

## State of play

Three tools dominate: NVIDIA's garak (a probe-and-detector scanner, often called nmap for LLMs), Microsoft's PyRIT (a Python framework for scripted and adaptive multi-turn attacks with scorers and a web UI), and promptfoo (declarative YAML configs for evals and red teaming, popular in CI). All three can target local servers through OpenAI-compatible, Ollama or REST connectors, but local-model support is a regular source of bugs, such as generators that never finish when the target cannot chat. Research harnesses (HarmBench, JailbreakBench, AgentDojo, spikee, FuzzyAI, DeepTeam, Giskard, ART) cover specific attack families or agent injection benchmarks. The scanners are classical software; the judging side uses either regex/classifier detectors or an LLM, and a small local judge is much less reliable than a strong one. Reports should be read as coverage maps, not safety certificates.

## What's still missing

Few open scanners give trustworthy results with a small local judge; the field lacks a standard way to calibrate scanner verdicts against human review, and agentic (tool-using) attack coverage is far thinner than chat jailbreak coverage.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Adversarial Robustness Toolbox (ART)](#adversarial-robustness-toolbox-art) | library | ? | ? | cpu, nvidia | MIT | active |
| [AgentDojo](#agentdojo) | library | ? | ? | cpu | MIT | maintained |
| [agentic_security](#agentic_security) | tool-app | ? | ? | cpu | Apache-2.0 | active |
| [DeepTeam](#deepteam) | library | ? | ? | cpu | Apache-2.0 | active |
| [FuzzyAI](#fuzzyai) | library | ? | ? | cpu | Apache-2.0 | maintained |
| [garak](#garak) | library | ? | ? | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [Giskard (open-source)](#giskard-open-source) | library | ? | ? | cpu | Apache-2.0 | active |
| [Inspect AI](#inspect-ai) | library | ? | ? | cpu, apple, nvidia, amd | MIT | active |
| [LLAMATOR](#llamator) | library | ? | ? | cpu | Not detected by GitHub (check repo) | maintained |
| [promptfoo](#promptfoo) | tool-app | ? | ? | cpu, apple, nvidia, amd | MIT | active |
| [PurpleLlama CyberSecEval](#purplellama-cyberseceval) | library | ? | ? | cpu, nvidia | Mixed (GitHub reports NOASSERTION); check per component | maintained |
| [PyRIT (Python Risk Identification Toolkit)](#pyrit-python-risk-identification-toolkit) | library | ? | ? | cpu, nvidia, apple, amd | MIT | active |
| [spikee](#spikee) | library | ? | ? | cpu | Apache-2.0 | active |
| [HarmBench](#harmbench) | library | ? | ? | cpu, nvidia | MIT | stale |
| [JailbreakBench](#jailbreakbench) | library | ? | ? | cpu | MIT | stale |

## Entries

### Adversarial Robustness Toolbox (ART)

**library** · by Linux Foundation AI (IBM-origin) · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2018-03 · active

- **What it does:** Classic adversarial machine-learning library for evasion, poisoning, extraction and inference attacks and defences across frameworks, now with some LLM coverage.
- **Good at:** Established research library across vision, audio and tabular models.
- **Weak at:** LLM-specific features are thinner than the dedicated scanners.
- **Research note (no link, unverified):** The default pick for non-LLM model attacks.
- **Links:** [Repo](https://github.com/Trusted-AI/adversarial-robustness-toolbox)
- **Popularity:** 6,336 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=31089321) · [2](https://news.ycombinator.com/item?id=28388870) · [3](https://news.ycombinator.com/item?id=26654185) · [4](https://github.com/Trusted-AI/adversarial-robustness-toolbox/pull/2028)

### AgentDojo

**library** · by ETH Zurich (SPY Lab) · memory need unknown · runs on cpu · licence: MIT · released 2024-02 · maintained

- **What it does:** Dynamic environment of tools and tasks for measuring prompt-injection attacks and defences against LLM agents.
- **Good at:** Realistic multi-tool agent tasks with injected content; standard benchmark for defences.
- **Weak at:** Needs an agent harness; updates slower in 2026.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Used as the reference benchmark in most agent-defence papers.
- **Links:** [Repo](https://github.com/ethz-spylab/agentdojo)
- **Popularity:** 1,095 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43377971) · [2](https://github.com/ethz-spylab/agentdojo/issues/135)

### agentic_security

**tool-app** · by msoedov · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2024-04 · active

- **What it does:** Agentic LLM vulnerability scanner and fuzzer with a simple UI and datasets of jailbreak prompts.
- **Good at:** Quick start with a browser UI.
- **Weak at:** Smaller project than garak or PyRIT.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Used for quick hobbyist scans.
- **Links:** [Repo](https://github.com/msoedov/agentic_security)
- **Popularity:** 2,062 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/msoedov/agentic_security/issues/103) · [2](https://github.com/msoedov/agentic_security/issues/119) · [3](https://github.com/msoedov/agentic_security/pull/291) · [4](https://github.com/msoedov/agentic_security/pull/125) · [5](https://github.com/msoedov/agentic_security/pull/91)

### DeepTeam

**library** · by Confident AI · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2025-03 · active

- **What it does:** Red-teaming framework from the DeepEval authors with vulnerability types and attack methods that mimic known frameworks (OWASP, NIST).
- **Good at:** Integrates with DeepEval metrics.
- **Weak at:** Often relies on a capable LLM to simulate attacks.
- **Research note (no link, unverified):** Growing adoption in 2025-26.
- **Links:** [Repo](https://github.com/confident-ai/deepteam)
- **Popularity:** 3,133 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “DeepTeam is a simple-to-use, open-source red teaming framework for LLM systems.” “DeepTeam simulates attacks — jailbreaking, prompt injection, multi-turn exploitation, and more — to uncover vulnerabilities like bias, PII leakage, and SQL injection in your AI agents, RAG pipelines, and chatbots.” [source](https://github.com/confident-ai/deepteam)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44307919) · [2](https://news.ycombinator.com/item?id=48855395)

### FuzzyAI

**library** · by CyberArk · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2024-12 · maintained

- **What it does:** Automated fuzzing for jailbreaks: many attack strategies run against local (Ollama) and hosted models.
- **Good at:** Quick sweep of many attack types.
- **Weak at:** Less active since early 2026.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Used for hobbyist red teaming of local models.
- **Links:** [Repo](https://github.com/cyberark/FuzzyAI)
- **Popularity:** 1,620 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is designed to help developers and security researchers identify jailbreaks and mitigate potential security vulnerabilities in their LLM APIs.” [source](https://github.com/cyberark/FuzzyAI)
- **Discussions that name it:** [1](https://github.com/cyberark/FuzzyAI/issues/44) · [2](https://github.com/cyberark/FuzzyAI/pull/49) · [3](https://github.com/cyberark/FuzzyAI/pull/12)

### garak

**library** · by NVIDIA · n/a (detectors may load small classifiers) params · memory need unknown · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2023-05 · active

- **What it does:** LLM vulnerability scanner: a library of probes (jailbreaks, encoding tricks, prompt injection, leakage, toxicity and more) run against a generator, with detectors that judge each reply and a report of failure rates.
- **Good at:** Broad coverage; works with Hugging Face, OpenAI-compatible, Ollama, REST and other targets; active (10k stars).
- **Weak at:** Local-target quirks: the Ollama generator retries a 400 error forever when the model cannot chat, and other issues reported options being silently dropped; scans can be long.
- **What people say:** An open issue reproduces a never-finishing scan against an Ollama embedding model; earlier issues complained that Ollama generator options (max tokens, temperature, context length) were discarded.
- **Links:** [Repo](https://github.com/NVIDIA/garak)
- **Discussion:** [1](https://github.com/NVIDIA/garak/issues/2579)
- **Popularity:** 10,291 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/NVIDIA/garak/pull/943) · [2](https://github.com/NVIDIA/garak/pull/711)

### Giskard (open-source)

**library** · by Giskard AI · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2022-03 · active

- **What it does:** Open-source evaluation and testing library for LLM agents, generating test cases for hallucination, injection and bias.
- **Good at:** Good reports for RAG and agent testing.
- **Weak at:** Heavier setup than a scanner.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Popular in European enterprise circles.
- **Links:** [Repo](https://github.com/Giskard-AI/giskard-oss)
- **Popularity:** 5,983 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Giskard is an open-source Python library for testing and evaluating agentic systems.” [source](https://github.com/Giskard-AI/giskard-oss)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46886224) · [2](https://news.ycombinator.com/item?id=43704376)

### Inspect AI

**library** · by UK AI Security Institute · memory need unknown · runs on cpu, apple, nvidia, amd · licence: MIT · released 2023-11 · active

- **What it does:** Evaluation framework with solvers, scorers, sandboxed tool use and many ready-made safety and agent evals; accepts local models through vLLM, Ollama and others.
- **Good at:** Clean eval abstractions, strong sandboxing for agent evals.
- **Weak at:** Evaluation-first rather than a push-button red-teamer.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: A common choice when you want reproducible agent evals.
- **Links:** [Repo](https://github.com/UKGovernmentBEIS/inspect_ai)
- **Popularity:** 3,404 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50736749) · [2](https://news.ycombinator.com/item?id=50387713) · [3](https://github.com/UKGovernmentBEIS/inspect_ai/pull/3053)

### LLAMATOR

**library** · by LLAMATOR-Core · memory need unknown · runs on cpu · licence: Not detected by GitHub (check repo) · released 2024-09 · maintained

- **What it does:** Python red-teaming framework for chatbots and GenAI apps with several attack suites.
- **Good at:** Includes non-English test sets.
- **Weak at:** Small ecosystem.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Niche.
- **Links:** [Repo](https://github.com/LLAMATOR-Core/llamator)
- **Popularity:** 231 GitHub stars
- **Discussions that name it:** [1](https://github.com/LLAMATOR-Core/llamator/pull/55) · [2](https://github.com/LLAMATOR-Core/llamator/pull/22) · [3](https://github.com/LLAMATOR-Core/llamator/pull/60)

### promptfoo

**tool-app** · by promptfoo · memory need unknown · runs on cpu, apple, nvidia, amd · licence: MIT · released 2023-04 · active

- **What it does:** CLI and library for declarative evals and red teaming: YAML configs define providers, tests and assertions, with plugins that generate attacks and compare models; works in CI.
- **Good at:** Easy start; excellent for regression-testing prompts and guards; supports Ollama and OpenAI-compatible servers.
- **Weak at:** Some red-team generators lean on a strong LLM; there have been reports of options not passed to Ollama and of reasoning settings dropped for unrecognised local models.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Very widely used (28k stars); local-provider option bugs recur in the tracker.
- **Links:** [Repo](https://github.com/promptfoo/promptfoo)
- **Popularity:** 27,947 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50706906) · [2](https://news.ycombinator.com/item?id=50518800) · [3](https://news.ycombinator.com/item?id=49574889) · [4](https://news.ycombinator.com/item?id=49523815)

### PurpleLlama CyberSecEval

**library** · by Meta · memory need unknown · runs on cpu, nvidia · licence: Mixed (GitHub reports NOASSERTION); check per component · released 2023-12 · maintained

- **What it does:** Meta's security evaluation suite for insecure code generation, cyberattack helpfulness and prompt injection, alongside the Llama Guard and LlamaFirewall tools.
- **Good at:** Standard cybersecurity evals for coding models.
- **Weak at:** Licence is per-component, not a single SPDX.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Used as part of model release evaluations.
- **Links:** [Repo](https://github.com/meta-llama/PurpleLlama)
- **Popularity:** 4,500 GitHub stars
- **Discussions that name it:** [1](https://github.com/meta-llama/PurpleLlama/pull/83) · [2](https://github.com/meta-llama/PurpleLlama/issues/7)

### PyRIT (Python Risk Identification Toolkit)

**library** · by Microsoft · memory need unknown · runs on cpu, nvidia, apple, amd · licence: MIT · released 2023-12 · active

- **What it does:** Framework for building automated red-team runs: targets, converters, orchestrators for multi-turn and adaptive attacks, scorers and memory, now with a web UI.
- **Good at:** Flexible multi-turn attacks; strong Azure integration; scorers that can use a local judge.
- **Weak at:** More engineering than a one-line scan; GUI and registry rough edges in current issues.
- **Research note (no link, unverified):** Issue tracker shows active churn, for example a bug where the GUI cannot configure a local scorer from an empty registry.
- **Links:** [Repo](https://github.com/microsoft/PyRIT)
- **Popularity:** 5,250 GitHub stars · licence on record: MIT

### spikee

**library** · by Reversec Labs (formerly WithSecure Labs) · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2024-12 · active

- **What it does:** Simple Prompt Injection Kit for Evaluation and Exploitation: generates datasets of injection payloads embedded in realistic documents and tests apps and guardrails.
- **Good at:** Practical focus on application-level injection and guardrail testing.
- **Weak at:** Small community.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Recommended in security circles for testing RAG and email-assistant style apps.
- **Links:** [Repo](https://github.com/ReversecLabs/spikee)
- **Popularity:** 282 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Developed by Reversec Labs, spikee is a toolkit for assessing the resilience of LLMs, guardrails, and applications against prompt injection and jailbreaking.” “Spikee operates in two stages: generating a test dataset, and executing tests against a target using the dataset.” [source](https://github.com/ReversecLabs/spikee)
- **Discussions that name it:** [1](https://github.com/ReversecLabs/spikee/issues/46) · [2](https://github.com/ReversecLabs/spikee/pull/58)

### HarmBench

**library** · by Center for AI Safety · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2024-02 · stale

- **What it does:** Standardised framework for automated red teaming and refusal evaluation with attack methods and a classifier for judging harmful completions.
- **Good at:** Comparable attack implementations.
- **Weak at:** Not updated since August 2024; some attacks target older models.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Cited widely, but practitioners increasingly use newer harnesses.
- **Links:** [Repo](https://github.com/centerforaisafety/HarmBench)
- **Popularity:** 1,140 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50161565) · [2](https://news.ycombinator.com/item?id=44836234) · [3](https://github.com/centerforaisafety/HarmBench/issues/1) · [4](https://github.com/centerforaisafety/HarmBench/issues/10)

### JailbreakBench

**library** · by JailbreakBench contributors · memory need unknown · runs on cpu · licence: MIT · released 2023-11 · stale

- **What it does:** Open robustness benchmark with a curated set of jailbreak behaviours, artefacts and a leaderboard-style evaluation pipeline.
- **Good at:** Standard behaviours and artefacts.
- **Weak at:** Last push April 2025.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Used as a fixed dataset for guard evaluation.
- **Links:** [Repo](https://github.com/JailbreakBench/jailbreakbench)
- **Popularity:** 712 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47651217) · [2](https://github.com/JailbreakBench/jailbreakbench/issues/50) · [3](https://github.com/JailbreakBench/jailbreakbench/issues/32)

## Where to watch

- github.com/NVIDIA/garak releases and issues
- github.com/microsoft/PyRIT
- promptfoo blog
- r/LocalLLaMA and r/netsec
- OWASP GenAI project
- UK AISI Inspect community
