# What's new

Models and methods added since the first research, newest first. [All families](README.md)

## 2026-12-07

| Name | Category | Memory (est.) | What it does |
|---|---|---|---|
| [Martelo-1](agents-safety/decision-pick-one-of-n-encoders.md#martelo-1) | Decision / pick-one-of-N encoders | 8.5 GB | Reads a text or JSON state in Brazilian Portuguese and answers typed questions about it (a choice among options, yes or no, or a score), giving each option a calibrated probability and a decided flag. It generates no free text. |
| [Sico-GUI-4B](agents-safety/gui-action-and-computer-use-agent-models-ui-tars-fara-holo-ui-venus-ma.md#sico-gui-4b) | GUI action and computer-use agent models (UI-TARS, Fara, Holo, UI-Venus, MAI-UI) | 9 GB | Multimodal Android GUI agent. Reads phone screenshots plus a task and emits structured actions such as tap, type, scroll, navigate and answer, with a short reasoning block. Fine-tuned from Qwen3.5-4B over seven rounds of data-model co-evolution. |
| [EKA-1](mid-size-single-job-llms/long-context-specialists.md#eka-1) | Long-context specialists | 15 GB | A text model for maths, code and reasoning, designed to stay efficient over long inputs (up to about 64K tokens). It mixes Mamba-2 state-space layers, sparse mixture-of-experts layers and attention. |
| [OpenThai2.1 ASR Edge](speech-audio/low-resource-and-dialect-speech-recognition.md#openthai21-asr-edge) | Low-resource and dialect speech recognition | 0.5 GB | Transcribes Thai speech to text on a CPU, with no punctuation and numbers written as words. Offers two output heads, a TDT head and a faster CTC head, and ships as a NeMo file and ONNX graphs. |
| [Swift Inkling 2 Mini GSQ-RCO GGUF](runtimes-tooling-serving/model-quantisation-formats-and-toolkits-gguf-awq-nncf-autoround-amd-qu.md#swift-inkling-2-mini-gsq-rco-gguf) | Model quantisation formats and toolkits (GGUF, AWQ, NNCF, AutoRound, AMD Quark, llm-compressor, SVDQuant, REAP expert pruning) | 10 GB | Compact mixed-precision GGUF quantisation of Swift Inkling 2 Mini, a reasoning model trained to use fewer thinking tokens while keeping accuracy close to its base model. |
| [4DAnything](vision/multi-view-3d-reconstruction.md#4danything) | Multi-view 3D reconstruction | 24 GB | Feed-forward 4D reconstruction from video: builds a canonical set of 3D Gaussians plus per-frame deformation so a scene can be replayed over time, using a fine-tuned SAM 3D Objects video backbone with sparse-structure, structured-latent and decoder stages. |
| [Amazon Ergo DSpark](agents-safety/speculative-decoding-drafters.md#amazon-ergo-dspark) | Speculative-decoding drafters | 6.48 GB | Draft model for speculative decoding: it proposes blocks of 8 tokens that the larger Amazon Ergo target model then verifies, speeding up generation. |
| [Inkling 2 Mini-3D-Coder](generation-image-3d-animation/text-to-3d.md#inkling-2-mini-3d-coder) | Text-to-3D | 15 GB | Turns a text scene description into a standalone Three.js HTML file that can be opened in a browser and explored. |

Builds with their refusal behaviour edited out, listed so the catalog is complete, not as a recommendation ([what these are](mid-size-single-job-llms/abliterated-uncensored-builds.md)):

| Name | Category | Memory (est.) | What it does |
|---|---|---|---|
| [Qwen4-35B-A3B abliterated-Strata](mid-size-single-job-llms/abliterated-uncensored-builds.md#qwen4-35b-a3b-abliterated-strata) | Abliterated / uncensored builds | 12 GB | An uncensored chat and reasoning model made by abliterating a Qwen4-based MoE model with a tensor-transplant method, with the refusal-related dense writers and routed expert down projections re-encoded in Strata's quantised block format. Also offered as llama.cpp-compatible GGUF builds at several quantisation tiers. |
| [Qwen4-35B-A3B-Heretic-GGUF](mid-size-single-job-llms/abliterated-uncensored-builds.md#qwen4-35b-a3b-heretic-gguf) | Abliterated / uncensored builds | 16 GB | Runs a Heretic-abliterated Qwen 4 mixture-of-experts model in several GGUF quantisations, including two hardware-aware mixed-precision builds, plus an optional small dense-only LoRA that further reduces refusals. |
| [Qwen4-35B-A3B-UNCENSORED-GGUF](mid-size-single-job-llms/abliterated-uncensored-builds.md#qwen4-35b-a3b-uncensored-gguf) | Abliterated / uncensored builds | 16 GB | Runs as an uncensored vision-language chat and reasoning model in llama.cpp, with image and video input, optional multi-token draft decoding and swappable memory tables. Offered in Q8_0, Q6_K, Q4_K_M and IQ2_XXS quants. |

## 2026-12-06

| Name | Category | Memory (est.) | What it does |
|---|---|---|---|
| [Shenava Rizeh v1.5](speech-audio/low-resource-and-dialect-speech-recognition.md#shenava-rizeh-v15) | Low-resource and dialect speech recognition | 0.1 GB | Transcribes Persian (Farsi) speech to text offline, using a 60M-parameter streaming-capable Zipformer2 transducer fine-tuned from the tinyasr Persian model; optionally adds a Persian KenLM language model. |
| [Qwen4-35B-A3B-Dflash2](agents-safety/speculative-decoding-drafters.md#qwen4-35b-a3b-dflash2) | Speculative-decoding drafters | 0.8 GB | A draft model that proposes several tokens in parallel, which the larger Qwen4-35B-A3B target model then verifies, speeding up generation in SGLang. It has five causal attention layers and ships as one BF16 safetensors file; the target model must be served alongside it. |
| [Spero-1](speech-audio/text-to-speech.md#spero-1) | Text-to-speech | 1 GB | Generates English speech from text, with two voices (spero-f1 and spero-m1) and a streaming inference stack. |
| [Chronos-3 Base](time-series-tabular-classic-ml/time-series-foundation-models-zero-shot-forecasting.md#chronos-3-base) | Time-series foundation models (zero-shot forecasting) | 1 GB | Zero-shot time series forecasting for univariate, multivariate and covariate-informed series, with optional steering by natural language text and aggregate forecasts (sum, max, min). |
| [tiny-voca-arabic-code-switching](tiny-tinyml-on-device/tiny-text-to-speech.md#tiny-voca-arabic-code-switching) | Tiny text-to-speech | 0.1 GB | Text-to-speech for Modern Standard Arabic with English words mixed in, with two synthetic voices (male and female). Runs from PyTorch or as an ONNX graph with Python text front end. |

## 2026-12-05

| Name | Category | Memory (est.) | What it does |
|---|---|---|---|
| [FLUNG 8B](mid-size-single-job-llms/diffusion-language-models.md#flung-8b) | Diffusion language models | 18 GB | Chat and general text generation by drafting 128-token blocks as noise and refining them in parallel, rather than one token at a time. |
| [MedGemma 2 E4B (instruction-tuned) GGUF](mid-size-single-job-llms/medical-llms.md#medgemma-2-e4b-instruction-tuned-gguf) | Medical LLMs | 5 GB | Multimodal medical question answering and reasoning over text and images, with some medical audio support, in a compact instruction-tuned model built on Gemma 4 for local and edge use. |

## 2026-12-04

| Name | Category | Memory (est.) | What it does |
|---|---|---|---|
| [Tess-4.5-26B-A3B](agents-safety/local-coding-agent-harnesses-and-chat-template-compatibility-openhands.md#tess-45-26b-a3b) | Local coding-agent harnesses and chat-template compatibility (OpenHands, aider, OpenCode, Qwen Code) | 17.6 GB | Agentic coding model that reads the working directory, uses the tools it is given, reasons before acting, keeps reasoning across agent-loop turns, and answers plainly when no tools are needed. Built as a looped mixture-of-experts with a million-token context window. |
| [MedGemma 2 26B A4B it](mid-size-single-job-llms/medical-llms.md#medgemma-2-26b-a4b-it) | Medical LLMs | 15 GB | Image-and-text medical assistant, instruction-tuned for chat (inferred from name and tags; model card is empty) |
| [Qwen4-35B-A3B GGUF (Unsloth)](runtimes-tooling-serving/model-quantisation-formats-and-toolkits-gguf-awq-nncf-autoround-amd-qu.md#qwen4-35b-a3b-gguf-unsloth) | Model quantisation formats and toolkits (GGUF, AWQ, NNCF, AutoRound, AMD Quark, llm-compressor, SVDQuant, REAP expert pruning) | 18 GB | Provides GGUF quantised builds of the Qwen4-35B-A3B image-and-text model, a mixture-of-experts language model with a vision encoder and a 1 million token context window, for local use with llama.cpp or Unsloth Desktop. |
| [Alpamayo 2 Edge for Robotics](robotics-games-simulation/robot-vision-language-action-policies.md#alpamayo-2-edge-for-robotics) | Robot vision-language-action policies | 5.3 GB | Predicts eight body-frame waypoints for robot navigation from a short history of camera frames and a goal, either a natural-language instruction (indoor) or a point ahead on a path (offroad). It can also answer text questions about camera images. |

## 2026-12-03

| Name | Category | Memory (est.) | What it does |
|---|---|---|---|
| [SnapRef Moss PRE1](generation-video-music-sound/character-and-pose-driven-animation.md#snapref-moss-pre1) | Character and pose-driven animation | 16 GB | Reference-image adapter for MOSS-Image: give one to four pictures of a character and write only the scene, and the character appears in a new pose or place while keeping the look of its reference pictures. Works as a ComfyUI custom node; no LoRA training or captions needed. |
| [Steppe H3 to FLUX.2 latent translator](generation-image-3d-animation/fast-preview-decoders.md#steppe-h3-to-flux2-latent-translator) | Fast preview decoders | 1 GB | Translates a MiniMax-H3-Image VAE latent into the FLUX.2 VAE latent of the same image, so it can be decoded by a FLUX.2 decoder without a second sampling pass of the base model. |
| [Lumine 2](robotics-games-simulation/game-playing-and-npc-agents.md#lumine-2) | Game-playing and NPC agents | 14.1 GB | Open generalist game agent that watches the screen at 5 Hz, plays with keyboard and mouse at 30 Hz, and optionally reasons before acting, completing full-length AAA game storylines. |
| [Kandinsky-ImageSR-2.0-Prune-2.7B](vision/image-upscaling-super-resolution.md#kandinsky-imagesr-20-prune-27b) | Image upscaling (super-resolution) | 2.17 GB | One-step diffusion upscaler that enhances an image at its own size or upscales it x2 and x4, redrawing lost detail such as skin, hair, fur, foliage and fabric. A pruned and distilled version of kandinskylab's model, with 12 of 20 attention heads and half the feed-forward width kept in every block, plus an int8 build. |
| [YuE2-RS-FTW-4.6B](generation-video-music-sound/instrumental-music-generation.md#yue2-rs-ftw-46b) | Instrumental music generation | 5 GB | Generates full songs from style lines and lyrics in several languages, growing YuE2-3B by adding ten new layers to 28 original ones. |
| [GigaAM Multilingual v2](speech-audio/low-resource-and-dialect-speech-recognition.md#gigaam-multilingual-v2) | Low-resource and dialect speech recognition | 1.6 GB | Transcribes speech in 21 languages, producing both raw unformatted and formatted transcripts, in full-context or streaming mode with short look-ahead settings. |
| [DR-Tulu2-4B](agents-safety/memory-extraction-and-query-expansion.md#dr-tulu2-4b) | Memory extraction and query expansion | 9 GB | Acts as a Deep Research agent that answers questions over multiple turns by issuing search queries, reading documents and reasoning over results until it gives a short answer or long-form report. |
| [Tess-4.5-26B-A3B-GGUF](runtimes-tooling-serving/model-quantisation-formats-and-toolkits-gguf-awq-nncf-autoround-amd-qu.md#tess-45-26b-a3b-gguf) | Model quantisation formats and toolkits (GGUF, AWQ, NNCF, AutoRound, AMD Quark, llm-compressor, SVDQuant, REAP expert pruning) | 17.6 GB | Runs the Tess-4.5 agentic coding model locally in llama.cpp, with optional vision projector and speculative-decoding draft. Built for working in a terminal, reading the working directory and the tools it is given, and keeping reasoning across agent turns. |
| [LightNav-0.5](robotics-games-simulation/robot-vision-language-action-policies.md#lightnav-05) | Robot vision-language-action policies | 9.1 GB | Navigation model that follows long language instructions, searches for open-vocabulary objects, tracks people, and outputs short chains of robot-local waypoints. It works across camera types (pinhole, fisheye, panorama, multi-camera rigs) and robot bodies. |
| [Inkling-2-Mini-Ora-GGUF](vision/small-vision-language-models-image-chat.md#inkling-2-mini-ora-gguf) | Small vision-language models (image chat) | 7.76 GB | Chat model that takes text and images and produces text, with reasoning and tool-calling support. Two llama.cpp GGUF quantized builds of Inkling-2-Mini at about 2.4 and 2.6 bits per weight. |
| [KLM 1.6-Chat](tiny-tinyml-on-device/tiny-language-models-100-600m.md#klm-16-chat) | Tiny language models (100-600M) | 0.2 GB | Small English chat model with tool calling and a 32K context window, built as a hybrid of Gated DeltaNet-2 and attention layers and tuned for conversation, instruction following and reasoning. |
| [Mithi Tiny](tiny-tinyml-on-device/tiny-text-to-speech.md#mithi-tiny) | Tiny text-to-speech | 50 MB | Turns text into speech in 11 Indian languages plus English, with two voices (male Satvik and female Charvi), outputting 24 kHz mono audio. Runs fully on device. |
| [VelvetVoice](tiny-tinyml-on-device/tiny-text-to-speech.md#velvetvoice) | Tiny text-to-speech | 0.25 GB | Lightweight text-to-speech built on a one-step flow-matching architecture. Supports voice cloning, preset voices, text-prompted voices (emotion, pitch, timbre, speed), streaming, and neural text normalization that turns symbols and formatting into natural speech. |
| [ocr-decision-0.8b](vision/visual-yes-no-verification-and-decision-models-cropped-detection-check.md#ocr-decision-08b) | Visual yes/no verification and decision models (cropped-detection checks, false-alarm filtering, typed answers over image state) | 1.7 GB | Answers yes/no and multiple-choice questions about a page image and an optional OCR or PDF text transcription in one forward pass, without generating text. Used for pre-OCR page triage, checking embedded PDF text layers, and flagging hallucinated text, omissions and repetition loops in OCR output. |

## 2026-12-02

| Name | Category | Memory (est.) | What it does |
|---|---|---|---|
| [Inkling-2-Mini GSQ-RCO GGUF](mid-size-single-job-llms/multilingual-small-chat.md#inkling-2-mini-gsq-rco-gguf) | Multilingual small chat | 8.98 GB | Provides non-uniform GGUF quantizations of Inkling-2-Mini at four sizes (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S), with each tensor assigned its own quantization type by a gradient-based search under a size budget. Includes a vision projector and a draft model for speculative decoding. |
