# Generated-image preference and reward scorers (PickScore, ImageReward, HPS)

*Family: [Generation: image, 3D & animation](README.md) · 11 entries · maturity: moving-fast · researched 2026-12-02*

Scores how much people would prefer a generated image (often given the prompt), used to rank candidates, filter datasets and as the reward in RL fine-tuning of image models.

**Uses:** Picking the best of N generations automatically; Filtering or ranking training images for fine-tunes; Reward signal for RLHF-style diffusion fine-tuning (ReFL, DPO, GRPO-style methods); Evaluating text-to-image checkpoints without human raters

## State of play

The first generation (PickScore, ImageReward, HPSv2) is CLIP- or BLIP-sized, runs on a few GB of VRAM and is the default in diffusion RL papers. From 2025 the trend is VLM-based reward models: HPSv3 on Qwen2-VL, HPSv3++ on Qwen3-VL-8B, UnifiedReward (2B to 72B on Qwen-VL) and VisionReward on CogVLM2, which are far more capable but cost 4 to 16 GB. Older cheap predictors (LAION aesthetic MLP on CLIP, cafe_aesthetic, SigLIP-based v2.5) remain the standard for dataset filtering. Known problems are reward hacking when the scorer is optimised against, ignoring the prompt, bias towards certain looks, and opaque score ranges: GitHub issues on HPSv2, ImageReward and HPSv3 ask what the score range means, report 'famous painting rated very low' and 'HPSv3 ignore prompt', and complain about dependency breakage with new Transformers versions.

## What's still missing

No small (under 1B) VLM preference model with the quality of HPSv3 yet; reward hacking and prompt-blind scoring are open problems. VisionReward-Image (CogVLM2 19B based) was left out as too big for 16 GB without a documented quantised build.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Aesthetic Predictor V2.5](#aesthetic-predictor-v25) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | AGPL-3.0 | maintained |
| [HPSv3](#hpsv3) | neural-model | 16 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [ImageReward](#imagereward) | neural-model | 3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [PickScore](#pickscore) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT (code); weights follow the repo | maintained |
| [Q-Align / OneAlign and pyiqa](#q-align--onealign-and-pyiqa) | library | 4 GB | ≤16 GB | nvidia, cpu | MIT (Q-Align model card); PolyForm Noncommercial plus NTU S-Lab licence (pyiqa README, which also shows an MIT label) | active |
| [UnifiedReward (2.0, Edit, Think, Flex)](#unifiedreward-20-edit-think-flex) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | MIT | active |
| [VQAScore (t2v_metrics)](#vqascore-t2v_metrics) | library | 6 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [cafe_aesthetic and Aesthetic Shadow](#cafe_aesthetic-and-aesthetic-shadow) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | AGPL-3.0 (cafe_aesthetic); licence unknown (Aesthetic Shadow) | stale |
| [HPSv2 / HPSv2.1 (Human Preference Score)](#hpsv2--hpsv21-human-preference-score) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | stale |
| [LAION improved aesthetic predictor](#laion-improved-aesthetic-predictor) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | stale |
| [MPS (Multi-dimensional Preference Score)](#mps-multi-dimensional-preference-score) | neural-model | ? | ? | nvidia | MIT | stale |

## Entries

### Aesthetic Predictor V2.5

**neural-model** · by community (discus0434) · SigLIP-based (size not stated) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: AGPL-3.0 · released 2024 · maintained

- **What it does:** A SigLIP-based rater giving 1 to 10 aesthetic scores, covering illustrations as well as photos; the repo calls 5.5 or higher a great aesthetic. pip package, a Space and a ComfyUI node exist; ONNX conversion available.
- **Good at:** Handles anime and illustrations better than the CLIP-L predictor, easy install.
- **Weak at:** AGPL licence; prompt-blind.
- **What people say:** Users ask whether it can rate face photos and report that the demo Space failed with a TypeError until a dependency fix was applied. One user says the v2 model predicted scores near 5 even for images with low dataset scores, and another questions the missing activation functions in the head.
- **Links:** [Hugging Face](https://huggingface.co/fsw/aesthetic-predictor-v2-5_onnx) · [Repo](https://github.com/discus0434/aesthetic-predictor-v2-5)
- **Discussion:** [1](https://github.com/discus0434/aesthetic-predictor-v2-5/issues/14) · [2](https://github.com/discus0434/aesthetic-predictor-v2-5/pull/11) · [3](https://github.com/discus0434/aesthetic-predictor-v2-5/issues/3) · [4](https://github.com/discus0434/aesthetic-predictor-v2-5/issues/12)
- **Popularity:** 444 GitHub stars · 1 Hugging Face likes · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/discus0434/aesthetic-predictor-v2-5/pull/8)

### HPSv3

**neural-model** · by Mizzen AI and CUHK MMLab · 7B (Qwen2-VL-based) params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** VLM-based preference model trained on HPDv3 (1.08M text-image pairs, 1.17M comparisons) spanning old and new generators and real photos; also a refinement loop called CoHP that picks better images without extra training data.
- **Good at:** Covers modern generators and real images better than CLIP-era scorers; training and CoHP code released.
- **Weak at:** Needs a 7B VLM at bf16 (16 GB here is the native-precision figure; a community GGUF repo is marked untested); recommended flash-attn install is awkward.
- **What people say:** Issue titles include 'Famous Painting being rated very low', 'Unreasonable reward for messy picture', 'HPSv3 ignore prompt', 'Emotion Bias', plus requests for a vLLM server, newer Transformers and quantisation support.
- **Links:** [Hugging Face](https://huggingface.co/MizzenAI/HPSv3) · [Repo](https://github.com/MizzenAI/HPSv3) · [Paper](https://arxiv.org/abs/2508.03789) · [Home](https://mizzenai.github.io/HPSv3.project/)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct)
- **Discussion:** [1](https://github.com/MizzenAI/HPSv3/issues) · [2](https://github.com/MizzenAI/HPSv3/issues/32) · [3](https://github.com/MizzenAI/HPSv3/issues/34)
- **Popularity:** 376 GitHub stars · 40 Hugging Face likes · 1,028 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/MizzenAI/HPSv3/issues/7) · [2](https://github.com/MizzenAI/HPSv3/issues/15) · [3](https://github.com/MizzenAI/HPSv3/issues/29) · [4](https://github.com/MizzenAI/HPSv3/issues/2) · [5](https://github.com/MizzenAI/HPSv3/issues/24)

### ImageReward

**neural-model** · by Tsinghua University and Zhipu AI (THUDM, now zai-org) · BLIP-based (exact size not stated) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-04 · maintained

- **What it does:** A reward model trained on 137k expert comparisons of DiffusionDB generations, packaged as the image-reward pip library. Also ships ReFL, a recipe for fine-tuning diffusion models with the reward, and a Stable Diffusion WebUI script that scores and filters images.
- **Good at:** Prompt-aware scoring, easy pip install, a Web UI plug-in, a full training recipe included.
- **Weak at:** Older SD-era data; installation breaks on new dependency versions; 58 open issues and a long-standing 'any progress on updating?' request.
- **What people say:** Issues include a dependency-resolver error, a failure to load the bert-base-uncased tokenizer, an import break on Transformers v5, a question about what the score range is, and the update request.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/ImageReward) · [Repo](https://github.com/THUDM/ImageReward) · [Paper](https://arxiv.org/abs/2304.05977)
- **Discussion:** [1](https://github.com/THUDM/ImageReward/issues) · [2](https://github.com/zai-org/ImageReward/issues/122) · [3](https://github.com/zai-org/ImageReward/issues/87)
- **Popularity:** 1,712 GitHub stars · 65 Hugging Face likes · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/zai-org/ImageReward/issues/21) · [2](https://github.com/zai-org/ImageReward/issues/26) · [3](https://github.com/zai-org/ImageReward/issues/18) · [4](https://github.com/zai-org/ImageReward/issues/45) · [5](https://github.com/zai-org/ImageReward/issues/56)

### PickScore

**neural-model** · by Stability AI / Tel Aviv University (Yuval Kirstain et al.) · about 1B (CLIP ViT-H/14 fine-tune) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT (code); weights follow the repo · released 2023-05 · maintained

- **What it does:** CLIP-H fine-tuned on the Pick-a-Pic dataset of real user choices between two generations; returns a prompt-image score and, with softmax, the probability one image is preferred among several.
- **Good at:** Cheap, quick to run, widely used as a reward and as a ranker, directly loadable with transformers.
- **Weak at:** 77-token prompt limit; trained on the Pick-a-Pic audience and its older models; optimising against it invites reward hacking.
- **What people say:** Practitioners report that the Pick-a-Pic dataset links have broken, with the v2 dataset returning 404 and v1 image URLs denying access. Others hit a Python dataclass error and a DeepSpeed failure when running the official training command, and ask how much data fine-tuning from the checkpoint would need.
- **Links:** [Hugging Face](https://huggingface.co/yuvalkirstain/PickScore_v1) · [Repo](https://github.com/yuvalkirstain/PickScore) · [Paper](https://arxiv.org/abs/2305.01569)
- **Discussion:** [1](https://github.com/yuvalkirstain/PickScore/issues/36) · [2](https://github.com/yuvalkirstain/PickScore/issues/4) · [3](https://github.com/yuvalkirstain/PickScore/issues/2) · [4](https://github.com/yuvalkirstain/PickScore/issues/17) · [5](https://github.com/yuvalkirstain/PickScore/issues/28)
- **Popularity:** 610 GitHub stars · 53 Hugging Face likes · 311,628 recent downloads · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “It can be used as a general scoring function, and for tasks such as human preference prediction, model evaluation, image ranking, and more.” [source](https://huggingface.co/yuvalkirstain/PickScore_v1)
- **Discussions that name it:** [1](https://github.com/yuvalkirstain/PickScore/issues/16)

### Q-Align / OneAlign and pyiqa

**library** · by Q-Future (Q-Align) and Chaofeng Chen (pyiqa) · Q-Align 7B (mPLUG-Owl2 based); pyiqa wraps NIMA, MUSIQ, TOPIQ and the new qrealign at 0.8B, 4B and 9B params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT (Q-Align model card); PolyForm Noncommercial plus NTU S-Lab licence (pyiqa README, which also shows an MIT label) · released 2023-12 · active

- **What it does:** Q-Align scores image quality, aesthetics or video quality as a 1-5 rating via a multimodal model. pyiqa is a PyTorch toolbox with dozens of full-reference and no-reference quality metrics; in 2026-06 it added qrealign, a Qwen3.5-VL scorer in three sizes.
- **Good at:** One install covers classic no-reference metrics and a modern scorer; useful for judging technical quality (blur, noise) rather than prompt match.
- **Weak at:** Not preference models for text-to-image; pyiqa licence text is contradictory on its page, so check LICENSE files before commercial use; 4 GB is the qrealign-lite estimate.
- **What people say:** Users mostly ask for help: NIMA failing to load from the Hugging Face hub, slow runs on Apple Silicon without an mps device, and a BRISQUE error. One user shortlists Q-Align (4-bit) as a no-reference metric for testing super-resolution outputs.
- **Links:** [Hugging Face](https://huggingface.co/q-future/one-align) · [Repo](https://github.com/chaofengc/IQA-PyTorch) · [Paper](https://arxiv.org/abs/2312.17090)
- **Discussion:** [1](https://github.com/chaofengc/IQA-PyTorch/issues/195) · [2](https://github.com/chaofengc/IQA-PyTorch/issues/190) · [3](https://github.com/chaofengc/IQA-PyTorch/issues/247) · [4](https://github.com/chaofengc/IQA-PyTorch/issues/237)
- **Popularity:** 3,461 GitHub stars · 46 Hugging Face likes · 18,241 recent downloads · licence on record: mit

### UnifiedReward (2.0, Edit, Think, Flex)

**neural-model** · by Fudan and Shanghai AI Lab (Yibin Wang, CodeGoat24) · 2B to 72B; 2B, 4B, 8B and 3B/7B are the sizes that fit 16 GB params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2025-03 · active

- **What it does:** A family of Qwen-VL-based reward models for both understanding and generation, doing pairwise ranking and pointwise scoring of images and video; later variants add image editing, chain-of-thought (Think) and flexible rubrics (Flex). Third-party GGUF builds exist.
- **Good at:** One model for image, edit and video judging, many sizes, vLLM serving, small versions on consumer GPUs (an 8B GGUF is listed by a community quantiser).
- **Weak at:** Slower than CLIP scorers because it is a VLM; small sizes are less reliable judges; footprint here is a Q4-class estimate for the 8B GGUF, not a stated number.
- **What people say:** Users want to know how to get point-wise scores for single images and ask for vLLM inference examples. One reports the 8B Qwen3-VL variant gave inaccurate scores with the default prompt template, and another asks whether the released training datasets are for reward training or DPO.
- **Links:** [Hugging Face](https://huggingface.co/CodeGoat24/UnifiedReward-2.0-qwen3vl-8b) · [Repo](https://github.com/CodeGoat24/UnifiedReward) · [Paper](https://arxiv.org/abs/2503.05236) · [Home](https://codegoat24.github.io/UnifiedReward/)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-VL 2B / 4B / 8B](../vision/small-vision-language-models-image-chat.md#qwen3-vl-2b--4b--8b)
- **Discussion:** [1](https://github.com/CodeGoat24/UnifiedReward/issues/1) · [2](https://github.com/CodeGoat24/UnifiedReward/issues/58) · [3](https://github.com/CodeGoat24/UnifiedReward/issues/76) · [4](https://github.com/CodeGoat24/UnifiedReward/issues/19) · [5](https://github.com/CodeGoat24/UnifiedReward/issues/68)
- **Popularity:** 834 GitHub stars · 3 Hugging Face likes · 580 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/CodeGoat24/UnifiedReward/issues/8)

### VQAScore (t2v_metrics)

**library** · by CMU (Zhiqiu Lin et al.) · wraps VLMs from 2B up (Qwen3-VL 2B, Gemma 3 4B and others) params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024 · active

- **What it does:** Scores text-image alignment by asking a vision-language model whether the image shows the prompt text and using the yes-probability. v3.1 (2026-06) swapped the original CLIP-FlanT5 for Qwen, Gemma and other VLMs; it also supports video and 3D.
- **Good at:** Catches compositional errors (counts, attributes) that CLIP-style scorers miss; the library is one line of Python.
- **Weak at:** Measures alignment, not beauty; the README says most models need 40 GB or more and suggests qwen3-vl-2b for small GPUs (footprint here is a rough figure for that size).
- **What people say:** One user asked how much work it would take to swap in CogVLM as the scoring vision-language model, using the LLaVA template example as a guide.
- **Links:** [Repo](https://github.com/linzhiqiu/t2v_metrics)
- **Discussion:** [1](https://github.com/linzhiqiu/t2v_metrics/issues/7)
- **Popularity:** 607 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/linzhiqiu/t2v_metrics/issues/29) · [2](https://github.com/linzhiqiu/t2v_metrics/issues/21)

### cafe_aesthetic and Aesthetic Shadow

**neural-model** · by cafeai / shadowlilac (community) · BEiT-base (about 86M) for cafe_aesthetic; 1.1B ViT for Aesthetic Shadow params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: AGPL-3.0 (cafe_aesthetic); licence unknown (Aesthetic Shadow) · released 2023 · stale

- **What it does:** Classifiers made for dataset curation of anime-diffusion fine-tunes: cafe_aesthetic flags aesthetically poor images on about 3.5k labelled samples, and Aesthetic Shadow rates anime art quality on 1024 px input.
- **Good at:** Cheap filters for anime and manga datasets.
- **Weak at:** Small training sets; cafe_aesthetic is built to err on keeping images; Aesthetic Shadow has no stated licence.
- **Research note (no link, unverified):** The cafe_aesthetic card says it is not perfect but that errors should average out over a big dataset.
- **Links:** [Hugging Face](https://huggingface.co/cafeai/cafe_aesthetic)
- **Popularity:** 56 Hugging Face likes · 1,552 recent downloads · licence on record: agpl-3.0

### HPSv2 / HPSv2.1 (Human Preference Score)

**neural-model** · by CUHK MMLab and SenseTime (Xiaoshi Wu et al.) · about 1B (CLIP ViT-H class, base not stated on the README) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2023-08 · stale

- **What it does:** Preference model trained on HPD v2 (about 798k choices over 430k images and 107k prompts); also a benchmark of prompt sets for ranking text-to-image models. v2.1 (2024-09) was retrained on higher-quality data and its scores are not comparable with v2.0.
- **Good at:** pip-installable, small, standard in model-comparison tables and as an RL reward.
- **Weak at:** Scores differ across environments in some reports; no documented score range; v2.0 and v2.1 numbers can't be compared.
- **What people say:** GitHub issues ask what the score range is, whether raw scores are available before averaging, how to reproduce the paper's accuracy, and what licence the data has.
- **Links:** [Hugging Face](https://huggingface.co/xswu/HPSv2) · [Repo](https://github.com/tgxs002/HPSv2) · [Paper](https://arxiv.org/abs/2306.09341)
- **Discussion:** [1](https://github.com/tgxs002/HPSv2/issues) · [2](https://github.com/tgxs002/HPSv2/issues/29) · [3](https://github.com/tgxs002/HPSv2/issues/35)
- **Popularity:** 680 GitHub stars · 17 Hugging Face likes · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/tgxs002/HPSv2/issues/7) · [2](https://github.com/tgxs002/HPSv2/issues/2) · [3](https://github.com/tgxs002/HPSv2/issues/30) · [4](https://github.com/tgxs002/HPSv2/issues/9) · [5](https://github.com/tgxs002/HPSv2/issues/4)

### LAION improved aesthetic predictor

**neural-model** · by LAION (Christoph Schuhmann) · small MLP on CLIP ViT-L/14 embeddings params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2022 · stale

- **What it does:** A tiny network on CLIP image embeddings that predicts an average human aesthetic rating (trained on SAC, LAION-Logos and AVA); the filter behind LAION-Aesthetics. Hugging Face ports (shunk031) make it loadable with transformers.
- **Good at:** Very cheap, ideal for coarse dataset filtering; no prompt needed.
- **Weak at:** Prompt-blind, favours a particular stock-photo look, and gives only an absolute score.
- **Research note (no link, unverified):** Used to build most large open image datasets; the repo has 10 open issues and no stated limits.
- **Links:** [Hugging Face](https://huggingface.co/shunk031/aesthetics-predictor-v2-sac-logos-ava1-l14-linearMSE) · [Repo](https://github.com/christophschuhmann/improved-aesthetic-predictor)
- **Popularity:** 1,349 GitHub stars · 11 Hugging Face likes · 8,617 recent downloads · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/christophschuhmann/improved-aesthetic-predictor/issues/15) · [2](https://github.com/christophschuhmann/improved-aesthetic-predictor/issues/13) · [3](https://github.com/christophschuhmann/improved-aesthetic-predictor/issues/9) · [4](https://github.com/christophschuhmann/improved-aesthetic-predictor/issues/5) · [5](https://github.com/christophschuhmann/improved-aesthetic-predictor/issues/1)

### MPS (Multi-dimensional Preference Score)

**neural-model** · by Kuaishou Kolors team · CLIP-style preference model (size not stated) params · memory need unknown · runs on nvidia · licence: MIT · released 2024-06 · stale

- **What it does:** CVPR 2024 preference model that scores images along several dimensions (aesthetics, alignment, detail and more, given as a condition string), but the released checkpoint covers overall preference only.
- **Good at:** Multi-dimension design and MIT licence.
- **Weak at:** Only the overall checkpoint is released; repo has two commits and 11 open issues.
- **Research note (no link, unverified):** Mentioned in related-work lists.
- **Links:** [Repo](https://github.com/Kwai-Kolors/MPS)
- **Popularity:** 207 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Kwai-Kolors/MPS/issues/2) · [2](https://github.com/Kwai-Kolors/MPS/issues/16) · [3](https://github.com/Kwai-Kolors/MPS/issues/7) · [4](https://github.com/Kwai-Kolors/MPS/issues/5)

## Where to watch

- github.com/MizzenAI (HPSv3), CodeGoat24 (UnifiedReward), zai-org (ImageReward, VisionReward)
- Hugging Face 'reward-model' and 'human-preference' tags, and the Pick-a-Pic and HPDv3 datasets
- Flow-GRPO and diffusion-RL papers, which publish which scorer they optimise against
- r/StableDiffusion and r/MachineLearning threads on reward hacking (not read)
