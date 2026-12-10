# Robot vision-language-action policies

*Family: [Robotics, games & simulation](README.md) · 40 entries · maturity: moving-fast · researched 2026-12-10*

Takes camera images, robot state and a text instruction and outputs motor or gripper commands, usually as short chunks of future actions.

**Uses:** Teaching a hobby arm (SO-100/SO-101) to pick and place from a few dozen demonstrations; Research on generalist manipulation across robot bodies; Edge deployment on Jetson boards for lab or warehouse arms; Humanoid and bimanual manipulation research

## State of play

The Hugging Face LeRobot library has become the common home: SmolVLA, pi0 and pi0.5, GR00T, X-VLA, WALL-OSS, LingBot-VLA and Cosmos policies are all packaged there, with per-benchmark checkpoints. Models in the 0.2B-4B range are now the ones people actually fine-tune at home; the 7B generation (OpenVLA, RDT2, MolmoAct) needs 4-bit quantization to fit 16 GB. A newer class called world-action models (FLUX.3 Action, Cosmos3 policies, DreamZero, Bagel-Robotics-1) bolts a video-prediction backbone onto the policy; most of those are 7B or larger. Practitioner reports in GitHub issues are mostly about plumbing rather than ideas: mismatched normalizers and camera slots in LeRobot checkpoints, LoRA fine-tunes that look good on loss but fail closed-loop, library-version breakages that silently ignore the image (OpenVLA on newer transformers), and a PyTorch-vs-JAX gap for pi0.5. An independent real-robot benchmark run on a Franka arm (PhAIL, posted to Hacker News) found all open models far slower than a human teleoperator on warehouse bin picking, so treat demo videos with caution. Classical ACT and Diffusion Policy remain the sturdy baselines for narrow single-task setups.

## What's still missing

No small VLA has independent real-robot evidence of broad generalization; GR00T 2 (a world-action model) was announced in November 2026 but weights were not confirmed. Safety stops, calibrated uncertainty and 16 GB-class world-action models are still missing.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ACT (Action Chunking Transformer)](#act-action-chunking-transformer) | neural-model | 1 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 (LeRobot port) | maintained |
| [Alpamayo 2 Edge for Robotics](#alpamayo-2-edge-for-robotics) | neural-model | 5.3 GB | ≤16 GB | nvidia | NVIDIA One-Way Noncommercial License (weights); Apache 2.0 (source code) | active |
| [Bagel-Robotics-1](#bagel-robotics-1) | neural-model | ? | ? | nvidia | Bagel Labs Research License 1.0 (free for non-commercial research; commercial needs a deal) | active |
| [Cosmos3 policies (Edge / Nano)](#cosmos3-policies-edge--nano) | neural-model | 10 GB | ≤16 GB | nvidia | OpenMDW-1.1 | active |
| [Diffusion Policy and VQ-BeT (LeRobot ports)](#diffusion-policy-and-vq-bet-lerobot-ports) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 (LeRobot checkpoints); original Diffusion Policy repo is MIT-style | maintained |
| [dobb-e (Home Pretrained Representations)](#dobb-e-home-pretrained-representations) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [Dream-VLA-7B](#dream-vla-7b) | neural-model | 10 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [F1-VLA](#f1-vla) | neural-model | 11.6 GB | ≤16 GB | nvidia | cc-by-nc-sa-4.0 | maintained |
| [FLUX.3 Action](#flux3-action) | neural-model | 10 GB | ≤16 GB | nvidia | FLUX Kommunity licence (gated, check the commercial terms) | active |
| [GigaBrain-0.7 and Giga-World-Policy](#gigabrain-07-and-giga-world-policy) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [GR00T N1.7 (and N1.5 / N1.6)](#gr00t-n17-and-n15--n16) | neural-model | 8 GB | ≤16 GB | nvidia | N1.7: NVIDIA Open Model License; N1.5 is under the NVIDIA one-way non-commercial licence (trap); N1.6 card states no licence in its metadata | active |
| [Hy-Embodied-0.5-VLA (UMI / RoboTwin)](#hy-embodied-05-vla-umi--robotwin) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [InternVLA-A1-3B](#internvla-a1-3b) | neural-model | 6 GB | ≤16 GB | nvidia | CC-BY-NC-SA-4.0 (non-commercial) | active |
| [LabVLA-5B-Base](#labvla-5b-base) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | active |
| [LeRobot](#lerobot) | library | 2 GB | ≤16 GB | nvidia, apple, cpu, amd | Apache-2.0 | active |
| [LightNav-0](#lightnav-0) | neural-model | 6 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [LightNav-0.5](#lightnav-05) | neural-model | 9.1 GB | ≤16 GB | nvidia | other | active |
| [LingBot-VLA v2](#lingbot-vla-v2) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 (LeRobot base checkpoint) | active |
| [MiniCPM-RobotManip / MiniCPM-RobotTrack](#minicpm-robotmanip--minicpm-robottrack) | neural-model | 4 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [MolmoAct / MolmoAct2](#molmoact--molmoact2) | neural-model | 6 GB | ≤16 GB | nvidia | Apache-2.0 on MolmoAct-7B-D; the MolmoAct2 metadata states no licence, check the card | active |
| [MoveIt 2 with OMPL and Pinocchio](#moveit-2-with-ompl-and-pinocchio) | classical-method | 1 GB | ≤16 GB | cpu | BSD-style (OMPL 3-clause BSD; Pinocchio BSD-2-Clause; MoveIt 2 is open source for commercial use) | active |
| [openpie-0.6](#openpie-06) | neural-model | 18.5 GB | 32 GB class | nvidia | Apache-2.0 | active |
| [pi0 / pi0.5 (openpi)](#pi0--pi05-openpi) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 (openpi code and base weights); LeRobot ports (lerobot/pi0_base, pi05_base) are tagged 'gemma' on Hugging Face because they derive from PaliGemma | active |
| [pi0-FAST and the FAST action tokenizer](#pi0-fast-and-the-fast-action-tokenizer) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [RDT-1B and RDT2](#rdt-1b-and-rdt2) | neural-model | 8 GB | ≤16 GB | nvidia | MIT (RDT-1B); Apache-2.0 (RDT2) | maintained |
| [RynnBrain 1.1 (2B)](#rynnbrain-11-2b) | neural-model | 5 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [SmolVLA](#smolvla) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [SpatialVLA, UniVLA, NORA, FLOWER, MiniVLA, TinyVLA](#spatialvla-univla-nora-flower-minivla-tinyvla) | neural-model | 3 GB | ≤16 GB | nvidia | SpatialVLA MIT; UniVLA Apache-2.0; MiniVLA and FLOWER MIT; NORA card says 'More Information Needed' | maintained |
| [TurboVLA](#turbovla) | neural-model | 1 GB | ≤16 GB | nvidia | unknown (paper states none; check the GitHub repository) | active |
| [UnifoLM-VLA-Base and UnifoLM-WMA-0](#unifolm-vla-base-and-unifolm-wma-0) | neural-model | 22.8 GB | 32 GB class | nvidia | UnifoLM-WMA-0 is tagged Apache-2.0 (gated); UnifoLM-VLA-Base shows no licence tag | active |
| [VITRA-VLA-3B](#vitra-vla-3b) | neural-model | 7 GB | ≤16 GB | nvidia | MIT | maintained |
| [VLA-0-Smol](#vla-0-smol) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [VLA-Adapter](#vla-adapter) | neural-model | 3 GB | ≤16 GB | nvidia | MIT | maintained |
| [VLA-JEPA](#vla-jepa) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [WALL-OSS](#wall-oss) | neural-model | 6 GB | ≤16 GB | nvidia | not stated in Hub metadata; check the repo | active |
| [X-VLA](#x-vla) | neural-model | 3 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Xiaomi-Robotics-0 (LIBERO checkpoint)](#xiaomi-robotics-0-libero-checkpoint) | neural-model | 11.3 GB | ≤16 GB | nvidia | apache-2.0 | active |
| [Magma-8B](#magma-8b) | neural-model | 6 GB | ≤16 GB | nvidia | MIT | stale |
| [Octo](#octo) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | superseded |
| [OpenVLA and OpenVLA-OFT](#openvla-and-openvla-oft) | neural-model | 5 GB | ≤16 GB | nvidia | MIT | superseded |

## Entries

### ACT (Action Chunking Transformer)

**neural-model** · by Stanford (ALOHA) / LeRobot · ~0.05B params · needs about 1 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 (LeRobot port) · released 2023-04 · maintained

- **What it does:** A small CVAE-transformer imitation policy that predicts chunks of future joint actions from camera images; trains from scratch per task in an hour or two.
- **Good at:** Narrow single-task manipulation with 50 or so demonstrations; light enough to run on a laptop and the standard SO-101 tutorial policy.
- **Weak at:** No language conditioning and little generalization beyond the demonstrated task.
- **What people say:** Cloud vendors' LeRobot tutorials validate ACT alongside pi0.5 and GR00T on SO-101, and the PhAIL benchmark included it as the non-VLA baseline. It is the one most people say works out of the box.
- **Links:** [Hugging Face](https://huggingface.co/lerobot/act_aloha_sim_transfer_cube_human) · [Repo](https://github.com/huggingface/lerobot)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47589797) · [2](https://aws.amazon.com/blogs/physical-ai/train-vla-models-with-hugging-face-lerobot-on-amazon-sagemaker-ai/)
- **Popularity:** 29,215 GitHub stars · 40 Hugging Face likes · 5,046 recent downloads · licence on record: apache-2.0

### Alpamayo 2 Edge for Robotics

**neural-model** · by NVIDIA · 2.6B params · needs about 5.3 GB of memory (estimate) · runs on nvidia · licence: NVIDIA One-Way Noncommercial License (weights); Apache 2.0 (source code) · released 2026-12-01 · active

- **What it does:** Predicts eight body-frame waypoints for robot navigation from a short history of camera frames and a goal, either a natural-language instruction (indoor) or a point ahead on a path (offroad). It can also answer text questions about camera images.
- **Good at:** Compact pretrained starting point for waypoint-based navigation from camera views, and for fine-tuning to a specific robot's camera setup and dynamics.
- **Weak at:** Non-commercial research use only. Needs a separate motion controller to execute the waypoints. Its embodiment-specific fine-tuning is required for new robots, and the code repo uses only the front camera view.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Alpamayo2-Edge-Robotics)
- **Family** (as declared on Hugging Face): fine-tuned from [nvidia/Cosmos3-Edge](https://huggingface.co/nvidia/Cosmos3-Edge)
- **How it works, from the project's page** (picked by a model, not rewritten): “NVIDIA Alpamayo 2 Edge for Robotics is a 2.6B-parameter vision-language-action model for embodied navigation across indoor and outdoor environments.” [source](https://huggingface.co/nvidia/Alpamayo2-Edge-Robotics)

### Bagel-Robotics-1

**neural-model** · by Bagel Labs · unknown params · memory need unknown · runs on nvidia · licence: Bagel Labs Research License 1.0 (free for non-commercial research; commercial needs a deal) · released 2026-11 · active

- **What it does:** A world-action model tagged for bimanual manipulation and model compression, with inference adapter and re-evaluation scripts.
- **Good at:** Reproducible evaluation tooling is part of the release.
- **Weak at:** Research-only licence and a brand new release with no community yet.
- **Research note (no link, unverified):** Its sibling worlddit repository already has large download counts.
- **Links:** [Hugging Face](https://huggingface.co/bageldotcom/Bagel-Robotics-1)
- **Popularity:** 20 Hugging Face likes · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Bagel-Robotics-1 is Bagel Labs’ open-weight world-action model for bimanual robot manipulation.” [source](https://huggingface.co/bageldotcom/Bagel-Robotics-1)
- **When to use it, from the project's page** (picked by a model, not rewritten): “In RoboDojo-Sim, Bagel-Robotics-1 uses both arms of an ARX X5 to build a tower.” “The grippers lift a wooden board together and place it across two supports.” “The robot places capped tubes upright in a rack.” [source](https://huggingface.co/bageldotcom/Bagel-Robotics-1)

### Cosmos3 policies (Edge / Nano)

**neural-model** · by NVIDIA · 3.9B (Edge), 15.8B (Nano) params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: OpenMDW-1.1 · released 2026-07 · active

- **What it does:** World-action models built on NVIDIA's Cosmos video backbone, with DROID and LIBERO policy checkpoints. The Edge variant is the one sized for local hardware; Nano is too large unless heavily quantized. Note: the 15.8B Nano variant is only feasible at 8-bit or lower and is borderline for 16 GB; only Edge is comfortable.
- **Good at:** Video-prediction-backed policies from the Cosmos ecosystem.
- **Weak at:** Heavy compared with SmolVLA; Nano (15.8B) does not fit 16 GB without aggressive quantization.
- **Research note (no link, unverified):** LeRobot has added LIBERO checkpoints; community GGUF conversions have appeared.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID)
- **Popularity:** 16 Hugging Face likes · 3,624 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Cosmos3 is an Omni-modal foundation model built on a Mixture-of-Transformers (MoT) architecture consisting of two complementary transformer towers: an autoregressive transformer for discrete token generation and a diffusion transformer for continuous multimodal generation.” [source](https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID)

### Diffusion Policy and VQ-BeT (LeRobot ports)

**neural-model** · by Columbia / Stanford; ported by LeRobot · 0.26B (Diffusion Policy PushT); 0.04B (VQ-BeT PushT) params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 (LeRobot checkpoints); original Diffusion Policy repo is MIT-style · released 2023-03 · maintained

- **What it does:** Policies that generate action sequences by denoising (Diffusion Policy) or by predicting discrete action tokens with behaviour transformers (VQ-BeT); trained per task from demonstrations.
- **Good at:** Multimodal action distributions in contact-rich tasks like pushing; robust single-task baselines.
- **Weak at:** Slow multi-step denoising at inference for the diffusion variant; no language input.
- **Research note (no link, unverified):** Mostly encountered as the PushT reference checkpoints and in LeRobot tutorials.
- **Links:** [Hugging Face](https://huggingface.co/lerobot/diffusion_pusht)
- **Popularity:** 67 Hugging Face likes · 4,633 recent downloads · licence on record: apache-2.0

### dobb-e (Home Pretrained Representations)

**neural-model** · by NYU (Lerrel Pinto lab) · 21M params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-11 · maintained

- **What it does:** A small visual representation (ResNet-class, trained on home videos) used as a frozen backbone for imitation learning in household robots; part of the Dobb-E open home-robot stack.
- **Good at:** Tiny, fast, runs anywhere; used as a drop-in visual encoder.
- **Weak at:** A vision encoder only; not a language-conditioned policy.
- **Research note (no link, unverified):** It still gets about 42K downloads on the Hub, mostly as a pretrained backbone dependency (Hub stat, not a thread).
- **Links:** [Hugging Face](https://huggingface.co/notmahi/dobb-e) · [Paper](https://arxiv.org/abs/2311.16098)
- **Popularity:** 87 Hugging Face likes · 166 recent downloads · licence on record: mit

### Dream-VLA-7B

**neural-model** · by Dream-org · 8.3B (diffusion language model backbone) params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** A VLA built on a diffusion language model (Dream-VL-7B) instead of an autoregressive one, predicting action chunks by iterative denoising. Needs custom code to load.
- **Good at:** A different backbone family from the usual PaliGemma/Qwen VLAs; a LoRA derivative (Jocasta-diff-VLA) exists for robosuite.
- **Weak at:** Needs trust_remote_code; roughly 17 GB in bf16 so a quantized or 8-bit load is needed for 16 GB.
- **Research note (no link, unverified):** Hub page shows about 2.2K downloads and 24 likes.
- **Links:** [Hugging Face](https://huggingface.co/Dream-org/Dream-VLA-7B) · [Paper](https://arxiv.org/abs/2512.22615)
- **Family** (as declared on Hugging Face): fine-tuned from [Dream-org/Dream-VL-7B](https://huggingface.co/Dream-org/Dream-VL-7B)
- **Popularity:** 24 Hugging Face likes · 85 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The model takes language instructions and camera images as input and generates robot actions.” [source](https://huggingface.co/Dream-org/Dream-VLA-7B)

### F1-VLA

**neural-model** · by Shanghai AI Laboratory (InternRobotics) · about 4B params · needs about 11.6 GB of memory (estimate) · runs on nvidia · licence: cc-by-nc-sa-4.0 · released 2025-09 · maintained

- **What it does:** A vision-language-action model with three expert transformers for understanding, visual generation and action. It predicts future visual frames and uses them to plan the action sequence, which the authors call predictive inverse dynamics.
- **Good at:** Manipulation tasks where predicted visual foresight is used to guide control.
- **Weak at:** Non-commercial licence; the card shows real-robot demonstrations on several platforms without a standard benchmark table.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/InternRobotics/F1-VLA) · [Paper](https://arxiv.org/abs/2509.06951)

### FLUX.3 Action

**neural-model** · by Black Forest Labs · 7.0B params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: FLUX Kommunity licence (gated, check the commercial terms) · released 2026-09 · active

- **What it does:** A world-action model from an image-generation lab: base, SO-101 and DROID variants packaged for LeRobot.
- **Good at:** Strong visual priors from video-model pre-training; SO-101 variant targets hobby arms.
- **Weak at:** 7B parameters in bf16 is about 14 GB, so use 8-bit for a 16 GB card; gated licence.
- **Research note (no link, unverified):** A lot of likes for a robotics release.
- **Links:** [Hugging Face](https://huggingface.co/black-forest-labs/flux-3-action-so101)
- **Family** (as declared on Hugging Face): fine-tuned from [black-forest-labs/flux-3-action-base](https://huggingface.co/black-forest-labs/flux-3-action-base)
- **Popularity:** 68 Hugging Face likes · 766 recent downloads · licence on record: other

### GigaBrain-0.7 and Giga-World-Policy

**neural-model** · by GigaAI · 4.1B (GigaBrain-0.7 base); 6.0B (Giga-World-Policy-0.5) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** Open embodied-AI models from GigaAI: a VLA base and a world-model-based policy that predicts future video alongside actions.
- **Good at:** Permissive licence and a diffusers-compatible release.
- **Weak at:** Giga-World-Policy at 6B needs 8-bit loading for 16 GB.
- **Research note (no link, unverified):** Moderate download counts on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/open-gigaai/GigaBrain-0.7-3.5B-Base)
- **Popularity:** 12 Hugging Face likes · 4,836 recent downloads · licence on record: apache-2.0

### GR00T N1.7 (and N1.5 / N1.6)

**neural-model** · by NVIDIA · 3.1B (N1.7), 3.3B (N1.6), 2.7B (N1.5) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: N1.7: NVIDIA Open Model License; N1.5 is under the NVIDIA one-way non-commercial licence (trap); N1.6 card states no licence in its metadata · released 2026-02 · active

- **What it does:** Humanoid-oriented VLA that pairs a SigLIP2 vision-language backbone with a diffusion-transformer action head. Isaac-GR00T includes fine-tuning recipes for SO-100/SO-101, Unitree G1 and benchmark suites, plus ONNX/TensorRT deployment aimed at Jetson.
- **Good at:** NVIDIA toolchain integration (Isaac Sim, synthetic data, Jetson deployment) and a steady release cadence.
- **Weak at:** Licence differences between versions; fine-tuning guidance is thin on memory use; some training bugs (history frames, gradient checkpointing on the action head) show up in issues.
- **What people say:** Guides describe GR00T as the natural choice when a project already depends on Isaac and sim-to-real, and as needing more compute than SmolVLA. The Isaac-GR00T issue tracker is mostly about dataset conversion and delta-index bugs, benchmark reproducibility, G1 joint ordering and a request to clarify the N1.7 weights licence.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/GR00T-N1.7-3B) · [Repo](https://github.com/NVIDIA/Isaac-GR00T)
- **Discussion:** [1](https://github.com/NVIDIA/Isaac-GR00T/issues) · [2](https://news.ycombinator.com/item?id=47589797)
- **Popularity:** 8,436 GitHub stars · 200 Hugging Face likes · 30,578 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Isaac GR00T N1.7 is the medium-sized version of our model built using pre-trained vision and language encoders, and uses a flow matching action transformer to model a chunk of actions conditioned on vision, language and proprioception.” [source](https://huggingface.co/nvidia/GR00T-N1.7-3B)
- **Discussions that name it:** [1](https://github.com/NVIDIA/Isaac-GR00T/issues/249) · [2](https://github.com/NVIDIA/Isaac-GR00T/issues/136) · [3](https://github.com/NVIDIA/Isaac-GR00T/issues/324) · [4](https://github.com/NVIDIA/Isaac-GR00T/issues/251) · [5](https://github.com/NVIDIA/Isaac-GR00T/issues/65)

### Hy-Embodied-0.5-VLA (UMI / RoboTwin)

**neural-model** · by Tencent · 4.5B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-06 · active

- **What it does:** VLA checkpoints fine-tuned from Tencent's HY-Embodied-0.5 embodied model, one for bimanual UMI-style data and one for the RoboTwin sim benchmark.
- **Good at:** Bimanual manipulation; Apache licence.
- **Weak at:** Task-specific checkpoints rather than a general base policy.
- **Research note (no link, unverified):** Hub page shows about 1.3K downloads and 15 likes on the UMI checkpoint.
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hy-Embodied-0.5-VLA-UMI) · [Paper](https://arxiv.org/abs/2606.14409)
- **Family** (as declared on Hugging Face): fine-tuned from [HY-Embodied-0.5 (2B MoT)](../robotics-games-simulation/embodied-reasoning-drone-and-driving-scene-vlms-robobrain-rynnbrain-ua.md#hy-embodied-05-2b-mot)
- **Popularity:** 15 Hugging Face likes · 173 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce Hy-Embodied-0.5-VLA (Hy-VLA) — an end-to-end Vision-Language-Action system that spans the full robot learning stack: data collection, model design, pre-training, supervised fine-tuning, RL post-training, and real-world deployment.” [source](https://huggingface.co/tencent/Hy-Embodied-0.5-VLA-UMI)

### InternVLA-A1-3B

**neural-model** · by InternRobotics (Shanghai AI Lab) · 3.2B params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2026-01 · active

- **What it does:** Qwen3-VL-2B based VLA that unifies scene understanding, future-frame generation and action prediction.
- **Good at:** Joint prediction of video and actions in a 3B package.
- **Weak at:** Non-commercial licence.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/InternRobotics/InternVLA-A1-3B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-VL-2B-Instruct](../documents-text/document-question-answering-legacy.md#qwen3-vl-2b-instruct)
- **Popularity:** 40 Hugging Face likes · 83 recent downloads · licence on record: cc-by-nc-sa-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “InternVLA-A1 integrates understanding, generation, and action experts via a Mixture-of-Transformers (MoT) framework, which synergizes MLLMs' semantic reasoning with world-model-style dynamics prediction to guide action execution.” [source](https://huggingface.co/InternRobotics/InternVLA-A1-3B)

### LabVLA-5B-Base

**neural-model** · by ZJU NLP (zjunlp) · 4.7B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2026-06 · active

- **What it does:** A VLA base model aimed at laboratory automation (pipetting, bench tasks), with a public demo Space.
- **Good at:** A niche domain, wet-lab robotics, with an MIT licence.
- **Weak at:** Very new; no independent reports found.
- **Research note (no link, unverified):** Hub page shows 527 downloads and 36 likes.
- **Links:** [Hugging Face](https://huggingface.co/zjunlp/LabVLA-5B-Base) · [Paper](https://arxiv.org/abs/2606.13578)
- **Popularity:** 36 Hugging Face likes · 57 recent downloads · licence on record: mit

### LeRobot

**library** · by Hugging Face · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu, amd · licence: Apache-2.0 · released 2024-05 · active

- **What it does:** The PyTorch library and dataset format for low-cost robots: teleoperation, data recording, training and evaluation of ACT, Diffusion Policy, SmolVLA, pi0, GR00T, X-VLA and more.
- **Good at:** A single CLI and Hub-hosted datasets so most open policies can be tried with the same code.
- **Weak at:** Rapid change means checkpoints, normalizers and camera-name conventions drift between releases.
- **What people say:** The issue tracker is large and active; many reports are about normalization, evaluation seeds and camera mapping rather than the models themselves.
- **Links:** [Repo](https://github.com/huggingface/lerobot)
- **Discussion:** [1](https://github.com/huggingface/lerobot/issues?q=smolvla+is%3Aissue&type=issues)
- **Popularity:** 29,215 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “LeRobot aims to provide models, datasets, and tools for real-world robotics in PyTorch.” “LeRobot provides a unified Robot class interface that decouples control logic from hardware specifics.” [source](https://github.com/huggingface/lerobot)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49117697) · [2](https://news.ycombinator.com/item?id=49709379)

### LightNav-0

**neural-model** · by LightOriginsHQ · 4.8B (Qwen3-VL-4B base) params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** A Qwen3-VL-4B fine-tune for embodied navigation: vision-language navigation and visual tracking, outputting navigation actions.
- **Good at:** Navigation and target-following, not arm manipulation; loads with standard transformers.
- **Weak at:** Not a manipulation policy; real-robot reports not found.
- **Research note (no link, unverified):** Hub page shows about 6.2K downloads and 37 likes.
- **Links:** [Hugging Face](https://huggingface.co/LightOriginsHQ/LightNav-0)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-VL 4B Instruct](../how-people-use-them-app-level-categories/nvr-camera-ai-descriptions.md#qwen3-vl-4b-instruct)
- **Popularity:** 37 Hugging Face likes · 2,152 recent downloads · licence on record: apache-2.0

### LightNav-0.5

**neural-model** · by Light Origins · 4.5B params · needs about 9.1 GB of memory (estimate) · runs on nvidia · licence: other · released 2026-12 · active

- **What it does:** Navigation model that follows long language instructions, searches for open-vocabulary objects, tracks people, and outputs short chains of robot-local waypoints. It works across camera types (pinhole, fisheye, panorama, multi-camera rigs) and robot bodies.
- **Good at:** Instruction-following navigation, object-goal search, person tracking, and adapting to different cameras and robot body sizes and speeds, all with one set of weights.
- **Weak at:** Needs a robot-style setup with egocentric video at about 10 Hz and a body description; it is a navigation policy, not a general chat model. Needs the project's own inference code and vLLM serving.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/LightOriginsHQ/LightNav-0.5)
- **Popularity:** 20 Hugging Face likes · 49 recent downloads · licence on record: other

### LingBot-VLA v2

**neural-model** · by Robbyant (Ant Group) · 6.4B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (LeRobot base checkpoint) · released 2026-07 · active

- **What it does:** A VLA with a sparse mixture-of-experts action expert and future-prediction training using DINO-Video and depth cues, aimed at cross-embodiment real-world use. Packaged in LeRobot.
- **Good at:** Cross-embodiment scaling in the maker's description and an LeRobot-native release.
- **Weak at:** 6.4B total parameters means quantization for 16 GB.
- **Research note (no link, unverified):** Interest is visible on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/lerobot/lingbot_vla_v2_base)
- **Popularity:** 3 Hugging Face likes · 869 recent downloads · licence on record: apache-2.0

### MiniCPM-RobotManip / MiniCPM-RobotTrack

**neural-model** · by OpenBMB · 1.5B (RobotManip); 0.45B (RobotTrack) params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** MiniCPM-based edge VLAs: RobotManip for manipulation and RobotTrack for visual target tracking and following.
- **Good at:** Small sizes with permissive licence from a lab known for on-device models.
- **Weak at:** New, with few third-party fine-tuning reports.
- **Research note (no link, unverified):** RobotManip gathered over a hundred likes on the Hub within weeks.
- **Links:** [Hugging Face](https://huggingface.co/openbmb/MiniCPM-RobotManip)
- **Popularity:** 118 Hugging Face likes · 302 recent downloads · licence on record: apache-2.0

### MolmoAct / MolmoAct2

**neural-model** · by Allen Institute for AI · 8.1B (MolmoAct-7B-D); 5.4B (MolmoAct2) params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 on MolmoAct-7B-D; the MolmoAct2 metadata states no licence, check the card · released 2025-08 · active

- **What it does:** An 'action reasoning' VLA that first predicts depth and a visual trace in image space, then actions. MolmoAct2 adds LIBERO and SO-100/101 fine-tuned checkpoints.
- **Good at:** Interpretable intermediate plan (you can see where it intends to move) and open data and training code from AI2.
- **Weak at:** Larger than the sub-4B models and needs 4-bit or 8-bit loading for a 16 GB card.
- **Research note (no link, unverified):** Low-volume discussion; it shows up mainly as one of the models in LeRobot-adjacent evaluation lists.
- **Links:** [Hugging Face](https://huggingface.co/allenai/MolmoAct2) · [Paper](https://arxiv.org/abs/2509.11480v2)
- **Popularity:** 37 Hugging Face likes · 2,352 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “MolmoAct2 is an open vision-language-action model for robot control.” [source](https://huggingface.co/allenai/MolmoAct2)

### MoveIt 2 with OMPL and Pinocchio

**classical-method** · by community (PickNik, INRIA/CNRS and others) · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-style (OMPL 3-clause BSD; Pinocchio BSD-2-Clause; MoveIt 2 is open source for commercial use) · released 2011 · active

- **What it does:** Classic sampling-based motion planning (OMPL), kinematics and dynamics (Pinocchio) and the MoveIt manipulation stack: collision-free trajectories with no learned model.
- **Good at:** Guaranteed collision checks, repeatable trajectories and no training data; the standard in industry arms.
- **Weak at:** Needs an accurate model of the robot and scene; cannot interpret an instruction or cope with unseen objects the way VLAs try to.
- **Research note (no link, unverified):** The claim that classical planning stays the safer choice for fixed workcells comes from the maintainers' own framing of commercial use.
- **Links:** [Repo](https://github.com/moveit/moveit2)
- **Popularity:** 2,136 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/moveit/moveit2/pull/2224) · [2](https://github.com/moveit/moveit2/pull/1546) · [3](https://github.com/moveit/moveit2/pull/2594) · [4](https://github.com/moveit/moveit2/pull/488) · [5](https://github.com/moveit/moveit2/pull/46)

### openpie-0.6

**neural-model** · by exla-ai · unknown (pi0-style) params · needs about 18.5 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** A community pi0-style policy with RL-from-experience (RECAP) training, shown on the ALOHA sim transfer-cube task.
- **Good at:** An example of applying reinforcement learning on top of a VLA.
- **Weak at:** Sim-only evidence from the model card tags; size not stated in Hub metadata.
- **Research note (no link, unverified):** Hub page shows 1.0K downloads and 40 likes.
- **Links:** [Hugging Face](https://huggingface.co/exla-ai/openpie-0.6)
- **Popularity:** 40 Hugging Face likes · 138 recent downloads · licence on record: apache-2.0

### pi0 / pi0.5 (openpi)

**neural-model** · by Physical Intelligence · 3.5B (pi0), 3.6B (pi0.5) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (openpi code and base weights); LeRobot ports (lerobot/pi0_base, pi05_base) are tagged 'gemma' on Hugging Face because they derive from PaliGemma · released 2025-02 · active

- **What it does:** PaliGemma-based VLA with a flow-matching action expert; pi0.5 adds open-world generalization training. openpi ships JAX and PyTorch code and base plus DROID/LIBERO fine-tuned checkpoints.
- **Good at:** The strongest widely available open generalist base for fine-tuning on a new robot; handles long tasks and varied scenes better than the small VLAs according to community comparisons.
- **Weak at:** Needs more than 8 GB for inference and far more for fine-tuning (openpi documents 22 GB+ for LoRA); LoRA runs can diverge from full fine-tunes in closed-loop behaviour.
- **What people say:** openpi issues are dominated by fine-tuning questions: LoRA and full fine-tune with near-identical loss but very different real success, PyTorch vs JAX results differing on LIBERO, NCCL crashes on multi-GPU training, Jetson Orin deployment trouble, and a few security notes about the unauthenticated policy server. The PhAIL real-robot benchmark post tested pi0.5 against GR00T, ACT and SmolVLA on one Franka arm.
- **Links:** [Hugging Face](https://huggingface.co/lerobot/pi05_base) · [Repo](https://github.com/Physical-Intelligence/openpi)
- **Family** (as declared on Hugging Face): fine-tuned from [google/paligemma-3b-pt-224](https://huggingface.co/google/paligemma-3b-pt-224)
- **Discussion:** [1](https://github.com/Physical-Intelligence/openpi/issues) · [2](https://news.ycombinator.com/item?id=47589797) · [3](https://huggingface.co/lerobot/pi05_base/discussions)
- **Popularity:** 14,830 GitHub stars · 126 Hugging Face likes · 23,321 recent downloads · licence on record: gemma
- **Discussions that name it:** [1](https://github.com/Physical-Intelligence/openpi/issues/405) · [2](https://github.com/Physical-Intelligence/openpi/issues/379)

### pi0-FAST and the FAST action tokenizer

**neural-model** · by Physical Intelligence · 3.5B (pi0-FAST); tokenizer is tiny params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-01 · maintained

- **What it does:** FAST compresses continuous action chunks into discrete tokens (a DCT-based scheme) so an autoregressive VLM can predict them like text; pi0-FAST is the policy built on it. The tokenizer is also reused by other VLAs.
- **Good at:** Faster training than diffusion-style action heads and a clean way to give any language model an action vocabulary.
- **Weak at:** Autoregressive decoding is slower at inference than flow matching for long chunks.
- **What people say:** An openpi issue reports a config-only change lifting pi0-FAST results on LIBERO-10 well above the baseline, which suggests the shipped defaults leave performance on the table.
- **Links:** [Hugging Face](https://huggingface.co/physical-intelligence/fast) · [Repo](https://github.com/Physical-Intelligence/openpi)
- **Discussion:** [1](https://github.com/Physical-Intelligence/openpi/issues)
- **Popularity:** 14,830 GitHub stars · 191 Hugging Face likes · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The action tokenizer maps any sequence of robot actions into a sequence of dense, discrete action tokens for training autoregressive VLA models.” [source](https://huggingface.co/physical-intelligence/fast)
- **Discussions that name it:** [1](https://github.com/Physical-Intelligence/openpi/issues/405) · [2](https://github.com/Physical-Intelligence/openpi/issues/379)

### RDT-1B and RDT2

**neural-model** · by Tsinghua (Robotics Diffusion Transformer team) · 1.2B (RDT-1B); 8.3B (RDT2-VQ) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT (RDT-1B); Apache-2.0 (RDT2) · released 2024-08 · maintained

- **What it does:** A diffusion transformer for bimanual manipulation. RDT2 moves to a Qwen2.5-VL backbone with a discrete (VQ) variant and a flow-matching (FM) variant, trained on large handheld-gripper data.
- **Good at:** Bimanual tasks and zero-shot generalization on the maker's own hardware.
- **Weak at:** The 8.3B RDT2-VQ needs quantization for 16 GB cards; limited third-party reproduction.
- **What people say:** Users report fine-tuning is hard: one got a low success rate after fine-tuning the 170M and 1B models on a single arm, and another asked how to fine-tune in a relative action space. Others hit a corrupt demo zip, a robot wandering during MuJoCo inference, and questions about fitting the T5-XXL text encoder on a 24GB GPU.
- **Links:** [Hugging Face](https://huggingface.co/robotics-diffusion-transformer/RDT2-VQ) · [Repo](https://github.com/thu-ml/RoboticsDiffusionTransformer)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-VL 3B / 7B](../vision/small-vision-language-models-image-chat.md#qwen25-vl-3b--7b)
- **Discussion:** [1](https://github.com/thu-ml/RoboticsDiffusionTransformer/issues/20) · [2](https://github.com/thu-ml/RoboticsDiffusionTransformer/issues/14) · [3](https://github.com/thu-ml/RoboticsDiffusionTransformer/issues/62) · [4](https://github.com/thu-ml/RoboticsDiffusionTransformer/issues/24) · [5](https://github.com/thu-ml/RoboticsDiffusionTransformer/issues/3)
- **Popularity:** 1,825 GitHub stars · 23 Hugging Face likes · 648 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/thu-ml/RoboticsDiffusionTransformer/issues/25)

### RynnBrain 1.1 (2B)

**neural-model** · by Alibaba DAMO Academy · 2.2B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** An embodied vision-language model for egocentric understanding, grounding and planning. It is a planner/perception brain rather than a low-level action policy.
- **Good at:** Spatial and temporal reasoning from a robot's point of view, in a small Apache package.
- **Weak at:** Does not output motor commands by itself.
- **Research note (no link, unverified):** Unusually high download count for the robotics tag, mostly as a drop-in embodied VLM.
- **Links:** [Hugging Face](https://huggingface.co/Alibaba-DAMO-Academy/RynnBrain1.1-2B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.5-2B (general VLM for document QA)](../documents-text/document-question-answering-legacy.md#qwen35-2b-general-vlm-for-document-qa)
- **Popularity:** 13 Hugging Face likes · 55,394 recent downloads · licence on record: apache-2.0

### SmolVLA

**neural-model** · by Hugging Face (LeRobot) · 0.45B params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** A compact VLA built on SmolVLM2-500M with a flow-matching action expert, trained on community-contributed LeRobot datasets. It is the default first model for SO-100/SO-101 arms because it is small enough to fine-tune on one consumer GPU.
- **Good at:** Cheap fine-tuning on a single GPU, a well-documented LeRobot path from data collection to deployment, and running on laptops including Apple Silicon (an MLX runtime has been proposed in the model's discussions).
- **Weak at:** Capacity limits on multi-task datasets, and checkpoint/config mismatches in the LeRobot ports (see issues); inference rate can be limited by unoptimized KV-cache handling.
- **What people say:** Guides call it the shortest documented path to a first SO-101 experiment. One project's model card reports its best SmolVLA still lagged pi0.5 on the same four-task dataset and blames the 450M capacity. GitHub issues show fine-tunes on ~100 episodes collapsing toward near-constant actions, LIBERO checkpoints shipped with n_action_steps and image-size defaults that cost success, and wrong camera slots when a camera is missing.
- **Links:** [Hugging Face](https://huggingface.co/lerobot/smolvla_base) · [Repo](https://github.com/huggingface/lerobot) · [Paper](https://arxiv.org/html/2506.01844v1)
- **Family** (as declared on Hugging Face): fine-tuned from [SmolVLM2 (256M, 500M, 2.2B)](../how-people-use-them-app-level-categories/nvr-camera-ai-descriptions.md#smolvlm2-256m-500m-22b)
- **Discussion:** [1](https://github.com/huggingface/lerobot/issues?q=smolvla+is%3Aissue&type=issues) · [2](https://huggingface.co/lerobot/smolvla_base/discussions) · [3](https://huggingface.co/Project-IRA/TPSoSe2026_SmolVLA_LeRobot_SO101_Finetuning_V6_Full) · [4](https://openelab.io/blogs/learn/vla-models-for-robot-arms)
- **Popularity:** 29,215 GitHub stars · 507 Hugging Face likes · 93,953 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SmolVLA is a compact, efficient Vision-Language-Action (VLA) model designed for affordable robotics, trainable on a single GPU and deployable on consumer hardware, while matching the performance of much larger VLAs through community-driven data.” [source](https://huggingface.co/lerobot/smolvla_base)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44368586) · [2](https://news.ycombinator.com/item?id=44373332)

### SpatialVLA, UniVLA, NORA, FLOWER, MiniVLA, TinyVLA

**neural-model** · by various academic labs · 0.5B-7.5B (SpatialVLA 4B, UniVLA 7.5B, NORA 3.8B, MiniVLA about 1B) params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: SpatialVLA MIT; UniVLA Apache-2.0; MiniVLA and FLOWER MIT; NORA card says 'More Information Needed' · released 2024-12 · maintained

- **What it does:** A tail of research VLAs on the Hub: SpatialVLA adds 3D position encodings, UniVLA learns latent actions, NORA is a Qwen2.5-VL-3B policy, FLOWER is a flow-matching VLA, and MiniVLA and TinyVLA test how small a backbone can be.
- **Good at:** Good references for specific ideas and for sub-2B experiments.
- **Weak at:** Mostly benchmark-specific checkpoints with few real-robot reports.
- **Research note (no link, unverified):** Low download counts and almost no practitioner threads, which suggests these are read for ideas rather than deployed.
- **Links:** [Hugging Face](https://huggingface.co/IPEC-COMMUNITY/spatialvla-4b-224-pt)
- **Family** (as declared on Hugging Face): fine-tuned from [google/paligemma2-3b-pt-224](https://huggingface.co/google/paligemma2-3b-pt-224)
- **Popularity:** 14 Hugging Face likes · 942 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “SpatialVLA is a spatial-enhanced vision-language-action model trained on 1.1 Million real robot episodes.” [source](https://huggingface.co/IPEC-COMMUNITY/spatialvla-4b-224-pt)

### TurboVLA

**neural-model** · by HUST (H-EmbodVis) · 0.2B params · needs about 1 GB of memory (estimate) · runs on nvidia · licence: unknown (paper states none; check the GitHub repository) · released 2026-07 · active

- **What it does:** A very small VLA with a DINOv3 vision encoder that the authors run at about 30 action chunks per second on a single consumer GPU with under 1 GB of memory, tested on an AgileX Piper arm.
- **Good at:** Real-time control rates and a tiny memory footprint.
- **Weak at:** Very new; weights availability is not confirmed in the paper and results come from the authors only.
- **What people say:** A dev.to write-up has amplified the sub-1 GB claim; no independent reproduction was found yet.
- **Links:** [Repo](https://github.com/H-EmbodVis/TurboVLA) · [Paper](https://huggingface.co/papers/2607.27205)
- **Discussion:** [1](https://dev.to/breachprotocol/a-robot-control-model-now-runs-32-times-a-second-on-a-gaming-gpu-in-under-a-gigabyte-lfa)
- **Popularity:** 732 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Instead of using a large language model as the central interface between perception and action, TurboVLA independently encodes visual observations and language instructions, directly exchanges information between them through lightweight bidirectional vision-language interaction, and predicts continuous action chunks with a compact decoder.” [source](https://github.com/H-EmbodVis/TurboVLA)
- **Discussions that name it:** [1](https://github.com/H-EmbodVis/TurboVLA/issues/8) · [2](https://github.com/H-EmbodVis/TurboVLA/issues/21) · [3](https://github.com/H-EmbodVis/TurboVLA/issues/24) · [4](https://github.com/H-EmbodVis/TurboVLA/issues/12)

### UnifoLM-VLA-Base and UnifoLM-WMA-0

**neural-model** · by Unitree Robotics · unknown params · needs about 22.8 GB of memory (estimate) · runs on nvidia · licence: UnifoLM-WMA-0 is tagged Apache-2.0 (gated); UnifoLM-VLA-Base shows no licence tag · released 2026-01 · active

- **What it does:** Unitree's open VLA and world-model-action checkpoints for its own humanoid and arm hardware.
- **Good at:** Tied to Unitree robots, the most common low-cost humanoid platform.
- **Weak at:** Licence and size are not stated on the VLA page; WMA is gated.
- **Research note (no link, unverified):** Hub page shows about 1.2K downloads and 20 likes for VLA-Base, 68 likes for WMA-0.
- **Links:** [Hugging Face](https://huggingface.co/unitreerobotics/UnifoLM-VLA-Base)
- **Popularity:** 20 Hugging Face likes · 91 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “UnifoLM-VLA-0 is a Vision–Language–Action (VLA) large model in the UnifoLM series, designed for general-purpose humanoid robot manipulation.” [source](https://huggingface.co/unitreerobotics/UnifoLM-VLA-Base)

### VITRA-VLA-3B

**neural-model** · by Microsoft · 3B params · needs about 7 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-12 · maintained

- **What it does:** A VLA pretrained on human egocentric hand videos converted to action labels, then fine-tuned on robot data. A way to get manipulation priors from cheap human video rather than robot teleoperation.
- **Good at:** Learning from human hand video; a small 3B size.
- **Weak at:** Little third-party evidence outside the authors' own demos.
- **Research note (no link, unverified):** Hub page shows about 1.4K downloads and 16 likes.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/VITRA-VLA-3B) · [Paper](https://arxiv.org/abs/2510.21571)
- **Popularity:** 16 Hugging Face likes · 117 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “VITRA is a novel approach for pretraining Vision-Language-Action (VLA) models for robotic manipulation using large-scale, unscripted, real-world videos of human hand activities.” [source](https://huggingface.co/microsoft/VITRA-VLA-3B)

### VLA-0-Smol

**neural-model** · by Robot-Learning-Collective · 0.5B params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** A LeRobot-integrated small VLA that outputs actions as plain text tokens instead of a dedicated action head, built as a lighter take on the VLA-0 idea.
- **Good at:** Very small and simple architecture; LIBERO-trained checkpoint available in LeRobot format.
- **Weak at:** Only a LIBERO checkpoint; no broad real-robot evidence.
- **Research note (no link, unverified):** Its project page notes that most recent VLAs sit at 3-7B and are slow and costly to run, which is the gap it targets (from a search snippet; the page itself was not opened).
- **Links:** [Hugging Face](https://huggingface.co/Robot-Learning-Collective/VLA-0-Smol) · [Home](https://robot-learning-collective.github.io/vla-0-smol)
- **Popularity:** 8 Hugging Face likes · 177 recent downloads · licence on record: apache-2.0

### VLA-Adapter

**neural-model** · by OpenHelix team · ~1.2B (Qwen2.5-0.5B backbone) params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-09 · maintained

- **What it does:** A light bridge from a small Qwen2.5-0.5B vision-language model to an action head; per-suite LIBERO checkpoints (Spatial, Object, Goal, Long) are published.
- **Good at:** Training at very small scale on a single consumer GPU.
- **Weak at:** Checkpoints are benchmark-specific and real-robot reports are scarce.
- **Research note (no link, unverified):** Little forum chatter; mainly seen as a reference point for how small a VLA backbone can go.
- **Links:** [Hugging Face](https://huggingface.co/VLA-Adapter/LIBERO-Spatial-Pro)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-0.5B](https://huggingface.co/Qwen/Qwen2.5-0.5B)
- **Popularity:** 6 Hugging Face likes · 639 recent downloads · licence on record: mit

### VLA-JEPA

**neural-model** · by community (LeRobot) · 3.1B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** A VLA that uses a JEPA-style latent prediction objective, with pre-trained and LIBERO checkpoints in LeRobot.
- **Good at:** Open weights with a latent-prediction recipe that is cheap to train.
- **Weak at:** Little real-robot evidence.
- **Research note (no link, unverified):** Moderate likes on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/lerobot/VLA-JEPA-Pretrain)
- **Popularity:** 12 Hugging Face likes · 627 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “VLA-JEPA is a Vision-Language-Action model that combines a Qwen3-VL language backbone with a self-supervised video world model (V-JEPA2) and a flow-matching DiT action head.” [source](https://huggingface.co/lerobot/VLA-JEPA-Pretrain)

### WALL-OSS

**neural-model** · by X Square Robot · 4.2B params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: not stated in Hub metadata; check the repo · released 2025-09 · active

- **What it does:** Qwen2.5-VL-based embodied foundation model with flow and FAST action variants, now with a 0.5 release in LeRobot.
- **Good at:** Keeps language and embodied reasoning in one model.
- **Weak at:** Licence is unclear from the metadata and the model is larger than SmolVLA.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/lerobot/wall-oss-0.5)
- **Family** (as declared on Hugging Face): fine-tuned from [x-square-robot/wall-oss-0.5](https://huggingface.co/x-square-robot/wall-oss-0.5)
- **Popularity:** 2 Hugging Face likes · 794 recent downloads

### X-VLA

**neural-model** · by 2toINF / Tsinghua AIR group · 0.9B params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** Florence-2-large based flow-matching VLA with soft prompts per embodiment so one model covers many robot bodies; LeRobot packages base, LIBERO, WidowX and folding checkpoints.
- **Good at:** Small size with cross-embodiment pre-training; cloth folding and WidowX checkpoints are provided.
- **Weak at:** Uses custom code on Hugging Face and the pre-training recipe is demanding to reproduce.
- **What people say:** One commenter describes X-VLA as predicting gripper poses and relative movement deltas rather than joint angles. A GitHub user asked for hardware setup instructions to run one of the pretrained checkpoints.
- **Links:** [Hugging Face](https://huggingface.co/2toINF/X-VLA-Pt) · [Repo](https://github.com/2toINF/X-VLA)
- **Family** (as declared on Hugging Face): fine-tuned from [Florence-2 and JoyCaption (image-to-prompt)](../generation-image-3d-animation/prompt-enhancers-and-text-encoder-llms-for-image-and-video-generators.md#florence-2-and-joycaption-image-to-prompt)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49709828) · [2](https://github.com/2toinf/X-VLA/issues/41)
- **Popularity:** 765 GitHub stars · 14 Hugging Face likes · 7,270 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “To facilitate and leverage the heterogeneity in rich robotic data sources, X-VLA introduces a Soft Prompt approach with minimally added parameters: we infuse prompt-learning concepts into cross-embodiment robot learning, introducing separate sets of learnable embeddings for each distinct embodiment.” [source](https://huggingface.co/2toINF/X-VLA-Pt)
- **Discussions that name it:** [1](https://github.com/2toinf/X-VLA/issues/67) · [2](https://github.com/2toinf/X-VLA/issues/42) · [3](https://github.com/2toinf/X-VLA/issues/66) · [4](https://github.com/2toinf/X-VLA/issues/63)

### Xiaomi-Robotics-0 (LIBERO checkpoint)

**neural-model** · by Xiaomi Robotics · 4.7B params · needs about 11.3 GB of memory (estimate) · runs on nvidia · licence: apache-2.0 · released 2026-02 · active

- **What it does:** A vision-language-action model with asynchronous execution aimed at real-time control, pre-trained on cross-embodiment robot trajectories and vision-language data. This repository holds the variant prepared for the LIBERO simulation suite.
- **Good at:** Language-conditioned manipulation with multi-view image input and a transformers-based loading path.
- **Weak at:** Needs a CUDA GPU with flash attention in the documented setup; robot-specific adaptation is still required for other arms.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/XiaomiRobotics/Xiaomi-Robotics-0-LIBERO) · [Paper](https://huggingface.co/papers/2602.12684)

### Magma-8B

**neural-model** · by Microsoft · 8.9B params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-02 · stale

- **What it does:** A multimodal agent foundation model trained for both UI navigation and robot manipulation using set-of-mark and trace-of-mark supervision.
- **Good at:** One model that covers screen agents and robot arms.
- **Weak at:** Surpassed by newer dedicated VLAs; custom code.
- **Research note (no link, unverified):** Accumulated many likes on release but very little deployment discussion since.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Magma-8B)
- **Popularity:** 419 Hugging Face likes · 873 recent downloads · licence on record: mit

### Octo

**neural-model** · by Berkeley RAIL · 27M (small), 93M (base) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-12 · superseded

- **What it does:** A small transformer policy with a diffusion action head, pre-trained on Open X-Embodiment and meant to be fine-tuned to new robots cheaply.
- **Good at:** Tiny footprint and fast fine-tuning; still used as a lightweight baseline.
- **Weak at:** Language grounding is weak compared with VLM-backbone VLAs; JAX-based code is aging.
- **Research note (no link, unverified):** Still appears as a baseline in recent papers; some community GGUF/ONNX conversions exist for SO-101 experiments.
- **Links:** [Hugging Face](https://huggingface.co/rail-berkeley/octo-small-1.5)
- **Popularity:** 9 Hugging Face likes · 560 recent downloads · licence on record: mit

### OpenVLA and OpenVLA-OFT

**neural-model** · by Stanford / Berkeley / TRI (OpenVLA team) · 7.5B params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-06 · superseded

- **What it does:** Prismatic (Llama-2 + DINOv2/SigLIP) VLA that emits tokenized actions; OFT is an optimized fine-tuning recipe with parallel decoding and per-benchmark checkpoints.
- **Good at:** Large community of reproductions and the LIBERO fine-tuned checkpoints; 4-bit quantization brings it into 16 GB.
- **Weak at:** Heavy for its age, slow autoregressive decoding, and older code that breaks on current library versions.
- **What people say:** A model-card discussion and a GitHub issue both report that on transformers 4.50 and later OpenVLA silently ignores the image and outputs the same action every time. Other issues cover failing on multi-GPU rigs with cards of 11 GB or less, LoRA fine-tunes collapsing to 0% on LIBERO, and weak SIMPLER transfer.
- **Links:** [Hugging Face](https://huggingface.co/openvla/openvla-7b) · [Repo](https://github.com/openvla/openvla)
- **Discussion:** [1](https://github.com/openvla/openvla/issues) · [2](https://huggingface.co/openvla/openvla-7b/discussions)
- **Popularity:** 7,372 GitHub stars · 270 Hugging Face likes · 66,876 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “The model takes language instructions and camera images as input and generates robot actions.” [source](https://huggingface.co/openvla/openvla-7b)

## Where to watch

- huggingface/lerobot and the Hugging Face robotics models page
- Physical-Intelligence/openpi
- NVIDIA/Isaac-GR00T
- PhAIL real-robot benchmark (phail.ai)
- r/LeRobot and r/robotics
- arXiv cs.RO new VLA papers
- InternRobotics, open-gigaai, robbyant, x-square-robot and openbmb orgs on Hugging Face
