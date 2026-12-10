# Embodied reasoning, drone and driving scene VLMs (RoboBrain, RynnBrain, UAV VLMs)

*Family: [Robotics, games & simulation](README.md) · 15 entries · maturity: moving-fast · researched 2026-12-10*

Vision-language models tuned to look at camera images or video from a robot, drone or car and answer in robot-useful terms: point to objects, judge space and affordances, plan steps or output trajectories.

**Uses:** Pointing at where to grasp or place an object from a camera image; Task planning and progress/reward estimation for a manipulation robot; Describing aerial imagery and returning machine-readable landing or target points; Scene understanding for driving and navigation

## State of play

Almost all of these are fine-tunes of Qwen-VL class backbones at 2B to 9B parameters, so they fit consumer GPUs and have community GGUF quantizations. Chinese labs (BAAI, Alibaba DAMO, Xiaomi, Unitree) and NVIDIA lead releases; capability is spatial grounding, 3D pointing and task planning rather than low-level motor control, so a separate policy usually executes the plan. The common integration problem is converting model output (2D points, text plans) into robot commands, which users ask about repeatedly. Drone-specific models are very thin: only one small aerial VLM turned up among the open weights.

## What's still missing

Drone and UAV vision-language models are very thin as open weights: only Miril-DroneVLM turned up, and navigation VLMs such as NaVILA exist but their licence was not confirmed here. No open model targets aerial navigation end to end.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Cosmos-Reason2 (2B and 8B)](#cosmos-reason2-2b-and-8b) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | NVIDIA Open Model License, gated on Hugging Face; code Apache-2.0 | active |
| [Cosmos-Reason2-32B (Q4_K_M GGUF)](#cosmos-reason2-32b-q4_k_m-gguf) | neural-model | 21 GB | 32 GB class | nvidia, apple, amd, cpu | NVIDIA Open Model License (other) | active |
| [Embodied-R1 and Embodied-R1.5](#embodied-r1-and-embodied-r15) | neural-model | 8 GB | ≤16 GB | nvidia | other (check model card; code Apache-2.0) | active |
| [HY-Embodied-0.5 (2B MoT)](#hy-embodied-05-2b-mot) | neural-model | 9.1 GB | ≤16 GB | nvidia | other (Tencent licence in the repository LICENSE file) | active |
| [MiMo-Embodied-7B](#mimo-embodied-7b) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | MIT | maintained |
| [Miril-DroneVLM-2B-2](#miril-dronevlm-2b-2) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu, phone | Apache-2.0 | active |
| [RoboBrain 2.5 (4B and 8B)](#robobrain-25-4b-and-8b) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [RoboBrain2.0-32B (Q4_K_M GGUF)](#robobrain20-32b-q4_k_m-gguf) | neural-model | 21 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [RoboRefer (2B and 8B)](#roborefer-2b-and-8b) | neural-model | 5 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [RynnBrain 1.1 (2B and 9B)](#rynnbrain-11-2b-and-9b) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [RynnBrain-30B-A3B (Q4)](#rynnbrain-30b-a3b-q4) | neural-model | 19 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [UnifoLM-ER-1 (4B)](#unifolm-er-1-4b) | neural-model | 9 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [VLAC (vision-language-action critic, 2B)](#vlac-vision-language-action-critic-2b) | neural-model | 5.3 GB | ≤16 GB | nvidia | cc-by-nc-sa-4.0 | maintained |
| [RoboBrain 2.0 (3B and 7B)](#robobrain-20-3b-and-7b) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | superseded |
| [VeBrain](#vebrain) | neural-model | 9 GB | ≤16 GB | nvidia | Apache-2.0 (weights); MIT (code) | stale |

## Entries

### Cosmos-Reason2 (2B and 8B)

**neural-model** · by NVIDIA · 2.4B and 8.8B (a 32B size also exists but is too large) params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: NVIDIA Open Model License, gated on Hugging Face; code Apache-2.0 · released 2025-12 · active

- **What it does:** A physical-AI reasoning VLM (Qwen3-VL base) that reasons about video of the physical world, embodied decisions and spatial-temporal common sense; also the backbone under Alpamayo 1 and 1.5.
- **Good at:** Video understanding with chain-of-thought for robots and vehicles; the 2B model is one of the most downloaded embodied VLMs.
- **Weak at:** NVIDIA's own stack lists 24 GB (2B) and 32 GB (8B) GPU memory as the minimum for its recipes, though community GGUF builds run in a few GB; gated download.
- **What people say:** Practitioners have run the 2B model quantized to W4A16 on Jetson boards with vLLM, including the 8 GB Orin Nano. One user trying to deploy it on a GB10 machine got a 'Qwen3 is not supported' error, and the vLLM route also failed.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Cosmos-Reason2-2B) · [Repo](https://github.com/nvidia-cosmos/cosmos-reason2)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-VL-2B-Instruct](../documents-text/document-question-answering-legacy.md#qwen3-vl-2b-instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47074652) · [2](https://news.ycombinator.com/item?id=47100098) · [3](https://news.ycombinator.com/item?id=47363419) · [4](https://github.com/nvidia-cosmos/cosmos-reason2/issues/29)
- **Popularity:** 461 GitHub stars · 462 Hugging Face likes · 408,687 recent downloads · licence on record: other

### Cosmos-Reason2-32B (Q4_K_M GGUF)

**neural-model** · by NVIDIA · 32B params · needs about 21 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: NVIDIA Open Model License (other) · released 2026-04 · active

- **What it does:** Physical-AI reasoning VLM for video and image understanding, embodied planning and data curation.
- **Good at:** Physical common sense, spatio-temporal reasoning over video, robot task planning.
- **Weak at:** Needs a 24 GB+ card or 32 GB Mac with little headroom; Q4_K_M file is 19.8 GB before context.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Cosmos-Reason2-32B) · [Repo](https://huggingface.co/mradermacher/Cosmos-Reason2-32B-GGUF)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-VL-32B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct)
- **Popularity:** 18 Hugging Face likes · 71,232 recent downloads · licence on record: other

### Embodied-R1 and Embodied-R1.5

**neural-model** · by Tsinghua / OpenMOSS (IffYuan) · 4.1B (3B-class v1); 8B for R1.5 params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: other (check model card; code Apache-2.0) · released 2025-06 · active

- **What it does:** A Qwen2-VL based model trained with reinforcement learning to output manipulation-relevant points and trajectories; R1.5 adds an 8B SFT model and a LIBERO policy.
- **Good at:** Pointing for manipulation (where to grasp, where to place) via RL-trained reasoning.
- **Weak at:** Model-card licence is not a standard open licence; no mainstream quantized builds seen.
- **What people say:** Users welcome the open release, but the Hugging Face collection ships without the training dataset. Another user asked for example code to convert the 2D visual trace into a 3D SE(3) trajectory.
- **Links:** [Hugging Face](https://huggingface.co/IffYuan/Embodied-R1-3B-v1) · [Repo](https://github.com/pickxiguapi/Embodied-R1) · [Paper](https://arxiv.org/abs/2508.13998) · [Home](https://embodied-r1.github.io)
- **Discussion:** [1](https://github.com/pickxiguapi/Embodied-R1/issues/4) · [2](https://github.com/pickxiguapi/Embodied-R1/issues/7)
- **Popularity:** 157 GitHub stars · 1 Hugging Face likes · 116 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Embodied-R1 is a 3B vision-language model (VLM) for general robotic manipulation.” [source](https://huggingface.co/IffYuan/Embodied-R1-3B-v1)

### HY-Embodied-0.5 (2B MoT)

**neural-model** · by Tencent Robotics X and HY Vision team · 2B (mixture-of-transformers; about 3.8B stored weights) params · needs about 9.1 GB of memory (estimate) · runs on nvidia · licence: other (Tencent licence in the repository LICENSE file) · released 2026-04 · active

- **What it does:** An image-text vision-language model for embodied perception and planning, built on a mixture-of-transformers design with latent tokens for each modality. The card describes a 2B edge variant and a larger 32B variant, and several robot VLA checkpoints are fine-tuned from it.
- **Good at:** Spatial and temporal perception of scenes and multi-step embodied reasoning as a planning front end.
- **Weak at:** Licence is a custom one, not a standard open licence; the card reports the model needs its own inference code.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/tencent/HY-Embodied-0.5) · [Paper](https://arxiv.org/abs/2604.07430)
- **Family** (as declared on Hugging Face): others here built on it: [Hy-Embodied-0.5-VLA (UMI / RoboTwin)](../robotics-games-simulation/robot-vision-language-action-policies.md#hy-embodied-05-vla-umi--robotwin)

### MiMo-Embodied-7B

**neural-model** · by Xiaomi MiMo · 8.3B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2025-11 · maintained

- **What it does:** A single VLM trained for both embodied tasks (planning, affordance, spatial) and autonomous-driving scene understanding, billed as the first open model to cover both.
- **Good at:** One model for robot and driving questions; permissive MIT licence; GGUF builds exist.
- **Weak at:** Evaluation code for the driving tasks has not been released, so claims are hard to check.
- **What people say:** GitHub issues ask for the evaluation code, report inference errors on the demo and mention a gap when users try to reproduce the published results.
- **Links:** [Hugging Face](https://huggingface.co/XiaomiMiMo/MiMo-Embodied-7B) · [Repo](https://github.com/XiaomiMiMo/MiMo-Embodied)
- **Discussion:** [1](https://github.com/XiaomiMiMo/MiMo-Embodied/issues/8) · [2](https://github.com/XiaomiMiMo/MiMo-Embodied/issues/9)
- **Popularity:** 415 GitHub stars · 77 Hugging Face likes · 2,482 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/XiaomiMiMo/MiMo-Embodied/issues/3) · [2](https://github.com/XiaomiMiMo/MiMo-Embodied/issues/4)

### Miril-DroneVLM-2B-2

**neural-model** · by Miril.ai · 2B-class (about 5.1B total with embeddings; Gemma 4 E2B base) params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu, phone · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** An aerial vision-language model: give it an overhead drone image and a plain-English question and it returns machine-readable JSON, one of a scene caption, an answer, a landing or delivery location, or a point on a target.
- **Good at:** Structured, software-friendly outputs from aerial imagery; ships bnb 4/8-bit, MLX and GGUF builds for edge deployment.
- **Weak at:** Civilian research model, explicitly not a flight-safety component; very new with little outside testing.
- **Research note (no link, unverified):** The model card itself says the typed output should go to an operator interface or separately validated application.
- **Links:** [Hugging Face](https://huggingface.co/MirilAI/Miril-DroneVLM-2B-2) · [Home](https://miril.ai)
- **Family** (as declared on Hugging Face): fine-tuned from [Gemma 4 E2B / E4B (audio input)](../speech-audio/small-audio-llms-and-speech-to-speech.md#gemma-4-e2b--e4b-audio-input)
- **Popularity:** 2 Hugging Face likes · 153 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “The target applications are civilian: delivery, first response, infrastructure inspection, agriculture, construction, mapping, and disaster recovery.” [source](https://huggingface.co/MirilAI/Miril-DroneVLM-2B-2)

### RoboBrain 2.5 (4B and 8B)

**neural-model** · by BAAI (Beijing Academy of AI) · 4.8B (4B) and 8.8B (8B-NV) params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Qwen3-VL based embodied brain that predicts 3D coordinates with depth, absolute-scale spatial measurements, manipulation trajectories and a dense temporal value (progress) signal for RL reward use.
- **Good at:** Spatial referring and trajectory prediction in 3D; task progress estimation usable as an RL reward; community GGUF builds exist.
- **Weak at:** Output is image-space or 3D points, so you must write the code that retargets to a robot; the 8B model card is gated on Hugging Face.
- **What people say:** A widely shared issue asks how model outputs connect to a Unitree G1; the authors answer that 2D points are re-targeted to 3D using the camera depth. Several threads are about installing the training stack.
- **Links:** [Hugging Face](https://huggingface.co/BAAI/RoboBrain2.5-4B) · [Repo](https://github.com/FlagOpen/RoboBrain2.5) · [Paper](https://arxiv.org/abs/2601.14352)
- **Discussion:** [1](https://github.com/FlagOpen/RoboBrain2.5/issues/16) · [2](https://github.com/FlagOpen/RoboBrain2.5/issues/26)
- **Popularity:** 1,157 GitHub stars · 16 Hugging Face likes · 731 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model can comprehend precise physical constraint instructions (e.g., "hovering 1-5 cm above").” [source](https://huggingface.co/BAAI/RoboBrain2.5-4B)
- **Discussions that name it:** [1](https://github.com/FlagOpen/RoboBrain2.5/issues/29) · [2](https://github.com/FlagOpen/RoboBrain2.5/issues/19) · [3](https://github.com/FlagOpen/RoboBrain2.5/issues/17)

### RoboBrain2.0-32B (Q4_K_M GGUF)

**neural-model** · by BAAI · 32B params · needs about 21 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** Embodied-brain VLM for pointing, affordance, trajectory and multi-step task planning.
- **Good at:** Spatial grounding, affordance and trajectory prediction for manipulation.
- **Weak at:** Older Qwen2.5-VL base; Q4_K_M is 19.9 GB, Q5_K_M 23.3 GB.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/BAAI/RoboBrain2.0-32B) · [Repo](https://huggingface.co/mradermacher/RoboBrain2.0-32B-GGUF)
- **Popularity:** 45 Hugging Face likes · 14 recent downloads · licence on record: apache-2.0

### RoboRefer (2B and 8B)

**neural-model** · by BUAA / BAAI collaborators (Zhoues) · 2B (NVILA-Lite based) and 8B params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-06 · maintained

- **What it does:** A spatial-referring VLM trained on the RefSpatial dataset to point at the object or free space described by a multi-step spatial instruction, optionally using a depth input.
- **Good at:** Multi-step spatial referring ('the cup to the left of the red box') with explicit reasoning; also used as a reasoning module inside BAAI's RoboBrain models.
- **Weak at:** Depth-aligned variants need a depth image; setup involves older transformers versions.
- **What people say:** Users asked whether the depth input is needed; the author points to an ablation showing it helps, and a user finds RGB-only still works reasonably.
- **Links:** [Hugging Face](https://huggingface.co/Zhoues/RoboRefer-2B-SFT) · [Repo](https://github.com/Zhoues/RoboRefer)
- **Family** (as declared on Hugging Face): fine-tuned from [NVILA-Lite 2B](../vision/small-vision-language-models-image-chat.md#nvila-lite-2b)
- **Discussion:** [1](https://github.com/Zhoues/RoboRefer/issues/10) · [2](https://github.com/Zhoues/RoboRefer/issues/4)
- **Popularity:** 270 GitHub stars · 8 Hugging Face likes · 109 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “RoboRefer-2B-SFT is an open-source vision-language model that is instruction-tuned on a mixture of RefSpatial datasets, instruction tuning, and referring datasets.” [source](https://huggingface.co/Zhoues/RoboRefer-2B-SFT)
- **Discussions that name it:** [1](https://github.com/Zhoues/RoboRefer/issues/15) · [2](https://github.com/Zhoues/RoboRefer/issues/11) · [3](https://github.com/Zhoues/RoboRefer/issues/23)

### RynnBrain 1.1 (2B and 9B)

**neural-model** · by Alibaba DAMO Academy · 2.2B (2B), 9B; a 122B-A10B MoE also exists but is too large params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** An egocentric, spatiotemporal embodied foundation model on Qwen3.5 backbones covering video understanding, grounding, native 3D and contact-point grounding, planning and navigation, with a companion RynnBrain-VLA for real-robot control.
- **Good at:** Small enough for a laptop GPU, strong at grounding and video over time, community GGUF builds exist; actively maintained with cookbooks.
- **Weak at:** Outputs are grounding and plans, not motor commands; newest checkpoints are still lightly reviewed by the community.
- **What people say:** The 2B checkpoint is by far the most downloaded of the embodied brains on Hugging Face. Issues ask for reproduction details for the 3D grounding evaluation and for the RynnBrain-VLA checkpoint and training code.
- **Links:** [Hugging Face](https://huggingface.co/Alibaba-DAMO-Academy/RynnBrain1.1-2B) · [Repo](https://github.com/alibaba-damo-academy/RynnBrain)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.5-2B (general VLM for document QA)](../documents-text/document-question-answering-legacy.md#qwen35-2b-general-vlm-for-document-qa)
- **Discussion:** [1](https://github.com/alibaba-damo-academy/RynnBrain/issues/8) · [2](https://github.com/alibaba-damo-academy/RynnBrain/issues/13)
- **Popularity:** 913 GitHub stars · 13 Hugging Face likes · 55,394 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/alibaba-damo-academy/RynnBrain/pull/11)

### RynnBrain-30B-A3B (Q4)

**neural-model** · by Alibaba DAMO Academy · 30B MoE (3B active) params · needs about 19 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** MoE embodied-perception and reasoning VLM based on Qwen3-VL-30B-A3B.
- **Good at:** Fast generation thanks to 3B active params; embodied QA and grounding.
- **Weak at:** Full 31B weights must be resident; bf16 is about 62 GB so use a quant (footprint is an estimate from the base Qwen3-VL-30B-A3B quants).
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Alibaba-DAMO-Academy/RynnBrain-30B-A3B)
- **Popularity:** 19 Hugging Face likes · 116 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “RynnBrain aims to serve as a physics-aware embodied brain: it observes egocentric scenes, grounds language to physical space and time, and supports downstream robotic systems with reliable localization and planning outputs.” [source](https://huggingface.co/Alibaba-DAMO-Academy/RynnBrain-30B-A3B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Locates objects, target areas, and predicts trajectories across long episodic context, enabling global spatial awareness.” [source](https://huggingface.co/Alibaba-DAMO-Academy/RynnBrain-30B-A3B)

### UnifoLM-ER-1 (4B)

**neural-model** · by Unitree Robotics · 4.4B (Qwen3-VL-4B base) params · needs about 9 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** An embodied-reasoning VLM from the humanoid vendor, trained on millions of samples of point prediction, object and 3D detection, trajectory prediction and spatial question answering.
- **Good at:** Spatial pointing and trajectory prediction aimed at Unitree robot stacks; part of a family with UnifoLM-VLA and UnifoLM-WMA models.
- **Weak at:** No quantized builds seen yet, so full bf16 is about 9 GB.
- **Research note (no link, unverified):** It is recent.
- **Links:** [Hugging Face](https://huggingface.co/unitreerobotics/UnifoLM-ER-1)
- **Popularity:** 12 Hugging Face likes · 253 recent downloads · licence on record: apache-2.0

### VLAC (vision-language-action critic, 2B)

**neural-model** · by Shanghai AI Laboratory (InternRobotics) · 2B params · needs about 5.3 GB of memory (estimate) · runs on nvidia · licence: cc-by-nc-sa-4.0 · released 2025-09 · maintained

- **What it does:** A pairwise critic built on a vision-language backbone that estimates task progress and judges task completion from images and a task description. It is meant to give dense reward signals for real-world robot reinforcement learning and to filter low-quality demonstrations. The card also announces an 8B variant.
- **Good at:** Scoring trajectories and progress frames for reward shaping or data curation.
- **Weak at:** Not a policy by itself in the 2B release; non-commercial licence.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/InternRobotics/VLAC) · [Paper](https://arxiv.org/abs/2509.15937)

### RoboBrain 2.0 (3B and 7B)

**neural-model** · by BAAI · 3.8B and 7B (a 32B size also exists but is too large) params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-06 · superseded

- **What it does:** Previous generation of the BAAI embodied brain: spatial understanding, pointing, affordances and multi-step planning from images and video.
- **Good at:** Widely quantized (several GGUF uploads) so easy to try in llama.cpp-class runtimes.
- **Weak at:** Superseded by 2.5 which adds depth-aware 3D outputs and value prediction.
- **What people say:** Users in the 2.5 tracker still reference the 2.0 G1 demo and ask for the robot-side integration code, which has not been published.
- **Links:** [Hugging Face](https://huggingface.co/BAAI/RoboBrain2.0-3B) · [Repo](https://github.com/FlagOpen/RoboBrain2.0)
- **Discussion:** [1](https://github.com/FlagOpen/RoboBrain2.5/issues/16)
- **Popularity:** 1,157 GitHub stars · 21 Hugging Face likes · 203 recent downloads · licence on record: apache-2.0

### VeBrain

**neural-model** · by OpenGVLab (Shanghai AI Lab) · 8.3B params · needs about 9 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (weights); MIT (code) · released 2025-10 · stale

- **What it does:** A multimodal model that unifies perception, reasoning and robot control by casting control as text-based tasks on keypoints, targeting legged robots and robot arms.
- **Good at:** Joint 'see, think, control' formulation for several robot types.
- **Weak at:** Repo last updated 2025-06; 8-bit loading is needed to fit comfortably in 16 GB and no community quantized builds were found.
- **Research note (no link, unverified):** Usage is mostly through the HF download count.
- **Links:** [Hugging Face](https://huggingface.co/OpenGVLab/VeBrain) · [Repo](https://github.com/OpenGVLab/VeBrain)
- **Popularity:** 87 GitHub stars · 2,068 recent downloads · licence on record: apache-2.0

## Where to watch

- BAAI FlagOpen
- Alibaba-DAMO-Academy on Hugging Face
- nvidia-cosmos
- Unitree UnifoLM releases
- Hugging Face models tagged robotics + image-text-to-text
- r/robotics
- r/LocalLLaMA
- Isaac-0.5 (Perceptron, 36B, Apache-2.0): bf16 is 71 GB; no verified GGUF so left out until a Q4 exists.
