# Mid-size vision-language models

*Family: [Mid-size single-job LLMs](README.md) · 2 entries · maturity: Mature at 30B, with several families. · researched 2026-12-02*

General image-plus-text models in the 20-32B class that run locally.

**Uses:** Document and screenshot reading; Image question answering; GUI and chart understanding

## State of play

Qwen3-VL 32B and 30B-A3B are the in-band vision-language models with official GGUF; Gemma 4 31B and Qwen3.5/3.6 also take image input.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Qwen3-VL-30B-A3B-Instruct (Q4_K_M)](#qwen3-vl-30b-a3b-instruct-q4_k_m) | neural-model | 20.5 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3-VL-32B-Instruct (Q4_K_M)](#qwen3-vl-32b-instruct-q4_k_m) | neural-model | 21.5 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |

## Entries

### Qwen3-VL-30B-A3B-Instruct (Q4_K_M)

**neural-model** · by Qwen (Alibaba) · 30B (3B active) params · needs about 20.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** MoE vision-language model; official Q4_K_M GGUF is 18.6 GB.
- **Good at:** Fast image-and-text chat on a 24 GB GPU.
- **Weak at:** Vision projector adds memory.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-VL-30B-A3B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct)
- **Popularity:** 28 Hugging Face likes · 65,657 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46130801) · [2](https://news.ycombinator.com/item?id=46008969)

### Qwen3-VL-32B-Instruct (Q4_K_M)

**neural-model** · by Qwen (Alibaba) · 32B params · needs about 21.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** Dense vision-language model; official Q4_K_M GGUF is 19.8 GB (plus a separate vision projector file).
- **Good at:** Document, chart and GUI understanding.
- **Weak at:** Dense and slower; vision projector adds memory.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-VL-32B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct)
- **Popularity:** 23 Hugging Face likes · 65,107 recent downloads · licence on record: apache-2.0
