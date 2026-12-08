# Model-free speculative decoding (n-gram drafting)

*Family: [How people use them (app-level categories)](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-02*

Speeds up an LLM by guessing the next few tokens from text already seen (the prompt, earlier output, a cache or suffix tree) and letting the main model verify them in one pass, with no separate draft model.

**Uses:** Faster code rewriting and edits; Summarisation and document QA that quote the input; Agent loops that repeat tool output; Small-GPU and iGPU inference where memory bandwidth is the limit

## State of play

The original idea is Prompt Lookup Decoding, which matches recent tokens against the prompt. llama.cpp now ships several draftless modes behind --spec-type: ngram-simple, ngram-map-k, an experimental ngram-map-k4v, ngram-mod (about 16 MB rolling hash shared across slots) and ngram-cache, and they can be stacked with a comma list, including with draft-mtp. vLLM and SGLang each have an n-gram mode (SGLang is CUDA only), and Arctic Inference adds Suffix Decoding for agent workloads. Research variants include Lookahead Decoding, REST and Token Recycling. Gains only appear when output repeats earlier context, so JSON-escaped tool calls, novel prose and heavy reasoning give little; tuning draft length per workload matters. MTP heads and DFlash-type drafters are not model-free but are the competing options in the same flag.

## What's still missing

No simple model-free method that handles JSON-escaped or tokenizer-shifted repeats (the case where ngram-mod collapses); MLX-LM and Ollama expose no n-gram mode that I could confirm; Hugging Face transformers' built-in prompt lookup has moved to custom_generate. SAM-Decoding appears in Spec-Bench but I did not open it.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [EAGLE-3 speculators (RedHatAI)](#eagle-3-speculators-redhatai) | neural-model | 2 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [llama.cpp ngram-cache and llama-lookup (static ngram cache)](#llamacpp-ngram-cache-and-llama-lookup-static-ngram-cache) | classical-method | 50 MB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [llama.cpp ngram-map-k and ngram-map-k4v](#llamacpp-ngram-map-k-and-ngram-map-k4v) | classical-method | <1 MB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [llama.cpp ngram-mod](#llamacpp-ngram-mod) | classical-method | 20 MB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [llama.cpp ngram-simple](#llamacpp-ngram-simple) | classical-method | <1 MB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [NVIDIA Qwen3.5 small draft models (0.8B, 4B)](#nvidia-qwen35-small-draft-models-08b-4b) | neural-model | 2 GB | ≤16 GB | nvidia | NVIDIA Open Model Agreement (base models Apache-2.0) | active |
| [Prompt Lookup Decoding (PLD)](#prompt-lookup-decoding-pld) | classical-method | <1 MB | ≤16 GB | cpu, nvidia, amd, apple | not stated on the repo page I read (check LICENSE) | maintained |
| [SGLang NGRAM speculative decoding](#sglang-ngram-speculative-decoding) | library | <1 MB | ≤16 GB | nvidia | Apache-2.0 (per project; not re-read this pass) | active |
| [Small draft models (llama.cpp --model-draft style)](#small-draft-models-llamacpp---model-draft-style) | neural-model | 1 GB | ≤16 GB | nvidia, amd, apple, cpu | mostly Apache-2.0 (alamios 0.5B drafts) | maintained |
| [Suffix Decoding (Arctic Inference)](#suffix-decoding-arctic-inference) | classical-method | 0.1 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [vLLM n-gram speculation](#vllm-n-gram-speculation) | library | <1 MB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Lookahead Decoding](#lookahead-decoding) | classical-method | <1 MB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [REST (retrieval-based speculative decoding)](#rest-retrieval-based-speculative-decoding) | classical-method | 0.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [Token Recycling](#token-recycling) | classical-method | 2 MB | ≤16 GB | nvidia | not stated on the repo page I read | stale |

## Entries

### EAGLE-3 speculators (RedHatAI)

**neural-model** · by Red Hat · ~1B head params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** Trained EAGLE-3 draft heads (Qwen3-8B, gpt-oss-20b, Gemma 4 26B-A4B and 31B) served through vLLM or SGLang with method eagle3.
- **Good at:** Higher accept rate than n-gram on chat workloads.
- **Weak at:** vLLM/SGLang only; heads are trained with thinking off on chat data.
- **Research note (no link, unverified):** No forum thread read this pass; listing and model card only.
- **Links:** [Hugging Face](https://huggingface.co/RedHatAI/Qwen3-8B-speculator.eagle3)
- **Popularity:** 29 Hugging Face likes · 50,248 recent downloads · licence on record: apache-2.0

### llama.cpp ngram-cache and llama-lookup (static ngram cache)

**classical-method** · by ggml-org (llama.cpp) · needs about 50 MB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024 · maintained

- **What it does:** Keeps statistics on short n-grams and drafts from their probabilities, can load external statistics from files, and the lookup examples demonstrate Prompt Lookup Decoding with ngram_min, ngram_max and n_draft.
- **Good at:** Static caches built from a corpus can help repetitive domains.
- **Weak at:** Cache misses from tokenization differences were reported and a normalisation fix was proposed.
- **What people say:** The original discussion proposing the cache API was a design thread with no measured results in it.
- **Links:** [Home](https://github.com/ggml-org/llama.cpp/tree/master/examples/lookup)
- **Discussion:** [1](https://github.com/ggml-org/llama.cpp/discussions/4235)
- **Popularity:** 137,067 GitHub stars · licence on record: MIT

### llama.cpp ngram-map-k and ngram-map-k4v

**classical-method** · by ggml-org (llama.cpp) · needs about <1 MB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2026 · active

- **What it does:** ngram-map-k drafts the tokens that follow a key n-gram once it has repeated enough times; ngram-map-k4v (experimental) keeps up to four continuations per key and drafts only the clearly most frequent one, meant for long repetitions.
- **Good at:** Inputs with long repeated structure.
- **Weak at:** k4v is experimental; benefits depend on repetition.
- **Research note (no link, unverified):** No practitioner reports read beyond the docs.
- **Links:** [Home](https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md)
- **Popularity:** 137,067 GitHub stars · licence on record: MIT

### llama.cpp ngram-mod

**classical-method** · by ggml-org (llama.cpp) · n/a (about 16 MB hash) params · needs about 20 MB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2026 · active

- **What it does:** Hashes rolling n-token windows to the next token in about 16 MB of constant memory with variable-length drafts; one pool is shared across server slots; --spec-default enables it.
- **Good at:** Repeated text or code, reasoning models that restate their thinking, summarisation; a user called it the winner on iGPUs because drafts come from the prompt and add no memory bandwidth.
- **Weak at:** Small n is discouraged and MoE models need long drafts; acceptance collapsed inside JSON-wrapped agent tool calls because escaping breaks literal n-gram matches; acceptance drops toward half under heavy reasoning.
- **What people say:** On a Ryzen AI Max+ 395 a user combined draft-mtp with ngram-mod for the best throughput and found draft depth above 12 hurt code; another on a Strix Halo found acceptance often under half on reasoning workloads; a Mac Studio user reported ngram-mod failing inside JSON agent calls while draft-mtp predicted straight through.
- **Links:** [Repo](https://github.com/ggml-org/llama.cpp) · [Home](https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md)
- **Discussion:** [1](https://github.com/ggml-org/llama.cpp/discussions/27154) · [2](https://github.com/ggml-org/llama.cpp/discussions/33209)
- **Popularity:** 137,067 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50582827) · [2](https://news.ycombinator.com/item?id=49753613)

### llama.cpp ngram-simple

**classical-method** · by ggml-org (llama.cpp) · needs about <1 MB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2026 · active

- **What it does:** Finds the most recent earlier match of the current n-gram and drafts the tokens that followed it; flags --spec-ngram-simple-size-n, -size-m and -min-hits.
- **Good at:** Least overhead; suited to rewriting source code.
- **Weak at:** Only helps when output repeats earlier context.
- **What people say:** Documented as the simplest option; users tune draft length per workload.
- **Links:** [Repo](https://github.com/ggml-org/llama.cpp) · [Home](https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md)
- **Discussion:** [1](https://github.com/ggml-org/llama.cpp/discussions/12072)
- **Popularity:** 137,067 GitHub stars · licence on record: MIT

### NVIDIA Qwen3.5 small draft models (0.8B, 4B)

**neural-model** · by NVIDIA · 0.8B / 4.2B params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: NVIDIA Open Model Agreement (base models Apache-2.0) · released 2026-11 · active

- **What it does:** Full small language models trained as external drafts for Qwen3.8-27B (also a Llama-3.2-1B one); GGUF builds exist; the 27B target itself is at the edge of 16 GB quantized.
- **Good at:** Card says it beats the built-in MTP head on its own benchmark.
- **Weak at:** Tested on Blackwell with vLLM; target is too large for many 16 GB cards.
- **Research note (no link, unverified):** No forum thread read this pass; listing and model card only.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Qwen3.5-4B-Qwen3.8-27B-Draft)
- **Family** (as declared on Hugging Face): fine-tuned from [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Popularity:** 97 Hugging Face likes · 3,566 recent downloads · licence on record: other

### Prompt Lookup Decoding (PLD)

**classical-method** · by community (Apoorv Saxena) · needs about <1 MB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: not stated on the repo page I read (check LICENSE) · released 2023-11 · maintained

- **What it does:** Original string-matching variant: find the last few generated tokens earlier in the prompt and propose the tokens that followed them, which the target model verifies so output is unchanged; integrated into vLLM and Hugging Face transformers.
- **Good at:** Input-grounded tasks such as summarisation, document QA, multi-turn chat and code editing.
- **Weak at:** Little gain on roleplay or first-turn chat with short prompts; the author tested greedy decoding only.
- **What people say:** A llama.cpp thread notes Hugging Face's built-in prompt-lookup support was later dropped from the latest Transformers release in favour of custom_generate methods.
- **Links:** [Repo](https://github.com/apoorvumang/prompt-lookup-decoding)
- **Discussion:** [1](https://github.com/ggml-org/llama.cpp/discussions/4235)
- **Popularity:** 625 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40110696) · [2](https://github.com/apoorvumang/prompt-lookup-decoding/issues/5)

### SGLang NGRAM speculative decoding

**library** · by SGLang project · n/a (trie cache up to 10M entries by default) params · needs about <1 MB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (per project; not re-read this pass) · released 2025 · active

- **What it does:** Builds an ngram cache from previously generated tokens, proposes drafts from it and verifies them with the target model; BFS (recency) or PROB (frequency) match types.
- **Good at:** No draft model to load.
- **Weak at:** CUDA only; no data-parallel attention; disables the overlap scheduler and mixed chunked prefill.
- **Links:** [Home](https://docs.sglang.io/advanced_features/speculative_decoding.html)

### Small draft models (llama.cpp --model-draft style)

**neural-model** · by community · 0.5B-1.5B params · needs about 1 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: mostly Apache-2.0 (alamios 0.5B drafts) · released 2025-01 · maintained

- **What it does:** Classic speculative decoding: a tiny same-tokenizer model drafts tokens that the big model verifies; community-trained 0.5B drafts exist for Mistral-Small-3.1, QwQ and DeepSeek-R1 distills.
- **Good at:** Real speedup when drafts and target share a tokenizer and domain.
- **Weak at:** Costs extra VRAM and a mismatched draft slows things; model-free n-gram needs none.
- **What people say:** One desktop-GPU user reports that larger models with speculative decoding run far slower than small models on their own. Others expect a small draft model to add a meaningful speedup, but give no measured results.
- **Links:** [Hugging Face](https://huggingface.co/alamios/Mistral-Small-3.1-DRAFT-0.5B)
- **Family** (as declared on Hugging Face): fine-tuned from [alamios/Qwenstral-Small-3.1-0.5B](https://huggingface.co/alamios/Qwenstral-Small-3.1-0.5B)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43385747) · [2](https://news.ycombinator.com/item?id=44655383)
- **Popularity:** 28 Hugging Face likes · 751 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42627384)

### Suffix Decoding (Arctic Inference)

**classical-method** · by Snowflake AI Research · n/a (suffix trees over prompts and prior outputs) params · needs about 0.1 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-11 · active

- **What it does:** Caches token sequences from prompts and earlier outputs in suffix trees and adaptively speculates more or fewer tokens by acceptance likelihood; targets agentic workloads like SWE tasks and text-to-SQL; ships as a vLLM plugin.
- **Good at:** Repetitive multi-agent and self-refinement loops.
- **Weak at:** Server-side vLLM plugin, not for llama.cpp desktops.
- **What people say:** Arctic Inference, the plugin behind this method, drew a report of worker processes being killed when used with vLLM tensor parallelism across four GPUs.
- **Links:** [Repo](https://github.com/snowflakedb/ArcticInference) · [Paper](https://arxiv.org/abs/2411.04975)
- **Discussion:** [1](https://github.com/snowflakedb/ArcticInference/issues/37)
- **Popularity:** 508 GitHub stars · licence on record: Apache-2.0

### vLLM n-gram speculation

**library** · by vLLM project · needs about <1 MB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024 · active

- **What it does:** n-gram speculative decoding mode in vLLM alongside suffix, EAGLE and DFlash methods.
- **Good at:** Free speed-up for server workloads that repeat context.
- **Weak at:** I could not open the vLLM n-gram docs page (rate limited), so configuration details are unverified here.
- **Research note (no link, unverified):** Not covered in a practitioner thread read this pass.
- **Links:** [Repo](https://github.com/vllm-project/vllm)
- **Popularity:** 98,121 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44023533)

### Lookahead Decoding

**classical-method** · by UCSD Hao AI Lab · needs about <1 MB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-02 · stale

- **What it does:** Uses Jacobi iteration to collect n-grams from the model's own parallel guesses into a pool and verifies candidates in the same forward pass, needing no draft model or datastore.
- **Good at:** Reduces latency with no extra model on a single GPU.
- **Weak at:** Only LLaMA is supported per the README; 30 commits and 32 open issues.
- **Research note (no link, unverified):** Seen as research code; the mainstream engines moved to simpler n-gram and suffix variants.
- **Links:** [Repo](https://github.com/hao-ai-lab/LookaheadDecoding)
- **Popularity:** 1,345 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39711859) · [2](https://news.ycombinator.com/item?id=38660472) · [3](https://news.ycombinator.com/item?id=38477292) · [4](https://github.com/hao-ai-lab/LookaheadDecoding/issues/14) · [5](https://github.com/hao-ai-lab/LookaheadDecoding/issues/44) · [6](https://github.com/hao-ai-lab/LookaheadDecoding/issues/33)

### REST (retrieval-based speculative decoding)

**classical-method** · by Princeton and collaborators · n/a (datastore about 465 MB for ShareGPT, about 924 MB for The Stack Python, up to 27 GB) params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023-11 · stale

- **What it does:** Retrieves draft tokens from a prebuilt text datastore by matching the current context, with no extra training.
- **Good at:** Domain datastores for repeated language such as code.
- **Weak at:** Needs a datastore on disk or RAM; small repo with 15 issues.
- **Research note (no link, unverified):** NAACL 2024 paper; listed in Spec-Bench next to PLD and Lookahead.
- **Links:** [Repo](https://github.com/FasterDecoding/REST)
- **Popularity:** 221 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “REST is a retrieval-based speculative decoding method designed to boost generation speed of LLMs.” [source](https://github.com/FasterDecoding/REST)
- **Discussions that name it:** [1](https://github.com/FasterDecoding/REST/issues/12) · [2](https://github.com/FasterDecoding/REST/issues/19)

### Token Recycling

**classical-method** · by academic (Luowaterbi) · n/a (adjacency matrix under 2 MB) params · needs about 2 MB of memory (estimate) · runs on nvidia · licence: not stated on the repo page I read · released 2024 · stale

- **What it does:** Stores candidate tokens from earlier decoding steps in an adjacency matrix and builds a draft tree by breadth-first search, training-free and with no draft model or datastore.
- **Good at:** Tiny memory footprint.
- **Weak at:** Research code with 5 commits adapted to Vicuna 1.3; integration with vLLM and SGLang still on the to-do list.
- **Research note (no link, unverified):** ACL 2025 oral; no practitioner thread.
- **Links:** [Repo](https://github.com/Luowaterbi/TokenRecycling)
- **Popularity:** 30 GitHub stars

## Where to watch

- github.com/ggml-org/llama.cpp docs/speculative.md and the open ngram PRs
- github.com/snowflakedb/ArcticInference
- github.com/hemingkx/Spec-Bench (lists PLD, Lookahead, REST, SAM-Decoding)
- r/LocalLLaMA speculative decoding threads
- vLLM and SGLang release notes
