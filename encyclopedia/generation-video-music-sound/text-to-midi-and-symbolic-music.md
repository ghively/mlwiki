# Text-to-MIDI and symbolic music

*Family: [Generation: video, music & sound](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-02*

Generates notes (MIDI, ABC or sheet-music text) rather than audio, from a text prompt or by continuing and filling in existing music.

**Uses:** Composition aids and melody ideas; Accompaniment and infilling inside a DAW; Classical-style sheet music; Game music sketches; Controllable scores that a song or synth model then performs

## State of play

Symbolic generators are small enough to run anywhere and are the editable middle layer people say they want ('an AI DAW, not Suno'). MIDI-LLM (Llama 3.2 1B with MIDI tokens, ISMIR 2026) is the current text-to-MIDI reference; text2midi (Dec 2024) was the first end-to-end model, and Aria and the Anticipatory Music Transformer cover continuation and accompaniment. NotaGen targets classical sheet music in ABC notation, and YuE2's editable ABC melody-and-chords score shows the symbolic stage becoming the control surface for audio models. Licences are a trap here: MIDI-LLM inherits the Llama 3.2 licence, MIDI-GPT and others are CC-BY-NC, while Aria, skytnt's midi-model and Moonbeam are Apache-2.0. Quality complaints are about generic cliches and long-range structure; musicians ask for tools that hand back editable intermediate assets.

## What's still missing

Nothing combines precise bar-level text control, multitrack structure and a permissive licence; MIDI-LLM carries the Llama licence and the strongest alternatives are non-commercial or piano-only.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Anticipatory Music Transformer](#anticipatory-music-transformer) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (HF cards) | maintained |
| [Aria (aria-medium)](#aria-aria-medium) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [asigalov61 MIDI transformers (Allegro, Ultimate Accompaniment, Guided Accompaniment)](#asigalov61-midi-transformers-allegro-ultimate-accompaniment-guided-accompaniment) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (HF tags) | maintained |
| [llama-midi (dx2102)](#llama-midi-dx2102) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | Not stated on the card (base model is Llama 3.2 1B) | maintained |
| [MIDI-GPT](#midi-gpt) | neural-model | 2.2 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-4.0 (non-commercial) | active |
| [MIDI-LLM](#midi-llm) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu | Llama 3.2 Community Licence | active |
| [MidiTok](#miditok) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [Moonbeam MIDI foundation model](#moonbeam-midi-foundation-model) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [NotaGen](#notagen) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | MIT | maintained |
| [pretty_midi and music21](#pretty_midi-and-music21) | library | 0.1 GB | ≤16 GB | cpu | MIT (pretty_midi); BSD-3-Clause (music21) | active |
| [skytnt midi-model (tv2o-medium)](#skytnt-midi-model-tv2o-medium) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [text2midi](#text2midi) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 on the HF card; MIT in the GitHub repo | maintained |
| [ChatMusician](#chatmusician) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | MIT (HF card) | stale |
| [MuseCoco](#musecoco) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 (HF tags) | stale |

## Entries

### Anticipatory Music Transformer

**neural-model** · by Stanford CRFM (Thickstun et al.) · 128M small; medium; 780M large params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (HF cards) · released 2023-06 · maintained

- **What it does:** Controllable infilling model that interleaves 'anticipated' control events so it can write accompaniment, fill gaps and extend MIDI.
- **Good at:** Real accompaniment and infilling; its tokenisation is reused by MIDI-LLM.
- **Weak at:** No text prompting; 2023 training data.
- **What people say:** Commenters hold it up as a good example of musician-centric, controllable music generation, one worth studying or distilling for its representation choices, and as the successor to OpenAI's MuseNet. On GitHub, users praise the results but report friction: fine-tuning is hard without JAX/Levanter expertise, there are environment setup problems, intermittent channel errors on longer prompts, and requests for instrument-specific conditioning and faster inference.
- **Links:** [Hugging Face](https://huggingface.co/stanford-crfm/music-large-800k) · [Repo](https://github.com/jthickstun/anticipation)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49377302) · [2](https://news.ycombinator.com/item?id=39996058) · [3](https://news.ycombinator.com/item?id=37497959) · [4](https://github.com/jthickstun/anticipation/issues/14) · [5](https://github.com/jthickstun/anticipation/issues/9) · [6](https://github.com/jthickstun/anticipation/issues/7)
- **Popularity:** 209 GitHub stars · 32 Hugging Face likes · 1,592 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/jthickstun/anticipation/issues/6)

### Aria (aria-medium)

**neural-model** · by EleutherAI · 0.66B params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-06 · maintained

- **What it does:** Llama-style model trained on about 60k hours of solo-piano MIDI transcriptions, with a generation checkpoint for continuations and an embedding checkpoint.
- **Good at:** Expressive piano continuations; Apache licence; Aria-MIDI dataset available.
- **Weak at:** Piano-focused; memorises famous pieces; best at continuing, not starting from scratch.
- **Research note (no link, unverified):** See the live jamming category.
- **Links:** [Hugging Face](https://huggingface.co/loubb/aria-medium-base) · [Repo](https://github.com/EleutherAI/aria) · [Paper](https://arxiv.org/abs/2506.23869)
- **Popularity:** 125 GitHub stars · 13 Hugging Face likes · 1,216 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Aria is a pretrained autoregressive generative model for symbolic music based on the LLaMA 3.2 (1B) architecture.” [source](https://huggingface.co/loubb/aria-medium-base)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model is most naturally suited for generating continuations of existing MIDI files rather than generating music from scratch (unconditioned).” [source](https://huggingface.co/loubb/aria-medium-base)

### asigalov61 MIDI transformers (Allegro, Ultimate Accompaniment, Guided Accompaniment)

**neural-model** · by Alex Lev (asigalov61) · small hobbyist transformers params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (HF tags) · released 2023-05 · maintained

- **What it does:** A family of single-author transformers for MIDI composition, accompaniment and classification, with Colab demos.
- **Good at:** Tiny and easy to run; permissive licence; many task-specific variants.
- **Weak at:** Quality varies and documentation is thin.
- **Research note (no link, unverified):** Frequently shows up in hobbyist MIDI projects.
- **Links:** [Hugging Face](https://huggingface.co/asigalov61/Ultimate-Accompaniment-Transformer)
- **Popularity:** 1 Hugging Face likes · licence on record: apache-2.0

### llama-midi (dx2102)

**neural-model** · by dx2102 (community) · 1.2B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Not stated on the card (base model is Llama 3.2 1B) · released 2025-02 · maintained

- **What it does:** Llama 3.2 1B fine-tuned to write MIDI scores as plain text, using the score title as a loose prompt.
- **Good at:** Drop-in replacement for the Llama checkpoint in standard code; hosted space.
- **Weak at:** Title-only prompting; Llama licence applies.
- **Research note (no link, unverified):** Small following; GGUF versions exist.
- **Links:** [Hugging Face](https://huggingface.co/dx2102/llama-midi)
- **Family** (as declared on Hugging Face): fine-tuned from [Llama 3.2 1B Instruct](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#llama-32-1b-instruct)
- **Popularity:** 9 Hugging Face likes · 128 recent downloads

### MIDI-GPT

**neural-model** · by Metacreation Lab (Simon Fraser University) · unknown (about 1.9 GB of files) params · needs about 2.2 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-4.0 (non-commercial) · released 2026-06 · active

- **What it does:** Multitrack MIDI infilling model that can control instrument, style, density and drum or note-level inpainting inside a bar or track.
- **Good at:** Fine-grained track and bar control, including drums.
- **Weak at:** Non-commercial; hard to find hands-on reports.
- **Research note (no link, unverified):** 47 likes on the repo.
- **Links:** [Hugging Face](https://huggingface.co/Metacreation/MIDI-GPT)
- **Popularity:** 48 Hugging Face likes · licence on record: cc-by-nc-4.0

### MIDI-LLM

**neural-model** · by MIT, Hooktheory, CMU (Sean Wu et al.) · 1.4B (HF safetensors reports 1.7B) params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Llama 3.2 Community Licence · released 2025-10 · active

- **What it does:** Llama 3.2 1B with an extended vocabulary of 55k MIDI tokens (onset, duration, instrument-pitch), continued-pretrained on music text and MIDI then fine-tuned on text-captioned MIDI to turn prompts into multi-instrument MIDI.
- **Good at:** Real text-to-MIDI with instrument choice; GGUF quantised builds exist; live demo.
- **Weak at:** Llama licence restrictions; prompts are descriptive rather than precise (no bar-level control).
- **What people say:** Feedback specific to MIDI-LLM is limited to GitHub issues. One user praised the demo quality but said the anticipation-transformer codebase is weak at long-term structure, and suggested a seq2seq-style setup instead. Others hit practical snags: the model's 55K-token vocabulary exceeds what the anticipation library's MIDI conversion supports, which raises an AssertionError, and one person asked whether it runs on Apple Silicon via MPS.
- **Links:** [Hugging Face](https://huggingface.co/slseanwu/MIDI-LLM_Llama-3.2-1B) · [Repo](https://github.com/slSeanWU/MIDI-LLM) · [Paper](https://arxiv.org/abs/2511.03942) · [Home](https://midi-llm-demo.vercel.app)
- **Family** (as declared on Hugging Face): fine-tuned from [meta-llama/Llama-3.2-1B](https://huggingface.co/meta-llama/Llama-3.2-1B)
- **Discussion:** [1](https://github.com/slSeanWU/MIDI-LLM/issues/4) · [2](https://github.com/slSeanWU/MIDI-LLM/issues/2) · [3](https://github.com/slSeanWU/MIDI-LLM/issues/1)
- **Popularity:** 159 GitHub stars · 45 Hugging Face likes · 5,118 recent downloads · licence on record: llama3.2

### MidiTok

**library** · by Nathan Fradet (community) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021 · active

- **What it does:** Python package that tokenises MIDI for language-model training and inference (REMI, TSD, Octuple and others).
- **Good at:** The standard tokenizer layer for symbolic music models.
- **Weak at:** Only a toolkit; no generator.
- **What people say:** One issue notes that MIDI parsing speed has long been the bottleneck of its preprocessing and points to a faster C++ parser, symusic, as an alternative to miditoolkit.
- **Links:** [Repo](https://github.com/Natooz/MidiTok)
- **Discussion:** [1](https://github.com/Natooz/MidiTok/issues/112)
- **Popularity:** 910 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “MidiTok can tokenize MIDI and abc files, i.e. convert them into sequences of tokens ready to be fed to models such as Transformer, for any generation, transcription or MIR task.” [source](https://github.com/Natooz/MidiTok)
- **Discussions that name it:** [1](https://github.com/Natooz/MidiTok/issues/147) · [2](https://github.com/Natooz/MidiTok/pull/28) · [3](https://github.com/Natooz/MidiTok/issues/15)

### Moonbeam MIDI foundation model

**neural-model** · by Guo et al. (academic) · 309M and 839M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** Pretrained MIDI foundation model published in 309M and 839M checkpoints for fine-tuning on generation and understanding tasks.
- **Good at:** Apache licence; small sizes; good base for custom fine-tunes.
- **Weak at:** Research release without a polished app.
- **Research note (no link, unverified):** Small audience.
- **Links:** [Hugging Face](https://huggingface.co/guozixunnicolas/moonbeam-midi-foundation-model)
- **Popularity:** 12 Hugging Face likes · licence on record: apache-2.0

### NotaGen

**neural-model** · by Yashan Wang et al. (academic) · 110M small, 244M medium, 516M large params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2025-01 · maintained

- **What it does:** LLM-style model for classical sheet music in ABC notation, pretrained on 1.6M pieces, fine-tuned on about 9k classical works and optimised with CLaMP-DPO reinforcement learning; a NotaGenX variant exists.
- **Good at:** Style-conditioned classical scores (period, composer, instrumentation); MIT licence.
- **Weak at:** Classical focus; listeners call outputs a 'list of clichés' without a distinct voice.
- **What people say:** Hacker News praised the idea of editable symbolic output ('we need an AI DAW, not Suno') but critics said the waltz sounded like elevator Chopin and liked the human performance more.
- **Links:** [Hugging Face](https://huggingface.co/ElectricAlexis/NotaGen) · [Repo](https://github.com/ElectricAlexis/NotaGen) · [Home](https://electricalexis.github.io/notagen-demo/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43452990)
- **Popularity:** 1,253 GitHub stars · 157 Hugging Face likes · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “NotaGen is a symbolic music generation model that explores the potential of producing high-quality classical sheet music.” [source](https://huggingface.co/ElectricAlexis/NotaGen)
- **Discussions that name it:** [1](https://github.com/ElectricAlexis/NotaGen/issues/3) · [2](https://github.com/ElectricAlexis/NotaGen/issues/15) · [3](https://news.ycombinator.com/item?id=43289638)

### pretty_midi and music21

**library** · by Colin Raffel; Michael Cuthbert (MIT) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT (pretty_midi); BSD-3-Clause (music21) · released 2014 (pretty_midi); 2006 (music21) · active

- **What it does:** Classical symbolic-music toolkits for reading, editing and writing MIDI and MusicXML, plus rule-based analysis and algorithmic composition such as Markov chains and chord grammars.
- **Good at:** Deterministic, editable and licence-friendly; the glue around every model here.
- **Weak at:** No learned generation of their own.
- **Research note (no link, unverified):** Standard references in every symbolic-music pipeline.
- **Links:** [Repo](https://github.com/cuthbertLab/music21)
- **Popularity:** 2,642 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37720561)

### skytnt midi-model (tv2o-medium)

**neural-model** · by SkyTNT (community) · 234M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023-08 · maintained

- **What it does:** MIDI event transformer that continues, infills and composes multi-instrument MIDI, with an ONNX export, a Windows app and a Hugging Face composer space.
- **Good at:** Small, permissive, ONNX; good for in-app use; trained on the Los Angeles and Monster MIDI datasets.
- **Weak at:** No text prompting; research-grade musical quality.
- **What people say:** Another MIDI-model author thanked SkyTNT for the code and Hugging Face app, built their own Allegro Music Transformer space on it, and suggested collaborating on custom MIDI input and inpainting. Users trying to train or run it report rough edges: a DataLoader error on a small dataset, a validation-interval error when training on 160 files, and NaN probabilities that crash sampling during generation. One user also asked whether the tokenizer could encode tracks one instrument at a time rather than all at once, to make continuing a single part easier.
- **Links:** [Hugging Face](https://huggingface.co/skytnt/midi-model-tv2o-medium) · [Repo](https://github.com/SkyTNT/midi-model)
- **Discussion:** [1](https://github.com/SkyTNT/midi-model/issues/6) · [2](https://github.com/SkyTNT/midi-model/issues/5) · [3](https://github.com/SkyTNT/midi-model/issues/7) · [4](https://github.com/SkyTNT/midi-model/issues/27) · [5](https://github.com/SkyTNT/midi-model/issues/8) · [6](https://github.com/SkyTNT/midi-model/issues/11)
- **Popularity:** 387 GitHub stars · 28 Hugging Face likes · 2,111 recent downloads · licence on record: apache-2.0

### text2midi

**neural-model** · by AMAAI Lab (SUTD) · about 0.25B plus a FLAN-T5-base encoder params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 on the HF card; MIT in the GitHub repo · released 2024-12 · maintained

- **What it does:** First end-to-end text-to-MIDI model: a FLAN-T5 text encoder feeds an autoregressive transformer decoder that writes REMI-tokenised MIDI with chords, tempo and style, trained on the MidiCaps dataset.
- **Good at:** Tiny; runs on CPU; permissive licence; live demo space; MidiCaps dataset is reusable.
- **Weak at:** Short pieces; less instrument control than MIDI-LLM.
- **What people say:** Practitioners who mention it welcome text-to-MIDI as a more useful direction than text-to-song, since it leaves room for sound designers. In the GitHub issues, users call the work inspiring but ask for the SymphonyNet preprocessing pipeline and processed data to be open-sourced, and for Mac MPS support because it currently only runs on CUDA.
- **Links:** [Hugging Face](https://huggingface.co/amaai-lab/text2midi) · [Repo](https://github.com/AMAAI-Lab/Text2midi) · [Paper](https://arxiv.org/abs/2412.16526)
- **Discussion:** [1](https://news.ycombinator.com/item?id=38745085) · [2](https://github.com/AMAAI-Lab/Text2midi/issues/5) · [3](https://github.com/AMAAI-Lab/Text2midi/issues/1)
- **Popularity:** 186 GitHub stars · 24 Hugging Face likes · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “By leveraging pretrained large language models and a powerful autoregressive transformer decoder, text2midi allows users to create symbolic music that aligns with detailed textual prompts, including musical attributes like chords, tempo, and style.” [source](https://huggingface.co/amaai-lab/text2midi)

### ChatMusician

**neural-model** · by M-A-P · 6.7B (LLaMA-2 based) params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT (HF card) · released 2023-11 · stale

- **What it does:** LLM that reads and writes music as ABC notation and answers music-theory questions, trained on MusicPile.
- **Good at:** Understands theory as well as writing; quantised GGUFs run on CPU.
- **Weak at:** 2023-era 7B; weaker than newer symbolic models.
- **Research note (no link, unverified):** 161 likes; replaced in practice by smaller specialised models.
- **Links:** [Hugging Face](https://huggingface.co/m-a-p/ChatMusician)
- **Popularity:** 161 Hugging Face likes · 764 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “It is based on continual pre-training and finetuning LLaMA2 on a text-compatible music representation, ABC notation, and the music is treated as a second language.” “ChatMusician can understand and generate music with a pure text tokenizer without any external multi-modal neural structures or tokenizers.” [source](https://huggingface.co/m-a-p/ChatMusician)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model currently only supports strict format and close-ended instructions for the music tasks.” “The model suffers from hallucinations, and shouldn't be used for music education.” [source](https://huggingface.co/m-a-p/ChatMusician)

### MuseCoco

**neural-model** · by MuseCoco authors (released as XinXuNLPer) · two-stage text-to-attribute and attribute-to-music models params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 (HF tags) · released 2023-06 · stale

- **What it does:** Two-stage pipeline: a model turns text into musical attributes, then a second model turns the attributes into MIDI.
- **Good at:** Interpretable attribute control.
- **Weak at:** 2023 research code, little maintenance.
- **Research note (no link, unverified):** Historic baseline.
- **Links:** [Hugging Face](https://huggingface.co/XinXuNLPer/MuseCoco_text2attribute)
- **Popularity:** 7 Hugging Face likes · 45 recent downloads · licence on record: apache-2.0

## Where to watch

- slSeanWU/MIDI-LLM
- AMAAI-Lab (text2midi, MidiCaps)
- EleutherAI/aria
- Metacreation Lab (GigaMIDI, MIDI-GPT)
- M-A-P (SheetSage2, MusicPile)
- projectlosangeles and asigalov61 datasets and transformers
- ISMIR proceedings
