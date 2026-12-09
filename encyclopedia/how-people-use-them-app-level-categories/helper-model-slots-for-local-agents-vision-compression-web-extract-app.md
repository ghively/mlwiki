# Helper model slots for local agents (vision, compression, web extract, approval, delegation, titles, MCP routing, goal judge, memory flush)

*Family: [How people use them (app-level categories)](README.md) · 11 entries · maturity: early · researched 2026-12-05*

Small side models that a local agent harness calls for chores around the main model: read an image or screenshot, compress long context, convert or summarise a web page, score whether an action should be approved, take a delegated sub-task, write a session title, choose among MCP tools, judge whether a goal or loop condition is met, and write or flush memories and search past skills and sessions.

**Uses:** Choosing a model per helper slot in a local agent harness; Deciding whether one small model can serve several light slots; Checking licences before shipping a helper model in a product

## State of play

Each slot already has a home elsewhere in the wiki: vision (Small vision-language models), compression (Prompt compression and context pruning), web extract (HTML to Markdown conversion), approval (Safety and content-moderation guards and Shell-command risk classification), delegation and MCP tool choice (Tool / function calling small LLMs and Tool and skill retrieval for agents), titles (Background task models for chat apps and Tiny title generation), goal judging (Judges and reward models), and memory flush and session search (Memory extraction and query expansion). Chat front ends already advise one small, fast, non-reasoning model for housekeeping calls, and a small multimodal general model such as Qwen3.5 4B is a common stand-in for several slots at once; the entries below are the purpose-built or general options the catalog lists for these jobs.

## What's still missing

No independent evidence was found on whether one small model can cover all of these slots well or whether per-slot models do better, so any combined setup is a hypothesis to test on your own traffic. No open model is built for approval or for goal judging; guard and judge models are substitutes. Slots that read untrusted text (web extract, compression, memory flush) need their output treated as data. Several well-known purpose-built options are non-commercial or custom-licensed (ReaderLM-v2, xLAM-2, Hammer 2.1, Aya Vision, Llama Guard, Arch-Function, Moondream 3.1).

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Chat-Titles-230M](#chat-titles-230m) | neural-model | 0.3 GB | ≤16 GB | cpu, phone, nvidia, apple | Apache-2.0 declared on the fine-tune; base LFM2.5 licence is listed as other | active |
| [FastEmbed](#fastembed) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Granite Guardian 4.1 (8B)](#granite-guardian-41-8b) | neural-model | 5.5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [Hindsight (agent memory system) and hs-decide-1-flash](#hindsight-agent-memory-system-and-hs-decide-1-flash) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 (hs-decide); MIT (Hindsight code) | active |
| [LLMLingua-2](#llmlingua-2) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | MIT (XLM-R large) / Apache-2.0 (BERT-base model card) | maintained |
| [MCP ToolRank 33M](#mcp-toolrank-33m) | neural-model | 0.15 GB | ≤16 GB | cpu, phone, browser | Apache-2.0 | active |
| [MiniCheck (Flan-T5-Large, DeBERTa-v3-Large, RoBERTa-Large)](#minicheck-flan-t5-large-deberta-v3-large-roberta-large) | neural-model | 1.8 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [Phi-4-mini-instruct](#phi-4-mini-instruct) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple, amd | MIT | maintained |
| [Qwen3.5 4B and 9B](#qwen35-4b-and-9b) | neural-model | 3.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | active |
| [Qwen3Guard-Gen (0.6B / 4B / 8B)](#qwen3guard-gen-06b--4b--8b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, amd, apple, npu | Apache-2.0 | active |
| [trafilatura](#trafilatura) | library | 0.1 GB | ≤16 GB | cpu, phone | Apache-2.0 (GPLv3+ before v1.8) | active |

## Entries

### Chat-Titles-230M

**neural-model** · by OleFranz · 0.23B (LFM2.5-230M) params · needs about 0.3 GB of memory (estimate) · runs on cpu, phone, nvidia, apple · licence: Apache-2.0 declared on the fine-tune; base LFM2.5 licence is listed as other · released 2026-05 · active

- **What it does:** LFM2.5-230M fine-tuned on a chat-titles dataset to give short chat titles; GGUF build available.
- **Good at:** Drop-in small model for local chat UIs, with training script on GitHub.
- **Weak at:** Base model licence needs checking; small user base.
- **Research note (no link, unverified):** A couple of hundred downloads of the GGUF.
- **Links:** [Hugging Face](https://huggingface.co/OleFranz/Chat-Titles-230M) · [Repo](https://github.com/OleFranz/Chat-Titles-230M)
- **Family** (as declared on Hugging Face): fine-tuned from [unsloth/LFM2.5-230M](https://huggingface.co/unsloth/LFM2.5-230M)
- **Popularity:** 2 Hugging Face likes · 32 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Chat-Titles-230M is a small chat-title generator fine-tuned on the ogrnz/chat-titles dataset, based on unsloth/LFM2.5-230M.” [source](https://huggingface.co/OleFranz/Chat-Titles-230M)

### FastEmbed

**library** · by Qdrant · e.g. bge-small 33M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023-07 · active

- **What it does:** Python library on ONNX Runtime for dense, sparse (SPLADE++), late-interaction (ColBERT, ColPali), image embeddings and cross-encoder reranking without PyTorch; fastembed-gpu adds CUDA and CoreML works on Apple silicon.
- **Good at:** Lightweight, no GPU needed, default bge-small model; good fit for serverless and containers.
- **Weak at:** Only listed models work out of the box; CoreML compiles per token length and falls back to CPU for small batches; GPU setup can need troubleshooting.
- **What people say:** A container user reports memory growing until the pod is killed when embedding many texts with a small bge model, echoing an older report of high memory on large texts.
- **Links:** [Repo](https://github.com/qdrant/fastembed)
- **Discussion:** [1](https://github.com/qdrant/fastembed/issues/222)
- **Popularity:** 3,320 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FastEmbed is a lightweight, fast, Python library built for embedding generation.” [source](https://github.com/qdrant/fastembed)

### Granite Guardian 4.1 (8B)

**neural-model** · by IBM · 8B params · needs about 5.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** An 8B judge that checks harm, jailbreaks, RAG groundedness and relevance, function-call hallucination and any custom criteria you write, with a thinking and a non-thinking mode.
- **Good at:** One model for safety and agent/RAG checks; Apache-2.0; official GGUF; usable as a reward model.
- **Weak at:** English only per its card; heavier than encoder guards.
- **What people say:** Reviewers single it out as the guard that also checks tool calls and groundedness; few forum threads yet.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-guardian-4.1-8b)
- **Family** (as declared on Hugging Face): fine-tuned from [ibm-granite/granite-4.1-8b](https://huggingface.co/ibm-granite/granite-4.1-8b)
- **Discussion:** [1](https://vdf.ai/blog/open-weight-guard-models-on-premises-ai/)
- **Popularity:** 52 Hugging Face likes · 9,601 recent downloads · licence on record: apache-2.0

### Hindsight (agent memory system) and hs-decide-1-flash

**neural-model** · by Vectorize (hindsight.ai) · 0.8B decision model params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 (hs-decide); MIT (Hindsight code) · released 2026-10 · active

- **What it does:** hs-decide-1-flash is a 0.8B Qwen3.5-based model that answers small memory decisions (is this new, does it matter, is the evidence enough) as typed probabilities in one forward pass; it runs at recall pruning, deduplication, consolidation and reflection steps inside the Hindsight memory system.
- **Good at:** Replaces many small LLM calls with one cheap one; serve on vLLM, MLX or Transformers.
- **Weak at:** Off by default in open-source Hindsight 1.2; on the cheapest LLMs its own cost can raise the total; reflect quality dips for some LLMs.
- **What people say:** Hindsight itself is one of the most-starred agent-memory projects (about 64k stars); the decision-model release was announced on Hacker News.
- **Links:** [Hugging Face](https://huggingface.co/hindsight-ai/hs-decide-1-flash) · [Repo](https://github.com/hindsightai/hindsight) · [Home](https://hindsight.ai/oss/blog/2026/11/03/hindsight-models)
- **Family** (as declared on Hugging Face): fine-tuned from [Same-family small draft models (Qwen3-0.6B for Qwen3, Qwen3.5-0.8B for Qwen3.5, Llama-3.2-1B for Llama-3.1-8B)](../agents-safety/speculative-decoding-drafters.md#same-family-small-draft-models-qwen3-06b-for-qwen3-qwen35-08b-for-qwen35-llama-32-1b-for-llama-31-8b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50354353)
- **Popularity:** 64,571 GitHub stars · 34 Hugging Face likes · 3,068 recent downloads · licence on record: apache-2.0

### LLMLingua-2

**neural-model** · by Microsoft Research · 177M (BERT multilingual base) / 559M (XLM-RoBERTa large) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (XLM-R large) / Apache-2.0 (BERT-base model card) · released 2024-03 · maintained

- **What it does:** Task-agnostic prompt compressor: a token-classification encoder trained on GPT-4-distilled MeetingBank data predicts which tokens to keep, giving 2x-5x shorter prompts without a causal LM.
- **Good at:** Fast CPU-friendly compression of long documents or transcripts with a controllable rate and no query needed.
- **Weak at:** 512-token limit per pass (same as base model); compression raises hallucination risk because details are lost; trained on meeting data.
- **What people say:** A maintainer states the context limit equals the base model's 512 tokens. An independent 2025 study ranks the LLMLingua family near the top at high compression but reports all methods increase hallucination.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/llmlingua-2-xlm-roberta-large-meetingbank) · [Repo](https://github.com/microsoft/LLMLingua) · [Paper](https://arxiv.org/abs/2403.12968) · [Home](https://www.microsoft.com/en-us/research/project/llmlingua/)
- **Discussion:** [1](https://huggingface.co/microsoft/llmlingua-2-xlm-roberta-large-meetingbank/discussions/2)
- **Popularity:** 6,932 GitHub stars · 30 Hugging Face likes · 304,893 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “It is a XLM-RoBERTa (large-sized model) finetuned to perform token classification for task agnostic prompt compression.” [source](https://huggingface.co/microsoft/llmlingua-2-xlm-roberta-large-meetingbank)

### MCP ToolRank 33M

**neural-model** · by Christian Engel · 33M params · needs about 0.15 GB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** bge-small fine-tuned on tool name-and-description text to retrieve MCP tools, with a 34 MB int8 ONNX file and a gateway CLI that offers BM25 plus an optional ToolRank hybrid.
- **Good at:** Millisecond-level routing on CPU for MCP tool catalogues.
- **Weak at:** Trained on a limited set of tool families, evaluated on answerable queries only, and its own card says gains on some sets are within noise.
- **Research note (no link, unverified):** Very new with a few hundred downloads.
- **Links:** [Hugging Face](https://huggingface.co/christianengel/mcp-toolrank-33m)
- **Family** (as declared on Hugging Face): quantized from [bge-small-en-v1.5](../ecosystems-hubs-catalogs/hugging-face-hub.md#bge-small-en-v15)
- **Popularity:** 1 Hugging Face likes · 411 recent downloads · licence on record: apache-2.0

### MiniCheck (Flan-T5-Large, DeBERTa-v3-Large, RoBERTa-Large)

**neural-model** · by UT Austin / NYU (Tang, Laban, Durrett) · 770M / 435M / 355M params · needs about 1.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-04 · maintained

- **What it does:** Sentence-level fact checkers that take a document and a claim and say whether the claim is supported, trained on synthetic multi-sentence reasoning data.
- **Good at:** Strong small checker per its authors; GGUF and ONNX ports; available through Ollama as bespoke-minicheck.
- **Weak at:** Claim-by-claim (you split the answer into sentences); documents beyond the context window must be chunked.
- **What people say:** One commenter describes the Bespoke-MiniCheck model as a pretty good detector of whether a claim is supported by its context, and calls it very useful for RAG. GitHub users mostly raise practical questions: how to run the 7B model under vLLM, how to enable GPU use now that the device parameter is gone, and how to reproduce the fine-tuning recipe.
- **Links:** [Hugging Face](https://huggingface.co/lytang/MiniCheck-Flan-T5-Large) · [Repo](https://github.com/Liyan06/MiniCheck)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42325209) · [2](https://github.com/Liyan06/MiniCheck/issues/12) · [3](https://github.com/Liyan06/MiniCheck/issues/7) · [4](https://github.com/Liyan06/MiniCheck/issues/15)
- **Popularity:** 234 GitHub stars · 16 Hugging Face likes · 27,642 recent downloads · licence on record: mit

### Phi-4-mini-instruct

**neural-model** · by Microsoft · 3.8B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: MIT · released 2025-02 · maintained

- **What it does:** Small dense instruct model with native function-calling format, widely pitched as a single-pick small agent model.
- **Good at:** Permissive licence; native tool tokens; fits an 8 GB GPU quantized.
- **Weak at:** Weaker multilingual and knowledge; reliability still drops on multi-step plans.
- **What people say:** A July 2026 agent-capability review ranked it the top small pick, paired with grammar-constrained decoding; footprint is an estimate for Q4.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Phi-4-mini-instruct)
- **Discussion:** [1](https://d-central.tech/local-llm-agent-capability/)
- **Popularity:** 889 Hugging Face likes · 300,316 recent downloads · licence on record: mit
- **When not to use it, from the project's page** (picked by a model, not rewritten): “However, it is still fundamentally limited by its size for certain tasks.” “The model simply does not have the capacity to store too much factual knowledge, therefore, users may experience factual incorrectness.” [source](https://huggingface.co/microsoft/Phi-4-mini-instruct)

### Qwen3.5 4B and 9B

**neural-model** · by Alibaba Qwen · 4B / 9B params · needs about 3.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** The mid-size natively multimodal Qwen3.5 models; the 4B fits in about 3.5 GB at 4-bit and the 9B in about 6.5 GB, both with image and video input and hybrid thinking.
- **Good at:** Best general local image understanding per gigabyte for many users: OCR, charts, screenshots, photo labelling and captioning with tool-use ability in the same model.
- **Weak at:** Thinking-on mode on dense images can time out or return empty output; Q8 builds of the 9B were reported unreliable in one community test; occasional wrong-subject labels.
- **What people say:** A June 2026 r/LocalLLaMA vision test mirrored on prismix put the 4B at Q4 with thinking off as the best 4-8 GB pick and the 9B at Q4 as solid but its Q8 as unusable. A PhotoPrism test found the 4B the strongest self-hosted photo labeller but sometimes naming the wrong subject.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-9B) · [Home](https://qwen.ai/blog?id=qwen3.5)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-9B-Base](https://huggingface.co/Qwen/Qwen3.5-9B-Base); others here built on it: [scadcoder-qwen3.5-9b](../long-tail-domains/text-to-cad.md#scadcoder-qwen35-9b), [Estragon-9B](../mid-size-single-job-llms/engine-verified-language-coders.md#estragon-9b), [CaptchaKraken v1.2](../security-ops/captcha-and-visual-challenge-solving-threat-model-beside-bot-defence.md#captchakraken-v12), [Clairic-flash](../documents-text/receipt-and-invoice-extraction-to-json.md#clairic-flash), [Cloudflare Clef Flash (9B)](../agents-safety/decision-pick-one-of-n-encoders.md#cloudflare-clef-flash-9b), [Lumine 2](../robotics-games-simulation/game-playing-and-npc-agents.md#lumine-2) and 10 more
- **Discussion:** [1](https://prismix.dev/news/ec6b5490ed7e) · [2](https://www.reddit.com/r/LocalLLaMA/comments/1ubx4rw/best_local_model_for_vision_2nd_benchmark_update/) · [3](https://docs.photoprism.app/developer-guide/vision/model-comparison/)
- **Popularity:** 2,390 Hugging Face likes · 5,354,462 recent downloads · licence on record: apache-2.0

### Qwen3Guard-Gen (0.6B / 4B / 8B)

**neural-model** · by Alibaba Qwen · 0.6B / 4B / 8B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, npu · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** Generative safety classifiers built on Qwen3 that label a prompt or a reply as safe, controversial or unsafe, with violated categories, across 119 languages and dialects.
- **Good at:** Three-level severity (lets you choose strictness), very wide language coverage, a 0.6B size that fits on a phone, GGUF and NPU builds on the Hub.
- **Weak at:** Fixed category list; the tokenizer and config disagree about context length; template problems in vLLM reported.
- **What people say:** In one independent open-source guard comparison the 4B model had the highest recall while the 12B Llama Guard and 20B gpt-oss-safeguard were more conservative. Hub threads are mostly about chat-template errors in vLLM and the unsafe categories list.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B) · [Paper](https://huggingface.co/papers/2510.14276)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B/discussions/8) · [2](https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B/discussions/7) · [3](https://arxiv.org/html/2605.28830v1)
- **Popularity:** 97 Hugging Face likes · 90,442 recent downloads · licence on record: apache-2.0

### trafilatura

**library** · by Adrien Barbaresi (adbar) · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 (GPLv3+ before v1.8) · released 2019 · active

- **What it does:** Python and CLI tool for crawling, main-text extraction and metadata, outputting TXT, Markdown, JSON, XML-TEI and more, with readability and jusText fallbacks.
- **Good at:** Robust article extraction including old hand-written HTML, non-English pages and metadata such as dates; the usual pick for RAG preprocessing.
- **Weak at:** Does not render JavaScript; occasional smashed words or truncated pages on odd markup; markdown fidelity for tables and code is basic.
- **What people say:** HN users call it the most reliable extractor they have tried, especially on 1990s HTML and non-English pages, and one chose it over Readability ports for quality and metadata. The long-running bug-list issue shows missing text or smashed words on some pages.
- **Links:** [Repo](https://github.com/adbar/trafilatura) · [Home](https://trafilatura.readthedocs.io/en/latest/evaluation.html)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37124424) · [2](https://news.ycombinator.com/item?id=44067409) · [3](https://github.com/adbar/trafilatura/issues/4)
- **Popularity:** 7,281 GitHub stars · licence on record: Apache-2.0

## Where to watch

- Model cards of the entries below
- huggingface.co/Qwen and huggingface.co/ibm-granite small models
- r/LocalLLaMA threads on auxiliary and task models
