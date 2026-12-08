# GUI action and computer-use agent models (UI-TARS, Fara, Holo, UI-Venus, MAI-UI)

*Family: [Agents & safety](README.md) · 27 entries · maturity: moving-fast · researched 2026-12-02*

Vision-language models that look at a screenshot and output the next click, keystroke or scroll (or just the pixel coordinates of a named element) so an agent can drive a browser, desktop or phone.

**Uses:** Local browser automation (fill forms, book, shop) without sending screenshots to a cloud API; Grounding: turn 'click the Save button' into screen coordinates for a bigger planner model; Mobile and Android UI testing and automation; Research on computer-use agents and RL for GUIs

## State of play

This went from one-off research releases to a steady stream of open 2B to 9B agents in about a year: UI-TARS-1.5 (April 2025), Fara-7B (Oct 2025) then Fara1.5, Holo1.5 then Holo2 then Holo3.1, MAI-UI, UI-Venus 1.5 and 2, GUI-Owl 1.5. Almost all are fine-tunes of Qwen2.5-VL, Qwen3-VL or Qwen3.5 bases, so they run in llama.cpp, vLLM or MLX and community GGUFs appear within days. The split is between pure grounding models (give coordinates, need a planner) and full agents (plan and act); the newest families ship both. In practice people still struggle with the glue: image-count limits in servers, reasoning-parser settings that swallow tool calls, and agent harnesses that were written for one model's action format. Vendors recommend running these in a sandbox and none are reliable enough to leave unattended on a real desktop. Benchmark claims are vendor-reported and not comparable across families, so none are quoted here.

## What's still missing

Nothing under 16 GB is reliable for unattended general desktop use; best-in-class results still come from 27B-and-up or cloud models. Few open models are trained against prompt-injection through on-screen content, and tooling that pairs a small agent with a policy or monitor layer is still ad hoc.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [browser-use](#browser-use) | library | ? | ? | cpu | MIT | active |
| [EvoCUA-32B-20260105 (UD-Q4_K_XL)](#evocua-32b-20260105-ud-q4_k_xl) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Fara1.5 (4B and 9B)](#fara15-4b-and-9b) | neural-model | 3.5 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT | active |
| [Fara1.5-27B (Q4_K_M)](#fara15-27b-q4_k_m) | neural-model | 19 GB | 32 GB class | nvidia, apple, amd, cpu | MIT | active |
| [GUI-Actor (2B verifier, 3B and 7B)](#gui-actor-2b-verifier-3b-and-7b) | neural-model | 1.5 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT | maintained |
| [GUI-Owl 1.5 (2B, 4B, 8B, Instruct and Think)](#gui-owl-15-2b-4b-8b-instruct-and-think) | neural-model | 2 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT | active |
| [GUI-Owl-1.5-32B-Instruct (Q4, approx)](#gui-owl-15-32b-instruct-q4-approx) | neural-model | 21 GB | 32 GB class | nvidia, apple, amd, cpu | MIT | active |
| [Holo2-4B](#holo2-4b) | neural-model | 3.5 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | maintained |
| [Holo3.1 (0.8B, 4B, 9B)](#holo31-08b-4b-9b) | neural-model | 1.5 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [Holo4-27B (Q4_K_M)](#holo4-27b-q4_k_m) | neural-model | 18.5 GB | 32 GB class | nvidia, apple, amd, cpu | CC-BY-NC-4.0 | active |
| [Holo4-35B-A3B (Q4_K_M)](#holo4-35b-a3b-q4_k_m) | neural-model | 24 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [MAI-UI (2B and 8B)](#mai-ui-2b-and-8b) | neural-model | 2 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [OmniParser V2](#omniparser-v2) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | Hub repo MIT; GitHub repo CC-BY-4.0; check per-component licences | maintained |
| [OpenCUA-7B](#opencua-7b) | neural-model | 6 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT | maintained |
| [Phi-Ground](#phi-ground) | neural-model | 4 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT | maintained |
| [Sico-GUI-4B](#sico-gui-4b) | neural-model | 9 GB | ≤16 GB | nvidia, amd, apple | MIT | active |
| [UI-TARS-1.5-7B](#ui-tars-15-7b) | neural-model | 6 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | maintained |
| [UI-Venus 1.5 (2B, 8B) and UI-Venus-Ground/Navi 7B](#ui-venus-15-2b-8b-and-ui-venus-groundnavi-7b) | neural-model | 2.5 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | maintained |
| [UI-Venus-1.5-30B-A3B (Q4_K_M)](#ui-venus-15-30b-a3b-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [UI-Venus-2-9B](#ui-venus-2-9b) | neural-model | 7 GB | ≤16 GB | nvidia, amd, apple, cpu | Licence not shown in Hub metadata; check repo | active |
| [CogAgent-9B (20241220)](#cogagent-9b-20241220) | neural-model | 9 GB | ≤16 GB | nvidia, amd, cpu | Custom 'other' licence (check) | superseded |
| [Fara-7B](#fara-7b) | neural-model | 6 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT | superseded |
| [Holo1.5 (3B, 7B)](#holo15-3b-7b) | neural-model | 3 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 for 7B; 'other' (Qwen research licence) for 3B; 72B non-commercial | superseded |
| [ShowUI-2B](#showui-2b) | neural-model | 2 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT | stale |
| [UGround-V1 (2B, 7B)](#uground-v1-2b-7b) | neural-model | 2 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | stale |
| [UI-TARS Desktop](#ui-tars-desktop) | tool-app | ? | ? | nvidia, amd, apple, cpu | Apache-2.0 | stale |
| [UI-TARS-2B-SFT and UI-TARS-7B-DPO (first generation)](#ui-tars-2b-sft-and-ui-tars-7b-dpo-first-generation) | neural-model | 2.5 GB | ≤16 GB | nvidia, amd, apple, cpu, phone | Apache-2.0 | superseded |

## Entries

### browser-use

**library** · by browser-use · memory need unknown · runs on cpu · licence: MIT · released 2024-10 · active

- **What it does:** Python library that gives an LLM a browser (DOM plus screenshots) through Playwright so it can perform web tasks; works with local OpenAI-compatible servers.
- **Good at:** A harness for experimenting with Fara, Qwen-VL and similar models for web tasks.
- **Weak at:** Quality depends heavily on the model's tool-call reliability; very fast-moving API.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: One of the most-starred agent projects on GitHub (over 120k), but I did not read specific threads about local small models.
- **Links:** [Repo](https://github.com/browser-use/browser-use)
- **Popularity:** 122,625 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Give it a task and the model does it in a real browser by writing Python: one persistent REPL, the browser-harness helpers and raw Chrome DevTools Protocol (CDP).” [source](https://github.com/browser-use/browser-use)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Find an available slot, pick a date and time, handle the CAPTCHA, and book a driving test.” [source](https://github.com/browser-use/browser-use)
- **Discussions that name it:** [1](https://github.com/browser-use/browser-use/pull/6314)

### EvoCUA-32B-20260105 (UD-Q4_K_XL)

**neural-model** · by Meituan · 32B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Computer-use agent trained for desktop tasks.
- **Good at:** Open computer-use agent at 32B; UD-Q4_K_XL is 20.1 GB.
- **Weak at:** Community GGUF only; dense 32B is slow on Macs.
- **Links:** [Hugging Face](https://huggingface.co/spicyneuron/meituan-EvoCUA-32B-20260105-GGUF)
- **Family** (as declared on Hugging Face): quantized from [meituan/EvoCUA-32B-20260105](https://huggingface.co/meituan/EvoCUA-32B-20260105)
- **Popularity:** 1 Hugging Face likes · 95 recent downloads · licence on record: apache-2.0

### Fara1.5 (4B and 9B)

**neural-model** · by Microsoft Research · 4.5B and 9.4B (a 27B sibling also exists but does not fit 16 GB) params · needs about 3.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT · released 2026-05 · active

- **What it does:** Browser-only computer-use agents that read screenshots (no DOM) and emit tool calls such as click, type, scroll, visit URL and web search, SFT'd from Qwen3.5 on synthetic verified trajectories. Trained to stop and ask before payments, sign-ins, sending messages or other irreversible steps.
- **Good at:** End-to-end web tasks from a plain-text goal; long context (262K) for many screenshots; the 'ask before irreversible action' behaviour; GGUFs available through bartowski and others.
- **Weak at:** Web browsers only, not general desktop apps; the card says to use it with Microsoft's own harness (Fara CLI or Magentic-UI) rather than a generic loop; not for sensitive data or high-risk domains per Microsoft.
- **What people say:** A GitHub issue on the Fara repo reports that llama.cpp's default --reasoning-format puts the whole output, tool_call included, into reasoning_content and leaves content empty, so OpenAI-compatible clients break until you pass --reasoning-format none. Others report running the 27B GGUF through Atomic Chat without Ollama or LM Studio.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Fara1.5-9B) · [Repo](https://github.com/microsoft/fara) · [Paper](https://huggingface.co/papers/2606.20785) · [Home](https://github.com/microsoft/magentic-ui)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.5 small family (0.8B, 2B, 4B, 9B) and Qwen3-4B-Instruct-2507](../agents-safety/tool-function-calling-small-llms.md#qwen35-small-family-08b-2b-4b-9b-and-qwen3-4b-instruct-2507)
- **Discussion:** [1](https://github.com/microsoft/fara/issues/82) · [2](https://github.com/microsoft/fara/issues/86)
- **Popularity:** 6,262 GitHub stars · 61 Hugging Face likes · 6,596 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/microsoft/fara/pull/19) · [2](https://github.com/microsoft/fara/pull/40) · [3](https://github.com/microsoft/fara/issues/21)

### Fara1.5-27B (Q4_K_M)

**neural-model** · by Microsoft · 27B params · needs about 19 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: MIT · released 2026-07 · active

- **What it does:** Computer-use web agent that acts from screenshots.
- **Good at:** MIT licence, 17.5 GB Q4_K_M, Q5/Q6 also fit (20.5/23.2 GB).
- **Weak at:** Q8_0 is 28.7 GB, over the band.
- **Links:** [Hugging Face](https://huggingface.co/bartowski/Fara1.5-27B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [microsoft/Fara1.5-27B](https://huggingface.co/microsoft/Fara1.5-27B)
- **Popularity:** 12 Hugging Face likes · 7,676 recent downloads · licence on record: mit

### GUI-Actor (2B verifier, 3B and 7B)

**neural-model** · by Microsoft · 2B to 7B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT · released 2025-06 · maintained

- **What it does:** Grounding models that attend to the target region instead of writing coordinates as text, plus a small 2B verifier that checks candidate click points.
- **Good at:** Very small grounding verifier you can bolt onto another agent; MIT.
- **Weak at:** Grounding only, no planning; fewer GGUF builds.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Little discussion beyond the paper and Hub.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/GUI-Actor-3B-Qwen2.5-VL)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-VL-3B](../vision/video-question-answering-small-video-llms.md#qwen25-vl-3b)
- **Popularity:** 12 Hugging Face likes · 908 recent downloads · licence on record: mit

### GUI-Owl 1.5 (2B, 4B, 8B, Instruct and Think)

**neural-model** · by mPLUG · 2.1B to 8.8B (32B also exists) params · needs about 2 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT · released 2026-02 · active

- **What it does:** Open GUI-agent family with Instruct and Think variants; the 8B Instruct is the most downloaded GUI agent on the Hub after UI-TARS-1.5.
- **Good at:** MIT licence; many sizes; GGUFs from mradermacher.
- **Weak at:** Limited public write-ups of failure modes; Think variants spend many tokens.
- **Research note (no link, unverified):** The download count (about 190k for the 8B) shows it is widely pulled, but I found no practitioner threads.
- **Links:** [Hugging Face](https://huggingface.co/mPLUG/GUI-Owl-1.5-8B-Instruct)
- **Popularity:** 13 Hugging Face likes · 193,201 recent downloads · licence on record: mit

### GUI-Owl-1.5-32B-Instruct (Q4, approx)

**neural-model** · by Alibaba mPLUG · 32B params · needs about 21 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: MIT · released 2026-02 · active

- **What it does:** GUI agent model; Q4 size is an estimate for a 32B (no GGUF listing checked; bf16 weights are 66.7 GB).
- **Good at:** Open weights, MIT.
- **Weak at:** Needs quantizing yourself unless a community GGUF is found.
- **Links:** [Hugging Face](https://huggingface.co/mPLUG/GUI-Owl-1.5-32B-Instruct)
- **Popularity:** 10 Hugging Face likes · 14,069 recent downloads · licence on record: mit

### Holo2-4B

**neural-model** · by H Company · 4.4B (Holo2 also has 8B, 30B-A3B, 235B-A22B) params · needs about 3.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2025-11 · maintained

- **What it does:** Navigation and computer-use VLM built on Qwen3-VL-4B-Thinking, successor to Holo1.5 for localisation and screen understanding.
- **Good at:** Small and permissively licensed; a good grounding backbone for a pipeline with a separate planner.
- **Weak at:** Superseded by Holo3.1 in H Company's own line-up; thinking-style output costs tokens.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Downloads are healthy for a niche model; no substantive forum threads found.
- **Links:** [Hugging Face](https://huggingface.co/Hcompany/Holo2-4B) · [Home](https://lp.hcompany.ai/blog/holo2)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-VL-4B-Thinking](https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking)
- **Popularity:** 27 Hugging Face likes · 29,354 recent downloads · licence on record: apache-2.0

### Holo3.1 (0.8B, 4B, 9B)

**neural-model** · by H Company · 0.8B to 9B (a 35B-A3B MoE exists but does not fit 16 GB) params · needs about 1.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** Qwen3.5-based vision-language agents for web, desktop and mobile with native function-calling so they plug into agent frameworks; H Company also publishes quantized checkpoints for local deployment.
- **Good at:** A genuinely tiny 0.8B variant for on-device grounding; Apache licence; one family covers planning, grounding and UI question answering.
- **Weak at:** Small sizes will miss on dense or unusual UIs; the model card's own numbers are vendor-reported; little independent field testing yet.
- **Research note (no link, unverified):** The 35B-A3B GGUF has by far the most downloads in the family, so most local interest is in the MoE; I found no forum thread on the small sizes.
- **Links:** [Hugging Face](https://huggingface.co/Hcompany/Holo-3.1-0.8B) · [Home](https://hub.hcompany.ai/quickstart)
- **Family** (as declared on Hugging Face): fine-tuned from [Same-family small draft models (Qwen3-0.6B for Qwen3, Qwen3.5-0.8B for Qwen3.5, Llama-3.2-1B for Llama-3.1-8B)](../agents-safety/speculative-decoding-drafters.md#same-family-small-draft-models-qwen3-06b-for-qwen3-qwen35-08b-for-qwen35-llama-32-1b-for-llama-31-8b)
- **Popularity:** 30 Hugging Face likes · 14,799 recent downloads · licence on record: apache-2.0

### Holo4-27B (Q4_K_M)

**neural-model** · by H Company · 27B params · needs about 18.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: CC-BY-NC-4.0 · released 2026-09 · active

- **What it does:** Dense 27B sibling of Holo4 for GUI actions; q4_k_m GGUF is 16.9 GB plus 0.9 GB vision projector.
- **Good at:** Smaller footprint than the 35B-A3B; fits 24 GB GPU.
- **Weak at:** Non-commercial licence; dense so slower than the A3B on unified memory.
- **Links:** [Hugging Face](https://huggingface.co/Hcompany/Holo4-27B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Hcompany/Holo4-27B](https://huggingface.co/Hcompany/Holo4-27B)
- **Popularity:** 40 Hugging Face likes · 10,468 recent downloads · licence on record: cc-by-nc-4.0

### Holo4-35B-A3B (Q4_K_M)

**neural-model** · by H Company · 35B MoE (3B active) params · needs about 24 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** Screen-grounded computer-use model: reads screenshots and emits click/type actions.
- **Good at:** Local GUI grounding and navigation with fast MoE decoding; permissive licence.
- **Weak at:** Q4_K_M file is 22.3 GB so little room for long screenshot context on 32 GB.
- **Links:** [Hugging Face](https://huggingface.co/bartowski/Hcompany_Holo4-35B-A3B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Hcompany/Holo4-35B-A3B](https://huggingface.co/Hcompany/Holo4-35B-A3B)
- **Popularity:** 2 Hugging Face likes · 38,095 recent downloads · licence on record: apache-2.0

### MAI-UI (2B and 8B)

**neural-model** · by Tongyi-MAI (Alibaba) · 2.1B and 8.8B (32B and 235B-A22B exist but are too large) params · needs about 2 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** Foundation GUI agent family for grounding and mobile navigation, with a small end-device pair that can run on a phone-class budget in quantized form.
- **Good at:** Mobile (Android) navigation; good small sizes with Apache licence; GGUFs exist.
- **Weak at:** Mobile-first; desktop coverage less proven; all headline numbers are self-reported.
- **What people say:** Users ask for GGUF or Ollama builds, since the quick start assumes vLLM, and for an FP8 quantized release. One user reports poor results reproducing the 8B model's Android World performance with the provided prompt script.
- **Links:** [Hugging Face](https://huggingface.co/Tongyi-MAI/MAI-UI-8B) · [Repo](https://github.com/Tongyi-MAI/MAI-UI) · [Paper](https://arxiv.org/pdf/2512.22047v1)
- **Discussion:** [1](https://github.com/Tongyi-MAI/MAI-UI/issues/7) · [2](https://github.com/Tongyi-MAI/MAI-UI/issues/2) · [3](https://github.com/Tongyi-MAI/MAI-UI/issues/37)
- **Popularity:** 2,439 GitHub stars · 194 Hugging Face likes · 17,095 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/Tongyi-MAI/MAI-UI/issues/12)

### OmniParser V2

**neural-model** · by Microsoft · small detector plus caption model (Florence-2 class) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Hub repo MIT; GitHub repo CC-BY-4.0; check per-component licences · released 2025-02 · maintained

- **What it does:** A screen parser rather than an agent: an icon/region detector plus a captioner that turns a screenshot into a list of labelled clickable elements for a text-only LLM to choose from.
- **Good at:** Lets a plain text LLM drive a GUI; light enough for CPU or small GPUs; very popular (over 1,000 Hub likes).
- **Weak at:** Adds latency and an extra pipeline stage; element labels can be wrong on unusual UIs.
- **What people say:** Setup reports are common: users hit a 'Windows host is not responding' validation error, a stuck omnibox VM, and a Florence-2 startup failure on Windows. A pull request fixes PaddleOCR 2.9+ argument breakage and pins Transformers for Florence-2.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/OmniParser-v2.0) · [Repo](https://github.com/microsoft/OmniParser)
- **Discussion:** [1](https://github.com/microsoft/OmniParser/issues/156) · [2](https://github.com/microsoft/OmniParser/issues/258) · [3](https://github.com/microsoft/OmniParser/pull/349)
- **Popularity:** 25,666 GitHub stars · 1,358 Hugging Face likes · 3,791 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “OmniParser is a general screen parsing tool, which interprets/converts UI screenshot to structured format, to improve existing LLM based UI agent.” “OmniParser is designed to be able to convert unstructured screenshot image into structured list of elements including interactable regions location and captions of icons on its potential functionality.” [source](https://huggingface.co/microsoft/OmniParser-v2.0)
- **When to use it, from the project's page** (picked by a model, not rewritten): “OmniParser is intended to be used on various screenshots, which includes both PC and Phone, and also on various applications.” [source](https://huggingface.co/microsoft/OmniParser-v2.0)
- **Discussions that name it:** [1](https://github.com/microsoft/OmniParser/issues/155) · [2](https://github.com/microsoft/OmniParser/issues/146)

### OpenCUA-7B

**neural-model** · by XLANG Lab (HKU) · 7B (8.3B with vision tower) params · needs about 6 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT · released 2025-07 · maintained

- **What it does:** Open computer-use foundation model trained on the AgentNet human-demonstration dataset, with its own data-collection tool; 32B and 72B siblings exist.
- **Good at:** Cross-OS desktop tasks; fully open data and training recipe.
- **Weak at:** Older than the 2026 families; slower community tooling than UI-TARS.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Mostly discussed in papers and as an open-recipe reference.
- **Links:** [Hugging Face](https://huggingface.co/xlangai/OpenCUA-7B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-VL 3B / 7B](../vision/small-vision-language-models-image-chat.md#qwen25-vl-3b--7b)
- **Popularity:** 34 Hugging Face likes · 10,598 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenCUA models (OpenCUA-7B, OpenCUA-32B, and OpenCUA-72B) are end-to-end computer-use foundation models that can produce executable actions in the computer environments with great planning and grounding capabilities.” [source](https://huggingface.co/xlangai/OpenCUA-7B)

### Phi-Ground

**neural-model** · by Microsoft · about 4B (Phi-3.5-vision base) params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT · released 2025-08 · maintained

- **What it does:** Family of GUI grounding models intended to be paired with a separate planner; Phi-Ground-Any is a later variant.
- **Good at:** Pairing a planner LLM with a small grounder.
- **Weak at:** Grounding only; needs the Microsoft inference recipe.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Little public discussion.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Phi-Ground)
- **Family** (as declared on Hugging Face): fine-tuned from [Phi-3.5-vision](../vision/small-vision-language-models-image-chat.md#phi-35-vision)
- **Popularity:** 21 Hugging Face likes · 2,104 recent downloads · licence on record: mit

### Sico-GUI-4B

**neural-model** · by Microsoft Sico · 4.5B params · needs about 9 GB of memory (estimate) · runs on nvidia, amd, apple · licence: MIT · released 2026-12-04 · active

- **What it does:** Multimodal Android GUI agent. Reads phone screenshots plus a task and emits structured actions such as tap, type, scroll, navigate and answer, with a short reasoning block. Fine-tuned from Qwen3.5-4B over seven rounds of data-model co-evolution.
- **Good at:** Multi-step Android phone tasks driven by screenshots, with a structured action output and a long context window.
- **Weak at:** Needs a specific system prompt and a harness to run end-to-end on a device. Its published score on the AndroidWorld benchmark is well below the larger 9B sibling, and it is not built for general image chat.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Sico-GUI-4B)

### UI-TARS-1.5-7B

**neural-model** · by ByteDance Seed · 7B (8.3B with vision tower) params · needs about 6 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** Qwen2.5-VL-based native GUI agent that sees screenshots and emits thought plus action text (click(start_box=...), type, scroll). The most downloaded open GUI agent, with GGUF and MLX conversions.
- **Good at:** Broad desktop, web and game UIs; huge ecosystem of quantizations and wrappers; clear action grammar.
- **Weak at:** Needs the UI-TARS action parser and prompt format; multi-image history trips servers with image limits; the 2B and older 7B SFT/DPO releases are weaker.
- **What people say:** Users of UI-TARS Desktop report the vLLM route failing with 400 errors and 'At most 1 image(s) may be provided in one request' when history screenshots are sent, and some say the model reports typing but nothing is typed.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance-Seed/UI-TARS-1.5-7B) · [Repo](https://github.com/bytedance/UI-TARS-desktop)
- **Discussion:** [1](https://github.com/bytedance/UI-TARS-desktop/issues/92)
- **Popularity:** 39,596 GitHub stars · 626 Hugging Face likes · 228,360 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43773042)

### UI-Venus 1.5 (2B, 8B) and UI-Venus-Ground/Navi 7B

**neural-model** · by inclusionAI (Ant Group) · 2.4B and 8.8B (30B-A3B also exists); older 7B and 72B params · needs about 2.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2026-02 · maintained

- **What it does:** Unified end-to-end GUI agent built by merging grounding, web and mobile specialists; the older UI-Venus 1.0 Ground/Navi models used GRPO reinforcement learning on Qwen2.5-VL.
- **Good at:** Strong small dense sizes with Apache licence; good grounding specialisation.
- **Weak at:** Superseded by UI-Venus-2 for the largest sizes; 1.0 models are older.
- **What people say:** Users report that the UI-Venus Navi-7B produces less stable action formatting than the 72B version, and that offline AndroidControl scores fall short of the paper. One asks whether the action space covers desktop actions such as double-click and hotkeys, since it looks mobile-focused.
- **Links:** [Hugging Face](https://huggingface.co/inclusionAI/UI-Venus-1.5-8B) · [Repo](https://github.com/inclusionAI/UI-Venus) · [Paper](https://arxiv.org/html/2602.09082)
- **Discussion:** [1](https://github.com/inclusionAI/UI-Venus/issues/17) · [2](https://github.com/inclusionAI/UI-Venus/issues/9) · [3](https://github.com/inclusionAI/UI-Venus/issues/3)
- **Popularity:** 1,082 GitHub stars · 29 Hugging Face likes · 1,308 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “UI-Venus 1.5 is a unified, end-to-end GUI Agent designed for robust real-world applications.” [source](https://huggingface.co/inclusionAI/UI-Venus-1.5-8B)

### UI-Venus-1.5-30B-A3B (Q4_K_M)

**neural-model** · by inclusionAI · 30B MoE (3B active) params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** GUI grounding and navigation MoE model.
- **Good at:** Q4_K_M 18.6 GB, fast MoE decoding.
- **Weak at:** Community GGUF (mradermacher), not first party.
- **Links:** [Hugging Face](https://huggingface.co/mradermacher/UI-Venus-1.5-30B-A3B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [inclusionAI/UI-Venus-1.5-30B-A3B](https://huggingface.co/inclusionAI/UI-Venus-1.5-30B-A3B)
- **Popularity:** 1,558 recent downloads · licence on record: apache-2.0

### UI-Venus-2-9B

**neural-model** · by inclusionAI (Ant Group) · 9B (from Qwen3.5-9B) params · needs about 7 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Licence not shown in Hub metadata; check repo · released 2026-08 · active

- **What it does:** General foundation GUI agent for mobile, web and desktop with a closed observe-reason-act loop, trained on a large pool of mobile apps and web domains. The card reports lower attack success on harmful-action tests than its Qwen3.5-9B base.
- **Good at:** One model across phone, browser and desktop; a bartowski GGUF exists; explicit safety evaluation on risky actions.
- **Weak at:** Card says the serving recipe was not canary-validated and to pin a vLLM version; licence not stated in metadata.
- **What people say:** Users report that the UI-Venus Navi-7B produces less stable action formatting than the 72B version, and that offline AndroidControl scores fall short of the paper. One asks whether the action space covers desktop actions such as double-click and hotkeys, since it looks mobile-focused.
- **Links:** [Hugging Face](https://huggingface.co/inclusionAI/UI-Venus-2-9B) · [Repo](https://github.com/inclusionAI/UI-Venus) · [Paper](https://arxiv.org/abs/2609.00028)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.5 small family (0.8B, 2B, 4B, 9B) and Qwen3-4B-Instruct-2507](../agents-safety/tool-function-calling-small-llms.md#qwen35-small-family-08b-2b-4b-9b-and-qwen3-4b-instruct-2507)
- **Discussion:** [1](https://github.com/inclusionAI/UI-Venus/issues/17) · [2](https://github.com/inclusionAI/UI-Venus/issues/9) · [3](https://github.com/inclusionAI/UI-Venus/issues/3)
- **Popularity:** 1,082 GitHub stars · 50 Hugging Face likes · 6,772 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “UI-Venus-2 is a general-purpose foundation GUI agent designed to operate across mobile applications, web platforms, and desktop operating systems through a unified closed-loop reasoning–action framework: the agent observes the current interface, reasons about the task state, executes an action, and incorporates environmental feedback into its next decision.” [source](https://huggingface.co/inclusionAI/UI-Venus-2-9B)

### CogAgent-9B (20241220)

**neural-model** · by Zhipu AI (zai-org) · 9B language plus vision (13.9B total) params · needs about 9 GB of memory (estimate) · runs on nvidia, amd, cpu · licence: Custom 'other' licence (check) · released 2024-12 · superseded

- **What it does:** Earlier GLM-4V-based GUI agent that outputs actions and grounded coordinates.
- **Good at:** Historical reference point.
- **Weak at:** Bigger and weaker than the 2025-26 families.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Seen mainly in older comparison tables.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/cogagent-9b-20241220)
- **Family** (as declared on Hugging Face): fine-tuned from [zai-org/glm-4v-9b](https://huggingface.co/zai-org/glm-4v-9b)
- **Popularity:** 55 Hugging Face likes · 502 recent downloads · licence on record: other

### Fara-7B

**neural-model** · by Microsoft Research · 7B (8.3B with vision tower) params · needs about 6 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT · released 2025-10 · superseded

- **What it does:** Microsoft's first small computer-use model: Qwen2.5-VL-7B trained on about 145K synthetic web trajectories, predicting coordinate-grounded actions from screenshots alone.
- **Good at:** Short action sequences (Microsoft says it finishes tasks in far fewer steps than UI-TARS-1.5-7B); GGUF builds exist for LM Studio and Ollama.
- **Weak at:** Replaced by Fara1.5; web tasks only; Microsoft itself says it is not production-ready and should be sandboxed.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Coverage on release stressed that the licence allows commercial use but that the model is a research preview. The Hub has community GGUFs and 'uncensored' re-tunes, which shows local interest.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Fara-7B) · [Repo](https://github.com/microsoft/fara) · [Paper](https://arxiv.org/abs/2511.19663) · [Home](https://www.microsoft.com/en-us/research/blog/fara-7b-an-efficient-agentic-model-for-computer-use/)
- **Popularity:** 6,262 GitHub stars · 615 Hugging Face likes · 4,613 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “Fara is a 7B Computer Use Agent (CUA) model specialized for taking actions on the web to accomplish high-level user tasks.” “Beyond understanding webpage layout and basic action mechanics, it plans and executes high-level goals like booking restaurants, applying for jobs, planning trips, and buying shopping lists.” [source](https://huggingface.co/microsoft/Fara-7B)

### Holo1.5 (3B, 7B)

**neural-model** · by H Company · 3.8B and 8.3B (72B variant is research-only) params · needs about 3 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 for 7B; 'other' (Qwen research licence) for 3B; 72B non-commercial · released 2025-09 · superseded

- **What it does:** Qwen2.5-VL-based models focused on UI element localisation and UI question answering for web, desktop and mobile.
- **Good at:** Pure grounding: screenshot plus element description to click coordinates.
- **Weak at:** Licence differs by size, so check each checkpoint (sources conflicted on the 7B until the card was read); superseded by Holo2 and Holo3.1.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Press coverage and the Hub card disagree about licences, which is the main practical warning.
- **Links:** [Hugging Face](https://huggingface.co/Hcompany/Holo1.5-7B) · [Paper](https://arxiv.org/pdf/2506.02865v1) · [Home](https://lp.hcompany.ai/blog/holo-1-5)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-VL 3B / 7B](../vision/small-vision-language-models-image-chat.md#qwen25-vl-3b--7b)
- **Popularity:** 95 Hugging Face likes · 614 recent downloads · licence on record: apache-2.0

### ShowUI-2B

**neural-model** · by Show Lab (NUS) · 2B params · needs about 2 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT · released 2024-11 · stale

- **What it does:** Early vision-language-action model for GUI that cuts screenshot tokens by skipping redundant patches; Qwen2-VL-2B base.
- **Good at:** Light enough for small GPUs; widely cited.
- **Weak at:** Older base model; newer 2B agents beat it.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Still has the highest like count of the small research GUI models (about 280), a sign of how many people tried it.
- **Links:** [Hugging Face](https://huggingface.co/showlab/ShowUI-2B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2-VL-2B-Instruct](https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct)
- **Popularity:** 284 Hugging Face likes · 2,206 recent downloads · licence on record: mit

### UGround-V1 (2B, 7B)

**neural-model** · by OSU NLP Group · 2.2B and 7B (72B exists) params · needs about 2 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2025-01 · stale

- **What it does:** Universal visual grounding for GUI agents, trained on a large synthetic set; built for the 'SeeAct-V' style where a planner LLM names an element and UGround finds it.
- **Good at:** Planner plus grounder designs; GGUFs exist.
- **Weak at:** Grounding only; superseded in accuracy by 2025-26 releases.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Mostly used as a baseline.
- **Links:** [Hugging Face](https://huggingface.co/osunlp/UGround-V1-2B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2-VL-2B](https://huggingface.co/Qwen/Qwen2-VL-2B)
- **Popularity:** 11 Hugging Face likes · 1,350 recent downloads · licence on record: apache-2.0

### UI-TARS Desktop

**tool-app** · by ByteDance · n/a (wrapper around UI-TARS models) params · memory need unknown · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2025-01 · stale

- **What it does:** Electron app that connects a UI-TARS model endpoint (local vLLM or a cloud endpoint) to your screen to run computer-use tasks. The GitHub repo is now archived.
- **Good at:** Easiest way to try UI-TARS on a real desktop; large user base (about 40k stars).
- **Weak at:** Archived; local-model setup is the common pain point; runs real mouse and keyboard, so it needs supervision.
- **What people say:** The most-discussed local issue is getting a locally served model to work at all (vLLM 400 errors).
- **Links:** [Repo](https://github.com/bytedance/UI-TARS-desktop)
- **Discussion:** [1](https://github.com/bytedance/UI-TARS-desktop/issues/92)
- **Popularity:** 39,596 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “UI-TARS Desktop is a desktop application that provides a native GUI Agent based on the UI-TARS model.” [source](https://github.com/bytedance/UI-TARS-desktop)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42806517) · [2](https://github.com/bytedance/UI-TARS-desktop/issues/268)

### UI-TARS-2B-SFT and UI-TARS-7B-DPO (first generation)

**neural-model** · by ByteDance · 2B and 7B params · needs about 2.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu, phone · licence: Apache-2.0 · released 2025-01 · superseded

- **What it does:** The January 2025 UI-TARS release: Qwen2-VL-based GUI agents in 2B, 7B and 72B sizes; the 2B is the smallest well-known GUI agent with GGUFs.
- **Good at:** Fits small GPUs and even CPUs for experiments.
- **Weak at:** Weaker than 1.5; superseded by UI-TARS-1.5 and by newer 2B to 4B models from Holo, MAI-UI and UI-Venus.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Mostly seen as a baseline in later papers; community GGUFs by bartowski and others keep it in use for tinkering.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance-Seed/UI-TARS-2B-SFT)
- **Popularity:** 41 Hugging Face likes · 2,765 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “UI-TARS is a next-generation native GUI agent model designed to interact seamlessly with graphical user interfaces (GUIs) using human-like perception, reasoning, and action capabilities.” “Unlike traditional modular frameworks, UI-TARS integrates all key components—perception, reasoning, grounding, and memory—within a single vision-language model (VLM), enabling end-to-end task automation without predefined workflows or manual rules.” [source](https://huggingface.co/ByteDance-Seed/UI-TARS-2B-SFT)

## Where to watch

- Hugging Face orgs: microsoft, Hcompany, inclusionAI, Tongyi-MAI, ByteDance-Seed, mPLUG, xlangai
- r/LocalLLaMA
- github.com/microsoft/fara and microsoft/magentic-ui issues
- OSWorld and ScreenSpot benchmark pages
- mradermacher, bartowski and Mungert for GGUF conversions
- OpenCUA-32B (xlangai) as another 32B GUI agent
