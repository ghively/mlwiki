# Code embeddings and code search

*Family: [Retrieval & embeddings](README.md) · 15 entries · maturity: moving-fast · researched 2026-12-02*

Finds code snippets, functions and files from a natural-language question or from other code, by meaning rather than by exact words.

**Uses:** Repo search and context retrieval for coding agents; Finding duplicate or similar functions; Documentation-to-code lookup; Code question answering (RAG)

## State of play

Two parallel tracks are live. Dedicated code embedders (Nomic CodeRankEmbed 137M and nomic-embed-code 7B, Jina code embeddings 0.5B/1.5B, Salesforce SFR-Embedding-Code, CodeSage v2, UniXcoder, CodeT5+ embedding) exist, but several are non-commercial licences. The more interesting 2026 action is in tools built for coding agents: MinishLab's Semble (static code embeddings plus lexical search, CPU only, local) and LightOn's ColGREP (multi-vector semantic grep, LateOn-Code models), alongside classical tools ripgrep and Zoekt. Agent practitioners are split: Show HN readers report that models trained on grep-heavy workflows distrust other search tools and re-read files anyway, while users of ColGREP and Semble report faster, cheaper exploration. General embedders (Qwen3-Embedding, EmbeddingGemma 2, Granite R2) now include code in training, shrinking the gap for small projects.

## What's still missing

No small open model handles repo-level, cross-file reasoning such as call-graph or type-aware retrieval; the best tools bolt AST or lexical signals onto embeddings. Many code embedders are non-commercial. Independent agent-level evaluations (does retrieval actually reduce cost and improve results versus plain grep) are largely missing.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CodeRankEmbed](#coderankembed) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | maintained |
| [CodeSage v2 (small / base / large)](#codesage-v2-small--base--large) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [ColGREP / NextPlaid](#colgrep--nextplaid) | tool-app | 3 GB | ≤16 GB | cpu, apple, nvidia, amd | Apache-2.0 | active |
| [cs (boyter)](#cs-boyter) | tool-app | ? | ? | cpu, apple | MIT | active |
| [jina-code-embeddings (0.5B / 1.5B)](#jina-code-embeddings-05b--15b) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, apple | CC-BY-NC-4.0 (non-commercial) | maintained |
| [LateOn-Code-edge / LateOn-Code](#lateon-code-edge--lateon-code) | neural-model | 70 MB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [nomic-embed-code](#nomic-embed-code) | neural-model | 4.5 GB | ≤16 GB | nvidia, apple, cpu, amd | Apache-2.0 | maintained |
| [potion-code-16M-v2 / blink-code-16M](#potion-code-16m-v2--blink-code-16m) | neural-model | 70 MB | ≤16 GB | cpu, nvidia, apple, browser, phone | MIT | active |
| [ripgrep](#ripgrep) | classical-method | 50 MB | ≤16 GB | cpu, apple | Unlicense / MIT dual | active |
| [Semble](#semble) | tool-app | 0.5 GB | ≤16 GB | cpu, apple, nvidia | MIT | active |
| [SFR-Embedding-Code (400M / 2B)](#sfr-embedding-code-400m--2b) | neural-model | 0.9 GB | ≤16 GB | nvidia, cpu, apple | CC-BY-NC-4.0 (non-commercial) | maintained |
| [Zoekt](#zoekt) | library | ? | ? | cpu | Apache-2.0 | active |
| [CodeT5+ 110M embedding](#codet5-110m-embedding) | neural-model | 0.25 GB | ≤16 GB | cpu, nvidia, apple | BSD-3-Clause | stale |
| [jina-embeddings-v2-base-code](#jina-embeddings-v2-base-code) | neural-model | 0.35 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | superseded |
| [UniXcoder](#unixcoder) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | stale |

## Entries

### CodeRankEmbed

**neural-model** · by Nomic AI · 137M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2024-11 · maintained

- **What it does:** A 137M bi-encoder trained for code retrieval with a query prefix, with a paired CodeRankLLM reranker and ONNX, int8 and GGUF community builds.
- **Good at:** Small, MIT-licensed, strong code-search embedder; the teacher used to distil MinishLab's potion-code static models.
- **Weak at:** Python-first training data; needs prefixed queries; ecosystem conversions are mostly community-made.
- **Research note (no link, unverified):** Moderately popular (150k monthly downloads), with several ONNX/GGUF community conversions; one Hub issue reports GPU memory not being released after use.
- **Links:** [Hugging Face](https://huggingface.co/nomic-ai/CodeRankEmbed)
- **Family** (as declared on Hugging Face): fine-tuned from [Snowflake/snowflake-arctic-embed-m-long](https://huggingface.co/Snowflake/snowflake-arctic-embed-m-long)
- **Popularity:** 85 Hugging Face likes · 148,822 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “CodeRankEmbed is a 137M bi-encoder supporting 8192 context length for code retrieval.” [source](https://huggingface.co/nomic-ai/CodeRankEmbed)

### CodeSage v2 (small / base / large)

**neural-model** · by Amazon (codesage) · ~130M / ~356M / ~1.3B params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-12 · maintained

- **What it does:** Contrastively trained code embedders across 9 languages in three sizes.
- **Good at:** Apache-2.0 sizes from small to large.
- **Weak at:** Little maintenance and low adoption (around 5k monthly downloads).
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/codesage/codesage-small-v2)
- **Popularity:** 5 Hugging Face likes · 865 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “CodeSage is a family of open code embedding models with an encoder architecture that supports a wide range of source code understanding tasks.” [source](https://huggingface.co/codesage/codesage-small-v2)

### ColGREP / NextPlaid

**tool-app** · by LightOn · 17M default model; 2.5 GB optional agent model params · needs about 3 GB of memory (estimate) · runs on cpu, apple, nvidia, amd · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** A single Rust binary for semantic code search that combines regex filters with late-interaction ranking, with an optional local 'agent mode' model that explores a repo like a sub-agent; backed by the NextPlaid multi-vector engine.
- **Good at:** Local semantic grep with regex plus meaning; auto-updating index; works in a terminal and for coding agents.
- **Weak at:** Linux release only ships CUDA encoder; AMD users must build ONNX Runtime themselves; first-time agent-mode download is 2.5 GB.
- **What people say:** A GitHub issue from an RX 7900 XTX user notes indexing runs on CPU while agent mode uses Vulkan, and that the maintainers welcomed a ROCm PR. An HN user cancelled a paid IDE AI add-on after testing it with Claude Code.
- **Links:** [Repo](https://github.com/lightonai/next-plaid)
- **Discussion:** [1](https://github.com/lightonai/next-plaid/issues/201) · [2](https://news.ycombinator.com/item?id=46990714)
- **Popularity:** 627 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48463236) · [2](https://news.ycombinator.com/item?id=47610177) · [3](https://news.ycombinator.com/item?id=47598199) · [4](https://news.ycombinator.com/item?id=48173521) · [5](https://news.ycombinator.com/item?id=50457507)

### cs (boyter)

**tool-app** · by community (Ben Boyter) · memory need unknown · runs on cpu, apple · licence: MIT · released 2022 · active

- **What it does:** A code-aware ranked search tool with an MCP server that does not build an index and ranks results with structural hints, described by its author in the Semble thread as a 'smarter grep'.
- **Good at:** No index, quick, works for agents.
- **Weak at:** Not semantic; no embeddings.
- **What people say:** The author compared approaches with Semble in the Show HN thread.
- **Links:** [Repo](https://github.com/boyter/cs)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48169874)
- **Popularity:** 1,080 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/boyter/cs/issues/35) · [2](https://github.com/boyter/cs/issues/23)

### jina-code-embeddings (0.5B / 1.5B)

**neural-model** · by Jina AI · 494M / 1.54B params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2025-08 · maintained

- **What it does:** Qwen-based code embedders with natural-language-to-code, code-to-code, code-to-NL and QA instruction tasks; GGUF builds are official.
- **Good at:** Multi-task code retrieval at 0.5B scale.
- **Weak at:** Non-commercial licence.
- **Research note (no link, unverified):** 36k monthly downloads for the 0.5B; GGUF conversions by third parties appeared.
- **Links:** [Hugging Face](https://huggingface.co/jinaai/jina-code-embeddings-0.5b)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-Coder-0.5B](https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B)
- **Popularity:** 20 Hugging Face likes · 31,674 recent downloads · licence on record: cc-by-nc-4.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model supports various types of code retrieval (text-to-code, code-to-code, code-to-text, code-to-completion) and technical question answering across 15+ programming languages.” [source](https://huggingface.co/jinaai/jina-code-embeddings-0.5b)

### LateOn-Code-edge / LateOn-Code

**neural-model** · by LightOn · 16.8M / 149M params · needs about 70 MB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Late-interaction (ColBERT-style, per-token vectors) code retrievers; the 17M edge model is the default in ColGREP.
- **Good at:** Fine-grained code-search with a model small enough to run on a laptop CPU.
- **Weak at:** Multi-vector indexes take more disk than single vectors.
- **What people say:** On HN a user who tested ColGREP reported a big improvement in speed and accuracy over their prior setup; the HF blog claims 15% fewer tokens in agent runs, which is a vendor claim.
- **Links:** [Hugging Face](https://huggingface.co/lightonai/LateOn-Code-edge) · [Home](https://huggingface.co/blog/lightonai/colgrep-lateon-code)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46990714)
- **Popularity:** 42 Hugging Face likes · 5,771 recent downloads · licence on record: apache-2.0

### nomic-embed-code

**neural-model** · by Nomic AI · 7.07B params · needs about 4.5 GB of memory (estimate) · runs on nvidia, apple, cpu, amd · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** A 7B code embedder released with official and community GGUF quantizations (about 4-5 GB at 4-bit).
- **Good at:** High-quality multi-language code search when you have 6-8 GB GPU or an Apple Silicon Mac.
- **Weak at:** Slow indexing relative to 100M-class models; bf16 is 14 GB.
- **Research note (no link, unverified):** 222k monthly downloads and many GGUF conversions (bartowski, mradermacher, LM Studio), showing it is run locally.
- **Links:** [Hugging Face](https://huggingface.co/nomic-ai/nomic-embed-code)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-Coder-7B-Instruct](../documents-text/table-question-answering-legacy.md#qwen25-coder-7b-instruct)
- **Popularity:** 124 Hugging Face likes · 206,611 recent downloads · licence on record: apache-2.0

### potion-code-16M-v2 / blink-code-16M

**neural-model** · by MinishLab · 16M params · needs about 70 MB of memory (estimate) · runs on cpu, nvidia, apple, browser, phone · licence: MIT · released 2026-07 · active

- **What it does:** Static code embedders built from a 62.5k-token code vocabulary; potion-code-16M-v2 was distilled from CodeRankEmbed and trained on CornStack, and blink-code-16M (Nov 2026) supersedes it at the same size.
- **Good at:** Millisecond-latency code search on CPU; the engine inside Semble.
- **Weak at:** No understanding of token order, so concept-level queries rely on the lexical half of the pipeline.
- **Research note (no link, unverified):** potion-code-16M-v2 has 124k monthly downloads. A Semble issue asks which repo searches benefit from Blink over Potion, showing users already compare them.
- **Links:** [Hugging Face](https://huggingface.co/minishlab/blink-code-16M)
- **Popularity:** 7 Hugging Face likes · 249 recent downloads · licence on record: mit

### ripgrep

**classical-method** · by community (BurntSushi) · needs about 50 MB of memory (estimate) · runs on cpu, apple · licence: Unlicense / MIT dual · released 2016 · active

- **What it does:** Fast regular-expression search over source trees, the tool that coding agents use by default.
- **Good at:** Exact and regex search with zero index; agents are heavily trained to use it.
- **Weak at:** No semantic understanding; large result dumps burn tokens.
- **What people say:** Show HN commenters note that models are so heavily tuned on grep that they distrust other search tools.
- **Links:** [Repo](https://github.com/BurntSushi/ripgrep)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48169874)
- **Popularity:** 70,693 GitHub stars · licence on record: Unlicense
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50720369) · [2](https://news.ycombinator.com/item?id=50651408) · [3](https://news.ycombinator.com/item?id=50583387) · [4](https://news.ycombinator.com/item?id=50575594) · [5](https://news.ycombinator.com/item?id=50536616) · [6](https://news.ycombinator.com/item?id=50496579)

### Semble

**tool-app** · by MinishLab · 16M (static model) params · needs about 0.5 GB of memory (estimate) · runs on cpu, apple, nvidia · licence: MIT · released 2026-04 · active

- **What it does:** A local code-search CLI and MCP server for coding agents that indexes a repo in about half a second on CPU and returns just the relevant snippets, installing integrations for Claude Code, Codex, OpenCode and others.
- **Good at:** Zero setup, no API key or GPU, repo index in under a second; installs skills and sub-agents for the common agents.
- **Weak at:** Models trained to prefer grep often ignore the tool or re-read results; savings counters have been reported inconsistent.
- **What people say:** The Show HN thread drew mixed views: commenters said agents are heavily trained on grep and distrust alternative tools, one found it made the agent worse in a small test, and others questioned the '98% fewer tokens than grep' framing. A GitHub issue from a Claude Code and OpenCode user says Sonnet respects the Semble instructions more than Opus or Haiku do.
- **Links:** [Repo](https://github.com/MinishLab/semble)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48169874) · [2](https://github.com/MinishLab/semble/issues/169)
- **Popularity:** 6,515 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/MinishLab/semble/pull/225) · [2](https://github.com/MinishLab/semble/pull/176) · [3](https://github.com/MinishLab/semble/pull/193)

### SFR-Embedding-Code (400M / 2B)

**neural-model** · by Salesforce · 434M / ~2B params · needs about 0.9 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2025-01 · maintained

- **What it does:** Code retrieval embedders from a major lab, 400M and 2B sizes.
- **Good at:** Strong code retrieval on benchmarks at 400M.
- **Weak at:** Non-commercial licence; low community uptake.
- **Research note (no link, unverified):** Low download counts (7k monthly); mostly cited on code-retrieval benchmarks.
- **Links:** [Hugging Face](https://huggingface.co/Salesforce/SFR-Embedding-Code-400M_R)
- **Popularity:** 36 Hugging Face likes · 7,031 recent downloads · licence on record: cc-by-nc-4.0

### Zoekt

**library** · by Sourcegraph (community) · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2016 · active

- **What it does:** A trigram-index code search engine that makes substring and regex search over large repo sets fast.
- **Good at:** Millisecond exact/regex search over huge monorepos.
- **Weak at:** Lexical only.
- **Research note (no link, unverified):** Actively developed (pushed the day of research).
- **Links:** [Repo](https://github.com/sourcegraph/zoekt)
- **Popularity:** 2,109 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Zoekt supports indexing and searching repositories on the command line.” [source](https://github.com/sourcegraph/zoekt)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48120357) · [2](https://news.ycombinator.com/item?id=47724432) · [3](https://github.com/sourcegraph/zoekt/pull/90)

### CodeT5+ 110M embedding

**neural-model** · by Salesforce · 110M params · needs about 0.25 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: BSD-3-Clause · released 2023-07 · stale

- **What it does:** A 256-dimension code and text embedding model derived from CodeT5+.
- **Good at:** Tiny dense code vectors with a permissive licence.
- **Weak at:** Old and surpassed by CodeRankEmbed.
- **Research note (no link, unverified):** 9k monthly downloads.
- **Links:** [Hugging Face](https://huggingface.co/Salesforce/codet5p-110m-embedding)
- **Popularity:** 69 Hugging Face likes · 9,447 recent downloads · licence on record: bsd-3-clause

### jina-embeddings-v2-base-code

**neural-model** · by Jina AI · 161M params · needs about 0.35 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023-11 · superseded

- **What it does:** An 8k-context, 30-language code embedder (code plus English text) with GGUF builds.
- **Good at:** Apache-2.0 code embedder with long context for whole-file embedding.
- **Weak at:** Old; behind CodeRankEmbed and the code-trained general models.
- **Research note (no link, unverified):** 105k monthly downloads; still used because of the permissive licence.
- **Links:** [Hugging Face](https://huggingface.co/jinaai/jina-embeddings-v2-base-code)
- **Popularity:** 150 Hugging Face likes · 103,590 recent downloads · licence on record: apache-2.0

### UniXcoder

**neural-model** · by Microsoft · 125M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2022-03 · stale

- **What it does:** A unified pre-trained encoder for code understanding and search that many code-clone and vulnerability-detection projects fine-tune.
- **Good at:** Reliable backbone for fine-tuned code classifiers and clone detection.
- **Weak at:** Zero-shot embeddings are weaker than purpose-trained retrievers.
- **Research note (no link, unverified):** 200k monthly downloads, largely from classification fine-tunes in research and competitions.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/unixcoder-base)
- **Popularity:** 70 Hugging Face likes · 218,795 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “UniXcoder is a unified cross-modal pre-trained model that leverages multimodal data (i.e. code comment and AST) to pretrain code representation.” [source](https://huggingface.co/microsoft/unixcoder-base)

## Where to watch

- CoIR and CodeSearchNet benchmarks
- github.com/MinishLab/semble and lightonai/next-plaid
- nomic-ai, jinaai, Salesforce on Hugging Face
- HN Show HN 'code search for agents' posts
