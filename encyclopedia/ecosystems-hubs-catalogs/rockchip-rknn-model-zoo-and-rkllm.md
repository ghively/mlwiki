# Rockchip RKNN Model Zoo and RKLLM

*Family: [Ecosystems, hubs & catalogs](README.md) · 5 entries · maturity: moving-fast · researched 2026-12-02*

Rockchip's toolchain for converting neural networks and large language models to run on the NPU of Rockchip system-on-chip boards, plus the on-board runtime packages that load them.

**Uses:** Orange Pi / Radxa Rock 5 boards; NPU object detection; small local LLMs on SBCs; Converting an ONNX object detector to an RKNN file on a Linux PC and running it on an RK3588 board; Running a pre-converted small LLM through the RKLLM runtime on an RK3588-class board; Loading RKNN models from Python on a board with RKNN-Toolkit-Lite2; Choosing a community-converted model from Hugging Face instead of converting it yourself

## State of play

Rockchip splits its tooling between a host-side conversion toolkit (RKNN-Toolkit2) and on-board runtimes (RKNN-Toolkit-Lite2 for Python and the native RKNN runtime), and it publishes the model zoo and the RKLLM LLM toolkit separately. The RKLLM stack targets the RK3588 family and, per Radxa's current guides, related chips in the RK3576 and RK3562 series. Recent RKLLM releases list a range of small instruction models and vision-language models, and the airockchip repository names Qwen-family and DeepSeek-distilled models. Community collections on Hugging Face provide pre-converted LLMs for boards that users do not want to convert themselves. Most board-level guides come from SBC vendors such as Radxa and Banana Pi rather than from Rockchip directly.

## What's still missing

Conversion and runtime are separate packages on separate machines, and support differs by chip and release, so a model that converts may not run on every board. Model support lists come from vendor docs and community pages that do not always match the latest release. Quantisation options on RK3588 are limited, which constrains quality for larger models. The licence of several packages is not stated in their PyPI metadata, so check the repository before redistributing converted files, and check each source model's licence too.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ezrkllm-collection (pre-converted RKLLM models)](#ezrkllm-collection-pre-converted-rkllm-models) | neural-model | ? | ? | npu | MIT (Hugging Face licence tag on the collection; check each model's own licence) | maintained |
| [RKLLM (rknn-llm toolkit and runtime)](#rkllm-rknn-llm-toolkit-and-runtime) | library | ? | ? | npu | see repo LICENSE | active |
| [RKNN Model Zoo (rknn_model_zoo)](#rknn-model-zoo-rknn_model_zoo) | library | ? | ? | npu | Apache-2.0 | active |
| [RKNN-Toolkit-Lite2 (on-board Python runtime)](#rknn-toolkit-lite2-on-board-python-runtime) | library | ? | ? | npu | unknown (PyPI metadata does not state one) | active |
| [RKNN-Toolkit2 (conversion toolkit)](#rknn-toolkit2-conversion-toolkit) | tool-app | ? | ? | cpu | unknown (PyPI metadata does not state one; check the repository) | active |

## Entries

### ezrkllm-collection (pre-converted RKLLM models)

**neural-model** · by community (Pelochus) · various small LLMs params · memory need unknown · runs on npu · licence: MIT (Hugging Face licence tag on the collection; check each model's own licence) · released 2024-04 · maintained

- **What it does:** A Hugging Face collection of language models already converted to the RKLLM format for RK3588-class boards, so users can skip the conversion step.
- **Good at:** Gives a quick starting point for running an LLM on an RK3588 board without a conversion toolchain.
- **Weak at:** Only the models in the collection are provided; each one is tied to the RKLLM release it was built with.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Pelochus/ezrkllm-collection)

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

### RKNN-Toolkit-Lite2 (on-board Python runtime)

**library** · by Rockchip (airockchip) · memory need unknown · runs on npu · licence: unknown (PyPI metadata does not state one) · released unknown · active

- **What it does:** Lightweight Python runtime that loads converted RKNN models on the board and runs them on the NPU.
- **Good at:** Small install on the board, with no conversion tools needed at run time.
- **Weak at:** Must match the conversion toolkit and the board's NPU driver version.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/airockchip/rknn-toolkit2/tree/master/rknn-toolkit-lite2) · [Home](https://pypi.org/pypi/rknn-toolkit-lite2/json)
- **Popularity:** 3,596 GitHub stars

### RKNN-Toolkit2 (conversion toolkit)

**tool-app** · by Rockchip (airockchip) · memory need unknown · runs on cpu · licence: unknown (PyPI metadata does not state one; check the repository) · released unknown · active

- **What it does:** Host-side Python toolkit that converts and quantises ONNX and other model files into RKNN files for Rockchip NPUs.
- **Good at:** Converts many common vision and transformer graphs for the NPU, with an offline conversion step so the board does not need the full toolkit.
- **Weak at:** Runs on a host PC, not on the board, so every board also needs a separate runtime package. Operator support varies by chip.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/airockchip/rknn-toolkit2) · [Home](https://pypi.org/pypi/rknn-toolkit2/json)
- **Popularity:** 3,596 GitHub stars

## Where to watch

- airockchip GitHub
- Armbian forum
- Radxa docs
- r/RockchipNPU
- <https://github.com/airockchip/rknn-llm>
- <https://github.com/airockchip/rknn_model_zoo>
- <https://pypi.org/pypi/rknn-toolkit2/json>
- <https://huggingface.co/Pelochus/ezrkllm-collection>
- <https://docs.radxa.com/en/rock5/rock5b/app-development/rkllm_usage>
