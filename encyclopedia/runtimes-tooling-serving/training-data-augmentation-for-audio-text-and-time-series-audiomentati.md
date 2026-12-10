# Training-data augmentation for audio, text and time series (audiomentations, nlpaug, tsaug)

*Family: [Runtimes, tooling & serving](README.md) · 6 entries · maturity: mature · researched 2026-12-05*

Libraries that make extra training examples by applying random but label-preserving changes to audio, text or time-series data, so small local models generalise better.

**Uses:** adding noise, reverb and pitch changes to keyword-spotting or speech training audio; synonym, back-translation and typo augmentation for small text classifiers; robustness tests that perturb text or media; warping, cropping and adding noise to sensor time series; augmenting audio on the GPU inside a PyTorch training loop

## State of play

Audio is the best served: audiomentations (MIT, CPU, around 40 transforms) is the common choice and torch-audiomentations does batched GPU augmentation for PyTorch, though its API is still marked early-stage. Text augmentation centres on nlpaug, which was revived on GitHub with a 2.0 line in 2026 (the PyPI package is still the 2022 1.1.11 release), and TextAttack, whose Augmenter and CLI offer EDA, WordNet, embedding, CheckList and back-translation recipes and which saw new releases in 2026. Time series is the weakest: tsaug, the best-known small library, was archived in October 2026. Meta's AugLy covers audio, image, text and video with more than 100 augmentations but has had no release since 2022 and its recent commits are only automated code-hygiene changes. Everything here runs on a CPU and installs from pip; the model-based text augmenters (contextual embeddings, back-translation) are the only parts that want a GPU.

## What's still missing

No maintained, general time-series augmentation library remains now that tsaug is archived, and multimodal augmentation (AugLy) has no active successor. Text augmentation that uses small local LLMs for paraphrasing is mostly ad-hoc scripts rather than libraries.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [audiomentations](#audiomentations) | library | 0.2 GB | ≤16 GB | cpu | MIT | maintained |
| [nlpaug](#nlpaug) | library | 0.2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [TextAttack (augmentation)](#textattack-augmentation) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [torch-audiomentations](#torch-audiomentations) | library | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [AugLy](#augly) | library | 0.5 GB | ≤16 GB | cpu | MIT (some dependencies use other licences) | stale |
| [tsaug](#tsaug) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | stale |

## Entries

### audiomentations

**library** · by Iver Jordal and community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019 · maintained

- **What it does:** Python library of about 40 waveform and spectrogram transforms (noise, filters, pitch shift, time stretch, room simulation, MP3 compression and more) with an Albumentations-style API, for mono or multichannel audio.
- **Good at:** Easy drop-in augmentation for speech, keyword-spotting and sound-event training in PyTorch or TensorFlow pipelines; broad set of realistic degradations.
- **Weak at:** CPU only (the project points to torch-audiomentations for GPU); last release 0.43.1 was in September 2025.
- **What people say:** One question reports a ModuleNotFoundError after installing audiomentations in an IDE.
- **Links:** [Repo](https://github.com/iver56/audiomentations)
- **Discussion:** [1](https://stackoverflow.com/questions/76136382)

### nlpaug

**library** · by Edward Ma and community · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019 · active

- **What it does:** Text, audio and spectrogram augmentation: character-level typo and OCR noise, word-level synonym, embedding and BERT-style contextual substitution, back-translation and sentence generation, chained with Flow pipelines.
- **Good at:** Many text augmentation styles in one API; cheap rule-based augmenters run on a CPU, model-based ones use Hugging Face models.
- **Weak at:** The revived 2.0 line (October 2026, Python 3.12+) is on GitHub while PyPI still serves 1.1.11 from 2022; contextual and back-translation augmenters need large downloads and a GPU to be fast.
- **What people say:** Users report a ModuleNotFoundError in PyCharm, an 'index_to_key' attribute error when using word2vec embeddings, a DataLoader worker crash in back-translation on macOS, and a '50256 is not in list' error from the GPT-2 sentence augmenter on Colab.
- **Links:** [Repo](https://github.com/makcedward/nlpaug)
- **Discussion:** [1](https://stackoverflow.com/questions/68416717) · [2](https://stackoverflow.com/questions/71032760) · [3](https://stackoverflow.com/questions/75649422) · [4](https://stackoverflow.com/questions/75214031)

### TextAttack (augmentation)

**library** · by QData lab, University of Virginia · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020 · active

- **What it does:** NLP framework for adversarial attacks, data augmentation and training; its Augmenter combines a transformation with constraints, and the textattack augment CLI rewrites a CSV column with recipes such as EDA, WordNet, embedding, CharSwap, CheckList, CLARE and back-translation.
- **Good at:** Constraint-checked augmentation (keeps changes small and grammatical); simple CSV-in, CSV-out command line; also useful for robustness testing of small classifiers.
- **Weak at:** Heavy dependency stack; model-based recipes are slow without a GPU; aimed at English.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/QData/TextAttack)
- **How it works, from the project's page** (picked by a model, not rewritten): “TextAttack is a Python framework for adversarial attacks, data augmentation, and model training in NLP.” [source](https://github.com/QData/TextAttack)

### torch-audiomentations

**library** · by Asteroid team · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020 · maintained

- **What it does:** PyTorch audio augmentation inspired by audiomentations; transforms are nn.Modules that work on batches on CPU or CUDA, mostly differentiable, with per-batch, per-example or per-channel modes.
- **Good at:** Fast batched augmentation on the GPU inside the training loop.
- **Weak at:** README says the API is early-stage and may change; known issues include memory leaks with multiprocessing, no official multi-GPU support and weak small pitch shifts; last release January 2025.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/asteroid-team/torch-audiomentations)

### AugLy

**library** · by Meta (facebookresearch) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT (some dependencies use other licences) · released 2021 · stale

- **What it does:** Multimodal augmentation library with more than 100 audio, image, text and video transforms modelled on how people alter content online (overlays, crops, emoji, re-encoding).
- **Good at:** Robustness and copy-detection training where inputs are edited social-media style; one API across four modalities.
- **Weak at:** No release since 1.0.0 in March 2022; recent commits are only automated type-checking changes; install of python-magic can fail.
- **What people say:** In the Hacker News thread one commenter pointed out that it overlaps with Albumentations for images.
- **Links:** [Repo](https://github.com/facebookresearch/AugLy)
- **Discussion:** [1](https://news.ycombinator.com/item?id=27548874)
- **How it works, from the project's page** (picked by a model, not rewritten): “AugLy is a data augmentations library that currently supports four modalities (audio, image, text & video) and over 100 augmentations.” [source](https://github.com/facebookresearch/AugLy)
- **When to use it, from the project's page** (picked by a model, not rewritten): “We designed AugLy to include many specific data augmentations that users perform in real life on internet platforms like Facebook's -- for example making an image into a meme, overlaying text/emojis on images/videos, reposting a screenshot from social media.” [source](https://github.com/facebookresearch/AugLy)

### tsaug

**library** · by Arundo Analytics · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019 · stale

- **What it does:** Small Python package of time-series augmenters (such as warping, cropping, drift and noise) that chain into a pipeline; also works on multichannel audio-like sequences.
- **Good at:** Simple API for augmenting sensor and signal data for deep learning.
- **Weak at:** Repository archived (read-only) in October 2026; last release 0.2.1 in 2020; no fixes for newer Python or NumPy.
- **What people say:** In the Show HN thread, a team member said they built it because they were training many deep learning models on time series and needed more examples, borrowing ideas from image augmentation libraries.
- **Links:** [Repo](https://github.com/arundo/tsaug)
- **Discussion:** [1](https://news.ycombinator.com/item?id=21623860)

## Where to watch

- iver56/audiomentations changelog
- asteroid-team/torch-audiomentations
- makcedward/nlpaug CHANGE.md (2.0 line)
- QData/TextAttack releases
- facebookresearch/AugLy for any revival
