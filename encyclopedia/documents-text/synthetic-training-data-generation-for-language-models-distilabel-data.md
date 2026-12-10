# Synthetic training data generation for language models (distilabel, DataDreamer, Bonito)

*Family: [Documents & text](README.md) · 6 entries · maturity: moving-fast · researched 2026-12-05*

Tools and small models that use an LLM, which can be a local one, to write instruction, Q&A, preference or classification examples, usually to fine-tune a smaller model.

**Uses:** turn your own documents into Q&A pairs for fine-tuning; build preference (chosen/rejected) data with an LLM judge; make instruction-tuning tasks for a niche domain without hand labelling; generate labelled examples for a small text classifier; distil a big local model into a small one

## State of play

Most tools are pipeline libraries that call an LLM through a backend: distilabel (vLLM, llama.cpp, Ollama, transformers and many APIs) is the best known, and Bespoke Curator and NVIDIA's NeMo Data Designer are the most actively developed in late 2026. Data Designer talks to any OpenAI-compatible server, so a local vLLM works, and NeMo Curator uses it for its own synthetic-data step. Meta's Synthetic Data Kit is a simple CLI for turning files into QA or chain-of-thought pairs with a local vLLM, but it has seen little work since October 2025. DataDreamer, a research-oriented library that also trains the student model, and Bonito, a 7B/8B model fine-tuned only to turn raw text into instruction tasks, both stopped in early 2025. Methods such as Self-Instruct and Evol-Instruct are implemented as steps inside these libraries rather than as tools of their own. The libraries themselves are light. The real cost is the local LLM, which sets both quality and speed.

## What's still missing

Nothing checks synthetic data quality or diversity well enough to replace reading samples by hand. Running a large judge model locally is slow, and Ollama and llama.cpp support is less polished than vLLM support in most tools.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Bespoke Curator](#bespoke-curator) | library | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [distilabel](#distilabel) | library | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [NeMo Data Designer](#nemo-data-designer) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Bonito](#bonito) | neural-model | 16 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (bonito-v1, Mistral-7B base); Llama 3.1 Community License (Llama-3.1-8B-bonito-v1) | stale |
| [DataDreamer](#datadreamer) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [Synthetic Data Kit](#synthetic-data-kit) | tool-app | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### Bespoke Curator

**library** · by Bespoke Labs · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-11 · active

- **What it does:** Python library for synthetic data and structured extraction: you define how to prompt a model and parse the reply, then run that over a dataset.
- **Good at:** Simple prompt-and-parse API on Hugging Face datasets; supports local vLLM and Ollama as providers; caching and a viewer for watching data as it is made.
- **Weak at:** Needs a separate local LLM. Many examples assume hosted APIs, which it also supports through LiteLLM.
- **What people say:** The Show HN thread was small. One commenter asked for data quality and diversity metrics because reviewing tens of thousands of examples by hand is hard, and the poster said these were in progress.
- **Links:** [Repo](https://github.com/bespokelabsai/curator) · [Home](https://docs.bespokelabs.ai/bespoke-curator)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42714096)
- **How it works, from the project's page** (picked by a model, not rewritten): “Rich Python based library for generating and curating synthetic data.” [source](https://github.com/bespokelabsai/curator)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Whether you are training a model or extracting structured data, Curator will prepare high-quality data quickly and robustly.” [source](https://github.com/bespokelabsai/curator)

### distilabel

**library** · by Argilla / Hugging Face (now community-maintained) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2023-11 · maintained

- **What it does:** Framework for building synthetic data and AI-feedback pipelines from steps and tasks (generation, judging, preference pairs) that call an LLM backend.
- **Good at:** Many backends, including local vLLM, llama.cpp (llama-cpp-python), Ollama and transformers; ready-made tasks for instruction, preference and judge data; outputs go straight to Hugging Face datasets.
- **Weak at:** Needs a separate local LLM, which sets the real memory need. The original authors have moved on, the last PyPI release was 1.5.3 in January 2025, and the README points to the develop branch for fixes.
- **What people say:** One macOS user hit a pydantic AttributeError with the Ollama backend that changing versions did not fix. A collaborator replied that several pipelines ran fine locally on the develop branch.
- **Links:** [Repo](https://github.com/argilla-io/distilabel)
- **Discussion:** [1](https://github.com/argilla-io/distilabel/issues/1150)
- **How it works, from the project's page** (picked by a model, not rewritten): “Distilabel is the framework for synthetic data and AI feedback for engineers who need fast, reliable and scalable pipelines based on verified research papers.” “Distilabel's programmatic approach allows you to build scalable pipelines for data generation and AI feedback.” [source](https://github.com/argilla-io/distilabel)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Distilabel can be used for generating synthetic data and AI feedback for a wide variety of projects including traditional predictive NLP (classification, extraction, etc.), or generative and large language model scenarios (instruction following, dialogue generation, judging etc.).” [source](https://github.com/argilla-io/distilabel)

### NeMo Data Designer

**library** · by NVIDIA · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** Generates synthetic datasets from scratch or from seed data by mixing statistical samplers with LLM-generated columns, with validation and health checks.
- **Good at:** Structured, schema-driven datasets; any OpenAI-compatible endpoint can be the model provider, and the docs name vLLM and TGI. Frequent releases (1.1.0 in November 2026). NeMo Curator also uses it.
- **Weak at:** Needs a separate LLM server. The defaults point to hosted providers (NVIDIA Build, OpenAI, OpenRouter), and the provider docs do not mention Ollama or llama.cpp by name.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/NVIDIA-NeMo/DataDesigner) · [Home](https://docs.nvidia.com/nemo/datadesigner/concepts/models/model-providers)

### Bonito

**neural-model** · by BatsResearch (Brown University) · 8B params · needs about 16 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (bonito-v1, Mistral-7B base); Llama 3.1 Community License (Llama-3.1-8B-bonito-v1) · released 2024-02 · stale

- **What it does:** A model fine-tuned to turn unannotated domain text into instruction-tuning tasks, such as extractive QA, yes-no QA or NLI, across 16 task types. It ships with a small Python library.
- **Good at:** Adapting a model to a specialised domain from raw text without GPT; runs through transformers or vLLM, and community GGUF quantisations of the Llama 3.1 version work in llama.cpp and LM Studio.
- **Weak at:** The authors evaluated only three task types and note it can produce factually wrong tasks and has no safety training. It needs a lot of unannotated text. 16 GB is BF16; GGUF quantisations need less. No commits since February 2025.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/BatsResearch/Llama-3.1-8B-bonito-v1) · [Repo](https://github.com/BatsResearch/bonito) · [Paper](https://arxiv.org/abs/2402.18334v1)
- **How it works, from the project's page** (picked by a model, not rewritten): “Bonito is an open-source model for conditional task generation: the task of converting unannotated text into task-specific training datasets for instruction tuning.” [source](https://huggingface.co/BatsResearch/Llama-3.1-8B-bonito-v1)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Bonito can be used to create synthetic instruction tuning datasets to adapt large language models on users' specialized, private data.” [source](https://huggingface.co/BatsResearch/Llama-3.1-8B-bonito-v1)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “While we demonstrate positive improvements on pretrained and instruction-tuned models, our observations are limited to the three task types (yes-no question answering, extractive question answering, and natural language inference) considered in our paper.” [source](https://huggingface.co/BatsResearch/Llama-3.1-8B-bonito-v1)

### DataDreamer

**library** · by University of Pennsylvania (datadreamer-dev) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-01 · stale

- **What it does:** Research library that chains prompting, synthetic data generation and training (fine-tuning, distillation) into reproducible, cached workflows.
- **Good at:** End-to-end generate-then-train workflows. Local backends include HFTransformers, VLLM and CTransformers, and it caches results for reproducibility.
- **Weak at:** No commits since February 2025, and open issues say it breaks with newer datasets and huggingface_hub releases. Needs a separate local LLM; no llama.cpp or Ollama class is listed.
- **What people say:** Users report import errors with newer datasets releases. One reporter found that pinning datasets to 3.2.0 avoids the error, and there is no maintainer reply.
- **Links:** [Repo](https://github.com/datadreamer-dev/DataDreamer) · [Home](https://datadreamer.dev/docs/latest/)
- **Discussion:** [1](https://github.com/datadreamer-dev/DataDreamer/issues/42)
- **How it works, from the project's page** (picked by a model, not rewritten): “DataDreamer is a powerful open-source Python library for prompting, synthetic data generation, and training workflows.” [source](https://github.com/datadreamer-dev/DataDreamer)

### Synthetic Data Kit

**tool-app** · by Meta (meta-llama) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2025-04 · stale

- **What it does:** CLI that ingests documents (PDF, HTML, YouTube transcripts and others), creates QA pairs, chain-of-thought examples or summaries with an LLM, filters them with an LLM judge and saves them in fine-tuning formats.
- **Good at:** Short four-command workflow (ingest, create, curate, save-as) for turning your own files into fine-tuning data with a local vLLM server.
- **Weak at:** Built around a vLLM server, with other servers only through an OpenAI-compatible api-endpoint setting. Users report vLLM crashes and requests that are not really concurrent. No commits since October 2025.
- **What people say:** A user asked whether vLLM was the only option because a custom config still tried localhost:8000. A maintainer answered that OpenAI-compatible endpoints work through the api-endpoint setting.
- **Links:** [Repo](https://github.com/meta-llama/synthetic-data-kit)
- **Discussion:** [1](https://github.com/meta-llama/synthetic-data-kit/issues/43)

## Where to watch

- <https://github.com/argilla-io/distilabel>
- <https://github.com/bespokelabsai/curator>
- <https://github.com/NVIDIA-NeMo/DataDesigner>
- <https://github.com/NVIDIA-NeMo/Curator>
