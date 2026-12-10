# Ollama library

*Family: [Ecosystems, hubs & catalogs](README.md) · 29 entries · maturity: mature · researched 2026-12-02*

A curated registry of ready-to-run packaged models for the Ollama runtime, pulled with one command and served over a local REST and OpenAI-compatible API.

**Uses:** One-command local chat, embedding and vision models; Embedding backends for RAG and agent memory; Local tool-calling models for agents; Typed decision and routing models

## State of play

The library page lists 273 model families on 2026-12-02. By pulls the leaders are still Llama 3.1 (121.6 million), nomic-embed-text (99.9 million), DeepSeek-R1 (95.6 million), Llama 3.2 and Qwen2.5, with Gemma 4 (30 million) and Qwen3.5 (28 million) as the newest big entries. Small specialists are well represented: embedding families (nomic-embed-text, mxbai-embed-large, bge-m3, all-minilm, qwen3-embedding, embeddinggemma-2), OCR (glm-ocr at 9.6 million pulls, deepseek-ocr), translategemma, medgemma, functiongemma at 270M, reader-lm, nuextract, guard models, plus a new 'decision' capability tag for models that return calibrated answers instead of text (laya, d1, d3, strands-decider, nimble, tev1, kev, pplx-decider, clef). Many new entries are 'cloud' only (GLM, Kimi, MiniMax, DeepSeek V4, Muse Spark Open), which are out of scope here, and Ollama v0.40.19 is current (2026-11-26). Critics say Ollama's names can mislead (the deepseek-r1 default tag is a small distilled model), its template handling and registry packaging lag upstream, storage is in hashed blobs that other tools cannot reuse and cloud models blur the local-only promise; fans say it remains the easiest way to get a working model. You can also pull any Hub GGUF with ollama run hf.co/&lt;user>/&lt;repo>:&lt;quant>.

## What's still missing

The registry has no filter for 'fits 16 GB', packaging lags upstream for new architectures, and the visible 'updated' dates on cards are relative strings, so true release dates have to be taken from the Hub.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [all-minilm](#all-minilm) | neural-model | 50 MB | ≤16 GB | cpu, nvidia, apple, browser, phone | Apache-2.0 | maintained |
| [bge-m3](#bge-m3) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [bonsai-2 (ternary vision models)](#bonsai-2-ternary-vision-models) | neural-model | 0.9 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [d1 and d1-omni (Liquid AI decision models)](#d1-and-d1-omni-liquid-ai-decision-models) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, phone | LFM Open License v1 | active |
| [d3 (vLLM Semantic Router decision models)](#d3-vllm-semantic-router-decision-models) | neural-model | 3.6 GB | ≤16 GB | apple, nvidia, cpu | Apache-2.0 | active |
| [deepseek-ocr](#deepseek-ocr) | neural-model | 6.7 GB | ≤16 GB | nvidia, apple, cpu | MIT | maintained |
| [embeddinggemma-2](#embeddinggemma-2) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple, browser, phone | Apache-2.0 | active |
| [functiongemma](#functiongemma) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | Gemma terms | active |
| [gemma4 (E2B, E4B)](#gemma4-e2b-e4b) | neural-model | 5.2 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | active |
| [glm-ocr](#glm-ocr) | neural-model | 1.8 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | active |
| [gpt-oss (20B)](#gpt-oss-20b) | neural-model | 14 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [granite-embedding 30M](#granite-embedding-30m) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Laya (decision model)](#laya-decision-model) | neural-model | 0.85 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [LFM3 family (1.7B, VL-2B, Audio-2B, Omni-2B)](#lfm3-family-17b-vl-2b-audio-2b-omni-2b) | neural-model | 1.7 GB | ≤16 GB | cpu, nvidia, apple, phone | LFM Open License v1 | active |
| [llama-guard3](#llama-guard3) | neural-model | 1.6 GB | ≤16 GB | cpu, nvidia, apple | Llama 3.2 community licence (gated on the Hub) | maintained |
| [medgemma (4B)](#medgemma-4b) | neural-model | 3.3 GB | ≤16 GB | cpu, nvidia, apple | Health AI Developer Foundations terms (gated) | maintained |
| [mxbai-embed-large](#mxbai-embed-large) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [nomic-embed-text](#nomic-embed-text) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | maintained |
| [nuextract](#nuextract) | neural-model | 2.2 GB | ≤16 GB | cpu, nvidia, apple | MIT (NuExtract-tiny); check the card per size | maintained |
| [Ollama (runtime and registry)](#ollama-runtime-and-registry) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT (source); free app; paid cloud tiers excluded here | active |
| [Ollama hf.co direct pull](#ollama-hfco-direct-pull) | tool-app | ? | ? | cpu, nvidia, amd, apple | Per model | active |
| [qwen3-embedding](#qwen3-embedding) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [qwen3.5 small sizes (0.8B-9B)](#qwen35-small-sizes-08b-9b) | neural-model | 1.3 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | Apache-2.0 | active |
| [Qwen3.6 (35B-A3B)](#qwen36-35b-a3b) | neural-model | 26.6 GB | 32 GB class | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [strands-decider](#strands-decider) | neural-model | 2 GB | ≤16 GB | apple | Apache-2.0 | active |
| [translategemma](#translategemma) | neural-model | 3.3 GB | ≤16 GB | cpu, nvidia, apple | Gemma terms (gated on the Hub) | active |
| [moondream (v2)](#moondream-v2) | neural-model | 1.7 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | stale |
| [reader-lm](#reader-lm) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-4.0 (non-commercial) | superseded |
| [smollm2 (135M, 360M, 1.7B)](#smollm2-135m-360m-17b) | neural-model | 0.27 GB | ≤16 GB | cpu, phone, browser, mcu | Apache-2.0 | superseded |

## Entries

### all-minilm

**neural-model** · by sentence-transformers · 22M and 33M params · needs about 50 MB of memory (estimate) · runs on cpu, nvidia, apple, browser, phone · licence: Apache-2.0 · released 2022-03 · maintained

- **What it does:** The smallest embedding packages in the registry (22M and 33M).
- **Good at:** Instant embeddings on any machine; about 4 million pulls.
- **Weak at:** English, short context.
- **What people say:** Practitioners mostly mention all-MiniLM-L6-v2 as a tiny default embedder for local retrieval, for example paired with BM25 in a local ADR search CLI via Transformers.js, and as small enough for mobile/edge at about 91 MB (45 MB quantized). One user reports it stays close to a much larger bge model on a banking intent classification task, while others note its 512-token window forces chunking and that gte-small scores higher on MTEB.
- **Links:** [Hugging Face](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) · [Home](https://ollama.com/library/all-minilm)
- **Family** (as declared on Hugging Face): quantized from [nreimers/MiniLM-L6-H384-uncased](https://huggingface.co/nreimers/MiniLM-L6-H384-uncased); others here built on it: [Xenova all-MiniLM-L6-v2 (ONNX)](../ecosystems-hubs-catalogs/browser-runtimes-webllm-transformers-js-litert-lm.md#xenova-all-minilm-l6-v2-onnx)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50487241) · [2](https://news.ycombinator.com/item?id=49886037) · [3](https://news.ycombinator.com/item?id=49833068) · [4](https://news.ycombinator.com/item?id=49739903) · [5](https://news.ycombinator.com/item?id=48812082)
- **Popularity:** 5,856 Hugging Face likes · 156,551,592 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This is a sentence-transformers model: It maps sentences & paragraphs to a 384 dimensional dense vector space and can be used for tasks like clustering or semantic search.” [source](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Our model is intended to be used as a sentence and short paragraph encoder.” “The sentence vector may be used for information retrieval, clustering or sentence similarity tasks.” [source](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “By default, input text longer than 256 word pieces is truncated.” [source](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)

### bge-m3

**neural-model** · by BAAI · 567M params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-01 · maintained

- **What it does:** A multilingual, multi-function (dense, sparse, multi-vector) embedder with 8K context; the Ollama package is 1.2 GB.
- **Good at:** Cross-lingual search and long documents; about 9 million pulls and 38 million Hub downloads.
- **Weak at:** Larger than MiniLM-class; the Ollama tag exposes only the dense vector.
- **What people say:** Practitioners mention bge-m3 mainly as a go-to open embedder for dense retrieval, often paired with BM25 in hybrid search, and as the 1024-dim local embedder served through Ollama in memory and RAG tools. One commenter found another model "junk compared to BGE M3" on their retrieval tasks, and its 8,192-token input window and multilingual coverage come up, including a smaller multilingual model distilled from it.
- **Links:** [Hugging Face](https://huggingface.co/BAAI/bge-m3) · [Home](https://ollama.com/library/bge-m3)
- **Family** (as declared on Hugging Face): others here built on it: [Vietnamese_Embedding_v2](../retrieval-embeddings/language-specific-retrieval-models.md#vietnamese_embedding_v2), [Llama-Karmx-Indic-Embedding-bge-m3](../retrieval-embeddings/language-specific-retrieval-models.md#llama-karmx-indic-embedding-bge-m3), [KURE-v1](../retrieval-embeddings/language-specific-retrieval-models.md#kure-v1)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47204524) · [2](https://news.ycombinator.com/item?id=47078119) · [3](https://news.ycombinator.com/item?id=46083076) · [4](https://news.ycombinator.com/item?id=49740582) · [5](https://news.ycombinator.com/item?id=48875295)
- **Popularity:** 3,658 Hugging Face likes · 37,635,195 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Multi-Functionality: It can simultaneously perform the three common retrieval functionalities of embedding model: dense retrieval, multi-vector retrieval, and sparse retrieval.” “Multi-Granularity: It is able to process inputs of different granularities, spanning from short sentences to long documents of up to 8192 tokens.” [source](https://huggingface.co/BAAI/bge-m3)

### bonsai-2 (ternary vision models)

**neural-model** · by Prism ML · 2B, 4B, 9B, 27B (ternary) params · needs about 0.9 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** Vision-capable thinking and tool-calling models in ternary weights: 2B is 911 MB, 4B 1.6 GB, default 3.2 GB and 27B 8.3 GB on Ollama, all with 256K context.
- **Good at:** A 27B-class model in 8.3 GB; about half the size of standard 4-bit builds.
- **Weak at:** Vendor-reported quality; some low-bit kernels are in a fork.
- **What people say:** Users running the 27B Ternary Bonsai 2.5 on a 24GB Mac mini report roughly 22-25 tokens/s with the Q2 GGUF, rising to about 49 tokens/s with speculative decoding, and 128k context fits in memory, making it plausible for agentic or batch coding. One says it is the first local model that lets them skip a cheap hosted model like Haiku for tasks in that scope. Others are more cautious: Bonsai 2 was judged worse than Qwen 27B Q4 in agentic coding, 2.5 is seen as a very good Q2-style quant trading some quality for speed, and one user's long-task test improved on time but not on steps passed.
- **Links:** [Hugging Face](https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf) · [Home](https://ollama.com/library/bonsai-2)
- **Family** (as declared on Hugging Face): quantized from [Qwen3.5 small family (0.8B, 2B, 4B, 9B) and Qwen3-4B-Instruct-2507](../agents-safety/tool-function-calling-small-llms.md#qwen35-small-family-08b-2b-4b-9b-and-qwen3-4b-instruct-2507)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50736824) · [2](https://news.ycombinator.com/item?id=50718343) · [3](https://news.ycombinator.com/item?id=50636582) · [4](https://news.ycombinator.com/item?id=50635106) · [5](https://news.ycombinator.com/item?id=50634916) · [6](https://news.ycombinator.com/item?id=50634870)
- **Popularity:** 232 Hugging Face likes · 2,215,004 recent downloads · licence on record: apache-2.0

### d1 and d1-omni (Liquid AI decision models)

**neural-model** · by Liquid AI · 3B (d1) and 600M (d1-omni) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: LFM Open License v1 · released 2026-10 · active

- **What it does:** Decision models built on LFM2.5-VL-3B (d1, 3.7 GB) and a 600M multimodal audio-capable variant (d1-omni) that return calibrated probabilities for typed questions.
- **Good at:** Small multimodal decisions on-device.
- **Weak at:** LFM Open License has usage conditions; not a chat model.
- **Research note (no link, unverified):** About 104 thousand and 89 thousand Ollama pulls.
- **Links:** [Home](https://ollama.com/library/d1)

### d3 (vLLM Semantic Router decision models)

**neural-model** · by vLLM Semantic Router · 2B, 4B, 9B, 27B params · needs about 3.6 GB of memory (estimate) · runs on apple, nvidia, cpu · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Decision models that take text, JSON state or a still image plus typed questions and return scores for choices, yes/no and rating scales, used to route support tickets and triage documents; d3:2b needs about 3.6 GB and the 4B default about 5.6 GB on Apple silicon.
- **Good at:** Tiny-to-mid sizes that sit in front of an agent as a router or judge.
- **Weak at:** Quality figures are the publisher's own index and are not repeated here; larger sizes (27B at 28.6 GB) exceed 16 GB.
- **Research note (no link, unverified):** Ollama shows about 156 thousand pulls and a d3-ultra repo (26B) is on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/vllm-sr/d3-ultra) · [Home](https://ollama.com/library/d3)
- **Popularity:** 73 Hugging Face likes · 2,691 recent downloads · licence on record: apache-2.0

### deepseek-ocr

**neural-model** · by DeepSeek · 3.3B params · needs about 6.7 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2025-10 · maintained

- **What it does:** A vision-language OCR model that compresses page images into few tokens; the Ollama package is 6.7 GB.
- **Good at:** Token-efficient OCR with grounding prompts.
- **Weak at:** Sensitive to exact prompt punctuation and newlines according to its Ollama page; superseded by DeepSeek-OCR-2 (2026-01).
- **What people say:** Practitioners mostly mention DeepSeek-OCR as one option among open OCR models. One commenter who tested many models found it performed significantly worse than Datalab Chandra and GLM OCR, which they rated more accurate or faster and cheaper. Others see its token-compressing approach as promising for cutting long-context costs, and note that newer models are being fine-tuned from it.
- **Links:** [Hugging Face](https://huggingface.co/deepseek-ai/DeepSeek-OCR) · [Home](https://ollama.com/library/deepseek-ocr)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49421088) · [2](https://news.ycombinator.com/item?id=50233587) · [3](https://news.ycombinator.com/item?id=50726010)
- **Popularity:** 3,348 Hugging Face likes · 1,901,935 recent downloads · licence on record: mit

### embeddinggemma-2

**neural-model** · by Google DeepMind · 270M-740M (multimodal) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple, browser, phone · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** A multimodal embedder that maps text, code, images, video and audio into one 768-dimension space; Ollama has 270M (378 MB), 440M, 570M (990 MB) and 740M (1.3 GB, text plus image) packages, and Transformers.js ONNX and LiteRT-LM builds exist.
- **Good at:** Smallest sizes run on a phone; one embedding space for mixed media; Matryoshka-style sizes.
- **Weak at:** Newer, so fewer retrieval comparisons by independent users; larger variants need more memory for the audio and vision towers.
- **What people say:** Practitioners are enthusiastic: one says it has been "absolutely blowing my mind," another says people aren't paying enough attention to it, and commenters see it as part of Google's push into multimedia with audio and image support. One builder embedded all of Hacker News with it on a laptop's integrated GPU, then ran int8 queries on the CPU. It is a multimodal embedding model rather than a decision model, so for few-shot classification one commenter would rather use a small audio-capable LLM, though a traditional classifier trained on its embeddings works well.
- **Links:** [Hugging Face](https://huggingface.co/google/embeddinggemma-2) · [Home](https://ollama.com/library/embeddinggemma-2)
- **Family** (as declared on Hugging Face): others here built on it: [Smaug-AI-Image-Detector](../security-ops/image-and-video-deepfake-detection.md#smaug-ai-image-detector), [MediaPipe Universal Embedder and Semantic Retriever (EmbeddingGemma 2)](../ecosystems-hubs-catalogs/mediapipe-task-bundles.md#mediapipe-universal-embedder-and-semantic-retriever-embeddinggemma-2), [egemma-pii-secrets](../security-ops/secret-detection-in-code-and-logs.md#egemma-pii-secrets), [EmbeddingGemma Multimodal JEV (Indic)](../retrieval-embeddings/language-specific-retrieval-models.md#embeddinggemma-multimodal-jev-indic)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50199218) · [2](https://news.ycombinator.com/item?id=50071960) · [3](https://news.ycombinator.com/item?id=50480483) · [4](https://news.ycombinator.com/item?id=50290768) · [5](https://news.ycombinator.com/item?id=50135748) · [6](https://news.ycombinator.com/item?id=50080176)
- **Popularity:** 3,283 Hugging Face likes · 448,535 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “EmbeddingGemma 2 is an open multimodal embedding model built by Google DeepMind which maps text (incl. code), images, video, and audio inputs—and combinations thereof—into a single, unified 768-dimensional vector space.” “The model has 740M total parameters, combining a 270M parameter text model with modular vision (170M) and audio (300M) encoders.” “Flexible footprint: Combines a 270M parameter text backbone (130M transformer \+ 140M embedder) with selectively loadable vision (170M) and audio (300M) encoders, allowing developers to load only the modalities required for their use case.” [source](https://huggingface.co/google/embeddinggemma-2)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Designed to run on consumer hardware such as mobile devices and laptops, EmbeddingGemma 2 delivers low-latency semantic representations for on-device applications, like search, retrieval-augmented generation (RAG), classification, and clustering.” [source](https://huggingface.co/google/embeddinggemma-2)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “In float16 the model returns NaN or silently degraded embeddings rather than raising an error, so the failure is easy to miss.” [source](https://huggingface.co/google/embeddinggemma-2)

### functiongemma

**neural-model** · by Google · 270M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: Gemma terms · released 2025-12 · active

- **What it does:** A Gemma 3 270M variant fine-tuned for function calling in single-turn scenarios; 301 MB on Ollama.
- **Good at:** A tool-call router small enough for a phone or Raspberry Pi; designed to be fine-tuned on your own tool set.
- **Weak at:** Not a chat model; the card says it needs task-specific fine-tuning for best accuracy; Gemma licence terms apply.
- **What people say:** Commenters see FunctionGemma as a tiny, fast model that is meant to be fine-tuned for a specific tool set. One person's fine-tune reached good tool-call accuracy on a Runescape database interface and beat the other small models they tried. Without fine-tuning, others found it unreliable, too error-prone for a terminal assistant, and worse than Liquid's LFM2.5 230M. It is also listed among the very small, very limited models whose usefulness depends on the use case.
- **Links:** [Hugging Face](https://huggingface.co/google/functiongemma-270m-it) · [Home](https://ollama.com/library/functiongemma)
- **Family** (as declared on Hugging Face): others here built on it: [Home LLM (Home-FunctionGemma-270m, Home-Llama-3.2-3B)](../ecosystems-hubs-catalogs/home-assistant-add-ons-and-hacs.md#home-llm-home-functiongemma-270m-home-llama-32-3b), [Community tool-calling fine-tunes (distil-labs, Home-FunctionGemma, Qwen3 tool-calling)](../agents-safety/tool-function-calling-small-llms.md#community-tool-calling-fine-tunes-distil-labs-home-functiongemma-qwen3-tool-calling)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49760514) · [2](https://news.ycombinator.com/item?id=49568989) · [3](https://news.ycombinator.com/item?id=49568789) · [4](https://news.ycombinator.com/item?id=49568717) · [5](https://news.ycombinator.com/item?id=49256008) · [6](https://news.ycombinator.com/item?id=48709078)
- **Popularity:** 1,139 Hugging Face likes · 15,913 recent downloads · licence on record: gemma

### gemma4 (E2B, E4B)

**neural-model** · by Google · E2B and E4B (about 8B with embeddings) params · needs about 5.2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Multimodal (text, image, audio) small Gemma 4 models with thinking and tools; Ollama's default E4B tag is 9.5 GB while the Google QAT q4_0 GGUF is 5.15 GB.
- **Good at:** One of the most-pulled new small models (about 30 million pulls) with first-party QAT builds.
- **Weak at:** The default Ollama tag is much bigger than the QAT build.
- **What people say:** One developer who builds a local macOS grammar checker tested small models on proofreading and found Gemma 4 E4B close to Qwen3.5 4B and ahead of Apple's on-device model, though still behind the cloud models. Others mention fine-tuning E4B with LoRA for video QA and running self-hosted Gemma 4 in production with tool calling.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-4-E4B-it) · [Home](https://ollama.com/library/gemma4)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-4-E4B](https://huggingface.co/google/gemma-4-E4B); others here built on it: [OpenVINO model hub on Hugging Face (LLMs, Whisper, Kokoro, rerankers as -ov repos)](../ecosystems-hubs-catalogs/intel-geti-and-openvino-open-model-zoo.md#openvino-model-hub-on-hugging-face-llms-whisper-kokoro-rerankers-as--ov-repos), [Gemma-4-E4B Godot (bekoozkan)](../mid-size-single-job-llms/engine-verified-language-coders.md#gemma-4-e4b-godot-bekoozkan), [HeliosLM HDL E4B](../mid-size-single-job-llms/hardware-description-verilog-rtl-coders.md#helioslm-hdl-e4b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50721767) · [2](https://news.ycombinator.com/item?id=50718420) · [3](https://news.ycombinator.com/item?id=50718075)
- **Popularity:** 1,984 Hugging Face likes · 3,782,915 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Featuring both Dense and Mixture-of-Experts (MoE) architectures, Gemma 4 is well-suited for tasks like text generation, coding, and reasoning.” “Coding – Code generation, completion, and correction.” [source](https://huggingface.co/google/gemma-4-E4B-it)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50732060)

### glm-ocr

**neural-model** · by Z.ai (Zhipu) · 1.3B params · needs about 1.8 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2026-01 · active

- **What it does:** A document OCR model with a CogViT visual encoder and a 0.5B GLM decoder; Ollama packages are 1.8 GB (q8_0) to 2.7 GB (bf16), with GGUF and Transformers.js support.
- **Good at:** Complex-document OCR at under 3 GB; about 9.6 million Ollama pulls and 2.5 million Hub downloads.
- **Weak at:** Specific to documents; not independently compared here.
- **What people say:** Practitioners praise GLM-OCR as a small model that runs on modest hardware, even laptops, with no token costs, and some say it beats Claude at plain OCR. One user found it slightly less accurate than Datalab Chandra but faster and cheaper, and another got good results on complex handwritten documents. A complaint from a datasheet-processing project was slow output, hallucinations, and failure to follow the requested schema.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/GLM-OCR) · [Home](https://ollama.com/library/glm-ocr)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49577756) · [2](https://news.ycombinator.com/item?id=49421088) · [3](https://news.ycombinator.com/item?id=48750605) · [4](https://news.ycombinator.com/item?id=48937089)
- **Popularity:** 2,225 Hugging Face likes · 2,520,495 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “GLM-OCR is a multimodal OCR model for complex document understanding, built on the GLM-V encoder–decoder architecture.” “The model integrates the CogViT visual encoder pre-trained on large-scale image–text data, a lightweight cross-modal connector with efficient token downsampling, and a GLM-0.5B language decoder.” [source](https://huggingface.co/zai-org/GLM-OCR)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Note that the SDK is currently designed for document parsing tasks only.” [source](https://huggingface.co/zai-org/GLM-OCR)

### gpt-oss (20B)

**neural-model** · by OpenAI · 20B (mixture of experts, about 3.6B active) params · needs about 14 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** Open-weight mixture-of-experts reasoning and general chat model from OpenAI, published as a 20B variant that can be pulled from the Ollama library. The Hugging Face repository lists the weights as MXFP4 quantized safetensors under Apache-2.0.
- **Good at:** General chat, step-by-step reasoning and tool use at a small active parameter count per token.
- **Weak at:** The full set of weights must fit in memory even though only a fraction is active per token.
- **What people say:** Two posts from one author report agentic coding tests of gpt-oss 20B against other local models, finding it strong on console tasks and weaker on GUI tasks, and noting template issues that affect agent runs. Another user asks when a successor model will arrive, and a third praises its quality on 16 GB consumer cards.
- **Links:** [Hugging Face](https://huggingface.co/openai/gpt-oss-20b) · [Paper](https://arxiv.org/abs/2508.10925) · [Home](https://ollama.com/library/gpt-oss)
- **Family** (as declared on Hugging Face): others here built on it: [gpt-oss-safeguard-20b](../agents-safety/safety-and-content-moderation-guards.md#gpt-oss-safeguard-20b)
- **Discussion:** [1](https://huggingface.co/openai/gpt-oss-20b/discussions/278) · [2](https://huggingface.co/openai/gpt-oss-20b/discussions/279) · [3](https://huggingface.co/openai/gpt-oss-20b/discussions/265)
- **Popularity:** 5,270 Hugging Face likes · 5,330,788 recent downloads · licence on record: apache-2.0

### granite-embedding 30M

**neural-model** · by IBM · 30M and 278M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-12 · maintained

- **What it does:** Small English (30M) and multilingual (278M) dense embedders; a 30M sparse variant also exists on the Hub.
- **Good at:** Apache-licensed corporate-friendly embedder at MiniLM size.
- **Weak at:** Low download counts compared with MiniLM and BGE.
- **What people say:** One commenter noticed that a small AI-text-detection classifier shares the architecture of ibm-granite/granite-embedding-30m-english, with a binary classification head on top. They used that model to build a browser extension that highlights likely LLM-generated text, so the 30M English embedder looks usable as a base for fine-tuned classifiers.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-embedding-30m-english) · [Home](https://ollama.com/library/granite-embedding)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48976190)
- **Popularity:** 34 Hugging Face likes · 44,629 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The model is designed to produce fixed length vector representations for a given text, which can be used for text similarity, retrieval, and search applications.” [source](https://huggingface.co/ibm-granite/granite-embedding-30m-english)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model is designed to produce fixed length vector representations for a given text, which can be used for text similarity, retrieval, and search applications.” [source](https://huggingface.co/ibm-granite/granite-embedding-30m-english)

### Laya (decision model)

**neural-model** · by Convai Innovations · 421M (322M multilingual) params · needs about 0.85 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** An encoder (ModernBERT-large) with a decision head that scores every option of up to 64 typed questions in one forward pass, with no text generation; shipped for email triage, content safety, intent routing and fact verification.
- **Good at:** Millisecond routing and classification with calibrated probabilities, as the card puts it 'nothing to parse, nothing to hallucinate'.
- **Weak at:** Not a chat model; you must frame the question and options; needs Ollama 0.40 or newer.
- **Research note (no link, unverified):** Its Hub repo has about 5,900 likes in two and a half months but only 17 thousand downloads, which suggests more interest than deployment so far.
- **Links:** [Hugging Face](https://huggingface.co/convaiinnovations/laya) · [Home](https://ollama.com/library/laya)
- **Family** (as declared on Hugging Face): others here built on it: [MediaPipe Decision Maker (Laya, GLiNER2.5-Decide, EmbeddingGemma)](../ecosystems-hubs-catalogs/mediapipe-task-bundles.md#mediapipe-decision-maker-laya-gliner25-decide-embeddinggemma)
- **Popularity:** 5,868 Hugging Face likes · 17,176 recent downloads · licence on record: apache-2.0

### LFM3 family (1.7B, VL-2B, Audio-2B, Omni-2B)

**neural-model** · by Liquid AI · 1.7B-2B params · needs about 1.7 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: LFM Open License v1 · released 2026-10 · active

- **What it does:** Tri-hybrid on-device models: a 1.7B text/tool model (1.7 GB on Ollama, about 1 GB at 4-bit), a 1.9B vision-language model, an audio model and an omni model that takes text, image, video and audio and replies in text and speech.
- **Good at:** Agentic tool use in a phone-sized memory footprint, with 256K context on the text model.
- **Weak at:** LFM licence is not OSI open source; video input for VL is marked 'soon'.
- **What people say:** Commenters mostly talk about the LFM2.5 generation rather than LFM3 itself. They praise Liquid's tiny models as reliably designed, with fewer doom loops, a vision variant, and better moderation than some much larger models. They also say it's still a tiny model, so don't expect it to code, and that odd output is often a chat template or tool-parser misconfiguration when serving.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM3-1.7B) · [Home](https://ollama.com/library/lfm3)
- **Family** (as declared on Hugging Face): fine-tuned from [LiquidAI/LFM3-1.7B-Base](https://huggingface.co/LiquidAI/LFM3-1.7B-Base); others here built on it: [LFM3-1.7B meeting-protocol (Russian)](../documents-text/summarization.md#lfm3-17b-meeting-protocol-russian), [LFM3 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#lfm3-17b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49253806) · [2](https://news.ycombinator.com/item?id=48095563) · [3](https://news.ycombinator.com/item?id=50267510) · [4](https://news.ycombinator.com/item?id=49258097)
- **Popularity:** 1,382 Hugging Face likes · 132,564 recent downloads · licence on record: other

### llama-guard3

**neural-model** · by Meta · 1B and 8B params · needs about 1.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Llama 3.2 community licence (gated on the Hub) · released 2024-09 · maintained

- **What it does:** Content-safety classifiers for LLM inputs and outputs; 1B is 1.6 GB and 8B is 4.9 GB on Ollama.
- **Good at:** A small prompt/response guard before or after another model.
- **Weak at:** Llama licence terms; categories fixed by Meta's taxonomy.
- **What people say:** Practitioners running red teams say Llama models, Llama Guard included, punch above their weight on safety accuracy without excessive guardrails, and Llama Guard 3 is welcomed for adding categories like defamation, elections and code interpreter abuse. Others say Meta's Llama Guard models lag behind newer moderation models from smaller labs. It is used for flagging bad actors, but commenters warn that it is only a classifier enforced by the serving process, so it is easy to skip with open weights, and that no detector can catch every injection attack.
- **Links:** [Hugging Face](https://huggingface.co/meta-llama/Llama-Guard-3-1B) · [Home](https://ollama.com/library/llama-guard3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41047795) · [2](https://news.ycombinator.com/item?id=49178347) · [3](https://news.ycombinator.com/item?id=49082826) · [4](https://news.ycombinator.com/item?id=48305866) · [5](https://news.ycombinator.com/item?id=48242101)
- **Popularity:** 158 Hugging Face likes · 147,686 recent downloads · licence on record: llama3.2

### medgemma (4B)

**neural-model** · by Google · 4B (27B also) params · needs about 3.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Health AI Developer Foundations terms (gated) · released 2025-05 · maintained

- **What it does:** Gemma 3 variants trained on medical text and images; MedGemma 1.5 4B is the update; both 4B packages are 3.3 GB on Ollama.
- **Good at:** Local medical image and text comprehension prototypes.
- **Weak at:** Not a medical device; gated licence; the 27B package (17 GB) does not fit 16 GB.
- **What people say:** Reports are mixed: one commenter says the 27B is on par with frontier models and the 4B is "insanely good" for lighter workloads, and another runs medgemma locally via llama.cpp with good GGUF results. Others are critical: a pathology test of the 27B and 1.5 4B found very low full agreement with reference diagnoses while both models reported high confidence, and a medical nonprofit found gpt-5-mini beat medgemma on specialist-recommendation cases.
- **Links:** [Hugging Face](https://huggingface.co/google/medgemma-1.5-4b-it) · [Home](https://ollama.com/library/medgemma1.5)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48280595) · [2](https://news.ycombinator.com/item?id=48361161) · [3](https://news.ycombinator.com/item?id=48718018) · [4](https://news.ycombinator.com/item?id=48001678)
- **Popularity:** 1,232 Hugging Face likes · 111,962 recent downloads · licence on record: other

### mxbai-embed-large

**neural-model** · by mixedbread.ai · 335M params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-03 · maintained

- **What it does:** A large English embedder with 17.6 million Ollama pulls.
- **Good at:** Higher retrieval quality than MiniLM-class models while still small.
- **Weak at:** English; 512-token input.
- **What people say:** Practitioners mention mxbai-embed-large as a go-to local embedder through Ollama, for example in a fully local Dify setup that ingests Obsidian notes for question answering, or for precomputing word embeddings for a lookup tool. One user found it gave more enjoyable results than a coding-focused embedding model they tried, and another lists it as a small (about 669 MB) staple alongside their chat models.
- **Links:** [Hugging Face](https://huggingface.co/mixedbread-ai/mxbai-embed-large-v1) · [Home](https://ollama.com/library/mxbai-embed-large)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43989121) · [2](https://news.ycombinator.com/item?id=40898717) · [3](https://news.ycombinator.com/item?id=41652123)
- **Popularity:** 834 Hugging Face likes · 1,879,667 recent downloads · licence on record: apache-2.0

### nomic-embed-text

**neural-model** · by Nomic AI · 137M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2024-02 · maintained

- **What it does:** A long-context text embedder (the Ollama tag is 274 MB at fp16).
- **Good at:** The default Ollama embedding model with about 99.9 million pulls; fast on CPU; also in Transformers.js.
- **Weak at:** English-centred v1.5; newer multilingual models (v2-moe, bge-m3, Qwen3-Embedding) are stronger across languages.
- **What people say:** Practitioners mostly mention nomic-embed-text as the default local embedder in small retrieval and agent-memory projects, typically run through Ollama and paired with SQLite, Chroma or BM25 keyword search in hybrid setups. It's also suggested as a go-to choice when searching Hugging Face for embedding models, alongside Qwen3-Embedding. One builder using it for semantic search over Urban Dictionary says they are still looking for a better open-source embedding model.
- **Links:** [Hugging Face](https://huggingface.co/nomic-ai/nomic-embed-text-v1.5) · [Home](https://ollama.com/library/nomic-embed-text)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47353339) · [2](https://news.ycombinator.com/item?id=47349319) · [3](https://news.ycombinator.com/item?id=48841008) · [4](https://news.ycombinator.com/item?id=47304386)
- **Popularity:** 912 Hugging Face likes · 10,468,203 recent downloads · licence on record: apache-2.0

### nuextract

**neural-model** · by NuMind · 3.8B (tiny 0.46B on the Hub) params · needs about 2.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (NuExtract-tiny); check the card per size · released 2024-06 · maintained

- **What it does:** A model fine-tuned to fill a JSON template from unstructured text; the Ollama package is 2.2 GB; NuExtract3 (4.5B, Apache-2.0, 2026-04) is the newer image-capable version.
- **Good at:** Schema-driven information extraction.
- **Weak at:** The Ollama tag is two years old and has a 4K context.
- **What people say:** One user reports using NuExtract locally to OCR bank statements with no fixed structure, finding it much better than Tesseract or a generic vision model and running fine on a single RTX 4090, though they note NuMind's hosted API costs about a third as much. NuMind's CEO says the models are meant to be fine-tuned to become really useful, pointing to the Hugging Face model card for the input/output format.
- **Links:** [Hugging Face](https://huggingface.co/numind/NuExtract3) · [Home](https://ollama.com/library/nuextract)
- **Family** (as declared on Hugging Face): fine-tuned from [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49290410) · [2](https://news.ycombinator.com/item?id=40884554)
- **Popularity:** 402 Hugging Face likes · 25,837 recent downloads · licence on record: apache-2.0

### Ollama (runtime and registry)

**tool-app** · by Ollama · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT (source); free app; paid cloud tiers excluded here · released 2023-07 · active

- **What it does:** A local model server and CLI with its own registry, Modelfile packaging, an MLX runner on Apple silicon and a v1/systemone endpoint for decision models; v0.40.19 was released 2026-11-26.
- **Good at:** Easiest first run: one command, sensible defaults, bundled chat template and parameters, an enormous integration ecosystem (about 189 thousand GitHub stars).
- **Weak at:** Hashed model storage not shared with other tools; limited quant choices; names can hide that a tag is a distilled variant; cloud models appear in the same list.
- **What people say:** A dev.to summary of the r/LocalLLaMA 'Stop using Ollama' thread (1,175 upvotes, 345 comments) lists complaints about about attribution to llama.cpp, lock-in and conservative defaults, while noting replies still credited its easy setup and curated registry; a Hacker News commenter found the store out of date and moved to llama-swap with raw GGUFs, another said a curated library is simpler than browsing Hub.
- **Links:** [Repo](https://github.com/ollama/ollama) · [Home](https://ollama.com/library)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49268552) · [2](https://news.ycombinator.com/item?id=47788385) · [3](https://sleepingrobots.com/dreams/stop-using-ollama/) · [4](https://dev.to/jamilxt/1175-redditors-just-told-you-to-stop-using-ollama-heres-why-local-ai-tooling-got-serious-2eia) · [5](https://discuss.huggingface.co/t/gguf-vs-ollama-direct-pull-which-one-actually-performs-better-need-guidance/175181)
- **Popularity:** 188,919 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50729994) · [2](https://news.ycombinator.com/item?id=50728838) · [3](https://news.ycombinator.com/item?id=50728667) · [4](https://news.ycombinator.com/item?id=50728617) · [5](https://github.com/ollama/ollama/pull/6279) · [6](https://github.com/ollama/ollama/issues/738)

### Ollama hf.co direct pull

**tool-app** · by Hugging Face / Ollama · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Per model · released 2024 · active

- **What it does:** Lets Ollama run any GGUF repo on the Hub (ollama run hf.co/user/repo:Q4_K_M), bypassing the curated library.
- **Good at:** Gets new models and any quant size the day they land on the Hub.
- **Weak at:** Template and parameters may not be set the way the creator intended; an ambiguous quant tag can resolve to the wrong file.
- **What people say:** A Hugging Face forum answer says GGUF is not worse than Ollama's own pull; the difference usually comes from chat template, stop tokens, context length and default parameters, which Ollama bundles for you.
- **Links:** [Home](https://huggingface.co/docs/hub/en/ollama)
- **Discussion:** [1](https://discuss.huggingface.co/t/gguf-vs-ollama-direct-pull-which-one-actually-performs-better-need-guidance/175181) · [2](https://discuss.huggingface.co/t/site-problem-for-ollama-pull/178339)

### qwen3-embedding

**neural-model** · by Alibaba Qwen · 0.6B, 4B, 8B params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** A multilingual embedding family in three sizes; the 0.6B package is 639 MB and the 4B is 2.5 GB.
- **Good at:** Size choices from a laptop CPU to a 16 GB GPU; 0.6B has 5.6 million Hub downloads.
- **Weak at:** The default 'latest' tag is the 8B at 4.7 GB.
- **What people say:** People mostly mention the small 0.6B model as a go-to local embedder for RAG and semantic search, often run via llama.cpp or MLX and stored in SQLite or Postgres with pgvector, sometimes paired with a Qwen reranker or hybrid lexical search. The 4B is also run locally, with one user noting it works on an older 8 GB GPU at a decent fraction of a bigger card's speed, and the long context window is cited as making chunking easier.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) · [Home](https://ollama.com/library/qwen3-embedding)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-0.6B-Base](https://huggingface.co/Qwen/Qwen3-0.6B-Base); others here built on it: [Octen-Embedding-0.6B / 4B / 8B](../retrieval-embeddings/text-embeddings.md#octen-embedding-06b--4b--8b), [Skill-Venus-Embedding-0.6B](../retrieval-embeddings/text-embeddings.md#skill-venus-embedding-06b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50058950) · [2](https://news.ycombinator.com/item?id=47619455) · [3](https://news.ycombinator.com/item?id=47585050) · [4](https://news.ycombinator.com/item?id=48841008) · [5](https://news.ycombinator.com/item?id=49740803) · [6](https://news.ycombinator.com/item?id=49739903)
- **Popularity:** 1,304 Hugging Face likes · 5,503,110 recent downloads · licence on record: apache-2.0

### qwen3.5 small sizes (0.8B-9B)

**neural-model** · by Alibaba Qwen · 0.8B, 2B, 4B, 9B (plus 27B, 35B, 122B) params · needs about 1.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Open multimodal thinking and tool-calling models; Ollama packages are 1.3 GB (0.8B), 3.1 GB (2B), 4.0 GB (4B) and 7.6 GB (9B), and WebLLM and LM Studio list them.
- **Good at:** One family across phone, browser and 16 GB laptop; 4B GGUF Q4_K_M is 2.7 GB.
- **Weak at:** The Hybrid DeltaNet architecture needed new runtime support (WebLLM had an open model-request issue for it).
- **What people say:** 28 million Ollama pulls and about 3 million Hub downloads for the 4B; a WebLLM issue asked for Qwen3.5 because its 3B-active MoE would suit browsers, and a maintainer later shipped it.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-4B) · [Home](https://ollama.com/library/qwen3.5)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-4B-Base](https://huggingface.co/Qwen/Qwen3.5-4B-Base); others here built on it: [Qwen3.5-4B-SFT-decompiler-O0 (community fine-tune)](../security-ops/neural-decompilation.md#qwen35-4b-sft-decompiler-o0-community-fine-tune), [EnAmouur Qwen3.5-4B BetterNote v1 (French meeting notes)](../documents-text/summarization.md#enamouur-qwen35-4b-betternote-v1-french-meeting-notes), [qwen3.5-4b-memory-v2 (ZeroMem)](../agents-safety/memory-extraction-and-query-expansion.md#qwen35-4b-memory-v2-zeromem), [chart2table-qwen3.5-4b-v1](../documents-text/chart-and-figure-to-data-table.md#chart2table-qwen35-4b-v1), [Transliteration 2.0 (UnimeType)](../documents-text/transliteration-romanisation-and-diacritic-restoration.md#transliteration-20-unimetype), [DR-Tulu2-4B](../agents-safety/memory-extraction-and-query-expansion.md#dr-tulu2-4b) and 15 more
- **Discussion:** [1](https://github.com/mlc-ai/web-llm/issues/778)
- **Popularity:** 1,276 Hugging Face likes · 3,014,678 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48557626)

### Qwen3.6 (35B-A3B)

**neural-model** · by Alibaba Qwen · 35B (mixture of experts, about 3B active) params · needs about 26.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Open-weight mixture-of-experts model from the Qwen family, offered in the Ollama library as a 35B tag. The Hugging Face repository is tagged image-text-to-text under Apache-2.0.
- **Good at:** General chat, coding and long-context work with a small active parameter count per token.
- **Weak at:** A Q4 quantization is around 22 GB of files, so it needs a machine with roughly 28 GB of memory or more for comfortable use.
- **What people say:** One commenter reports running it in an NVFP4 build on a 16 GB laptop GPU with 64 GB of system RAM, and flags the figures as a log snapshot rather than a proper benchmark.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.6-35B-A3B) · [Home](https://ollama.com/library/qwen3.6)
- **Family** (as declared on Hugging Face): others here built on it: [MemT-1.0 (Nano, Flash, Pro; and Strata GGUF)](../agents-safety/memory-extraction-and-query-expansion.md#memt-10-nano-flash-pro-and-strata-gguf), [Huihui-Qwen3.6-35B-A3B-abliterated (MTP GGUF)](../mid-size-single-job-llms/abliterated-uncensored-builds.md#huihui-qwen36-35b-a3b-abliterated-mtp-gguf), [Fine-tuned small grammar LLMs (LFM2-700M, SmolLM2-135M, Qwen3.5-0.8B proofreaders, Qwen3.6 grammar distill)](../documents-text/spelling-and-grammar-checking.md#fine-tuned-small-grammar-llms-lfm2-700m-smollm2-135m-qwen35-08b-proofreaders-qwen36-grammar-distill), [Qwen3.6-35B-A3B (UD-Q4_K_M)](../agents-safety/tool-function-calling-small-llms.md#qwen36-35b-a3b-ud-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50783297)
- **Popularity:** 3,182 Hugging Face likes · 2,994,542 recent downloads · licence on record: apache-2.0

### strands-decider

**neural-model** · by Strands Agents · 2B params · needs about 2 GB of memory (estimate) · runs on apple · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A 2B decision model on Qwen3.5-2B-Base with a trained decision head for classification, routing and scoring; the Ollama package is 2.0 GB and needs Ollama 0.40 on an Apple-silicon Mac (MLX).
- **Good at:** Agent routing decisions for the Strands framework.
- **Weak at:** Ollama build is Mac-only; Hub repos exist for other runtimes.
- **What people say:** Commenters describe Strands Decider as a discriminative model with a classification head rather than a generative LLM, similar in purpose to Jev, and see the main story as a tiny 2B model replacing a large, expensive LLM (Sonnet 4.6) in a high-volume classification workload at Amazon. Some pushed back that the setup isn't really an "agent", and one flagged that on long tickets it drops the oldest comments to fit.
- **Links:** [Hugging Face](https://huggingface.co/StrandsAgents/strands-decider-2B-qwen3.5-v1-2610) · [Home](https://ollama.com/library/strands-decider)
- **Family** (as declared on Hugging Face): adapter on [Qwen/Qwen3.5-2B-Base](https://huggingface.co/Qwen/Qwen3.5-2B-Base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50540296) · [2](https://news.ycombinator.com/item?id=50539672) · [3](https://news.ycombinator.com/item?id=50440543) · [4](https://news.ycombinator.com/item?id=50444431) · [5](https://news.ycombinator.com/item?id=50439491)
- **Popularity:** 20 Hugging Face likes · 16,820 recent downloads · licence on record: apache-2.0

### translategemma

**neural-model** · by Google · 4B, 12B, 27B params · needs about 3.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Gemma terms (gated on the Hub) · released 2026-01 · active

- **What it does:** Open translation models built on Gemma 3 for 55 languages, with text and image input; Ollama packages are 3.3 GB (4B), 8.1 GB (12B) and 17 GB (27B).
- **Good at:** Local translation on a laptop at 4B; handles text inside images.
- **Weak at:** Single fixed prompt format; the 27B package does not fit 16 GB.
- **What people say:** Users report good results for its size: one developer uses it in an Android Studio localization plugin, another runs the 27B locally on a MacBook to extract text from images, translate it to English and describe the picture, and a short comment simply calls it great. People also use it as a local translator for privacy and as a base for fine-tuning on smaller languages like Welsh, though one tester noted that models differ in the interface they expect and in how they handle proper nouns and markdown.
- **Links:** [Hugging Face](https://huggingface.co/google/translategemma-4b-it) · [Home](https://ollama.com/library/translategemma)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49311345) · [2](https://news.ycombinator.com/item?id=47847238) · [3](https://news.ycombinator.com/item?id=47585755) · [4](https://news.ycombinator.com/item?id=47431107) · [5](https://news.ycombinator.com/item?id=48121803) · [6](https://news.ycombinator.com/item?id=47851124)
- **Popularity:** 932 Hugging Face likes · 10,293 recent downloads · licence on record: gemma

### moondream (v2)

**neural-model** · by Moondream (vikhyatk) · 1.9B params · needs about 1.7 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2024-03 · stale

- **What it does:** A tiny vision-language model described as 'a tiny vision language model that kicks ass and runs anywhere'; 1.7 GB on Ollama.
- **Good at:** Quick image captioning and simple VQA on edge devices.
- **Weak at:** Ollama tag is old; the card warns it can struggle with nuanced instructions.
- **Research note (no link, unverified):** About 2.3 million Ollama pulls and 2.3 million Hub downloads show lasting use despite age.
- **Links:** [Hugging Face](https://huggingface.co/vikhyatk/moondream2) · [Home](https://ollama.com/library/moondream)
- **Family** (as declared on Hugging Face): superseded by [moondream/moondream3-preview](https://huggingface.co/moondream/moondream3-preview)
- **Popularity:** 1,442 Hugging Face likes · 2,261,981 recent downloads · licence on record: apache-2.0

### reader-lm

**neural-model** · by Jina AI · 0.5B and 1.5B params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2024-09 · superseded

- **What it does:** Converts raw HTML to Markdown (352 MB for 0.5B); the Hub now carries ReaderLM-v2.
- **Good at:** Clean article text from messy HTML in a small model.
- **Weak at:** Non-commercial licence on the 0.5B weights; ReaderLM-v2 replaced it.
- **Research note (no link, unverified):** About 997 thousand Ollama pulls.
- **Links:** [Hugging Face](https://huggingface.co/jinaai/reader-lm-0.5b) · [Home](https://ollama.com/library/reader-lm)
- **Popularity:** 150 Hugging Face likes · 124 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Jina Reader-LM is a series of models that convert HTML content to Markdown content, which is useful for content conversion tasks.” [source](https://huggingface.co/jinaai/reader-lm-0.5b)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Jina Reader-LM is a series of models that convert HTML content to Markdown content, which is useful for content conversion tasks.” [source](https://huggingface.co/jinaai/reader-lm-0.5b)

### smollm2 (135M, 360M, 1.7B)

**neural-model** · by Hugging Face · 135M, 360M, 1.7B params · needs about 0.27 GB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: Apache-2.0 · released 2024-10 · superseded

- **What it does:** Tiny general text models (271 MB, 726 MB, 1.8 GB on Ollama) that run in a browser tab; superseded by SmolLM3.
- **Good at:** Smallest usable chat models; WebLLM and Transformers.js demos use the 135M and 360M sizes.
- **Weak at:** Limited reasoning and factual accuracy.
- **Research note (no link, unverified):** About 4.3 million Ollama pulls and 800 thousand Hub downloads for the 135M instruct.
- **Links:** [Hugging Face](https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct) · [Home](https://ollama.com/library/smollm2)
- **Family** (as declared on Hugging Face): quantized from [HuggingFaceTB/SmolLM2-135M](https://huggingface.co/HuggingFaceTB/SmolLM2-135M); others here built on it: [SmolVLM-256M](../tiny-tinyml-on-device/tiny-image-backbones-and-zero-shot.md#smolvlm-256m), [Turnsense](../speech-audio/end-of-turn-turn-taking-detection.md#turnsense)
- **Popularity:** 472 Hugging Face likes · 821,453 recent downloads · licence on record: apache-2.0

## Where to watch

- ollama.com/library?sort=newest
- github.com/ollama/ollama releases
- r/ollama and r/LocalLLaMA
- Hacker News threads on Ollama vs llama.cpp
- Hugging Face forum threads on hf.co pulls
