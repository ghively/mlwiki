# NVR / camera AI descriptions

*Family: [How people use them (app-level categories)](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-02*

Uses a local vision-language model (and an embedding model) to describe what a security camera saw, write review summaries and make footage searchable by text.

**Uses:** Frigate object and review descriptions; Home Assistant camera notifications; Searching past events by description; False-alarm verification of detections

## State of play

Frigate 0.18 has a GenAI layer with roles for descriptions, chat and embeddings, working with Ollama, llama.cpp or any OpenAI-compatible server, and produces object descriptions, structured review descriptions with a threat score, and review summaries. Its docs recommend qwen3-vl for small objects, Qwen 3.6/3.8 and Gemma 4 for situational understanding, and say CPU inference is not recommended. Frigate's separate Semantic Search uses Jina CLIP embeddings locally. LLM Vision brings the same idea to Home Assistant from Frigate events or camera snapshots. Practitioners discover that tiny models can invent people in empty frames, that review requests can overflow the configured Ollama context, and that a separate yes/no verification step on cropped detections works better than free description. Frigate docs currently recommend qwen3-vl, qwen3.6/3.8 and gemma4 for descriptions, warn that CPU inference is impractical, and note that smaller models may fail the structured output review descriptions need; qwen3-vl is better at small objects while gemma4 can be vague about actions.

## What's still missing

No open tiny model is trained for security-camera scenes with a false-alarm yes/no output; current VLMs hallucinate people in empty frames, so users stack a detector plus a separate verification prompt.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [embeddinggemma and Qwen3-VL-Embedding (Frigate semantic search)](#embeddinggemma-and-qwen3-vl-embedding-frigate-semantic-search) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple | Gemma terms (gated) for embeddinggemma; Apache-2.0 expected for Qwen embeddings (not verified) | active |
| [Frigate GenAI (object and review descriptions)](#frigate-genai-object-and-review-descriptions) | tool-app | 6 GB | ≤16 GB | nvidia, apple, amd, cpu | MIT (Frigate code; the Frigate name and logo are trademarks) | active |
| [Frigate license plate recognition (YOLOv9 plate detector + PaddleOCR)](#frigate-license-plate-recognition-yolov9-plate-detector--paddleocr) | tool-app | 1 GB | ≤16 GB | cpu, nvidia | Frigate MIT; PaddleOCR Apache-2.0 | active |
| [Frigate object detectors (YOLOv9, YOLO-NAS, YOLOv6n, SSD MobileNet)](#frigate-object-detectors-yolov9-yolo-nas-yolov6n-ssd-mobilenet) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, amd, npu | Frigate MIT; model licences vary per upstream (YOLOv9 is GPL-3.0 upstream, YOLO-NAS has restricted weights; check each) | active |
| [Frigate Semantic Search (Jina CLIP)](#frigate-semantic-search-jina-clip) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Frigate MIT; Jina model terms per upstream (not checked) | active |
| [Gemma 4 E4B and 12B](#gemma-4-e4b-and-12b) | neural-model | 3.5 GB | ≤16 GB | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [LLM Vision (Home Assistant)](#llm-vision-home-assistant) | tool-app | 4 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [MiniCPM-V 4.7 1B](#minicpm-v-47-1b) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple, amd, npu | Apache-2.0 | active |
| [Qwen3-VL 4B Instruct](#qwen3-vl-4b-instruct) | neural-model | 3 GB | ≤16 GB | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3.5 9B (for Frigate GenAI)](#qwen35-9b-for-frigate-genai) | neural-model | 6 GB | ≤16 GB | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Scrypted](#scrypted) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, apple | see repository LICENSE (not named on the page read) | active |
| [SmolVLM2 (256M, 500M, 2.2B)](#smolvlm2-256m-500m-22b) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | Apache-2.0 | active |
| [Viseron](#viseron) | tool-app | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [Moondream 2](#moondream-2) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | superseded |

## Entries

### embeddinggemma and Qwen3-VL-Embedding (Frigate semantic search)

**neural-model** · by Google / Alibaba · 0.3B (embeddinggemma) params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Gemma terms (gated) for embeddinggemma; Apache-2.0 expected for Qwen embeddings (not verified) · released 2025-07 · active

- **What it does:** Frigate docs name embeddinggemma-2 and qwen3-vl-embedding for the embeddings role; using a chat model there returns vectors but poor matches with no error.
- **Good at:** Small multilingual embeddings for text search over event descriptions.
- **Weak at:** Wrong model type silently degrades search.
- **What people say:** Users report weaker retrieval than bge-base, including on long chunks, where one thread says it favours shorter passages that resemble the query, and on Korean retrieval tasks. One thread reports that similarity scores differ from the demo values, and another asks why the head has two linear layers with an identity activation. Users ask for ONNX and PyTorch weights, and a community ONNX build is pointed to.
- **Links:** [Hugging Face](https://huggingface.co/google/embeddinggemma-300m) · [Home](https://docs.frigate.video/configuration/genai/genai_config)
- **Family** (as declared on Hugging Face): others here built on it: [Sony Interactive grooming-risk-classifier](../agents-safety/child-safety-grooming-and-personal-information-detection-roblox-pii-cl.md#sony-interactive-grooming-risk-classifier)
- **Discussion:** [1](https://huggingface.co/google/embeddinggemma-300m/discussions/8) · [2](https://huggingface.co/google/embeddinggemma-300m/discussions/3) · [3](https://huggingface.co/google/embeddinggemma-300m/discussions/13) · [4](https://huggingface.co/google/embeddinggemma-300m/discussions/25)
- **Popularity:** 2,110 Hugging Face likes · 854,433 recent downloads · licence on record: gemma

### Frigate GenAI (object and review descriptions)

**tool-app** · by Frigate / Blake Blackshear · n/a (choose a model) params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: MIT (Frigate code; the Frigate name and logo are trademarks) · released 2025 · active

- **What it does:** Optional feature that sends tracked-object thumbnails or review frames to a vision model for captions, JSON review descriptions with a threat-level score, and summary reports, using Ollama, llama.cpp or an OpenAI-compatible server.
- **Good at:** Local-first, role-split providers, custom prompts using label, sub-label and camera.
- **Weak at:** Docs say CPU inference is too slow; Ollama needs OLLAMA_NUM_PARALLEL=1 and the model pulled in advance; open issues include review frame budget exceeding num_ctx, descriptions silently stopping after long uptime, too many images to Review GenAI, and timeouts.
- **What people say:** A maintainer told a user asking for a local model that Qwen3.5 9B or Qwen3-VL are the best options and that Gemma is not quite as good at actions over time; the llama.cpp provider is preferred when context limits bite.
- **Links:** [Repo](https://github.com/blakeblackshear/frigate) · [Home](https://docs.frigate.video/configuration/genai/genai_config)
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/discussions/23779) · [2](https://github.com/blakeblackshear/frigate/discussions/23432) · [3](https://github.com/blakeblackshear/frigate/discussions?discussions_q=genai+ollama+model)
- **Popularity:** 38,170 GitHub stars · licence on record: MIT

### Frigate license plate recognition (YOLOv9 plate detector + PaddleOCR)

**tool-app** · by community (Frigate) · small params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Frigate MIT; PaddleOCR Apache-2.0 · released 2025 · active

- **What it does:** Optional Frigate feature that detects plates with a light YOLOv9 model and reads them with PaddleOCR small or large; needs 4 GB RAM and AVX2; no LLM involved.
- **Good at:** Runs fully local on CPU; dedicated LPR camera mode.
- **Weak at:** Plates must be human-readable; overlays can be misread; dedicated mode bypasses zones and masks.
- **What people say:** Frigate is praised as a local NVR that can run license plate recognition on ordinary hardware without cloud services. One user found Frigate's built-in person detection on a TPU more than adequate and got little from extra face-recognition add-ons.
- **Links:** [Home](https://docs.frigate.video/configuration/license_plate_recognition)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48589756) · [2](https://news.ycombinator.com/item?id=44799308)

### Frigate object detectors (YOLOv9, YOLO-NAS, YOLOv6n, SSD MobileNet)

**tool-app** · by community (Frigate) · 2-60M depending on size params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, npu · licence: Frigate MIT; model licences vary per upstream (YOLOv9 is GPL-3.0 upstream, YOLO-NAS has restricted weights; check each) · released 2024 · active

- **What it does:** Frigate runs one detector at a time: YOLOv9 (sizes t to e, s at 320 suggested) on OpenVINO, ONNX, ROCm, Apple silicon, XDNA2 and Rockchip; YOLOv6n on Hailo; YOLO-NAS on MemryX; SSD MobileNet on Synaptics; MobileNet v2 or Mobiledet on CPU and Coral.
- **Good at:** Real-time person, car and animal detection on cheap accelerators; the GenAI layer only describes what these find.
- **Weak at:** Detector choice is tied to hardware; CPU detection is flagged for testing only.
- **What people say:** Users praise the lightweight detectors combined with Home Assistant automations and notifications. Running detection on plain CPU was reported as heavy, and one user moved from Docker on a Mac Mini to get Apple Silicon acceleration.
- **Links:** [Home](https://docs.frigate.video/configuration/object_detectors)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49063337) · [2](https://news.ycombinator.com/item?id=49984624) · [3](https://news.ycombinator.com/item?id=48357319)

### Frigate Semantic Search (Jina CLIP)

**neural-model** · by Frigate with Jina AI models · Jina CLIP v1 small (quantized) and large; v2 supports 89 languages params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Frigate MIT; Jina model terms per upstream (not checked) · released 2024 · active

- **What it does:** Local image and text embeddings so you can search events by text or by image; v1 is English only and recommended for most users, v2 is multilingual but needs a lot more RAM and a discrete GPU; a GenAI provider can supply embeddings instead.
- **Good at:** Search past events by free text, descriptions embedded with the v1 text model.
- **Weak at:** Needs 8 GB RAM and AVX/AVX2 minimum, 16 GB plus a GPU recommended; switching models requires reindexing.
- **Research note (no link, unverified):** The docs say v2 is only about 3 percent better than v1, so v1 stays the default for English speakers.
- **Links:** [Home](https://docs.frigate.video/configuration/semantic_search)

### Gemma 4 E4B and 12B

**neural-model** · by Google · E4B (about 4B effective) and 12B; QAT q4_0 GGUF builds params · needs about 3.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026 · active

- **What it does:** Multimodal Gemma 4 models recommended in Frigate's docs for situational understanding, with QAT 4-bit builds that fit small GPUs.
- **Good at:** General scene understanding at small sizes.
- **Weak at:** Frigate docs say wording can be vague and a maintainer said Gemma is not as good at analysing actions over time in video.
- **What people say:** Suggested as the 12B QAT option for similar VRAM, with the caveat about actions over time.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-4-E4B-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-4-E4B](https://huggingface.co/google/gemma-4-E4B); others here built on it: [OpenVINO model hub on Hugging Face (LLMs, Whisper, Kokoro, rerankers as -ov repos)](../ecosystems-hubs-catalogs/intel-geti-and-openvino-open-model-zoo.md#openvino-model-hub-on-hugging-face-llms-whisper-kokoro-rerankers-as--ov-repos), [Gemma-4-E4B Godot (bekoozkan)](../mid-size-single-job-llms/engine-verified-language-coders.md#gemma-4-e4b-godot-bekoozkan), [HeliosLM HDL E4B](../mid-size-single-job-llms/hardware-description-verilog-rtl-coders.md#helioslm-hdl-e4b)
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/discussions/23779)
- **Popularity:** 1,984 Hugging Face likes · 3,782,915 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Featuring both Dense and Mixture-of-Experts (MoE) architectures, Gemma 4 is well-suited for tasks like text generation, coding, and reasoning.” “They are well-suited for reasoning, agentic workflows, coding, and multimodal understanding.” [source](https://huggingface.co/google/gemma-4-E4B-it)

### LLM Vision (Home Assistant)

**tool-app** · by community (valentinfrlch) · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024 · active

- **What it does:** Home Assistant integration that analyses images, videos, live camera feeds and Frigate events with Ollama, Open WebUI or LocalAI (or cloud APIs), keeps a timeline and memory of people, pets and objects, and ships notification blueprints.
- **Good at:** Easy hook for AI summaries in HA notifications.
- **Weak at:** Issue counts are dominated by cloud (Gemini) quota errors and blueprint template problems; local-model issues are mostly connection, HTTPS and keep_alive settings.
- **What people say:** Top local issues are keep_alive for Ollama, Open WebUI connection and HTTPS for LocalAI rather than description quality.
- **Links:** [Repo](https://github.com/valentinfrlch/ha-llmvision)
- **Discussion:** [1](https://github.com/valentinfrlch/ha-llmvision/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 1,541 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “LLM Vision is a Home Assistant integration that uses multimodal large language models to analyze images, videos, live camera feeds, and Frigate events.” [source](https://github.com/valentinfrlch/ha-llmvision)
- **Discussions that name it:** [1](https://github.com/valentinfrlch/ha-llmvision/issues/262) · [2](https://github.com/valentinfrlch/ha-llmvision/issues/185) · [3](https://github.com/valentinfrlch/ha-llmvision/issues/398) · [4](https://github.com/valentinfrlch/ha-llmvision/issues/533) · [5](https://github.com/valentinfrlch/ha-llmvision/issues/75)

### MiniCPM-V 4.7 1B

**neural-model** · by OpenBMB · 1B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple, amd, npu · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** On-device multimodal model with image, multi-image and video understanding; one user ran it on an Intel UHD 630 iGPU through OpenVINO GenAI for Frigate GenAI.
- **Good at:** Runs on a 2020 mini PC iGPU with 16 GB RAM, leaving the CPU free; a separate yes/no check on person alerts caught all false alarms in the user's small test.
- **Weak at:** Free-form descriptions often invented a person in empty frames; needs nightly OpenVINO, a legacy Intel driver and a patched chat template to disable thinking.
- **What people say:** The author's key finding was that 9 of 15 person alerts had no person and descriptions still invented one, so they use a yes/no verification on cropped detections and send 'no' as a quiet probably-false-alarm notification.
- **Links:** [Hugging Face](https://huggingface.co/openbmb/MiniCPM-V-4.7-1B)
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/discussions/24651)
- **Popularity:** 237 Hugging Face likes · 506,323 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Based on the intra-ViT early compression technique from LLaVA-UHD v4, MiniCPM-V 4.7 compresses visual tokens early within the vision encoder, reducing computation in subsequent encoder layers.” [source](https://huggingface.co/openbmb/MiniCPM-V-4.7-1B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “MiniCPM-V 4.7 can run on phones and tablets.” [source](https://huggingface.co/openbmb/MiniCPM-V-4.7-1B)

### Qwen3-VL 4B Instruct

**neural-model** · by Alibaba (Qwen) · 4B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** Vision-language model that Frigate's docs call strongest for spotting small objects and interactions; GGUF and FP8 builds exist.
- **Good at:** Small objects and actions in frames.
- **Weak at:** Very large qwen3-vl cloud variants get retired by hosts; a user running 4B on an AMD iGPU hit context overflow from Frigate's frame budgeting.
- **What people say:** Frigate maintainers recommend it; one user ran qwen3-vl 4b on an HX370 iGPU via Ollama and hit exceed_context_size errors on review requests.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct)
- **Family** (as declared on Hugging Face): others here built on it: [LightNav-0](../robotics-games-simulation/robot-vision-language-action-policies.md#lightnav-0), [TimeLens2 (4B)](../vision/video-moment-retrieval-and-highlight-detection.md#timelens2-4b), [Ops-ColQwen3-4B](../retrieval-embeddings/visual-document-retrieval.md#ops-colqwen3-4b), [Tomoro ColQwen3 Embed 4B](../retrieval-embeddings/visual-document-retrieval.md#tomoro-colqwen3-embed-4b)
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/discussions/23432) · [2](https://github.com/blakeblackshear/frigate/discussions/23779)
- **Popularity:** 535 Hugging Face likes · 1,456,342 recent downloads · licence on record: apache-2.0

### Qwen3.5 9B (for Frigate GenAI)

**neural-model** · by Alibaba (Qwen) · 9B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Multimodal 9B model that a Frigate maintainer named among the best options for GenAI descriptions on 8 to 16 GB VRAM.
- **Good at:** Situational understanding in the 9B class.
- **Weak at:** Weaker on small details such as objects in hands, per Frigate's docs for the Qwen 3.6/3.8 line.
- **What people say:** Recommended alongside Qwen3-VL in the 'what local model for best GenAI descriptions' thread.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-9B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-9B-Base](https://huggingface.co/Qwen/Qwen3.5-9B-Base); others here built on it: [scadcoder-qwen3.5-9b](../long-tail-domains/text-to-cad.md#scadcoder-qwen35-9b), [Estragon-9B](../mid-size-single-job-llms/engine-verified-language-coders.md#estragon-9b), [CaptchaKraken v1.2](../security-ops/captcha-and-visual-challenge-solving-threat-model-beside-bot-defence.md#captchakraken-v12), [Clairic-flash](../documents-text/receipt-and-invoice-extraction-to-json.md#clairic-flash), [Cloudflare Clef Flash (9B)](../agents-safety/decision-pick-one-of-n-encoders.md#cloudflare-clef-flash-9b), [Lumine 2](../robotics-games-simulation/game-playing-and-npc-agents.md#lumine-2) and 10 more
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/discussions/23779)
- **Popularity:** 2,390 Hugging Face likes · 5,354,462 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50604696) · [2](https://news.ycombinator.com/item?id=50514378)

### Scrypted

**tool-app** · by community (Koushik Dutta) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: see repository LICENSE (not named on the page read) · released 2019 · active

- **What it does:** Home video integration platform and NVR that streams to HomeKit, Google Home and Alexa with smart detections and a plugin SDK; the research found no local LLM description feature on the README.
- **Good at:** Camera-ecosystem bridge.
- **Weak at:** Licence and AI plugin details not confirmed.
- **What people say:** Users run it on a home computer to bridge ONVIF or cheap cameras into HomeKit and Apple TV, and to proxy camera streams. One user reported that a Hikvision doorbell's button and call state did not show up in HomeKit.
- **Links:** [Repo](https://github.com/koush/scrypted)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49053289) · [2](https://news.ycombinator.com/item?id=49519961) · [3](https://github.com/koush/scrypted/issues/533)
- **Popularity:** 6,069 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Scrypted is a high performance home video integration platform and NVR with smart detections.” [source](https://github.com/koush/scrypted)
- **Discussions that name it:** [1](https://github.com/koush/scrypted/issues/878) · [2](https://news.ycombinator.com/item?id=49714425)

### SmolVLM2 (256M, 500M, 2.2B)

**neural-model** · by Hugging Face · 256M, 500M and 2.2B params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: Apache-2.0 · released 2025-02 · active

- **What it does:** Small image and video vision-language models that run in a browser or on a phone and are candidates for cheap frame captions.
- **Good at:** Tiny, runs almost anywhere.
- **Weak at:** Frigate's docs do not recommend them; descriptions are generic compared with 4B+ models.
- **What people say:** Commenters describe it as very fast thanks to its small size and point to llama.cpp GGUF builds for running it locally. One project used it for number recognition in a sports-video notebook.
- **Links:** [Hugging Face](https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct)
- **Family** (as declared on Hugging Face): quantized from [HuggingFaceTB/SmolVLM-500M-Instruct](https://huggingface.co/HuggingFaceTB/SmolVLM-500M-Instruct); others here built on it: [SmolVLA](../robotics-games-simulation/robot-vision-language-action-policies.md#smolvla)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43943706) · [2](https://news.ycombinator.com/item?id=46294477)
- **Popularity:** 200 Hugging Face likes · 1,591,464 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SmolVLM2-500M-Video is a lightweight multimodal model designed to analyze video content.” [source](https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46766571)

### Viseron

**tool-app** · by community (roflcoopter) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019 · active

- **What it does:** Self-hosted local-only NVR with object detection, motion detection and face recognition configured in a web UI; the README lists no LLM description feature.
- **Good at:** Alternative to Frigate with a built-in web config.
- **Weak at:** No visible vision-language description support.
- **What people say:** One commenter who already runs Frigate found Viseron new and interesting. Another asked for a version that runs on a Jetson Nano.
- **Links:** [Repo](https://github.com/roflcoopter/viseron)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41778259) · [2](https://github.com/roflcoopter/viseron/issues/108)
- **Popularity:** 3,749 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Self-hosted, local only NVR and AI Computer Vision software.” [source](https://github.com/roflcoopter/viseron)
- **When to use it, from the project's page** (picked by a model, not rewritten): “With features such as object detection, motion detection, face recognition and more, it gives you the power to keep an eye on your home, office or any other place you want to monitor.” [source](https://github.com/roflcoopter/viseron)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41778011) · [2](https://news.ycombinator.com/item?id=34408242) · [3](https://github.com/roflcoopter/viseron/pull/306) · [4](https://github.com/roflcoopter/viseron/issues/837)

### Moondream 2

**neural-model** · by Moondream (vikhyatk) · about 1.9B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2024 · superseded

- **What it does:** Small vision-language model for captions, queries and pointing; the card says the newer Moondream 3 Preview is the latest generation.
- **Good at:** Captioning and simple visual questions at small size.
- **Weak at:** Previous generation; not in Frigate's recommended list.
- **What people say:** Practitioners report Moondream 2 as fast and accurate for describing images, and one uses it to auto-label object detection datasets. That commenter found later releases improved recall but lowered precision. Another asked whether the Moondream 3 preview's move to a more restrictive licence than version 2's Apache 2.0 was permanent.
- **Links:** [Hugging Face](https://huggingface.co/vikhyatk/moondream2)
- **Family** (as declared on Hugging Face): superseded by [moondream/moondream3-preview](https://huggingface.co/moondream/moondream3-preview)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45392782) · [2](https://news.ycombinator.com/item?id=45392508) · [3](https://news.ycombinator.com/item?id=45395014)
- **Popularity:** 1,442 Hugging Face likes · 2,261,981 recent downloads · licence on record: apache-2.0

## Where to watch

- github.com/blakeblackshear/frigate discussions
- docs.frigate.video genai and semantic_search pages
- github.com/valentinfrlch/ha-llmvision
- r/frigate_nvr and r/homeassistant
- huggingface.co/openbmb and huggingface.co/Qwen vision models
