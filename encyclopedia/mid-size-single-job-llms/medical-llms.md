# Medical LLMs

*Family: [Mid-size single-job LLMs](README.md) · 17 entries · maturity: moving-fast · researched 2026-12-02*

Language and vision-language models tuned on clinical and biomedical text to answer medical questions, summarise notes, read images such as X-rays and extract clinical entities.

**Uses:** Drafting and summarising clinical notes (not diagnosis); Medical education Q and A; Radiology report drafting from images; Local clinical NER and de-identification

## State of play

Google's MedGemma line (4B 1.5 with images, 27B text) is the reference open family but ships under Google's Health AI Developer Foundations terms and is gated. Everything else is Apache or MIT: Intelligent Internet's II-Medical-8B, FreedomIntelligence's HuatuoGPT-3 (an RL-only recipe), Alibaba's Lingshu vision models, and Tether AI's new MedPsy 1.7B and 4B built for phones. Older Llama-3 era specialists (OpenBioLLM, Med42) and BioMistral are now mostly historical. OpenMed is building a local-first clinical NLP toolkit around entity extraction and HIPAA-style de-identification, and has even shown training-free weight edits. Every card says not for clinical use; image-modality bugs (for example CT scans coming out as chest X-ray reports) show these models are brittle outside their training formats.

## What's still missing

Open models that fit 16 GB and are cleared for anything beyond research and drafting do not exist; every card says not a medical device. The strongest new medical models (Baichuan-M2-32B, Sage-Med-Preview 35B-A3B, Fastino healthcare MoEs, HuatuoGPT-3-32B) are over 16 GB even quantised. There is almost no independent, practitioner-run evaluation of these models outside the vendors. Recent Hub uploads are dominated by safety-research "emergent misalignment" medical fine-tunes (deliberately bad advice) and toy triage demos; filter by organisation, not by the word "medical". OpenMed-Medical-27B-Preview (Apache-2.0, GGUF 2026-11) and Inkling2-Mini-MedicalTrialReasoning (26B, 8-bit) are borderline or over 16 GB.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [HuatuoGPT-3 (8B / 9B / 7B-Pangu)](#huatuogpt-3-8b--9b--7b-pangu) | neural-model | 5.5 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [II-Medical-8B](#ii-medical-8b) | neural-model | 5.5 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | maintained |
| [Lingshu-32B (Q4_K_M)](#lingshu-32b-q4_k_m) | neural-model | 21.5 GB | 32 GB class | nvidia, apple, amd, cpu | MIT | active |
| [Lingshu-7B (and 32B)](#lingshu-7b-and-32b) | neural-model | 6 GB | ≤16 GB | nvidia, cpu, apple, amd | MIT | maintained |
| [MedGemma 1.5 4B (it)](#medgemma-15-4b-it) | neural-model | 3.4 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Health AI Developer Foundations terms (gated, not Apache) | active |
| [MedGemma 2 26B A4B it](#medgemma-2-26b-a4b-it) | neural-model | 15 GB | ≤16 GB | nvidia, apple | Other (custom licence, see repo) | active |
| [MedGemma 2 E4B (instruction-tuned) GGUF](#medgemma-2-e4b-instruction-tuned-gguf) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | HAI-DEF Terms of Use (other) | active |
| [MedGemma 27B (multimodal, Q4_K_M)](#medgemma-27b-multimodal-q4_k_m) | neural-model | 18 GB | 32 GB class | nvidia, apple, amd, cpu | Health AI Developer Foundations terms | active |
| [MedGemma 27B text-it (v1)](#medgemma-27b-text-it-v1) | neural-model | 14.8 GB | ≤16 GB | nvidia, apple, amd, cpu | Health AI Developer Foundations terms (gated) | maintained |
| [MedPsy-4B and MedPsy-1.7B](#medpsy-4b-and-medpsy-17b) | neural-model | 2.8 GB | ≤16 GB | cpu, nvidia, apple, amd, phone | Apache-2.0 | active |
| [OpenMed Qwen3 WSP-Clinical (0.6B and 1.7B)](#openmed-qwen3-wsp-clinical-06b-and-17b) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple, phone, amd | Apache-2.0 | active |
| [OpenMed SDK](#openmed-sdk) | library | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [SushiOrbit tinyaya-global-medical](#sushiorbit-tinyaya-global-medical) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | CC-BY-NC-4.0 (non-commercial) | active |
| [BioMistral-7B](#biomistral-7b) | neural-model | 4.7 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | stale |
| [II-Medical-32B-Preview (Q4_K_M)](#ii-medical-32b-preview-q4_k_m) | neural-model | 21.5 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | stale |
| [Llama3-Med42-8B](#llama3-med42-8b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple, amd | Llama 3 community licence | superseded |
| [Llama3-OpenBioLLM-8B](#llama3-openbiollm-8b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple, amd | Llama 3 community licence | superseded |

## Entries

### HuatuoGPT-3 (8B / 9B / 7B-Pangu)

**neural-model** · by FreedomIntelligence (CUHK Shenzhen) · 8B (also 9B vision, 7B Pangu, 32B) params · needs about 5.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** Medical LLM trained from a base model with an RL-only recipe ('SeedRL') in one stage; thinking is on by default and it outputs a think block before the answer. English and Chinese.
- **Good at:** Bilingual medical reasoning; a 9B vision variant exists.
- **Weak at:** Thinking-by-default makes answers long; little community feedback yet.
- **Research note (no link, unverified):** The GitHub repo has a single housekeeping issue.
- **Links:** [Hugging Face](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-8B) · [Repo](https://github.com/FreedomIntelligence/HuatuoGPT-3)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-8B-Base](https://huggingface.co/Qwen/Qwen3-8B-Base)
- **Popularity:** 35 GitHub stars · 10 Hugging Face likes · 2,483 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/FreedomIntelligence/HuatuoGPT-3/issues/1)

### II-Medical-8B

**neural-model** · by Intelligent Internet · 8B params · needs about 5.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2025-06 · maintained

- **What it does:** Qwen3-8B fine-tuned on reasoning data for medical question answering, then optimised with DAPO reinforcement learning; successor to II-Medical-7B-Preview.
- **Good at:** Medical reasoning answers with open weights and many community GGUFs.
- **Weak at:** Aimed at question answering, not documents or images; reasoning output is long.
- **Research note (no link, unverified):** The card has only an explainer-video and a README thread; its practical reputation is through the many third-party quants.
- **Links:** [Hugging Face](https://huggingface.co/Intelligent-Internet/II-Medical-8B)
- **Popularity:** 217 Hugging Face likes · 1,192 recent downloads · licence on record: apache-2.0

### Lingshu-32B (Q4_K_M)

**neural-model** · by Alibaba DAMO (Lingshu) · 32B params · needs about 21.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: MIT · released 2025-06 · active

- **What it does:** Medical multimodal LLM on Qwen2.5-VL covering imaging and text QA; Q4_K_M GGUF is 19.9 GB.
- **Good at:** Medical VQA and report generation.
- **Weak at:** Research use only; larger than most local medical models.
- **What people say:** Users reported missing preprocessor and vocabulary files, which the maintainers uploaded. Users ask for fine-tuning or SFT scripts, and replies point to LLaMA-Factory since the model is Qwen2.5-VL based. One thread reports the 32B model failing to load with a safetensors header error, and another asks why the smaller model scores higher on report generation, which the maintainers say was surprising to them.
- **Links:** [Hugging Face](https://huggingface.co/lingshu-medical-mllm/Lingshu-32B)
- **Discussion:** [1](https://huggingface.co/lingshu-medical-mllm/Lingshu-32B/discussions/2) · [2](https://huggingface.co/lingshu-medical-mllm/Lingshu-32B/discussions/1) · [3](https://huggingface.co/lingshu-medical-mllm/Lingshu-32B/discussions/5) · [4](https://huggingface.co/lingshu-medical-mllm/Lingshu-32B/discussions/4)
- **Popularity:** 84 Hugging Face likes · 1,684 recent downloads · licence on record: mit

### Lingshu-7B (and 32B)

**neural-model** · by Alibaba DAMO Academy · 7B (multimodal) params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu, apple, amd · licence: MIT · released 2025-06 · maintained

- **What it does:** Qwen2.5-VL based medical multimodal model for medical VQA and radiology report generation across a dozen imaging modalities, with an open MedEvalKit evaluation toolkit and an MCP tool server.
- **Good at:** Open-licence medical image Q and A and report drafting on a single consumer GPU.
- **Weak at:** Runtime friction: a Qwen2.5-VL attribute error with newer Transformers appears in the issues; training details for 3D images are asked about.
- **What people say:** Hub threads are mostly environment errors (is_causal attribute error, version pinning) and requests for the evaluation scripts.
- **Links:** [Hugging Face](https://huggingface.co/lingshu-medical-mllm/Lingshu-7B) · [Repo](https://github.com/alibaba-damo-academy/MedEvalKit) · [Paper](https://arxiv.org/abs/2506.07044)
- **Discussion:** [1](https://huggingface.co/lingshu-medical-mllm/Lingshu-7B/discussions/4)
- **Popularity:** 271 GitHub stars · 86 Hugging Face likes · 8,172 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/alibaba-damo-academy/MedEvalKit/issues/29) · [2](https://github.com/alibaba-damo-academy/MedEvalKit/issues/1) · [3](https://github.com/alibaba-damo-academy/MedEvalKit/issues/30) · [4](https://github.com/alibaba-damo-academy/MedEvalKit/issues/14) · [5](https://github.com/alibaba-damo-academy/MedEvalKit/issues/3)

### MedGemma 1.5 4B (it)

**neural-model** · by Google · 4B (multimodal) params · needs about 3.4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Health AI Developer Foundations terms (gated, not Apache) · released 2026-01 · active

- **What it does:** Gemma-based 4B vision-language medical model for radiology, dermatology, pathology, ophthalmology images and clinical text, now with improved document and 3D-style imaging support; replaces MedGemma 4B v1 (2025-05). A 2.5 GB Q4_K_M GGUF plus a 0.85 GB vision projector exists via Unsloth.
- **Good at:** Reading common 2D medical images and clinical reasoning prompts at a phone-sized footprint.
- **Weak at:** Not validated for multi-turn use and sensitive to prompt format; users hit CT-versus-X-ray template problems; it is not a medical device.
- **What people say:** Issue reports say CT slices fall back to a chest X-ray report template when fed through a generic pipeline instead of the official windowing notebook, and a startup founder found Gemini better than MedGemma for knee X-rays. Google maintainers answered both with reproduction requests.
- **Links:** [Hugging Face](https://huggingface.co/google/medgemma-1.5-4b-it) · [Repo](https://github.com/google-health/medgemma) · [Paper](https://arxiv.org/abs/2604.05081) · [Home](https://huggingface.co/unsloth/medgemma-1.5-4b-it-GGUF)
- **Discussion:** [1](https://github.com/google-health/medgemma/issues/76) · [2](https://github.com/google-health/medgemma/issues/73)
- **Popularity:** 1,658 GitHub stars · 1,232 Hugging Face likes · 111,962 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48718018) · [2](https://github.com/Google-Health/medgemma/issues/76) · [3](https://github.com/Google-Health/medgemma/issues/18) · [4](https://github.com/Google-Health/medgemma/issues/49)

### MedGemma 2 26B A4B it

**neural-model** · by Google · 25.8B total, about 4B active (mixture params · needs about 15 GB of memory (estimate) · runs on nvidia, apple · licence: Other (custom licence, see repo) · released 2026-12 · active

- **What it does:** Image-and-text medical assistant, instruction-tuned for chat (inferred from name and tags; model card is empty)
- **Good at:** Not stated in the card
- **Weak at:** Not stated in the card
- **What people say:** Users ask whether the Gemma MTP drafter can be used with this model, and a reply says it may not speed things up much because the model is fine-tuned. One thread describes a third-party port to C++ and CUDA.
- **Links:** [Hugging Face](https://huggingface.co/google/medgemma-2-26B-A4B-it)
- **Discussion:** [1](https://huggingface.co/google/medgemma-2-26B-A4B-it/discussions/1) · [2](https://huggingface.co/google/medgemma-2-26B-A4B-it/discussions/2)

### MedGemma 2 E4B (instruction-tuned) GGUF

**neural-model** · by Unsloth (quantised build of Google MedGemma 2) · ~4B effective (about 8B total with params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: HAI-DEF Terms of Use (other) · released 2026-12 · active

- **What it does:** Multimodal medical question answering and reasoning over text and images, with some medical audio support, in a compact instruction-tuned model built on Gemma 4 for local and edge use.
- **Good at:** Medical text and image comprehension, clinical-style reasoning, and running on a laptop or phone-class device in quantised GGUF form with a long context window.
- **Weak at:** Not for clinical use; outputs can be wrong or incomplete and need expert checking. Not a substitute for a clinician.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/medgemma-2-E4B-it-GGUF)
- **Family** (as declared on Hugging Face): quantized from [google/medgemma-2-E4B-it](https://huggingface.co/google/medgemma-2-E4B-it)

### MedGemma 27B (multimodal, Q4_K_M)

**neural-model** · by Google · 27B params · needs about 18 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Health AI Developer Foundations terms · released 2025-07 · active

- **What it does:** Multimodal 27B built on Gemma 3 for medical text and images; Q4_K_M GGUF is 16.5 GB (the text-only variant is the same size).
- **Good at:** Medical question answering and report-style reasoning.
- **Weak at:** Not for clinical decisions; Gemma 3 base is older than Gemma 4.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/google/medgemma-27b-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-3-27b-pt](https://huggingface.co/google/gemma-3-27b-pt)
- **Popularity:** 516 Hugging Face likes · 34,773 recent downloads · licence on record: other

### MedGemma 27B text-it (v1)

**neural-model** · by Google · 27B params · needs about 14.8 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Health AI Developer Foundations terms (gated) · released 2025-07 · maintained

- **What it does:** Text-only 27B medical Gemma 3 model. The IQ4_XS GGUF is 14.8 GB and Q3_K_M 13.4 GB (Q4_K_M is 16.5 GB, over the limit), so it only just fits.
- **Good at:** The strongest MedGemma text model that still has a 16 GB quant.
- **Weak at:** Barely fits and leaves almost no room for context; newer small models claim to match it.
- **Research note (no link, unverified):** Mostly used as the yardstick small models are compared against (for example Tether's MedPsy card); Unsloth GGUF threads are about template and runtime bugs.
- **Links:** [Hugging Face](https://huggingface.co/google/medgemma-27b-text-it) · [Paper](https://arxiv.org/abs/2507.05201) · [Home](https://huggingface.co/unsloth/medgemma-27b-text-it-GGUF)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-3-27b-pt](https://huggingface.co/google/gemma-3-27b-pt)
- **Popularity:** 524 Hugging Face likes · 15,649 recent downloads · licence on record: other

### MedPsy-4B and MedPsy-1.7B

**neural-model** · by Tether AI Research (QVAC) · 4B / 1.7B params · needs about 2.8 GB of memory (estimate) · runs on cpu, nvidia, apple, amd, phone · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Text-only medical models post-trained from Qwen3-4B-Thinking-2507 (and a 1.7B sibling) with supervised then reinforcement learning, built for on-device use through Tether's QVAC SDK; there are official GGUFs.
- **Good at:** Claims better medical answers than much larger models while using fewer reasoning tokens, aimed at private on-device use.
- **Weak at:** Brand new (NeurIPS 2026 paper); vendor claims only, no independent checks found.
- **Research note (no link, unverified):** Released early November 2026 and still unexamined.
- **Links:** [Hugging Face](https://huggingface.co/qvac/MedPsy-4B) · [Repo](https://github.com/tether-ai-research/qvac-medpsy) · [Paper](https://arxiv.org/abs/2611.02011)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-4B-Thinking-2507](../mid-size-single-job-llms/small-math-reasoners.md#qwen3-4b-thinking-2507)
- **Popularity:** 17 Hugging Face likes · 1,444 recent downloads · licence on record: apache-2.0

### OpenMed Qwen3 WSP-Clinical (0.6B and 1.7B)

**neural-model** · by OpenMed · 0.6B / 1.7B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, amd · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Qwen3 models whose weights were edited by hand (three attention-head output projections in the 1.7B) with no training, so that medical exam multiple-choice questions come back in the requested answer format, following the MIT CSAIL 'weight-space programming' idea.
- **Good at:** A curiosity that shows format-following can be fixed by weight edits, at tiny size.
- **Weak at:** Edits fix answer formatting, not medical knowledge; it is a research artefact.
- **Research note (no link, unverified):** The card itself reports the gain with a confidence interval over the unedited model.
- **Links:** [Hugging Face](https://huggingface.co/OpenMed/Qwen3-1.7B-WSP-Clinical)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-1.7B](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#qwen3-17b)
- **Popularity:** 2 Hugging Face likes · 1,030 recent downloads · licence on record: apache-2.0

### OpenMed SDK

**library** · by OpenMed (Maziyar Panahi) · n/a (hosts 2,200+ models) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025 · active

- **What it does:** Local-first healthcare NLP toolkit for clinical named-entity extraction and HIPAA-style PII de-identification on your own hardware, wrapping the OpenMed model collection.
- **Good at:** Keeping patient text on-premises while extracting entities and masking identifiers.
- **Weak at:** Entity extraction and de-identification are not the same as generating clinical text; recall limits matter for privacy.
- **What people say:** A GitHub bug report says an OpenMed clinical NER model tags words such as 'PP' and 'sugar' as chemical entities in clinical text.
- **Links:** [Hugging Face](https://huggingface.co/OpenMed) · [Repo](https://github.com/maziyarpanahi/openmed)
- **Discussion:** [1](https://github.com/maziyarpanahi/openmed/issues/1856)
- **Popularity:** 5,890 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/maziyarpanahi/openmed/issues/27)

### SushiOrbit tinyaya-global-medical

**neural-model** · by SushiOrbit (community) · about 3B (Tiny Aya fine-tune) params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: CC-BY-NC-4.0 (non-commercial) · released 2026-11 · active

- **What it does:** Community medical fine-tune of Cohere Tiny Aya Global, published as LoRA, FP16 and a Q3_K_M GGUF for phone-class hardware.
- **Good at:** Multilingual medical Q&A at a tiny footprint.
- **Weak at:** Non-commercial licence inherited from Tiny Aya; no clinical validation; one-person project.
- **Research note (no link, unverified):** Just published (Nov 2026), a handful of likes.
- **Links:** [Hugging Face](https://huggingface.co/SushiOrbit/tinyaya-global-medical-fp16)
- **Family** (as declared on Hugging Face): fine-tuned from [Tiny Aya (global, earth, fire, water)](../mid-size-single-job-llms/multilingual-small-chat.md#tiny-aya-global-earth-fire-water)
- **Popularity:** 2 Hugging Face likes · 254 recent downloads · licence on record: cc-by-nc-4.0

### BioMistral-7B

**neural-model** · by BioMistral (Avignon / Nantes) · 7B params · needs about 4.7 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2024-02 · stale

- **What it does:** Mistral-7B further pre-trained on PubMed Central text with several merged variants and a GGUF; evaluated in nine European languages.
- **Good at:** Multilingual biomedical text understanding at 7B.
- **Weak at:** Old base and no instruct polish, no updates.
- **Research note (no link, unverified):** Threads are housekeeping plus a question about memory needs and long sequences; nothing recent.
- **Links:** [Hugging Face](https://huggingface.co/BioMistral/BioMistral-7B)
- **Popularity:** 524 Hugging Face likes · 6,156 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “BioMistral is a suite of Mistral-based further pre-trained open source models suited for the medical domains and pre-trained using textual data from PubMed Central Open Access (CC0, CC BY, CC BY-SA, and CC BY-ND).” [source](https://huggingface.co/BioMistral/BioMistral-7B)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “We advise refraining from utilizing BioMistral in medical contexts unless it undergoes thorough alignment with specific use cases and undergoes further testing, notably including randomized controlled trials in real-world medical environments.” “BioMistral 7B may possess inherent risks and biases that have not yet been thoroughly assessed.” [source](https://huggingface.co/BioMistral/BioMistral-7B)

### II-Medical-32B-Preview (Q4_K_M)

**neural-model** · by Intelligent Internet · 32B params · needs about 21.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-07 · stale

- **What it does:** Medical reasoning 32B preview; Q4_K_M GGUF is 19.8 GB.
- **Good at:** Clinical-style text reasoning.
- **Weak at:** Preview; superseded by the 8B II-Medical line already listed.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Intelligent-Internet/II-Medical-32B-Preview)
- **Popularity:** 53 Hugging Face likes · 520 recent downloads · licence on record: apache-2.0

### Llama3-Med42-8B

**neural-model** · by M42 Health · 8B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Llama 3 community licence · released 2024-08 · superseded

- **What it does:** Clinically aligned Llama-3 8B (and 70B) instruct models; the card states they are not ready for real clinical use.
- **Good at:** A 2024 open clinical-chat baseline.
- **Weak at:** Aged; superseded by Qwen3-based medical models.
- **What people say:** One thread asks where the instruction fine-tuning approach is documented; the maintainers point to a paper describing full fine-tuning of the 8B and 70B models.
- **Links:** [Hugging Face](https://huggingface.co/m42-health/Llama3-Med42-8B)
- **Discussion:** [1](https://huggingface.co/m42-health/Llama3-Med42-8B/discussions/2)
- **Popularity:** 102 Hugging Face likes · 1,922 recent downloads · licence on record: llama3
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The Med42-v2 suite of models is not ready for real clinical use.” [source](https://huggingface.co/m42-health/Llama3-Med42-8B)

### Llama3-OpenBioLLM-8B

**neural-model** · by Saama / aaditya · 8B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Llama 3 community licence · released 2024-04 · superseded

- **What it does:** Llama-3-8B biomedical instruct model tuned with DPO and distillation data; a GGUF exists.
- **Good at:** Was a widely cited open biomedical baseline in 2024.
- **Weak at:** Aged base (Llama 3), no updates since early 2025, Llama-licence restrictions.
- **Research note (no link, unverified):** Now cited mostly as history.
- **Links:** [Hugging Face](https://huggingface.co/aaditya/Llama3-OpenBioLLM-8B)
- **Family** (as declared on Hugging Face): fine-tuned from [meta-llama/Meta-Llama-3-8B](https://huggingface.co/meta-llama/Meta-Llama-3-8B)
- **Popularity:** 255 Hugging Face likes · 1,963 recent downloads · licence on record: llama3

## Where to watch

- huggingface.co/google (MedGemma, TxGemma)
- huggingface.co/OpenMed
- huggingface.co/qvac
- huggingface.co/FreedomIntelligence
- huggingface.co/lingshu-medical-mllm
- github.com/google-health/medgemma
- r/LocalLLaMA
- r/MedicalAI
- arxiv: MedGemma and MedPsy reports
