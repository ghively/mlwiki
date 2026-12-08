# Rockchip RKNN Model Zoo and RKLLM

*Family: [Ecosystems, hubs & catalogs](README.md) · 2 entries · maturity: moving-fast · researched 2026-12-02*

Vendor toolchains and examples for running vision, speech and small language models on Rockchip RK35xx NPUs found in cheap ARM boards.

**Uses:** Orange Pi / Radxa Rock 5 boards; NPU object detection; small local LLMs on SBCs

## State of play

airockchip maintains rknn_model_zoo for vision, OCR, speech and translation, and a separate rknn-llm repo whose list now includes Qwen, Gemma, Phi, MiniCPM, InternVL and SmolVLM families. Conversion runs on an x86 Linux PC and then the model is copied to the board. Community write-ups say the RK3588 only does W8A8 for LLMs and reach roughly 10-15 tokens per second on 1-2B models; larger ones such as ChatGLM3 6B are single-digit. The kernel driver is open source but the userspace stack is closed, and an open driver is in progress.

## What's still missing

Proprietary userspace; open NPU driver incomplete.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [RKLLM (rknn-llm toolkit and runtime)](#rkllm-rknn-llm-toolkit-and-runtime) | library | ? | ? | npu | see repo LICENSE | active |
| [RKNN Model Zoo (rknn_model_zoo)](#rknn-model-zoo-rknn_model_zoo) | library | ? | ? | npu | Apache-2.0 | active |

## Entries

### RKLLM (rknn-llm toolkit and runtime)

**library** · by Rockchip (airockchip) · memory need unknown · runs on npu · licence: see repo LICENSE · released 2024 · active

- **What it does:** PC-side toolkit converts and quantizes Hugging Face LLMs and VLMs to .rkllm; a C/C++ runtime runs them on RK3588, RK3576, RK3562 and RV1126B NPUs. Supported families include Qwen2 to Qwen3.5, Gemma 2 to 4, Phi, MiniCPM, InternVL, SmolVLM, RWKV7 and DeepSeekOCR.
- **Good at:** Running 0.5B-4B LLMs and VLMs at modest speed on a few-watt board.
- **Weak at:** W8A8 only on RK3588; 4096-token context limit reported; throughput low; closed-source userspace.
- **What people say:** A Turing Pi write-up and Radxa docs describe the x86 convert step; CNX Software found a DeepSeek R1 1.5B distill at about 15 tokens/s but called it quite dumb at that size.
- **Links:** [Repo](https://github.com/airockchip/rknn-llm)
- **Discussion:** [1](https://www.cnx-software.com/2024/07/15/rockchip-rkllm-toolkit-npu-accelerated-large-language-models-rk3588-rk3588s-rk3576/) · [2](https://cnx-software.com/2025/02/09/deepseek-rockchip-rk3588-npu-ai-acceleration-15-tokens-per-second) · [3](https://forum.armbian.com/topic/56993-npu-and-rkllm-support-on-rockchip-rk3588-nanopc-t6-and-rk3576-nanopi-m5/) · [4](https://docs.radxa.com/en/rock5/rock5b/app-development/rkllm_usage)
- **Popularity:** 1,795 GitHub stars
- **Discussions that name it:** [1](https://github.com/airockchip/rknn-llm/issues/304) · [2](https://github.com/airockchip/rknn-llm/issues/388) · [3](https://github.com/airockchip/rknn-llm/issues/421) · [4](https://github.com/airockchip/rknn-llm/issues/482) · [5](https://github.com/airockchip/rknn-llm/issues/480)

### RKNN Model Zoo (rknn_model_zoo)

**library** · by Rockchip (airockchip) · memory need unknown · runs on npu · licence: Apache-2.0 · released 2023 · active

- **What it does:** Export and inference examples (Python and C API) for classification, detection, pose, segmentation, face keypoints, plate recognition, OCR, translation, image-text matching and speech on RK3562 to RK3588 and RV1126B.
- **Good at:** Broad vision-and-speech coverage on very cheap boards.
- **Weak at:** Needs the proprietary RKNN-Toolkit2 conversion; no LLMs in this repo; older RV11xx chips have limited support.
- **What people say:** The MNT Research forum notes the ecosystem is in flux and points to a RockchipNPU Reddit community.
- **Links:** [Repo](https://github.com/airockchip/rknn_model_zoo)
- **Discussion:** [1](https://community.mnt.re/t/has-anyone-done-any-local-llm-inference-on-the-rk3588-whats-the-performance-like/2996)
- **Popularity:** 2,941 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “RKNN Model Zoo is developed based on the RKNPU SDK toolchain and provides deployment examples for current mainstream algorithms.” [source](https://github.com/airockchip/rknn_model_zoo)
- **Discussions that name it:** [1](https://github.com/airockchip/rknn_model_zoo/issues/193) · [2](https://github.com/airockchip/rknn_model_zoo/issues/333) · [3](https://github.com/airockchip/rknn_model_zoo/issues/303) · [4](https://github.com/airockchip/rknn_model_zoo/issues/302)

## Where to watch

- airockchip GitHub
- Armbian forum
- Radxa docs
- r/RockchipNPU
