# World models and interactive video

*Family: [Robotics, games & simulation](README.md) · 17 entries · maturity: moving-fast · researched 2026-12-10*

Neural simulators that generate the next frames of a world conditioned on your keyboard, mouse or controller inputs, so you can move through something that is rendered by a network instead of a game engine.

**Uses:** Prototyping game ideas and walkable scenes; Training or evaluating robot and driving policies in imagination; Latent world models that let RL agents plan; Playable AI demos

## State of play

Interactive video diffusion went from research demos to downloadable local models in about a year. Etched and Decart's Oasis (500M, Minecraft) and Microsoft's WHAM were early open releases; in 2026 Overworld's Waypoint-1.5 (1.2B, Apache) added a desktop client for consumer GPUs, Skywork's Matrix-Game 4.0 (5B, Apache) has presets for 16 GB RTX 50-series cards, and Robbyant's LingBot-World V2 ships a 1.3B causal-fast variant under a non-commercial licence. Hacker News reactions describe Waypoint as an open-weights Genie with short memory: the world drifts and blends within seconds. Google's Genie 3 is closed and a lot of newer models (Hunyuan-GameCraft needs at least 24 GB, Matrix-Game 2.0 states 24 GB, Hy-Nomas targets a 24 GB RTX 4090) fall outside 16 GB. Beyond games, world models for planning are a separate line: DreamerV3 and TD-MPC2 for RL, V-JEPA 2 as a latent predictor, and NVIDIA Cosmos for robot and driving video. Open problems are long-term memory and object permanence, resolution at 16 GB, and honest controllability.

## What's still missing

Only a few interactive world models run at usable frame rates in 16 GB (Waypoint 360p, Matrix-Game 4.0 on 50-series cards, tiny game-specific ones); none keeps long-term object permanence, and Genie 3 remains closed. Quantized 16 GB builds of the larger 5B-14B models would close the gap.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [comma worldmodel-4B](#comma-worldmodel-4b) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | active |
| [Cosmos Predict 2.5 (2B)](#cosmos-predict-25-2b) | neural-model | 12 GB | ≤16 GB | nvidia | NVIDIA Open Model License (gated: request access) | active |
| [DIAMOND](#diamond) | neural-model | 4 GB | ≤16 GB | nvidia, cpu, apple | MIT | maintained |
| [Hunyuan-GameCraft-1.0](#hunyuan-gamecraft-10) | neural-model | ? | ? | nvidia | Tencent community licence (check; Hub shows no tag) | maintained |
| [LingBot-World V2 (1.3B causal-fast)](#lingbot-world-v2-13b-causal-fast) | neural-model | 8 GB | ≤16 GB | nvidia | CC-BY-NC-SA-4.0 (non-commercial); the first LingBot-World release was Apache-2.0 | active |
| [lucidml GTA world model (Summaryformer)](#lucidml-gta-world-model-summaryformer) | neural-model | 4 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Matrix-Game 4.0](#matrix-game-40) | neural-model | 16 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Matrix-Game-3.0 (base model, bf16, text encoder offloaded)](#matrix-game-30-base-model-bf16-text-encoder-offloaded) | neural-model | 26 GB | 32 GB class | nvidia | MIT (per Matrix-Game-2.0 card; check 3.0 card) | active |
| [Self-Forcing](#self-forcing) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Seoul World Model](#seoul-world-model) | neural-model | 4.9 GB | ≤16 GB | nvidia | cc-by-nc-4.0 (weights; NVIDIA open model licence files are included in the repository) | active |
| [TD-MPC2](#td-mpc2) | neural-model | 2 GB | ≤16 GB | nvidia | MIT | maintained |
| [V-JEPA 2](#v-jepa-2) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | MIT (ViT-L); Apache-2.0 (ViT-g) | active |
| [Waypoint-1.5 (1B and 1B-360P)](#waypoint-15-1b-and-1b-360p) | neural-model | 16 GB | ≤16 GB | nvidia, apple | Apache-2.0 (weights); the Biome desktop client is GPL-3.0 | active |
| [Yume 1.5 (5B)](#yume-15-5b) | neural-model | 8 GB | ≤16 GB | nvidia, apple | Apache-2.0 | maintained |
| [Matrix-Game 2.0 and 3.0](#matrix-game-20-and-30) | neural-model | 10 GB | ≤16 GB | nvidia | MIT (2.0); Apache-2.0 (3.0) | superseded |
| [Oasis 500M (Open-Oasis)](#oasis-500m-open-oasis) | neural-model | 6 GB | ≤16 GB | nvidia | MIT (gated on Hugging Face: request access) | stale |
| [WHAM (Muse) 200M and 1.6B](#wham-muse-200m-and-16b) | neural-model | 4 GB | ≤16 GB | nvidia | Microsoft Research licence (non-commercial research only) | stale |

## Entries

### comma worldmodel-4B

**neural-model** · by comma.ai · 4B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2026-09 · active

- **What it does:** A driving world model trained on comma5k, from the open-source driver-assist company, for simulating driving scenes.
- **Good at:** MIT licence and open data from real driving.
- **Weak at:** Driving only.
- **Research note (no link, unverified):** About 5 Hub likes.
- **Links:** [Hugging Face](https://huggingface.co/commaai/worldmodel-4B)
- **Popularity:** 5 Hugging Face likes · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Predicts paired-camera latents and a driving plan from future anchors, frame history, and ego motion.” [source](https://huggingface.co/commaai/worldmodel-4B)

### Cosmos Predict 2.5 (2B)

**neural-model** · by NVIDIA · 2B params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: NVIDIA Open Model License (gated: request access) · released 2025-07 · active

- **What it does:** A world foundation model that produces text-to-video, image-to-video and video-to-video for physical-AI uses, with post-trained derivatives for driving and robot manipulation (for example omni-dreams and the seoul-world-model).
- **Good at:** The base for many robotics and driving world models.
- **Weak at:** Video memory needs depend on resolution and length; gated access.
- **Research note (no link, unverified):** Heavily downloaded as a base model; derivatives (naver-ai/seoul-world-model is CC-BY-NC-4.0) carry their own licences.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Cosmos-Predict2.5-2B)
- **Popularity:** 225 Hugging Face likes · 12,064 recent downloads · licence on record: other

### DIAMOND

**neural-model** · by Eloi Alonso et al. (University of Geneva, Edinburgh) · small diffusion U-Net (hundreds of millions for CS:GO) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2024-05 · maintained

- **What it does:** A diffusion world model for RL: agents train inside it on Atari, and a CS:GO branch lets you play the generated Counter-Strike map with a keyboard; the code notes the fast config runs best on CUDA and also works on CPU at lower fps.
- **Good at:** A readable open codebase for diffusion world models plus Atari agent training in imagination.
- **Weak at:** Short consistency windows, low resolution, game-specific.
- **What people say:** Hacker News discussion of the Doom GameNGen paper (the model DIAMOND's CS:GO branch descends from in spirit) debated whether the model memorises 1B frames of footage versus truly generalises.
- **Links:** [Hugging Face](https://huggingface.co/eloialonso/diamond) · [Repo](https://github.com/eloialonso/diamond) · [Paper](https://arxiv.org/pdf/2405.12399)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41375548)
- **Popularity:** 2,138 GitHub stars · 33 Hugging Face likes · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/eloialonso/diamond/issues/9) · [2](https://github.com/eloialonso/diamond/issues/8) · [3](https://github.com/eloialonso/diamond/issues/41) · [4](https://github.com/eloialonso/diamond/issues/29)

### Hunyuan-GameCraft-1.0

**neural-model** · by Tencent · unknown (video diffusion; large) params · memory need unknown · runs on nvidia · licence: Tencent community licence (check; Hub shows no tag) · released 2025-08 · maintained

- **What it does:** An action-conditioned game-video generator built on HunyuanVideo that makes high-dynamic interactive clips. Probably too heavy for 16 GB without heavy offloading.
- **Good at:** Strong visual quality in demos.
- **Weak at:** Heavy video backbone; likely over 16 GB unless aggressively offloaded.
- **Research note (no link, unverified):** 292 likes and several community Spaces; many users report it is demo-oriented (Hub stats only).
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hunyuan-GameCraft-1.0) · [Paper](https://arxiv.org/abs/2506.17201)
- **Popularity:** 292 Hugging Face likes · 1,955 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “To achieve fine-grained action control, we unify standard keyboard and mouse inputs into a shared camera representation space, facilitating smooth interpolation between various camera and movement operations.” [source](https://huggingface.co/tencent/Hunyuan-GameCraft-1.0)

### LingBot-World V2 (1.3B causal-fast)

**neural-model** · by Robbyant (Ant Group) · 1.3B (also 14B variants) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-SA-4.0 (non-commercial); the first LingBot-World release was Apache-2.0 · released 2026-07 · active

- **What it does:** An interactive world model from image, text and actions with a distilled causal-fast variant. The 1.3B version is the small one; a community NVFP4 build of the 14B model exists for Blackwell cards.
- **Good at:** Long-horizon consistency and action-conditioned world generation from the maker's description.
- **Weak at:** Non-commercial licence for V2; the 14B variants do not fit 16 GB comfortably.
- **What people say:** A Show HN post reports a community-optimised 1.3B build at 16 fps on one RTX 5090 at 832x464 using FP16 decoding and SageAttention; a commenter asked what the advantage is over a simple Unreal scene.
- **Links:** [Hugging Face](https://huggingface.co/robbyant/lingbot-world-v2-14b-causal-fast-diffusers) · [Repo](https://github.com/Robbyant/lingbot-world-v2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49758853)
- **Popularity:** 1,950 GitHub stars · 14 Hugging Face likes · 255 recent downloads · licence on record: cc-by-nc-sa-4.0

### lucidml GTA world model (Summaryformer)

**neural-model** · by lucidml (individual developer) · 0.63B params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A from-scratch autoregressive world model trained on an 800-hour GTA V dataset that keeps recent frames whole and older frames as summary tokens; weights and a streaming server are included, no training code.
- **Good at:** Small enough for consumer GPUs with a novel memory design.
- **Weak at:** One game and no training code; very new.
- **Research note (no link, unverified):** The author describes testing ideas on consumer hardware.
- **Links:** [Hugging Face](https://huggingface.co/lucidml/gta)
- **Popularity:** 24 Hugging Face likes · 420 recent downloads · licence on record: apache-2.0

### Matrix-Game 4.0

**neural-model** · by Skywork AI · 5B (one checkpoint per scene) params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A causal few-step video model that renders successive chunks conditioned on a low-poly RGB stream and text, so a game-like scene gets neural rendering; scene checkpoints for a castle, ancient Egypt and a racing scene. The repo ships single-GPU presets for A100, RTX 5090, 5080 and 5070 Ti.
- **Good at:** Runs on a 16 GB RTX 5070 Ti or 5080 per the README with FP8 and SageAttention, and is the most permissively licensed of the Matrix-Game line.
- **Weak at:** Fixed prompts on the smaller cards; needs Linux and a 50-series GPU for the optimised presets.
- **What people say:** Hacker News posts about Matrix-Game 2.0 and 3.0 drew almost no comments, so practitioner feedback on 4.0 is still thin.
- **Links:** [Hugging Face](https://huggingface.co/Skywork/Matrix-Game-4.0) · [Repo](https://github.com/SkyworkAI/Matrix-Game)
- **Family** (as declared on Hugging Face): fine-tuned from [Wan2.2-Fun Control (5B and A14B)](../generation-video-music-sound/character-and-pose-driven-animation.md#wan22-fun-control-5b-and-a14b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44881740) · [2](https://news.ycombinator.com/item?id=47760372)
- **Popularity:** 3,022 GitHub stars · 72 Hugging Face likes · 790 recent downloads · licence on record: apache-2.0

### Matrix-Game-3.0 (base model, bf16, text encoder offloaded)

**neural-model** · by Skywork · ~6B DiT + umT5-XXL params · needs about 26 GB of memory (estimate) · runs on nvidia · licence: MIT (per Matrix-Game-2.0 card; check 3.0 card) · released 2026-01 · active

- **What it does:** Real-time interactive world model that generates controllable game video from an image and action inputs.
- **Good at:** Keyboard and mouse controlled world generation, long-horizon coherence.
- **Weak at:** Footprint estimated from file sizes (12.9 GB DiT + 11.4 GB umT5 + VAEs); NVIDIA GPU is the practical target, Apple support is community MLX ports.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Skywork/Matrix-Game-3.0)
- **Family** (as declared on Hugging Face): fine-tuned from [Wan2.2 TI2V-5B](../generation-video-music-sound/text-to-video.md#wan22-ti2v-5b)
- **Popularity:** 135 Hugging Face likes · 221 recent downloads · licence on record: apache-2.0

### Self-Forcing

**neural-model** · by Xun Huang et al. (gdhe17 on Hugging Face) · 1.3B (Wan2.1-T2V-1.3B) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-06 · maintained

- **What it does:** A training method and checkpoints for autoregressive streaming video diffusion at real-time rates on one GPU. It is a video generator, not action-conditioned, but is a base for several world models; FP8, NVFP4 and GGUF community builds exist.
- **Good at:** Streaming video at interactive latency on consumer GPUs.
- **Weak at:** No built-in keyboard control.
- **What people say:** Reported to degrade video quality noticeably. Suited only to very simple scenes, such as a character smiling and then turning around.
- **Links:** [Hugging Face](https://huggingface.co/gdhe17/Self-Forcing)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44384024)
- **Popularity:** 131 Hugging Face likes · 29,380 recent downloads · licence on record: apache-2.0

### Seoul World Model

**neural-model** · by NAVER AI (naver-ai) · 2B (fine-tuned from a Cosmos video base) params · needs about 4.9 GB of memory (estimate) · runs on nvidia · licence: cc-by-nc-4.0 (weights; NVIDIA open model licence files are included in the repository) · released 2026-10 · active

- **What it does:** An autoregressive world model fine-tuned from a Cosmos video base that renders street-level video of Seoul from coordinates, camera actions and a text prompt. It conditions on nearby street-view images retrieved from a reference database.
- **Good at:** Camera-controlled rendering along real city routes, with the retrieval step supplying location-specific appearance.
- **Weak at:** Non-commercial licence; the generation pipeline needs the Cosmos-based code and a CUDA GPU with more memory than the weights alone.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/naver-ai/seoul-world-model) · [Paper](https://arxiv.org/abs/2603.15583) · [Home](https://seoul-world-model.github.io/)

### TD-MPC2

**neural-model** · by Nicklas Hansen et al. · 1M-317M params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023-10 · maintained

- **What it does:** A model-based RL method: it learns a latent world model and plans with model-predictive control; released with 104 continuous-control tasks and checkpoints up to 317M.
- **Good at:** Continuous control with a single hyperparameter set; 8 GB GPUs are enough for single-task online RL.
- **Weak at:** Control tasks rather than pixel-rich games; old MuJoCo dependencies.
- **What people say:** Recommended over JEPA-style models for better task performance, since it learns to predict task reward, though one view is that it trades general representations for task specificity. Users have hit a log-prob mismatch against torchrl and SAC, and a TensorDict error when running evaluate.py on a downloaded checkpoint.
- **Links:** [Hugging Face](https://huggingface.co/nicklashansen/tdmpc2) · [Repo](https://github.com/nicklashansen/tdmpc2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50492210) · [2](https://news.ycombinator.com/item?id=50495939) · [3](https://github.com/nicklashansen/tdmpc2/issues/44) · [4](https://github.com/nicklashansen/tdmpc2/issues/52)
- **Popularity:** 1,011 GitHub stars · 16 Hugging Face likes · licence on record: mit
- **When not to use it, from the project's page** (picked by a model, not rewritten): “We do not expect our model checkpoints to generalize to new (unseen) tasks as is.” [source](https://huggingface.co/nicklashansen/tdmpc2)
- **Discussions that name it:** [1](https://github.com/nicklashansen/tdmpc2/issues/13)

### V-JEPA 2

**neural-model** · by Meta FAIR · 0.33B (ViT-L) to 1.0B (ViT-g) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT (ViT-L); Apache-2.0 (ViT-g) · released 2025-04 · active

- **What it does:** A self-supervised video encoder that predicts latent future states; an action-conditioned variant is used for planning with robot arms rather than pixels.
- **Good at:** Understanding and predicting video in latent space cheaply; useful as a frozen vision backbone.
- **Weak at:** Does not generate pixels; planning demos are limited.
- **What people say:** Discussion centers on its planning results: the action-conditioned V-JEPA 2-AC, post-trained on robot data, is cited for planning and robot manipulation in new environments. It is also described as likely having some basic spatial modelling, unlike text-only LLMs.
- **Links:** [Hugging Face](https://huggingface.co/facebook/vjepa2-vitl-fpc64-256)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46954162) · [2](https://news.ycombinator.com/item?id=49768425)
- **Popularity:** 217 Hugging Face likes · 403,849 recent downloads · licence on record: mit

### Waypoint-1.5 (1B and 1B-360P)

**neural-model** · by Overworld · 1.2B (card) / 1.9B (Hub tensors) params · needs about 16 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 (weights); the Biome desktop client is GPL-3.0 · released 2026-04 · active

- **What it does:** A real-time interactive video world model driven by keyboard and mouse with up to 512 frames of context. The 720p model targets RTX 30 series and up, the 360p variant targets weaker gaming PCs and Apple Silicon; w8a8 and NVFP4 quantization are supported.
- **Good at:** The most practical locally runnable interactive world model with a one-click desktop client (Biome).
- **Weak at:** The client README asks for 16 GB or more of VRAM and a 5090 for best results; the world drifts and morphs over a few seconds of play.
- **What people say:** On the Waypoint-1 Hacker News thread, people called it an open-weights version of Genie and noted that a 5090 for 20-30 fps is not as bad as feared; one tester said the weapon dissolved into the scenery and the whole scene blended into an abstract space within seconds, but that unlike GPT-3 it is Apache licensed.
- **Links:** [Hugging Face](https://huggingface.co/Overworld/Waypoint-1.5-1B) · [Repo](https://github.com/Wayfarer-Labs/world_engine)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46733301) · [2](https://news.ycombinator.com/item?id=46827710)
- **Popularity:** 197 GitHub stars · 72 Hugging Face likes · 1,594 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/Overworldai/world_engine/pull/34) · [2](https://github.com/Overworldai/world_engine/pull/25) · [3](https://github.com/Overworldai/world_engine/pull/3)

### Yume 1.5 (5B)

**neural-model** · by Yume team (stdstu123 on Hugging Face) · 5.2B params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-12 · maintained

- **What it does:** An image-to-world and text-to-world model with camera-keyboard control at 720p based on a 5B Wan-style transformer; MLX 4-bit builds for Apple Silicon exist.
- **Good at:** Keyboard-controlled exploration from a single image.
- **Weak at:** Not real-time on small GPUs; no long memory.
- **Research note (no link, unverified):** A few hundred downloads for the MLX conversions suggest early Mac tinkering.
- **Links:** [Hugging Face](https://huggingface.co/stdstu123/Yume-5B-720P)
- **Popularity:** 95 Hugging Face likes · 5,125 recent downloads · licence on record: apache-2.0

### Matrix-Game 2.0 and 3.0

**neural-model** · by Skywork AI · about 1.3B (2.0, SkyReels base); 5B (3.0, Wan2.2-TI2V base) params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: MIT (2.0); Apache-2.0 (3.0) · released 2025-08 · superseded

- **What it does:** Autoregressive diffusion world models that generate minutes of video at about 25 fps (2.0) and aim at 720p 40 fps with INT8 and distillation (3.0). The 2.0 README lists a GPU with at least 24 GB as the tested requirement.
- **Good at:** Open weights with real-time distillation; community MLX and Diffusers conversions exist.
- **Weak at:** Official hardware guidance is above 16 GB; glitchy frames were reported by early testers; 4.0 supersedes both.
- **What people say:** A blog tester called 2.0 pretty good for an open model with some glitched frames; the Hacker News launch posts had little discussion.
- **Links:** [Hugging Face](https://huggingface.co/Skywork/Matrix-Game-3.0) · [Repo](https://github.com/SkyworkAI/Matrix-Game)
- **Family** (as declared on Hugging Face): fine-tuned from [Wan2.2 TI2V-5B](../generation-video-music-sound/text-to-video.md#wan22-ti2v-5b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44881740) · [2](https://news.ycombinator.com/item?id=47760372)
- **Popularity:** 3,022 GitHub stars · 135 Hugging Face likes · 221 recent downloads · licence on record: apache-2.0

### Oasis 500M (Open-Oasis)

**neural-model** · by Etched and Decart · 0.5B params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: MIT (gated on Hugging Face: request access) · released 2024-10 · stale

- **What it does:** A Minecraft-playing transformer-diffusion world model released as 500M weights; the first widely noticed interactive playable world model.
- **Good at:** Historical reference and small enough for a gaming GPU.
- **Weak at:** Poor object permanence and drift; superseded by 2026 models.
- **What people say:** Hacker News users playing the demo said grass near the camera spawned walls, they could never reach anything they walked toward, and turning around 360 degrees showed no memory.
- **Links:** [Hugging Face](https://huggingface.co/Etched/oasis-500m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42041611)
- **Popularity:** 521 Hugging Face likes · 282 recent downloads · licence on record: mit

### WHAM (Muse) 200M and 1.6B

**neural-model** · by Microsoft Research · 0.2B and 1.6B params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Microsoft Research licence (non-commercial research only) · released 2025-02 · stale

- **What it does:** A world and human action model trained on Ninja Theory's game Bleeding Edge that predicts visuals and controller actions; weights for 200M and 1.6B are released with sample data.
- **Good at:** Small weights from a named academic effort with a published paper.
- **Weak at:** Research-only licence and tied to a single game.
- **Research note (no link, unverified):** The Hub card is the reference.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/wham) · [Paper](https://www.nature.com/articles/s41586-025-08600-3)
- **Popularity:** 272 Hugging Face likes · 1,036 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “WHAM consists of two components, an encoder-decoder VQ-GAN trained to encode game visuals to a discrete representation, and a transformer backbone trained to perform next-token prediction.” [source](https://huggingface.co/microsoft/wham)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Behaviour Policy: Given visuals, the model predicts the next controller action.” “Full Generation: The model generates both the visuals and the controller actions a human player might take in the game.” [source](https://huggingface.co/microsoft/wham)

## Where to watch

- Overworld Waypoint and Biome releases
- Skywork Matrix-Game repository
- Robbyant LingBot-World
- NVIDIA Cosmos
- Hugging Face models tagged world-model
- r/LocalLLaMA and r/StableDiffusion for interactive video quantizations
- arXiv cs.CV 'interactive video generation'
- Cosmos3-Nano (15.7B, 35 GB bf16) is just over the band until a verified quant appears.
- Hunyuan-GameCraft-1.0 (30 GB checkpoint) needs quantisation to fit.
