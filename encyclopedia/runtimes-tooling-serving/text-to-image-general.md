# Text-to-image (general)

*Family: [Runtimes, tooling & serving](README.md) · 1 entries · maturity: ? · researched 2026-12-10*

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [HunyuanImage 2.1](#hunyuanimage-21) | neural-model | 21.5 GB | 32 GB class | nvidia | Tencent Hunyuan Community License (custom, not an OSI licence; the Hugging Face card disallows use in the EU) | stale |

## Entries

### HunyuanImage 2.1

**neural-model** · by Tencent Hunyuan · 17B diffusion transformer params · needs about 21.5 GB of memory (estimate) · runs on nvidia · licence: Tencent Hunyuan Community License (custom, not an OSI licence; the Hugging Face card disallows use in the EU) · released 2025-09 · stale

- **What it does:** Text-to-image diffusion model with a 17B diffusion transformer. Prompts are read by a multimodal language model and a character-aware encoder, which the model card says helps with text rendering in English and Chinese.
- **Good at:** Text rendering in images in English and Chinese, according to the model card. FP8 weights are published so the model can run on a 24 GB GPU with offloading.
- **Weak at:** The footprint covers the FP8 transformer only (about 17.9 GB times 1.2). Text encoders add memory, and the card recommends CPU offloading. The bf16 transformer (about 35 GB) is outside the scope. Last Hugging Face update is October 2025.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/tencent/HunyuanImage-2.1) · [Paper](https://arxiv.org/abs/2509.04545)
