# Microsoft Foundry Local and Windows on-device AI

*Family: [Ecosystems, hubs & catalogs](README.md) · 1 entries · maturity: moving-fast · researched 2026-12-02*

Microsoft's local runtime and curated catalog that downloads the model variant matching the PC's CPU, GPU or NPU.

**Uses:** shipping offline Windows apps; NPU LLMs on Copilot+ PCs

## State of play

Foundry Local reached general availability in April 2026. The SDK is MIT but the CLI is under Microsoft software licence terms, and model licences are per model. It picks NPU variants for Qualcomm, AMD Vitis and Intel NPUs on Windows and runs offline after download. Microsoft frames it for shipping apps rather than experimentation.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Foundry Local](#foundry-local) | tool-app | ? | ? | cpu, nvidia, npu | SDK MIT; CLI under Microsoft Software License Terms; models per model | active |

## Entries

### Foundry Local

**tool-app** · by Microsoft · memory need unknown · runs on cpu, nvidia, npu · licence: SDK MIT; CLI under Microsoft Software License Terms; models per model · released 2025 · active

- **What it does:** On-device runtime, CLI, SDK and curated model catalog with OpenAI-compatible API that auto-selects hardware-optimised variants.
- **Good at:** Zero-setup hardware matching on Windows including NPUs.
- **Weak at:** Curated catalog only; CLI is not open source.
- **Links:** [Repo](https://github.com/microsoft/Foundry-Local) · [Home](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50026066) · [2](https://news.ycombinator.com/item?id=49041621) · [3](https://news.ycombinator.com/item?id=48389140) · [4](https://news.ycombinator.com/item?id=48359899) · [5](https://news.ycombinator.com/item?id=48280246)

## Where to watch

- devblogs.microsoft.com/foundry
