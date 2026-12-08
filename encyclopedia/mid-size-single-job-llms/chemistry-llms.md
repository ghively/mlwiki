# Chemistry LLMs

*Family: [Mid-size single-job LLMs](README.md) · 16 entries · maturity: moving-fast · researched 2026-12-02*

Models that read and write molecular structures (SMILES), explain reactions, plan syntheses and answer chemistry questions, usually next to classical cheminformatics tools.

**Uses:** Reaction outcome and retrosynthesis suggestions; Naming and structure conversion (IUPAC to SMILES); Property-aware molecule proposals (solubility, pKa); Literature Q and A

## State of play

The best-known open chemistry LLM family is OpenDFM's ChemDFM (v1.5 8B, v2.0 14B, ChemDFM-R reasoning 14B, RetroDFM-R for retrosynthesis), but it is AGPL-3.0 for the chat models. FutureHouse's ether0 is a 24B reasoning model for molecule-generating tasks under Apache-2.0, and Shanghai AI Lab's Intern-S1-mini is a general science model that includes molecular formulas and synthesis planning. Google's TxGemma covers drug-property prediction under its Health AI terms. People still treat LLM chemistry cautiously: ether0 can wrongly flag harmless prompts, and the models are only good on the tasks they were trained for. RDKit, Chemprop and AiZynthFinder remain the reliable backbone and the right tool for validation.

## What's still missing

There is no permissively licensed small chemistry chat model with an active community: ChemDFM chat models are AGPL, TxGemma is gated, and ether0 only handles its trained tasks. LLM answers must be validated with RDKit; independent evaluations of these models are scarce, and the larger Sage-S2.1 science models were not verified to fit 16 GB.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AiZynthFinder](#aizynthfinder) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Chem-R-8B](#chem-r-8b) | neural-model | 5.2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 tag on card but gated and built on Llama-3.1-8B-Instruct (Llama licence also applies) | maintained |
| [ChemBERTa (77M and 10M, MLM and MTR)](#chemberta-77m-and-10m-mlm-and-mtr) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, amd, apple, browser | not stated on cards (check each repo) | maintained |
| [ChemDFM-R-14B](#chemdfm-r-14b) | neural-model | 9 GB | ≤16 GB | nvidia, cpu, apple, amd | AGPL-3.0 | active |
| [ChemDFM-v1.5-8B](#chemdfm-v15-8b) | neural-model | 5.5 GB | ≤16 GB | cpu, nvidia, apple, amd | AGPL-3.0 | maintained |
| [ChemDFM-v2.0-14B](#chemdfm-v20-14b) | neural-model | 9 GB | ≤16 GB | nvidia, cpu, apple, amd | AGPL-3.0 | active |
| [Chemprop](#chemprop) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | see repo LICENSE (GitHub lists 'other') | active |
| [ether0](#ether0) | neural-model | 14.5 GB | ≤16 GB | nvidia, apple, cpu, amd | Apache-2.0 | maintained |
| [Intern-S1-mini](#intern-s1-mini) | neural-model | 6 GB | ≤16 GB | nvidia, cpu, apple, amd | Apache-2.0 | maintained |
| [RDKit](#rdkit) | library | 0.2 GB | ≤16 GB | cpu, browser | BSD-3-Clause | active |
| [RetroDFM-R-8B](#retrodfm-r-8b) | neural-model | 5.5 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [TxGemma (2B / 9B predict and chat)](#txgemma-2b--9b-predict-and-chat) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, apple, amd | Health AI Developer Foundations terms (gated) | maintained |
| [ChemGPT (4.7M and 1.2B)](#chemgpt-47m-and-12b) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, amd, apple | not stated on cards | stale |
| [ChemLLM-7B-Chat-1.5](#chemllm-7b-chat-15) | neural-model | 4.7 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | stale |
| [GT4SD multitask-text-and-chemistry-t5-base-augm](#gt4sd-multitask-text-and-chemistry-t5-base-augm) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | stale |
| [LlaSMol-Mistral-7B](#llasmol-mistral-7b) | neural-model | 4.7 GB | ≤16 GB | nvidia, cpu | CC-BY-4.0 | stale |

## Entries

### AiZynthFinder

**library** · by AstraZeneca (MolecularAI) · small policy networks plus Monte Carlo tree search params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020 · maintained

- **What it does:** Retrosynthetic planning tool: a neural network proposes reaction templates and tree search assembles routes from purchasable starting materials.
- **Good at:** Multi-step route search with explicit stock checks, which LLMs cannot do.
- **Weak at:** Needs template policy files; last pushed April 2026.
- **What people say:** Users mostly file bug reports and setup questions: Monte Carlo tree search returning near-identical routes for different first-step templates, unclear template application for selective templates, a Jupyter interface error, and a missing Keras policy model file. A Google Colab notebook was contributed so people can try it without a local setup.
- **Links:** [Repo](https://github.com/MolecularAI/aizynthfinder)
- **Discussion:** [1](https://github.com/MolecularAI/aizynthfinder/issues/110) · [2](https://github.com/MolecularAI/aizynthfinder/issues/42) · [3](https://github.com/MolecularAI/aizynthfinder/issues/128) · [4](https://github.com/MolecularAI/aizynthfinder/issues/12) · [5](https://github.com/MolecularAI/aizynthfinder/pull/16)
- **Popularity:** 927 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “AiZynthFinder is a tool for retrosynthetic planning.” “The default algorithm is based on a Monte Carlo tree search that recursively breaks down a molecule to purchasable precursors.” “The tree search is guided by a policy that suggests possible precursors by utilizing a neural network trained on a library of known reaction templates.” [source](https://github.com/MolecularAI/aizynthfinder)
- **Discussions that name it:** [1](https://github.com/MolecularAI/aizynthfinder/issues/38)

### Chem-R-8B

**neural-model** · by weidawang (community) · 8B params · needs about 5.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 tag on card but gated and built on Llama-3.1-8B-Instruct (Llama licence also applies) · released 2025-10 · maintained

- **What it does:** Reasoning-style chemistry fine-tune of Llama-3.1-8B-Instruct accompanying a 2025 paper.
- **Good at:** Chemistry reasoning and reaction questions.
- **Weak at:** Gated; tiny following; licence is ambiguous because of the Llama base.
- **Research note (no link, unverified):** About 11 likes and 500 downloads, no discussion.
- **Links:** [Hugging Face](https://huggingface.co/weidawang/Chem-R-8B)
- **Family** (as declared on Hugging Face): fine-tuned from [meta-llama/Llama-3.1-8B-Instruct](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct)
- **Popularity:** 11 Hugging Face likes · 29 recent downloads · licence on record: apache-2.0

### ChemBERTa (77M and 10M, MLM and MTR)

**neural-model** · by DeepChem / seyonec · 10M to 77M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser · licence: not stated on cards (check each repo) · released 2022-03 · maintained

- **What it does:** RoBERTa-style encoders pretrained on SMILES strings from ZINC/PubChem; used to embed molecules for property prediction.
- **Good at:** Cheap molecular embeddings and fine-tuning for property classification on a laptop CPU.
- **Weak at:** Encoder only, cannot chat; fixed 2022 recipe; newer graph models often preferred.
- **What people say:** The comments are brief. One author of a newer generative model groups ChemBERTa with earlier models like MolGPT that they say can produce invalid or nonexistent structures. Another team reports using ChemBERTa, alongside ProtBERT, as a pretrained encoder for ligand sequences in a protein-ligand binding affinity predictor, citing lower training compute.
- **Links:** [Hugging Face](https://huggingface.co/DeepChem/ChemBERTa-77M-MTR) · [Home](https://huggingface.co/seyonec/ChemBERTa-zinc-base-v1)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45957679) · [2](https://news.ycombinator.com/item?id=39326176)
- **Popularity:** 26 Hugging Face likes · 147,989 recent downloads

### ChemDFM-R-14B

**neural-model** · by OpenDFM · 14B params · needs about 9 GB of memory (estimate) · runs on nvidia, cpu, apple, amd · licence: AGPL-3.0 · released 2025-10 · active

- **What it does:** A chemistry reasoning model trained with 'atomised' knowledge (functional group annotations, ChemFG) and mix-sourced distillation so it explains its chemical reasoning step by step.
- **Good at:** Interpretable chemistry reasoning; the ChemFG-Tool (Apache-2.0) finds functional groups to check its claims.
- **Weak at:** Long reasoning outputs; AGPL.
- **Links:** [Hugging Face](https://huggingface.co/OpenDFM/ChemDFM-R-14B) · [Repo](https://github.com/OpenDFM/ChemFG-Tool) · [Paper](https://arxiv.org/abs/2507.21990)
- **Popularity:** 14 GitHub stars · 8 Hugging Face likes · 172 recent downloads · licence on record: agpl-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Then, we propose a *mix-sourced distillation* method that integrates expertise in atomized knowledge with general reasoning skills, followed by domain-specific reinforcement learning to enhance chemical reasoning.” [source](https://huggingface.co/OpenDFM/ChemDFM-R-14B)

### ChemDFM-v1.5-8B

**neural-model** · by OpenDFM · 8B params · needs about 5.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: AGPL-3.0 · released 2024-11 · maintained

- **What it does:** Llama-3-8B based chemistry dialogue model; GGUFs exist.
- **Good at:** The smallest practical ChemDFM.
- **Weak at:** Older than v2.0; same licence issue; repo issues ask about training data availability.
- **What people say:** GitHub issues ask whether the training data is public and report problems with the evaluation code.
- **Links:** [Hugging Face](https://huggingface.co/OpenDFM/ChemDFM-v1.5-8B) · [Paper](https://arxiv.org/abs/2401.14818)
- **Discussion:** [1](https://github.com/OpenDFM/ChemDFM/issues/1)
- **Popularity:** 11 Hugging Face likes · 749 recent downloads · licence on record: agpl-3.0

### ChemDFM-v2.0-14B

**neural-model** · by OpenDFM (Shanghai Jiao Tong University) · 14B params · needs about 9 GB of memory (estimate) · runs on nvidia, cpu, apple, amd · licence: AGPL-3.0 · released 2025-10 · active

- **What it does:** Qwen2.5-14B domain-pretrained on web-scale molecules and reactions with functional-group information, then instruction tuned on a more diverse chemistry dataset; non-thinking dialogue model.
- **Good at:** General chemistry dialogue and molecule-text tasks.
- **Weak at:** AGPL-3.0 can be a blocker for products; task prompts matter (a user asked for the detailed task prompts).
- **What people say:** Sparse community: the Hub card has one thread, a request for detailed task prompts.
- **Links:** [Hugging Face](https://huggingface.co/OpenDFM/ChemDFM-v2.0-14B) · [Repo](https://github.com/OpenDFM/ChemDFM)
- **Discussion:** [1](https://huggingface.co/OpenDFM/ChemDFM-v2.0-14B/discussions/1)
- **Popularity:** 114 GitHub stars · 13 Hugging Face likes · 852 recent downloads · licence on record: agpl-3.0
- **Discussions that name it:** [1](https://github.com/OpenDFM/ChemDFM/issues/4)

### Chemprop

**neural-model** · by Chemprop community (MIT / Broad) · small message-passing networks params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: see repo LICENSE (GitHub lists 'other') · released 2019 · active

- **What it does:** Directed message-passing neural networks that learn molecular properties from graphs; trains in minutes on small datasets.
- **Good at:** Property prediction from your own assay data, where a general LLM is poor.
- **Weak at:** Needs training data per property; no language interface.
- **What people say:** Its released code is praised as unusually high quality for academic work. It was used to train an antibiotic-discovery model, and one reviewer dismissed the model as meh in that context.
- **Links:** [Repo](https://github.com/chemprop/chemprop)
- **Discussion:** [1](https://news.ycombinator.com/item?id=22381683) · [2](https://news.ycombinator.com/item?id=22380747) · [3](https://news.ycombinator.com/item?id=37910495)
- **Popularity:** 2,543 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Chemprop is a repository containing message passing neural networks for molecular property prediction.” [source](https://github.com/chemprop/chemprop)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38784973)

### ether0

**neural-model** · by FutureHouse · 24B params · needs about 14.5 GB of memory (estimate) · runs on nvidia, apple, cpu, amd · licence: Apache-2.0 · released 2025-06 · maintained

- **What it does:** Mistral-Small-24B reasoning model trained with RL to answer English questions and output molecules as SMILES: IUPAC to SMILES, formula to SMILES, solubility, pKa, scent, receptor binding, ADME, toxicity, one-step retrosynthesis, reaction outcomes and more.
- **Good at:** Proposing or editing molecules to hit a property, with an open benchmark.
- **Weak at:** Not a chat model; out-of-task prompts fail (it cannot answer 'what is the pKa of X'); 24B only just fits 16 GB at Q4 (estimate).
- **What people say:** Users reported it wrongly called curcumin and phytic acid chemical weapons on off-task prompts; FutureHouse said safety post-training sometimes causes false positives and that on-task prompts work.
- **Links:** [Hugging Face](https://huggingface.co/futurehouse/ether0) · [Paper](https://arxiv.org/abs/2506.17238)
- **Family** (as declared on Hugging Face): fine-tuned from [mistralai/Mistral-Small-24B-Instruct-2501](https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501)
- **Discussion:** [1](https://huggingface.co/futurehouse/ether0/discussions/1) · [2](https://huggingface.co/futurehouse/ether0/discussions/2)
- **Popularity:** 74 Hugging Face likes · 655 recent downloads · licence on record: apache-2.0

### Intern-S1-mini

**neural-model** · by Shanghai AI Laboratory (InternLM) · 8B + 0.3B vision encoder params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu, apple, amd · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** Lightweight scientific multimodal reasoning model (Qwen3-8B plus InternViT) further pretrained on 5T tokens, over half of them scientific, with a dynamic tokenizer for molecular formulas and protein sequences; a GGUF exists.
- **Good at:** Reading chemical structures, protein sequences and synthesis planning in one general model.
- **Weak at:** Generalist rather than a chemistry specialist; newer Sage-S2.1 science models from the same lab are being rolled out.
- **Research note (no link, unverified):** No real threads read; used as the compact entry point to the Intern-S family.
- **Links:** [Hugging Face](https://huggingface.co/internlm/Intern-S1-mini) · [Paper](https://arxiv.org/abs/2508.15763)
- **Popularity:** 114 Hugging Face likes · 14,640 recent downloads · licence on record: apache-2.0

### RDKit

**library** · by RDKit community · needs about 0.2 GB of memory (estimate) · runs on cpu, browser · licence: BSD-3-Clause · released 2006 · active

- **What it does:** The standard open cheminformatics toolkit: parse and validate SMILES, compute descriptors, fingerprints, substructure search, 2D and 3D handling.
- **Good at:** Checking whether an LLM's molecule is even valid and computing properties exactly.
- **Weak at:** Not generative; learning curve.
- **What people say:** Practitioners call RDKit the standard open cheminformatics toolkit, and a pharma-industry contributor notes that its GPL licence has not stopped companies from using it. Concerns raised at a user group are long-term funding and leadership succession, and at least one project lists it in its stack for molecule search.
- **Links:** [Repo](https://github.com/rdkit/rdkit) · [Home](https://www.rdkit.org)
- **Discussion:** [1](https://news.ycombinator.com/item?id=8623741) · [2](https://news.ycombinator.com/item?id=50358901) · [3](https://news.ycombinator.com/item?id=47593403)
- **Popularity:** 3,719 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “The RDKit is a collection of cheminformatics and machine-learning software written in C++ and Python.” [source](https://github.com/rdkit/rdkit)

### RetroDFM-R-8B

**neural-model** · by OpenDFM · 8B params · needs about 5.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Qwen3-8B reasoning model for retrosynthesis trained by continual pretraining, distilled chain-of-thought SFT and reinforcement learning, with a human-readable reasoning trace; can reconstruct multi-step routes.
- **Good at:** Explaining why a retrosynthesis step is plausible.
- **Weak at:** Single-purpose; needs RDKit-style checks on the SMILES it outputs.
- **Research note (no link, unverified):** Too new for threads; the authors report double-blind chemist assessments in the card.
- **Links:** [Hugging Face](https://huggingface.co/OpenDFM/RetroDFM-R-8B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)
- **Popularity:** 98 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “RetroDFM-R is a reasoning-driven large language model designed for chemical retrosynthesis.” “RetroDFM-R is trained through a three-stage pipeline: (1) continual pretraining on retrosynthesis-focused chemical data, (2) supervised fine-tuning on distilled chain-of-thought reasoning samples, and (3) reinforcement learning to further enhance step-by-step reasoning and prediction quality.” [source](https://huggingface.co/OpenDFM/RetroDFM-R-8B)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Current version of RetroDFM-R may generate incorrect or misleading information.” [source](https://huggingface.co/OpenDFM/RetroDFM-R-8B)

### TxGemma (2B / 9B predict and chat)

**neural-model** · by Google · 2B / 9B (27B also) params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Health AI Developer Foundations terms (gated) · released 2025-03 · maintained

- **What it does:** Gemma 2 fine-tunes for therapeutics: predict properties such as toxicity and binding from molecules, with 'chat' variants that explain.
- **Good at:** Drug-discovery style property prediction from SMILES at 2B or 9B.
- **Weak at:** Gated and not Apache; assumes the structured prompt formats it was tuned on.
- **Research note (no link, unverified):** Hub card pages are gated so discussions could not be read; it is used mainly via Google's notebooks.
- **Links:** [Hugging Face](https://huggingface.co/google/txgemma-9b-chat)
- **Popularity:** 50 Hugging Face likes · 187 recent downloads · licence on record: other

### ChemGPT (4.7M and 1.2B)

**neural-model** · by Frey et al. (Neural Scaling of Deep Chemical Models) · 4.7M to 1.2B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: not stated on cards · released 2022-05 · stale

- **What it does:** GPT-Neo style generative models over SELFIES strings that produce new molecules; released as a scaling study.
- **Good at:** Unconditional molecule generation and as a baseline.
- **Weak at:** No instruction following, no property control; stale since 2022.
- **Research note (no link, unverified):** Low downloads (hundreds); a research artifact more than a tool.
- **Links:** [Hugging Face](https://huggingface.co/ncfrey/ChemGPT-1.2B)
- **Popularity:** 17 Hugging Face likes · 309 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “ChemGPT is a transformers model for generative molecular modeling, which was pretrained on the PubChem10M dataset.” [source](https://huggingface.co/ncfrey/ChemGPT-1.2B)

### ChemLLM-7B-Chat-1.5

**neural-model** · by Shanghai AI Laboratory (AI4Chem) · 7B (20B also) params · needs about 4.7 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2024-04 · stale

- **What it does:** InternLM2-based chemistry chat model billed as the first open chemistry LLM; 1.5 SFT and DPO versions followed.
- **Good at:** A 2024 baseline for chemistry chat.
- **Weak at:** Aged base, little activity; the card itself tells users to use the 1.5 versions.
- **Research note (no link, unverified):** Not discussed in 2026 threads read; the lab now ships Intern-S1 and Sage science models instead. (Link corrected in review: the first pass pointed at the 1.0 card; the 1.5 DPO card lists licence "other".)
- **Links:** [Hugging Face](https://huggingface.co/AI4Chem/ChemLLM-7B-Chat-1_5-DPO) · [Paper](https://arxiv.org/abs/2402.06852)
- **Popularity:** 30 Hugging Face likes · 131 recent downloads · licence on record: other

### GT4SD multitask-text-and-chemistry-t5-base-augm

**neural-model** · by IBM / GT4SD · about 220M (T5-base) params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-05 · stale

- **What it does:** T5 model that translates between text and molecules and does forward/retro reaction tasks, part of the Generative Toolkit for Scientific Discovery.
- **Good at:** Text-to-molecule and molecule captioning on CPU.
- **Weak at:** Narrow tasks; older checkpoint.
- **Research note (no link, unverified):** About 2K downloads; used mainly via the GT4SD library.
- **Links:** [Hugging Face](https://huggingface.co/GT4SD/multitask-text-and-chemistry-t5-base-augm)
- **Popularity:** 11 Hugging Face likes · 1,964 recent downloads · licence on record: mit

### LlaSMol-Mistral-7B

**neural-model** · by OSU NLP Group · 7B (LoRA adapter) params · needs about 4.7 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-4.0 · released 2024-02 · stale

- **What it does:** LoRA adapters (on Mistral, Llama 2, CodeLlama, Galactica) trained on the SMolInstruct dataset for small-molecule tasks such as name conversion, property prediction and reaction prediction.
- **Good at:** A reproducible baseline and dataset for chemistry instruction tuning.
- **Weak at:** Adapter only; dated; superseded by newer reasoning models.
- **Research note (no link, unverified):** No threads; its dataset (SMolInstruct) is the lasting contribution.
- **Links:** [Hugging Face](https://huggingface.co/osunlp/LlaSMol-Mistral-7B) · [Repo](https://github.com/OSU-NLP-Group/LLM4Chem) · [Paper](https://arxiv.org/abs/2402.09391)
- **Popularity:** 117 GitHub stars · 20 Hugging Face likes · licence on record: cc-by-4.0

## Where to watch

- huggingface.co/OpenDFM
- huggingface.co/futurehouse
- huggingface.co/internlm
- huggingface.co/google (TxGemma)
- github.com/rdkit/rdkit
- github.com/chemprop/chemprop
- r/chemistry
- r/comp_chem
- r/LocalLLaMA
