# Pico story models (<10M)

*Family: [Tiny, TinyML & on-device](README.md) · 12 entries · maturity: research-only · researched 2026-12-02*

Language models with fewer than about 10 million parameters, usually trained on small synthetic corpora like TinyStories so they can produce short, grammatical text on a microcontroller or in a few megabytes.

**Uses:** teaching and from-scratch training demos; interpretability research on tiny transformers; proving a language model runs on a microcontroller, ESP32 or Game Boy; test fixtures for inference engines like llama.cpp; toy story and NPC text generators

## State of play

This tier is a research and hobby niche rather than a product category. The anchor is Microsoft Research's TinyStories (2023): models from 1M to 33M parameters trained on GPT-generated children's stories that speak fluent, simple English but know nothing else; an HN commenter notes the paper was a precursor to the Phi synthetic-data work. Karpathy's llama2.c packaged 260K, 15M, 42M and 110M TinyStories checkpoints with a one-file C runner, and that 260K model is now the standard 'smallest real model' for embedded demos, including an ESP32-S3 and a stock Game Boy Color, and as a test model in llama.cpp. Newer open families (SimpleStories, PicoKittens, BabyLM baselines) target interpretability and data-efficiency research. None of these answer questions or follow instructions; what they show is how little capacity grammatical English needs. Many 'tiny-random' models on the Hub are untrained test fixtures with random weights and should not be mistaken for these.

## What's still missing

No open pico model is trained for anything other than English story text; a <10M multilingual or task-specific (command, intent, log-line) generative model with a clear licence does not exist.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BabyLM baselines (GPT-BERT 10M / 100M)](#babylm-baselines-gpt-bert-10m--100m) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (per cards) | maintained |
| [llama2.c tinyllamas (stories260K, 15M, 42M, 110M)](#llama2c-tinyllamas-stories260k-15m-42m-110m) | neural-model | 2 MB | ≤16 GB | cpu, mcu, phone, browser | MIT (repository); checkpoints carry no separate licence statement | maintained |
| [PicoMistral-23M and AbstractsLlama-8M](#picomistral-23m-and-abstractsllama-8m) | neural-model | 50 MB | ≤16 GB | cpu, mcu, browser, phone | Apache-2.0 | active |
| [PicoStories-853K](#picostories-853k) | neural-model | 3 MB | ≤16 GB | cpu, mcu, browser, phone | Apache-2.0 | active |
| [SimpleStories (1.25M, 5M, 11M, 35M)](#simplestories-125m-5m-11m-35m) | neural-model | 10 MB | ≤16 GB | cpu, nvidia, browser | MIT | active |
| [TinyStories 1M / 3M / 8M / 28M / 33M](#tinystories-1m--3m--8m--28m--33m) | neural-model | 20 MB | ≤16 GB | cpu, nvidia, apple, browser, phone | no licence stated on the model cards; the TinyStories dataset is CDLA-Sharing-1.0 | maintained |
| [TinyStories-260K on a Game Boy Color](#tinystories-260k-on-a-game-boy-color) | tool-app | 1 MB | ≤16 GB | mcu | MIT | active |
| [ESP32-LLM (llama2.c on ESP32-S3)](#esp32-llm-llama2c-on-esp32-s3) | tool-app | 1 MB | ≤16 GB | mcu | not stated on the README (based on llama2.c, MIT) | stale |
| [Tiny-LLM (13M)](#tiny-llm-13m) | neural-model | 30 MB | ≤16 GB | cpu, mcu, browser | MIT | stale |
| [TinyStories Chinese variants (110M, tinystories_zh)](#tinystories-chinese-variants-110m-tinystories_zh) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, phone | CC / Apache-2.0 (varies; check cards) | stale |
| [TinyStories-656K (GGUF)](#tinystories-656k-gguf) | neural-model | 2 MB | ≤16 GB | cpu, mcu, browser | Apache-2.0 | stale |
| [TinyStories-Instruct 1M / 3M / 8M / 28M / 33M](#tinystories-instruct-1m--3m--8m--28m--33m) | neural-model | 20 MB | ≤16 GB | cpu, nvidia, apple, browser | no licence stated on the model cards | stale |

## Entries

### BabyLM baselines (GPT-BERT 10M / 100M)

**neural-model** · by BabyLM Challenge community · 10M and 100M words-of-data tracks (models around 100M params) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (per cards) · released 2025-05 · maintained

- **What it does:** Reference models from the BabyLM challenge, which studies sample-efficient language-model training on developmentally plausible amounts of text.
- **Good at:** Reproducible baselines for data-efficient pretraining research.
- **Weak at:** Not task models; the '10M' refers to words of training data, not parameters.
- **What people say:** Academic audience; covered by the Transmitter and NYT as a cognitive-science project.
- **Links:** [Hugging Face](https://huggingface.co/BabyLM-community/babylm-baseline-10m-gpt-bert-mixed) · [Home](https://babylm.github.io/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35767910)
- **Popularity:** 2 Hugging Face likes · 10,753 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It can also be used for mask infilling.” [source](https://huggingface.co/BabyLM-community/babylm-baseline-10m-gpt-bert-mixed)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It can be used for language generation but given its small size and low number of words trained on, do not expect LLM-level performance.” [source](https://huggingface.co/BabyLM-community/babylm-baseline-10m-gpt-bert-mixed)

### llama2.c tinyllamas (stories260K, 15M, 42M, 110M)

**neural-model** · by Andrej Karpathy · 260K, 15M, 42M, 110M params · needs about 2 MB of memory (estimate) · runs on cpu, mcu, phone, browser · licence: MIT (repository); checkpoints carry no separate licence statement · released 2023-07 · maintained

- **What it does:** Llama-2-architecture TinyStories models trained with llama2.c, with a ~700-line dependency-free C inference file. The 260K model (dim 64, 5 layers, ~1 MB) is the standard 'smallest transformer that still tells a story'.
- **Good at:** Education and hackability; running a real transformer on anything with a C compiler, including microcontrollers.
- **Weak at:** Only stories; the README itself says the project is for education, not efficiency.
- **What people say:** Community ports exist in Java, pure Python, Mojo and Haskell (seen as Hacker News posts), and the 260K checkpoint is republished by ggml-org as a llama.cpp test model, which says it is the de-facto hello-world for new runtimes. The README itself calls the project young and aimed at education, with over a hundred open issues and pull requests.
- **Links:** [Hugging Face](https://huggingface.co/karpathy/tinyllamas) · [Repo](https://github.com/karpathy/llama2.c)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37047081)
- **Popularity:** 20,504 GitHub stars · 218 Hugging Face likes · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38834619) · [2](https://news.ycombinator.com/item?id=36942086)

### PicoMistral-23M and AbstractsLlama-8M

**neural-model** · by PicoKittens · 23M and 8M params · needs about 50 MB of memory (estimate) · runs on cpu, mcu, browser, phone · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** From-scratch tiny models from the same lab: PicoMistral-23M learns conversational structure from 120k UltraChat samples, AbstractsLlama-8M is a pico model for scientific-abstract style text.
- **Good at:** Grammatically correct English on very weak hardware.
- **Weak at:** Semantic drift; PicoMistral-23M is above the 10M mark; not factual.
- **Research note (no link, unverified):** No community threads found; the author's own card calls them experimental.
- **Links:** [Hugging Face](https://huggingface.co/PicoKittens/PicoMistral-23M)
- **Popularity:** 12 Hugging Face likes · 92 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Semantic Drift: Due to its small size, the model often loses the "thread" of a conversation or shifts topics unexpectedly.” [source](https://huggingface.co/PicoKittens/PicoMistral-23M)

### PicoStories-853K

**neural-model** · by PicoKittens · 853K (853,120) params · needs about 3 MB of memory (estimate) · runs on cpu, mcu, browser, phone · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** A Mistral-architecture model trained from scratch (not a fine-tune) for single-paragraph story generation at under a million parameters.
- **Good at:** Basic English sentence structure and punctuation in a few MB.
- **Weak at:** Logic gets surreal as generation lengthens and it invents words at low-probability tokens; the card says so itself.
- **Research note (no link, unverified):** Barely discussed (single-digit likes); useful mainly as an Apache-licensed alternative to TinyStories checkpoints with unclear licences.
- **Links:** [Hugging Face](https://huggingface.co/PicoKittens/PicoStories-853K)
- **Popularity:** 3 Hugging Face likes · 34 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “PicoStories-853K is an ultra-compact, "pico-sized" language model based on the Mistral architecture, trained from scratch by Pico-Kittens.” [source](https://huggingface.co/PicoKittens/PicoStories-853K)

### SimpleStories (1.25M, 5M, 11M, 35M)

**neural-model** · by SimpleStories project (Lennart Finke and collaborators) · 1.25M, 5M, 11M, 35M params · needs about 10 MB of memory (estimate) · runs on cpu, nvidia, browser · licence: MIT · released 2025-04 · active

- **What it does:** A tiny model family and synthetic story dataset built as a more diverse successor to TinyStories, with a V2 generation in 2025-09, explicitly aimed at interpretability research.
- **Good at:** A clean, MIT-licensed family at several sizes for interpretability and data-quality experiments.
- **Weak at:** Stories only; not meant for end users.
- **What people say:** The author announced the dataset in the TinyStories HN thread as a successor; the 1.25M model has tens of thousands of downloads.
- **Links:** [Hugging Face](https://huggingface.co/SimpleStories/SimpleStories-1.25M)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42576755)
- **Popularity:** 3 Hugging Face likes · 47,879 recent downloads · licence on record: mit

### TinyStories 1M / 3M / 8M / 28M / 33M

**neural-model** · by Microsoft Research (Ronen Eldan, Yuanzhi Li) · 1M to 33M (the <10M members are 1M, 3M, 8M) params · needs about 20 MB of memory (estimate) · runs on cpu, nvidia, apple, browser, phone · licence: no licence stated on the model cards; the TinyStories dataset is CDLA-Sharing-1.0 · released 2023-05 · maintained

- **What it does:** GPT-Neo-style transformers trained only on a synthetic dataset of short stories written with a 3-4 year old's vocabulary; they were built to test how small a language model can be and still write coherent English.
- **Good at:** Fluent, consistent simple stories and a clean testbed for studying how language ability emerges in small models.
- **Weak at:** Knows nothing outside children's story vocabulary; cannot answer questions; the 1M model drifts after a few sentences.
- **What people say:** The 2025 HN thread on the paper treats it as a key precursor to Microsoft's synthetic-data Phi models, argues over whether 'coherent' is measurable, and has one commenter wishing for a tiny model that only recognises 'lights on / lights off'. Someone also notes the GPT-4-as-grader evaluation is questionable.
- **Links:** [Hugging Face](https://huggingface.co/roneneldan/TinyStories-1M) · [Paper](https://arxiv.org/abs/2305.07759)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42576755)
- **Popularity:** 77 Hugging Face likes · 314,575 recent downloads

### TinyStories-260K on a Game Boy Color

**tool-app** · by community (Maddie Reese) · 260K (stories260K, INT8) params · needs about 1 MB of memory (estimate) · runs on mcu · licence: MIT · released 2026-05 · active

- **What it does:** A GBDK-2020 ROM that runs the llama2.c stories260K transformer on a stock Game Boy Color using row-wise INT8 and fixed-point math, with the KV cache in cartridge SRAM.
- **Good at:** Demonstrating the floor of what a transformer needs: it really runs on an 8-bit handheld cartridge.
- **Weak at:** Roughly one token every 2 minutes 49 seconds, 16-token context, greedy decoding only, one model shape; output is sometimes ungrammatical.
- **What people say:** Posted to HN without comment; the repo is itself a stunt, not a practical tool.
- **Links:** [Repo](https://github.com/maddiedreese/gbc-transformer)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48127464)
- **Popularity:** 73 GitHub stars · licence on record: MIT

### ESP32-LLM (llama2.c on ESP32-S3)

**tool-app** · by community (AIWintermuteAI) · 260K (stories260K) params · needs about 1 MB of memory (estimate) · runs on mcu · licence: not stated on the README (based on llama2.c, MIT) · released 2025-06 · stale

- **What it does:** A port of llama2.c to the ESP32-S3 with 8 MB PSRAM (LILYGO T-Camera S3), using dual-core matmul and ESP-DSP SIMD dot-product kernels to reach about 19 tokens per second.
- **Good at:** A practical hello-world for running a real LLM on a 4-dollar microcontroller.
- **Weak at:** Only the 260K story model; needs ESP-IDF; no licence file stated.
- **What people say:** Cited in the HN discussion of the ESP32-S3 BitNet cluster as the earlier proof that language models run on ESP32 hardware.
- **Links:** [Repo](https://github.com/AIWintermuteAI/esp32-llm)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44415664) · [2](https://news.ycombinator.com/item?id=49884625)
- **Popularity:** 93 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47107338) · [2](https://news.ycombinator.com/item?id=44050440)

### Tiny-LLM (13M)

**neural-model** · by community (arnir0) · 13M params · needs about 30 MB of memory (estimate) · runs on cpu, mcu, browser · licence: MIT · released 2024-11 · stale

- **What it does:** A from-scratch ~13M Llama-style English model with GGUF conversions, used as a small demo and test model.
- **Good at:** Small enough for any machine.
- **Weak at:** Not coherent beyond short text; above the 10M mark.
- **Research note (no link, unverified):** Moderate downloads, no discussion found.
- **Links:** [Hugging Face](https://huggingface.co/arnir0/Tiny-LLM)
- **Popularity:** 81 Hugging Face likes · 5,351 recent downloads · licence on record: mit

### TinyStories Chinese variants (110M, tinystories_zh)

**neural-model** · by community (fzmnm, flyingfishinwater) · 110M and smaller params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: CC / Apache-2.0 (varies; check cards) · released 2023-09 · stale

- **What it does:** Community retrains of the TinyStories recipe on Chinese stories.
- **Good at:** Showing the recipe transfers to other languages.
- **Weak at:** Above the 10M mark in the 110M case; small usage.
- **Research note (no link, unverified):** No notable discussion found.
- **Links:** [Hugging Face](https://huggingface.co/fzmnm/TinyStoriesChinese-110M)
- **Popularity:** 1 Hugging Face likes · 669 recent downloads · licence on record: cc

### TinyStories-656K (GGUF)

**neural-model** · by community (raincandy-u) · 656K params · needs about 2 MB of memory (estimate) · runs on cpu, mcu, browser · licence: Apache-2.0 · released 2024-06 · stale

- **What it does:** A Q8_0 GGUF of a 656K-parameter TinyStories-trained Llama, runnable in llama.cpp.
- **Good at:** A ready-made GGUF smaller than 1 MB for testing llama.cpp-based runtimes.
- **Weak at:** Stories only.
- **Research note (no link, unverified):** Niche; used as a test model.
- **Links:** [Hugging Face](https://huggingface.co/raincandy-u/TinyStories-656K-Q8_0-GGUF)
- **Family** (as declared on Hugging Face): quantized from [raincandy-u/TinyStories-656K](https://huggingface.co/raincandy-u/TinyStories-656K)
- **Popularity:** 4 Hugging Face likes · 1,291 recent downloads · licence on record: apache-2.0

### TinyStories-Instruct 1M / 3M / 8M / 28M / 33M

**neural-model** · by Microsoft Research (Ronen Eldan, Yuanzhi Li) · 1M to 33M params · needs about 20 MB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: no licence stated on the model cards · released 2023-05 · stale

- **What it does:** Variants of the TinyStories models trained on instruction-style prompts that specify words, features or a summary the story must contain.
- **Good at:** Following simple story constraints such as 'include the word...'.
- **Weak at:** No other instruction following; same narrow vocabulary as the base models.
- **Research note (no link, unverified):** Little separate discussion; treated as part of the TinyStories release.
- **Links:** [Hugging Face](https://huggingface.co/roneneldan/TinyStories-Instruct-1M) · [Paper](https://arxiv.org/abs/2305.07759)
- **Popularity:** 4 Hugging Face likes · 1,313 recent downloads

## Where to watch

- roneneldan, karpathy and SimpleStories on Hugging Face
- PicoKittens on Hugging Face
- BabyLM community
- Hacker News Show HN posts about LLMs on microcontrollers
- ggml-org test models
