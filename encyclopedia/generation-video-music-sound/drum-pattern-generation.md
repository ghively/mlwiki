# Drum pattern generation

*Family: [Generation: video, music & sound](README.md) · 9 entries · maturity: unsolved · researched 2026-12-02*

Writes new drum patterns as MIDI or step-sequencer data (kick, snare, hats and fills) for a given style, tempo and feel.

**Uses:** Beat making and song sketching; Hardware sequencer and Eurorack patterns; Humanising or varying existing grooves; Game and loop-pack generation; Rhythm ideas for producers

## State of play

This is a genuinely thin category. The only widely used neural drum generators are Google Magenta's 2018-2019 models (GrooVAE, MusicVAE drum loops, DrumsRNN), which run in the browser through Magenta.js but are no longer developed. Newer general MIDI models can write drum parts (MIDI-LLM, MIDI-GPT, the skytnt MIDI transformer) but none is tuned or evaluated for drum patterns specifically. Most practical open tools are rule-based or stochastic: Euclidean rhythm generators, probabilistic 'psychoacoustic' generators like Beatstoch, and style-engine pattern builders for hardware such as the Squarp Hapax. A few hobbyist projects wrap a general LLM with few-shot examples (pydrums). Audio models only touch drums indirectly: dettato-drums transcribes drum audio to MIDI, JASCO conditions on a drum track to make audio, and RAVE has a funk-drum timbre model. A Hacker News generative drum machine got attention in 2025 but is closed source.

## What's still missing

No maintained, permissively licensed neural model is built specifically for drum patterns; the best learned option is Google's 2019 GrooVAE and everything newer is generic MIDI or rule-based.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Beatstoch](#beatstoch) | classical-method | 0.1 GB | ≤16 GB | cpu | Unlicense (public domain) | active |
| [Drum Pattern Generator for Squarp Hapax](#drum-pattern-generator-for-squarp-hapax) | classical-method | 10 MB | ≤16 GB | browser, cpu | MIT | active |
| [DrumsRNN and the Neural Drum Machine (Magenta.js)](#drumsrnn-and-the-neural-drum-machine-magentajs) | neural-model | 0.1 GB | ≤16 GB | browser, cpu | Apache-2.0 | maintained |
| [Euclidean rhythm generators (Bjorklund algorithm; A-RYTH-MATIK)](#euclidean-rhythm-generators-bjorklund-algorithm-a-ryth-matik) | classical-method | 1 MB | ≤16 GB | mcu, cpu | MIT (A-RYTH-MATIK; other implementations vary, for example GPL-3.0 for an Arduino one) | active |
| [General MIDI models used for drums (MIDI-LLM, MIDI-GPT, skytnt midi-model)](#general-midi-models-used-for-drums-midi-llm-midi-gpt-skytnt-midi-model) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | Llama 3.2 licence / CC-BY-NC / Apache-2.0 respectively | maintained |
| [Magenta Studio (Max for Live plugins)](#magenta-studio-max-for-live-plugins) | tool-app | 0.2 GB | ≤16 GB | apple, cpu | Apache-2.0 (repo LICENSE) | maintained |
| [GrooVAE and MusicVAE drum loop models (Magenta)](#groovae-and-musicvae-drum-loop-models-magenta) | neural-model | 0.1 GB | ≤16 GB | browser, cpu, nvidia | Apache-2.0 | stale |
| [GrooveTransformer](#groovetransformer) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | No licence stated in the repository | stale |
| [pydrums](#pydrums) | tool-app | 5 GB | ≤16 GB | cpu, nvidia, apple | MIT | stale |

## Entries

### Beatstoch

**classical-method** · by James See (community) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Unlicense (public domain) · released 2025-10 · active

- **What it does:** BPM-aware stochastic drum MIDI generator: probabilistic house, breaks and generic patterns with swing, ghost notes, golden-ratio microtiming and velocity curves, available as a pip package and CLI.
- **Good at:** Instant, no model; tempo-aware; humanise mode; public domain.
- **Weak at:** Only a few styles; the 'psychoacoustic' claims are the author's own and unproven.
- **What people say:** Posted on Hacker News in 2025 with no discussion.
- **Links:** [Repo](https://github.com/james-see/beatstoch)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45549718)
- **Popularity:** 3 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “BPM-aware stochastic drum MIDI generator - Create dynamic, probabilistic drum patterns that adapt to any song's BPM.” [source](https://github.com/james-see/beatstoch)

### Drum Pattern Generator for Squarp Hapax

**classical-method** · by pokidokiman (community) · needs about 10 MB of memory (estimate) · runs on browser, cpu · licence: MIT · released 2026 · active

- **What it does:** Standalone HTML pattern engine with eight lanes, twelve styles, drop/fill/buildup/break variations, swing and seeded randomness for the Hapax sequencer.
- **Good at:** Works offline in a browser; reproducible seeds; research-backed rule sets.
- **Weak at:** Hardware-specific; rule-based, not learned.
- **Research note (no link, unverified):** One star; no discussion.
- **Links:** [Repo](https://github.com/pokidokiman/drum-pattern-generator)
- **Popularity:** 1 GitHub stars · licence on record: MIT

### DrumsRNN and the Neural Drum Machine (Magenta.js)

**neural-model** · by Google Magenta · tiny (browser models) params · needs about 0.1 GB of memory (estimate) · runs on browser, cpu · licence: Apache-2.0 · released 2018 · maintained

- **What it does:** LSTM drum-continuation model, with browser demos such as Neural Drum Machine and Drumbot, available through Magenta.js MusicRNN.
- **Good at:** Runs with no install; good teaching example.
- **Weak at:** Simple patterns; 2018 model class.
- **Research note (no link, unverified):** Remains the first answer when someone asks for a neural drum machine in the browser.
- **Links:** [Repo](https://github.com/magenta/magenta-js)
- **Popularity:** 2,135 GitHub stars · licence on record: Apache-2.0

### Euclidean rhythm generators (Bjorklund algorithm; A-RYTH-MATIK)

**classical-method** · by community (Modulove and others) · n/a (runs on a microcontroller) params · needs about 1 MB of memory (estimate) · runs on mcu, cpu · licence: MIT (A-RYTH-MATIK; other implementations vary, for example GPL-3.0 for an Arduino one) · released 2005 (algorithm); 2026 (A-RYTH-MATIK push) · active

- **What it does:** Classical algorithm that spreads N hits across M steps as evenly as possible to produce world-music rhythms; implemented in Eurorack modules, Arduino sketches and plug-ins.
- **Good at:** Deterministic, tiny, hardware friendly; the well-understood non-neural baseline.
- **Weak at:** Rhythmic skeletons only; no style, fills or dynamics.
- **What people say:** Commenters use Euclidean generators as iPad and browser sequencers, and point to Toussaint's paper arguing that many traditional world rhythms are Euclidean patterns. One A-RYTH-MATIK user reported the gate-sequencer firmware's encoder and button stopped working while the euclid firmware worked.
- **Links:** [Repo](https://github.com/modulove/A-RYTH-MATIK)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46369942) · [2](https://news.ycombinator.com/item?id=33581942) · [3](https://github.com/modulove/A-RYTH-MATIK/issues/39)
- **Popularity:** 47 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/modulove/A-RYTH-MATIK/issues/10)

### General MIDI models used for drums (MIDI-LLM, MIDI-GPT, skytnt midi-model)

**neural-model** · by various · 0.2B to 1.4B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Llama 3.2 licence / CC-BY-NC / Apache-2.0 respectively · released 2023 to 2026 · maintained

- **What it does:** Multi-instrument MIDI transformers whose token vocabularies include drum channels, so they can write or infill drum parts when prompted with a drum-heavy description or surrounding tracks.
- **Good at:** Can generate a whole arrangement with drums in context.
- **Weak at:** Not specialised or evaluated for drum feel; no controls like swing or groove templates.
- **Research note (no link, unverified):** No drum-specific threads found; users ask for 'a DAW with autopilot', which these approximate.
- **Links:** [Hugging Face](https://huggingface.co/slseanwu/MIDI-LLM_Llama-3.2-1B)
- **Family** (as declared on Hugging Face): fine-tuned from [meta-llama/Llama-3.2-1B](https://huggingface.co/meta-llama/Llama-3.2-1B)
- **Popularity:** 45 Hugging Face likes · 5,118 recent downloads · licence on record: llama3.2

### Magenta Studio (Max for Live plugins)

**tool-app** · by Google Magenta · needs about 0.2 GB of memory (estimate) · runs on apple, cpu · licence: Apache-2.0 (repo LICENSE) · released 2019 · maintained

- **What it does:** Set of five plugins in a Max for Live device built on Magenta models; Magenta's documentation lists drum tools (Drumify, Groove) among them, which this run did not re-read.
- **Good at:** Works inside Ableton with no model setup.
- **Weak at:** Requires Ableton Live with Max for Live; models date from 2018-2019.
- **What people say:** Users recommend it inside Ableton Live and say it generates interesting melodic content at the click of a button. Complaints include a roughly 900 MB Max for Live device that struggled on a modest machine, and a request for Linux support.
- **Links:** [Repo](https://github.com/magenta/magenta-studio) · [Home](https://magenta.tensorflow.org/studio/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=36276589) · [2](https://news.ycombinator.com/item?id=20525018) · [3](https://news.ycombinator.com/item?id=23159574) · [4](https://github.com/magenta/magenta-studio/issues/13)
- **Popularity:** 1,282 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/magenta/magenta-studio/issues/42) · [2](https://news.ycombinator.com/item?id=21768841)

### GrooVAE and MusicVAE drum loop models (Magenta)

**neural-model** · by Google Magenta · about 60 MB per checkpoint params · needs about 0.1 GB of memory (estimate) · runs on browser, cpu, nvidia · licence: Apache-2.0 · released 2019 · stale

- **What it does:** Variational autoencoders for 2-bar and 4-bar drum loops that can sample new patterns, interpolate between grooves, humanise quantised drums and add hi-hats; mirrored as TensorFlow checkpoints by community apps.
- **Good at:** Tiny; runs in the browser via Magenta.js; humanising and tap-to-drum are real, distinctive features.
- **Weak at:** TensorFlow-era, no maintenance of the original repository (archived); limited to short loops in a few styles.
- **Research note (no link, unverified):** Still the model that hobbyist drum tools quote; a community 'Drum Studio' project mirrored the GrooVAE checkpoints for its AI groove generator.
- **Links:** [Hugging Face](https://huggingface.co/AEmotionStudio/drumstudio-groovae-models) · [Repo](https://github.com/magenta/magenta-js)
- **Popularity:** 2,135 GitHub stars · licence on record: Apache-2.0

### GrooveTransformer

**neural-model** · by Behzad Haki (Music Technology Group, UPF) · small (research model) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: No licence stated in the repository · released 2022 · stale

- **What it does:** Variational version of the Monotonic Groove Transformer for generating drum grooves from rhythmic input (research code).
- **Good at:** Research prototype for interactive groove generation.
- **Weak at:** No licence; last pushed in 2023; setup is research-lab style.
- **Research note (no link, unverified):** A few dozen GitHub stars; no forum discussion found.
- **Links:** [Repo](https://github.com/behzadhaki/GrooveTransformer)
- **Popularity:** 20 GitHub stars

### pydrums

**tool-app** · by Scribbletune contributors · uses any Ollama LLM (for example Llama 3.1 8B) params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-09 · stale

- **What it does:** Few-shot prompting of a local Ollama LLM with 200+ example drum patterns across 15+ styles to write a pattern from a description, then convert it to MIDI.
- **Good at:** Natural-language to drum MIDI with any local model; CLI and interactive mode.
- **Weak at:** Quality depends on the general LLM; tiny community; last push 2025-09.
- **Research note (no link, unverified):** Eight GitHub stars; no discussion.
- **Links:** [Repo](https://github.com/scribbletune/pydrums)
- **Popularity:** 8 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “PyDrums is a comprehensive Python toolkit that uses AI (via Ollama) to generate professional drum patterns from text descriptions and convert them to MIDI files.” [source](https://github.com/scribbletune/pydrums)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Perfect for musicians, producers, and developers working with rhythm and percussion.” [source](https://github.com/scribbletune/pydrums)

## Where to watch

- magenta/magenta-js and the Groove MIDI Dataset
- Music Technology Group, UPF (Behzad Haki)
- Hugging Face search for 'drum' and 'groove'
- r/edmproduction and r/WeAreTheMusicMakers (not reachable by this run)
- Show HN beat-maker and sequencer posts
- MIDI-GPT (Metacreation Lab) for drum infill
