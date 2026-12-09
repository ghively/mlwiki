# Voice agent frameworks and pipeline orchestration

*Family: [Speech & audio](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-02*

Provides the plumbing for real-time voice agents: audio transport, voice activity detection, turn handling, interruption, and swappable speech-to-text, LLM and text-to-speech stages.

**Uses:** Building a phone or browser voice assistant on local models; Handing a call between specialist agents; Running a voice agent against an OpenAI Realtime-style endpoint on your own machine; Home Assistant style local voice pipelines

## State of play

Two Python frameworks lead: Pipecat (Daily and community) and LiveKit Agents, both with big plugin lists covering cloud and local services such as Whisper, Moonshine, Kokoro, Piper and Ollama. LiveKit adds a WebRTC server and telephony, and its semantic turn-detection models carry a separate model licence. Hugging Face's speech-to-speech is the open-model, one-command alternative that speaks the OpenAI Realtime protocol. Newer self-hosted platforms (Dograh, FireRedChat, TEN) add visual builders or full-duplex options, and older ones such as Vocode have gone quiet. Open problems are latency on consumer hardware, echo and interruption handling, and keeping the whole stack off the cloud.

## What's still missing

A single open framework with fully local defaults and strong echo cancellation and barge-in is still missing: Pipecat and LiveKit lean on cloud services by default, and the fully local options are younger or narrower. Latency on consumer hardware is not published in comparable form.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Bolna](#bolna) | library | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [Dograh](#dograh) | tool-app | 1 GB | ≤16 GB | cpu | BSD-2-Clause | active |
| [EdgeVox](#edgevox) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 | active |
| [Hugging Face speech-to-speech](#hugging-face-speech-to-speech) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 | active |
| [Kyutai Unmute](#kyutai-unmute) | library | ? | ? | nvidia | MIT | maintained |
| [LiveKit Agents](#livekit-agents) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (LiveKit turn-detection models use a separate LiveKit Model License) | active |
| [Open-LLM-VTuber](#open-llm-vtuber) | tool-app | 4 GB | ≤16 GB | cpu, nvidia, apple | MIT per the LICENSE file | maintained |
| [Pipecat](#pipecat) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple, browser | BSD-2-Clause | active |
| [RealtimeSTT](#realtimestt) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 for the library; engines and models carry their own licences | active |
| [TEN Framework](#ten-framework) | library | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 with extra conditions (no hosting on end-user devices, no deployment that competes with Agora) | active |
| [Wyoming protocol](#wyoming-protocol) | library | 0.1 GB | ≤16 GB | cpu, mcu | MIT | active |
| [FireRedChat](#fireredchat) | library | ? | ? | nvidia | Apache-2.0 | stale |
| [Vocode (vocode-core)](#vocode-vocode-core) | library | 0.5 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### Bolna

**library** · by Bolna · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2024-08 · active

- **What it does:** Open-source conversational voice agent framework aimed at telephony agents.
- **Good at:** Phone-call agent building with swappable providers.
- **Weak at:** Smaller community than Pipecat or LiveKit; the research only read the repo summary.
- **What people say:** An open-source orchestration framework for voice agents, aimed at telephony. One user built a dockerized stack from its examples with Whisper, Llama 3 and MeloTTS and reports that Whisper and MeloTTS work fine for their use. A GitHub issue shows its conversation config, with options for latency optimisation, hang-up after silence and interruption handling.
- **Links:** [Repo](https://github.com/bolna-ai/bolna)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40870160) · [2](https://github.com/bolna-ai/bolna/issues/225) · [3](https://news.ycombinator.com/item?id=41259336)
- **Popularity:** 838 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Bolna is the end-to-end open source production ready framework for quickly building LLM based voice driven conversational applications.” [source](https://github.com/bolna-ai/bolna)

### Dograh

**tool-app** · by Dograh · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2025-09 · active

- **What it does:** Self-hosted voice agent platform pitched as an open alternative to Vapi and Retell, with a visual workflow builder, MCP support and telephony.
- **Good at:** Low-code agent building and call flows for business use.
- **Weak at:** Platform-style stack, so more moving parts than a library.
- **What people say:** Users describe Dograh as a self-hostable, open-source alternative to Vapi and Retell with telephony, a knowledge base and MCP support. One team moved from Vapi to self-hosted open-source stacks to cut platform fees, and latency was raised as a concern, which the maintainers attribute to system resources and LLM providers.
- **Links:** [Repo](https://github.com/dograh-hq/dograh) · [Home](https://docs.dograh.com)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48020642) · [2](https://news.ycombinator.com/item?id=47354282) · [3](https://news.ycombinator.com/item?id=46189900) · [4](https://news.ycombinator.com/item?id=46285393) · [5](https://news.ycombinator.com/item?id=47235885)
- **Popularity:** 6,318 GitHub stars · licence on record: BSD-2-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47353729)

### EdgeVox

**library** · by nrl-ai · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Offline voice agent framework for robots with agents, skills, workflows, ROS2 integration and 16 languages, running on CPU, CUDA or Metal with no cloud.
- **Good at:** Fully offline robot voice pipelines.
- **Weak at:** Very new and tiny community; the research only read the repo summary.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/nrl-ai/edgevox)
- **Popularity:** 19 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Offline voice agent framework for robots and desktop apps.” “Agents are the program model — write @tool and @skill functions in Python; compose them with Sequence, Fallback, Loop, Parallel, and Router workflows; delegate across agents with OpenAI-SDK-style handoffs.” [source](https://github.com/nrl-ai/edgevox)

### Hugging Face speech-to-speech

**library** · by Hugging Face · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-08 · active

- **What it does:** Open-model voice agent that runs on your machine: Silero VAD, Parakeet TDT, Qwen3.5-4B and Qwen3-TTS by default, every stage swappable, serving the OpenAI Realtime protocol over WebSocket and WebRTC. It is the conversation backend for Reachy Mini robots.
- **Good at:** One-command local setup and a drop-in Realtime-compatible endpoint for apps built for the OpenAI API.
- **Weak at:** NVIDIA and Apple are the supported paths; an AMD user found the default Qwen3-TTS failed on missing CUDA libraries and fell back to Kokoro on CPU. Early threads reported choppy audio on slower GPUs.
- **What people say:** The AMD ROCm request has a user saying the pipeline works but slower on CPU, and another commenter praising that it does one thing and gets out of the way. Older threads cover choppy audio and Mac setup problems.
- **Links:** [Repo](https://github.com/huggingface/speech-to-speech)
- **Discussion:** [1](https://github.com/huggingface/speech-to-speech/issues/296) · [2](https://github.com/huggingface/speech-to-speech/issues/24)
- **Popularity:** 13,933 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A low-latency voice agent built from open models that runs entirely on your computer.” [source](https://github.com/huggingface/speech-to-speech)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This pipeline runs in production as the conversation backend for thousands of Reachy Mini robots.” [source](https://github.com/huggingface/speech-to-speech)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41963512) · [2](https://github.com/huggingface/speech-to-speech/issues/26)

### Kyutai Unmute

**library** · by Kyutai · n/a (wraps Kyutai STT and TTS around any text LLM) params · memory need unknown · runs on nvidia · licence: MIT · released 2025-06 · maintained

- **What it does:** Wraps Kyutai's low-latency speech-to-text and text-to-speech around any text LLM, with a web front end and backend connected over WebSocket.
- **Good at:** Natural-feeling turn-taking with a model of your choice.
- **Weak at:** The reference setup serves the LLM through OpenRouter; going fully local means pointing it at your own server.
- **Links:** [Repo](https://github.com/kyutai-labs/unmute)
- **Popularity:** 1,565 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Unmute is a system that allows text LLMs to listen and speak by wrapping them in Kyutai's Text-to-speech and Speech-to-text models.” [source](https://github.com/kyutai-labs/unmute)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Architecture must be x86_64, no aarch64 support is planned.” [source](https://github.com/kyutai-labs/unmute)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44579748) · [2](https://github.com/kyutai-labs/unmute/pull/151)

### LiveKit Agents

**library** · by LiveKit · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (LiveKit turn-detection models use a separate LiveKit Model License) · released 2023-10 · active

- **What it does:** Framework for realtime voice agents that join a LiveKit room as participants, with job dispatch, telephony via SIP, MCP tool support, tests and a transformer-based semantic turn detector; a JS and TypeScript version exists.
- **Good at:** Production-style deployment with the open-source LiveKit WebRTC server and phone integration.
- **Weak at:** Works best with the LiveKit server stack, and the turn-detection model licence is not Apache.
- **What people say:** Builders run voice agents that join LiveKit rooms, and one published a tutorial wiring a speech API into a LiveKit voice agent. A team running production voice agents on LiveKit built an open-source observability layer for per-stage latency and cost per call, because debugging was hard without it.
- **Links:** [Repo](https://github.com/livekit/agents)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44951292) · [2](https://news.ycombinator.com/item?id=44873367)
- **Popularity:** 15,450 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47243605) · [2](https://news.ycombinator.com/item?id=47225169)

### Open-LLM-VTuber

**tool-app** · by community · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT per the LICENSE file · released 2023-11 · maintained

- **What it does:** Offline-capable voice companion with hands-free voice interaction, interruption, vision and a Live2D avatar, using Ollama or other local LLM back ends.
- **Good at:** A packaged, friendly local voice assistant with avatar.
- **Weak at:** Companion-oriented rather than a general framework; remote use needs https for the microphone.
- **What people say:** A Qwen3-TTS engine with voice cloning has been added as a TTS option, and an MCP plus tool-calling module was proposed for it. One reported problem is that microphone speech got no response on Windows 11 with Whisper large-v3 and Qwen2.5, while the same setup worked on Windows 10. Docker support was merged into the main branch.
- **Links:** [Repo](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber)
- **Discussion:** [1](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber/issues/24) · [2](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber/pull/378) · [3](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber/pull/334)
- **Popularity:** 15,128 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Open-LLM-VTuber is a unique voice-interactive AI companion that not only supports real-time voice conversations and visual perception but also features a lively Live2D avatar.” [source](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber)

### Pipecat

**library** · by Daily and community · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: BSD-2-Clause · released 2023-12 · active

- **What it does:** Python framework of composable pipelines for voice and multimodal agents with WebRTC and WebSocket transports, many STT, LLM and TTS services (including local ones such as Whisper, Moonshine, Kokoro, Piper and Ollama), Silero VAD, RNNoise and multi-agent handoff.
- **Good at:** Broad service coverage, client SDKs for web and mobile, and structured conversation flows through the Pipecat Flows add-on.
- **Weak at:** Python pipelines take time to learn; the integration list is mostly cloud services, so a fully local stack needs choosing the right extras.
- **What people say:** A voice-agent builder says they revisit Pipecat often because it is relevant to voice agents, but they never adopted it since their custom solutions worked better. Others point to its turn-finalisation utilities as a reference for end-of-turn detection.
- **Links:** [Repo](https://github.com/pipecat-ai/pipecat) · [Home](https://docs.pipecat.ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50045090) · [2](https://news.ycombinator.com/item?id=50043018)
- **Popularity:** 17,570 GitHub stars · licence on record: BSD-2-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Pipecat is an open-source Python framework for building real-time voice and multimodal conversational agents.” “Build a single voice agent or a full multi-agent system where specialists hand off, fan out in parallel, and coordinate over a shared bus, locally or distributed across processes and machines.” [source](https://github.com/pipecat-ai/pipecat)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50087964) · [2](https://github.com/pipecat-ai/pipecat/pull/2356) · [3](https://github.com/pipecat-ai/pipecat/pull/3621) · [4](https://github.com/pipecat-ai/pipecat/pull/2150) · [5](https://github.com/pipecat-ai/pipecat/pull/4629)

### RealtimeSTT

**library** · by Kolja Beigel (KoljaB) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 for the library; engines and models carry their own licences · released 2023-08 · active

- **What it does:** Python speech-to-text library with voice activity detection, wake words and live transcript updates, built for assistants; defaults to faster-whisper and adds faster pause transcripts for turn judging.
- **Good at:** Quick start for a local assistant front end.
- **Weak at:** Only the listening half; you add the LLM and TTS.
- **What people say:** Used for real-time speech-to-text on older Nvidia cards, reported to work without noticeable delay in German and English. It has wake-word support for pvporcupine and openWakeWord, and its silence detection feeds sentence-completion turn detection. One reported problem is that very long continuous real-time transcription produces huge sentence chunks that are slow to process, even on CUDA.
- **Links:** [Repo](https://github.com/KoljaB/RealtimeSTT)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37974122) · [2](https://news.ycombinator.com/item?id=38683449) · [3](https://github.com/KoljaB/RealtimeSTT/issues/117) · [4](https://news.ycombinator.com/item?id=43903581) · [5](https://news.ycombinator.com/item?id=43900517)
- **Popularity:** 10,267 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/KoljaB/RealtimeSTT/issues/78) · [2](https://github.com/KoljaB/RealtimeSTT/issues/7) · [3](https://github.com/KoljaB/RealtimeSTT/issues/3)

### TEN Framework

**library** · by TEN-framework (Agora) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 with extra conditions (no hosting on end-user devices, no deployment that competes with Agora) · released 2024-06 · active

- **What it does:** Framework for real-time conversational voice agents with RTC and WebSocket examples, plus companion TEN VAD and TEN Turn Detection projects.
- **Good at:** Agent examples with memory, VAD and turn detection extensions, and a polyglot extension system.
- **Weak at:** The licence restrictions are unusual for open source, so read them before shipping.
- **What people say:** Developers describe TEN Framework as an open-source framework for real-time multimodal agents with reusable extensions, and recent releases added extension SDKs for C++, Go, Python and Node.js. Its companion TEN VAD is pitched as a fast voice activity detector with ONNX support for deployment across platforms.
- **Links:** [Repo](https://github.com/TEN-framework/ten-framework)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44274544) · [2](https://news.ycombinator.com/item?id=41623998) · [3](https://news.ycombinator.com/item?id=44441459)
- **Popularity:** 11,248 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “TEN is an open-source framework for real-time multimodal conversational AI.” [source](https://github.com/TEN-framework/ten-framework)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44667371) · [2](https://github.com/TEN-framework/ten-framework/pull/1706) · [3](https://github.com/TEN-framework/ten-framework/pull/2357) · [4](https://github.com/TEN-framework/ten-framework/pull/2399) · [5](https://github.com/TEN-framework/ten-framework/pull/1663)

### Wyoming protocol

**library** · by Open Home Foundation · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu · licence: MIT · released 2023-09 · active

- **What it does:** Peer-to-peer JSONL-plus-PCM protocol Home Assistant uses to connect voice services (wake word, speech-to-text, text-to-speech, satellites).
- **Good at:** Mixing and matching local voice components across machines in a home network.
- **Weak at:** No authentication or encryption by design, so keep it on a trusted network.
- **What people say:** Used as the Wyoming transport in Home Assistant's voice pipeline, typically with wyoming-faster-whisper for speech-to-text, wyoming-piper for text-to-speech and an Ollama or OpenAI-compatible LLM. Community wrappers reportedly exist for other engines such as Kokoro. A GitHub issue reports that the Wyoming Whisper and Piper services have no documented HTTP endpoint, so they are hard to call with curl.
- **Links:** [Repo](https://github.com/OHF-Voice/wyoming)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49253849) · [2](https://news.ycombinator.com/item?id=48826675) · [3](https://news.ycombinator.com/item?id=43368983) · [4](https://github.com/OHF-Voice/wyoming/issues/14)
- **Popularity:** 424 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40748735) · [2](https://github.com/OHF-Voice/wyoming/issues/5)

### FireRedChat

**library** · by FireRedTeam · n/a (bundles TTS, ASR, personalised VAD and end-of-turn models) params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-09 · stale

- **What it does:** Self-hosted stack for real-time voice agents built on a LiveKit server, with its own pVAD, end-of-turn detector, ASR and TTS services and no external APIs.
- **Good at:** A zero-cloud pipeline with personalised VAD to ignore other speakers.
- **Weak at:** Last pushed September 2025; heavier multi-service deployment.
- **Links:** [Repo](https://github.com/FireRedTeam/FireRedChat)
- **Popularity:** 610 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FireRedChat offers a fully self-hosted solution for building real-time voice AI agents.” [source](https://github.com/FireRedTeam/FireRedChat)
- **Discussions that name it:** [1](https://github.com/FireRedTeam/FireRedChat/issues/13) · [2](https://github.com/FireRedTeam/FireRedChat/issues/25) · [3](https://github.com/FireRedTeam/FireRedChat/issues/2) · [4](https://github.com/FireRedTeam/FireRedChat/issues/21) · [5](https://github.com/FireRedTeam/FireRedChat/issues/9)

### Vocode (vocode-core)

**library** · by Vocode · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023-02 · stale

- **What it does:** Library for voice-based LLM apps that connects to phone calls and meetings.
- **Good at:** Was an early popular option for phone agents.
- **Weak at:** No commits since late 2024 and the README asks for community maintainers.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/vocodedev/vocode-core)
- **Popularity:** 3,811 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Vocode is an open source library that makes it easy to build voice-based LLM apps.” [source](https://github.com/vocodedev/vocode-core)

## Where to watch

- pipecat-ai/pipecat and pipecat-flows
- livekit/agents and agents-js
- huggingface/speech-to-speech
- TEN-framework and TEN VAD
- Home Assistant voice and the Open Home Foundation
- r/LocalLLaMA and r/selfhosted voice threads
