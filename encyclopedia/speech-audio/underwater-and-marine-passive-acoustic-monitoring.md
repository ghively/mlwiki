# Underwater and marine passive acoustic monitoring

*Family: [Speech & audio](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-02*

Detects and classifies whale, dolphin, fish and reef sounds in hydrophone recordings, either with purpose-built detectors or with general bioacoustic embeddings and a small classifier on top.

**Uses:** Real-time killer whale alerts from a hydrophone network; Counting baleen whale calls in multi-year ocean recordings; Judging coral reef health from reef soundscapes; Building a new call classifier from a handful of labelled examples

## State of play

Google's open route went from single-purpose detectors (a humpback model in 2018, an orca model, then a 12-class multispecies whale model on Kaggle Models) to bird-trained embedding models: Google's own follow-up work found Perch 2.0 embeddings plus a simple linear classifier a better start for new marine tasks than the earlier whale model, despite almost no underwater training audio. SurfPerch (2024) did the same job for tropical reefs and is now mostly a historical step. Survey work and regulatory monitoring still lean on classical suites (PAMGuard, Raven) with deep-learning detectors bolted on, while orca-specific systems (OrcaHello, ORCA-SPOT, ANIMAL-SPOT) are small ResNet-style CNNs run by conservation groups. Open problems are narrow species coverage (the whale model saw 8 of roughly 94 cetacean species), killer whale ecotypes that stay tangled in embeddings, shifts between hydrophone types and sites, and a thin supply of open models for fish, invertebrates and ship noise.

## What's still missing

DolphinGemma (Google, about 400M parameters, designed for a Pixel phone) was announced in April 2025 with an open release promised for that summer; I could not confirm weights on Hugging Face or Kaggle, so it is left out. There is no open fish, invertebrate or ship-noise classifier with the polish of the whale model, and the multispecies whale model's licence was not confirmed from a primary page.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ANIMAL-SPOT](#animal-spot) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | maintained |
| [AVES / AVEX animal vocalization encoders](#aves--avex-animal-vocalization-encoders) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT (code); check the checkpoint terms before commercial use | active |
| [Koogu](#koogu) | library | 2 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | maintained |
| [Multispecies whale model](#multispecies-whale-model) | neural-model | ? | ? | cpu, nvidia | Not stated on the pages I could open (Kaggle Models listing); the training code repo is Apache-2.0 | maintained |
| [NatureLM-audio](#naturelm-audio) | neural-model | ? | ? | nvidia | CC-BY-NC-SA-4.0 (non-commercial); needs the separately licensed Llama 3.1 base | active |
| [OpenSoundscape](#opensoundscape) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [OrcaHello](#orcahello) | neural-model | ? | ? | cpu | MIT | active |
| [PAMGuard](#pamguard) | tool-app | ? | ? | cpu | GPL-3.0 | active |
| [Perch 2.0](#perch-20) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Perch-Hoplite](#perch-hoplite) | library | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Raven Pro and Raven Lite](#raven-pro-and-raven-lite) | tool-app | ? | ? | cpu | Proprietary. Raven Lite is free; Raven Pro is paid (vendor page gives a range of $50 to $800; licence terms not shown) | active |
| [BioLingual](#biolingual) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Not stated on the Hugging Face card | stale |
| [ORCA-SPOT](#orca-spot) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | stale |
| [SurfPerch](#surfperch) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | CC-BY-4.0 (Zenodo record) | superseded |

## Entries

### ANIMAL-SPOT

**neural-model** · by Christian Bergler (FAU Erlangen) · about 11M (ResNet18-based) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2021 · maintained

- **What it does:** Animal-independent framework for target/noise detection, species identification and call-type classification, with a detailed user guide.
- **Good at:** Training your own detector for any species from labelled clips without writing the pipeline yourself.
- **Weak at:** You must bring labelled data; installation notes are still marked to-do for some operating systems.
- **What people say:** Users mostly report setup and training problems: pickling errors on macOS, config audio parameters not applied during training, and dataset splitting that leaves the training set empty. One user also reports that tensorboard summaries do not work.
- **Links:** [Repo](https://github.com/ChristianBergler/ANIMAL-SPOT)
- **Discussion:** [1](https://github.com/ChristianBergler/ANIMAL-SPOT/issues/2) · [2](https://github.com/ChristianBergler/ANIMAL-SPOT/issues/12) · [3](https://github.com/ChristianBergler/ANIMAL-SPOT/issues/3) · [4](https://github.com/ChristianBergler/ANIMAL-SPOT/issues/10) · [5](https://github.com/ChristianBergler/ANIMAL-SPOT/issues/5)
- **Popularity:** 47 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/ChristianBergler/ANIMAL-SPOT/issues/7)

### AVES / AVEX animal vocalization encoders

**neural-model** · by Earth Species Project · about 95M (HuBERT-base class) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (code); check the checkpoint terms before commercial use · released 2022-10 · active

- **What it does:** Self-supervised audio encoders trained on animal sounds that give embeddings for downstream probes; the AVEX library now wraps newer checkpoints (ESP-AVES2) and probe heads. Google's marine transfer paper used AVES-bio as one of its comparison embeddings.
- **Good at:** General animal-sound embeddings with a simple linear probe, covering species beyond birds.
- **Weak at:** Not a ready classifier: you supply labels and a probe. Marine coverage depends on which checkpoint you load.
- **Research note (no link, unverified):** Used mainly as a research baseline; no practitioner threads read.
- **Links:** [Repo](https://github.com/earthspecies/avex) · [Home](https://github.com/earthspecies/aves)
- **Popularity:** 50 GitHub stars · licence on record: MIT

### Koogu

**library** · by Shyam Madhusudhana · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2020 · maintained

- **What it does:** Python package for preparing audio, training TensorFlow models, evaluating them and running them over large datasets in animal bioacoustics.
- **Good at:** A full train-and-apply workflow for low-frequency calls such as those of baleen whales.
- **Weak at:** TensorFlow-based and GPL-licensed, which limits some uses.
- **What people say:** One user reported that pip install said the requirements were satisfied, yet the imports still failed after installing.
- **Links:** [Repo](https://github.com/shyamblast/Koogu)
- **Discussion:** [1](https://github.com/shyamblast/Koogu/issues/1)
- **Popularity:** 55 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/shyamblast/Koogu/issues/6) · [2](https://github.com/shyamblast/Koogu/issues/7) · [3](https://github.com/shyamblast/Koogu/issues/3) · [4](https://github.com/shyamblast/Koogu/issues/2)

### Multispecies whale model

**neural-model** · by Google Research · n/a (not stated) params · memory need unknown · runs on cpu, nvidia · licence: Not stated on the pages I could open (Kaggle Models listing); the training code repo is Apache-2.0 · released 2024 · maintained

- **What it does:** Multi-label whale call classifier over 5-second spectrogram windows with 12 classes across 8 species (humpback, killer, blue, fin, minke, Bryde's, North Atlantic right, North Pacific right), including the Bryde's Biotwang and separate orca whistle and echolocation classes. Grew out of Google's 2018 humpback detector built with NOAA.
- **Good at:** Ready-made species-level labels for the main baleen whales and orcas, plus pretrained embeddings that the Perch tooling can reuse for new sounds.
- **Weak at:** Covers 8 of roughly 94 cetacean species. Orca echolocation and whistles trade false positives against false negatives more sharply, and some blue and fin whale labels were pseudo-labels. Google's own later comparison favours Perch 2.0 embeddings for new tasks.
- **Research note (no link, unverified):** No practitioner threads found; the maintainers' own blog lists the limits above. The companion training-code repo (examplegen) is flagged as not an officially supported Google product and was last pushed in 2022.
- **Links:** [Repo](https://github.com/matt-har-vey/multispecies-whale-detection) · [Home](https://research.google/blog/whistles-songs-boings-and-biotwangs-recognizing-whale-vocalizations-with-ai/)
- **Popularity:** licence on record: Apache-2.0

### NatureLM-audio

**neural-model** · by Earth Species Project · about 665M trained weights on top of Llama-3.1-8B-Instruct and a BEATs encoder params · memory need unknown · runs on nvidia · licence: CC-BY-NC-SA-4.0 (non-commercial); needs the separately licensed Llama 3.1 base · released 2025-03 · active

- **What it does:** An audio-language model for bioacoustics that can name species, detect calls, caption sounds and guess life stage from a prompt plus a recording.
- **Good at:** Asking free-form questions about an animal recording and getting a species-level answer for many taxa.
- **Weak at:** Heavy: it needs the 8B Llama base and no official quantised build was seen, so I could not confirm a 16 GB fit. Non-commercial licence.
- **Research note (no link, unverified):** About 109K Hub downloads and two community demo Spaces; repo issues are CLI details such as a missing merging-alpha option.
- **Links:** [Hugging Face](https://huggingface.co/EarthSpeciesProject/NatureLM-audio) · [Repo](https://github.com/earthspecies/NatureLM-audio) · [Paper](https://arxiv.org/abs/2411.07186)
- **Family** (as declared on Hugging Face): fine-tuned from [meta-llama/Llama-3.1-8B-Instruct](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct)
- **Popularity:** 113 GitHub stars · 40 Hugging Face likes · 116,000 recent downloads · licence on record: cc-by-nc-sa-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “NatureLM-audio is the first audio-language foundation model specifically designed for bioacoustics.” “It is trained on a diverse dataset of text-audio pairs spanning bioacoustics, speech, and music, enabling it to perform tasks such as species classification, detection, captioning, and lifestage classification.” “The model uses a BEATs audio encoder, Q-Former for connecting audio embeddings to the LLM, and Llama-3.1-8B-Instruct as the text generator.” [source](https://huggingface.co/EarthSpeciesProject/NatureLM-audio)
- **When to use it, from the project's page** (picked by a model, not rewritten): “NatureLM-audio can be used directly for bioacoustic tasks such as species classification, detection, and captioning.” “It is particularly useful for biodiversity monitoring, conservation, and animal behavior studies.” [source](https://huggingface.co/EarthSpeciesProject/NatureLM-audio)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model is not designed for tasks outside of bioacoustics.” “The model does not currently perform fine-grained detection with exact time stamps.” “Bias: The model may exhibit biases towards bird vocalizations due to the overrepresentation of bird datasets in the training data.” [source](https://huggingface.co/EarthSpeciesProject/NatureLM-audio)
- **Discussions that name it:** [1](https://github.com/earthspecies/NatureLM-audio/issues/6) · [2](https://github.com/earthspecies/NatureLM-audio/pull/1)

### OpenSoundscape

**library** · by Kitzes Lab (University of Pittsburgh) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2018 · active

- **What it does:** Python utilities for loading audio, building spectrograms, training and running CNNs, reading Raven annotations, and RIBBIT, a signal-processing detector for periodic calls.
- **Good at:** Gluing bioacoustic pipelines together, including a classical non-neural detector for pulsed calls.
- **Weak at:** A toolbox, not a pretrained marine model.
- **What people say:** Users apply OpenSoundscape to sound localisation, and one builder credits its localisation algorithm. The project's own tracker says Windows installation is difficult, and the 0.7.0 release simplified CNN training and prediction.
- **Links:** [Repo](https://github.com/kitzeslab/opensoundscape) · [Home](https://opensoundscape.org)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40499060) · [2](https://news.ycombinator.com/item?id=41119521) · [3](https://github.com/kitzeslab/opensoundscape/issues/210) · [4](https://github.com/kitzeslab/opensoundscape/pull/499)
- **Popularity:** 225 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenSoundscape (OPSO) is free and open source Python utility library analyzing bioacoustic data.” [source](https://github.com/kitzeslab/opensoundscape)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40515442)

### OrcaHello

**neural-model** · by Orcasound (community, Microsoft hackathon contributors) · memory need unknown · runs on cpu · licence: MIT · released 2020 · active

- **What it does:** Real-time killer whale call detector for Orcasound's Puget Sound hydrophone network: classifies overlapping 2-second segments from live streams, emails moderators on detections and has a public moderator portal.
- **Good at:** A working end-to-end community system, from Raspberry Pi hydrophone nodes to expert-moderated alerts.
- **Weak at:** Tuned to Southern Resident orcas in one location; the hosted pipeline is built around Azure and AWS services.
- **Research note (no link, unverified):** No outside threads read. The README credits annual hackathons and volunteers, and the repo is still being pushed to.
- **Links:** [Repo](https://github.com/orcasound/orcahello) · [Home](https://ai4orcas.net/portfolio/orcahello/)
- **Popularity:** 62 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/orcasound/orcahello/pull/650) · [2](https://github.com/orcasound/orcahello/pull/641) · [3](https://github.com/orcasound/orcahello/pull/701)

### PAMGuard

**tool-app** · by PAMGuard project (University of St Andrews and partners) · memory need unknown · runs on cpu · licence: GPL-3.0 · released 2022 · active

- **What it does:** Open-source Java program for detecting, classifying and localising marine mammal and other bioacoustic signals in real time or in large datasets, with detector modules and visual checking tools.
- **Good at:** Real-time operation on a standard laptop for surveys and mitigation, plus review displays for human analysts.
- **Weak at:** Setup and module configuration are fiddly; issues show detector warnings and data-acquisition errors.
- **Research note (no link, unverified):** The most-discussed issues are a data reset after a DAQ error, a Debian installer scaling problem and detector error messages.
- **Links:** [Repo](https://github.com/PAMGuard/PAMGuard) · [Home](http://www.pamguard.org)
- **Popularity:** 77 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “PAMGuard is a bioacoustics analysis program designed for use in real time research contexts and for the processing of large datasets.” “PAMGuard is a modular program with two modes; real-time and viewer.” [source](https://github.com/PAMGuard/PAMGuard)
- **Discussions that name it:** [1](https://github.com/PAMGuard/PAMGuard/issues/241) · [2](https://github.com/PAMGuard/PAMGuard/issues/373)

### Perch 2.0

**neural-model** · by Google DeepMind · about 100M (inferred from a 409 MB fp32 file; not stated by Google) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** Classifies about 14,800 classes (mostly birds, plus frogs, insects and some mammals) from 5-second, 32 kHz clips and emits 1,536-number embeddings built to be linearly separable. Google's NeurIPS 2025 workshop paper shows those embeddings transfer to underwater tasks such as baleen whale species and killer whale populations.
- **Good at:** Few-label transfer: a linear classifier or an agile-modelling loop on its embeddings gets a new marine classifier going quickly, even though it saw almost no underwater audio. Community TFLite and ONNX conversions run on a Raspberry Pi 5.
- **Weak at:** Species logits are uncalibrated and unreliable for rare species, so thresholds need tuning on your own data. It has no dedicated whale output classes, and some killer whale ecotypes stay intermixed in the embeddings. The first released SavedModel only ran on GPU.
- **What people say:** A user trying it on a CPU-only work laptop hit an error; the maintainer replied that the SavedModel change made it GPU-only and later posted a CPU-compatible version on Kaggle Models. Community quantised builds (fp16 about 205 MB, int8 about 105 MB) are aimed at Raspberry Pi 4 and 5.
- **Links:** [Hugging Face](https://huggingface.co/cgeorgiaw/Perch) · [Repo](https://github.com/google-research/perch-hoplite) · [Paper](https://arxiv.org/abs/2512.03219) · [Home](https://research.google/blog/how-ai-trained-on-birds-is-surfacing-underwater-mysteries/)
- **Family** (as declared on Hugging Face): others here built on it: [Perch 2.0 (and Perch-Hoplite)](../speech-audio/bioacoustics-birds-bats-wildlife.md#perch-20-and-perch-hoplite)
- **Discussion:** [1](https://github.com/google-research/perch-hoplite/issues/35) · [2](https://huggingface.co/ernensbjorn/perch-v2-int8-tflite)
- **Popularity:** 134 GitHub stars · 11 Hugging Face likes · 198 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Perch is a bioacoustics model trained to classify nearly 15,000 species and generate audio embeddings that are useful for a variety of downstream applications (such as individual identification or estimating coral reef health).” [source](https://huggingface.co/cgeorgiaw/Perch)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Perch makes predictions for most bird species as well as a variety of frogs, crickets, grasshoppers and mammals.” [source](https://huggingface.co/cgeorgiaw/Perch)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “But note that the output logits for species are uncalibrated and possibly unreliable for rare species, and we recommend that you use your own data to tune detection thresholds.” [source](https://huggingface.co/cgeorgiaw/Perch)

### Perch-Hoplite

**library** · by Google Research · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-11 · active

- **What it does:** Stores large volumes of audio embeddings in a vector database and runs an agile-modelling loop on top: search by example, label results, train a linear classifier, repeat. Includes a model zoo wrapper so Perch, SurfPerch, the whale model and BirdNET can all feed it.
- **Good at:** Turning a big unlabelled hydrophone archive into a working classifier for a new sound in a short session after the one-off embedding pass.
- **Weak at:** Embedding a large archive takes a while up front; maintainers call the older Perch repo partly out of date and point to Hoplite for practical use.
- **What people say:** Issue threads are mostly about install and database edge cases (stereo query audio, duplicate windows) and the CPU-only Perch 2.0 request, which was fixed by updating the dependency to TF 2.20.
- **Links:** [Repo](https://github.com/google-research/perch-hoplite)
- **Discussion:** [1](https://github.com/google-research/perch-hoplite/issues/35)
- **Popularity:** 134 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45396004) · [2](https://github.com/google-research/perch-hoplite/issues/80)

### Raven Pro and Raven Lite

**tool-app** · by Cornell Lab of Ornithology · memory need unknown · runs on cpu · licence: Proprietary. Raven Lite is free; Raven Pro is paid (vendor page gives a range of $50 to $800; licence terms not shown) · released unknown · active

- **What it does:** Desktop sound analysis software with a band-limited energy detector and a Learning Detector that runs ML models (examples include BirdNET, blue whale and North Atlantic right whale models), with spreadsheet-style selection tables.
- **Good at:** Manual annotation and checking detector output against human labels; its table format is widely used in the field.
- **Weak at:** Closed source and mostly a viewer and annotation tool, not a model.
- **Links:** [Home](https://www.ravensoundsoftware.com/software/raven-pro/)

### BioLingual

**neural-model** · by Earth Species Project (David Robinson et al.) · n/a (CLAP architecture) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Not stated on the Hugging Face card · released 2023-07 · stale

- **What it does:** A CLAP-style audio-text model trained on the AnimalSpeak dataset, so you can score recordings against text descriptions of animal sounds without training a classifier.
- **Good at:** Zero-shot tagging and audio-to-text retrieval across many animal groups.
- **Weak at:** Hub repo not updated since 2023; zero-shot labels on hydrophone data are untested against purpose-built detectors, so check on your own recordings.
- **Research note (no link, unverified):** Roughly 100K downloads on Hugging Face suggest it is used as an embedding backbone; no forum threads read.
- **Links:** [Hugging Face](https://huggingface.co/davidrrobinson/BioLingual)
- **Popularity:** 9 Hugging Face likes · 4,739 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “An audio-text model for bioacoustics based on contrastive language-audio pretraining.” [source](https://huggingface.co/davidrrobinson/BioLingual)
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use this model for bioacoustic zero shot audio classification, or for fine-tuning on bioacoustic tasks.” [source](https://huggingface.co/davidrrobinson/BioLingual)

### ORCA-SPOT

**neural-model** · by Christian Bergler (FAU Erlangen) · about 11M (ResNet18-based) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2019 · stale

- **What it does:** Killer whale sound detection toolkit using a ResNet18-style CNN on spectrograms.
- **Good at:** A compact, trainable orca detector with a published method.
- **Weak at:** Last pushed in 2022; ANIMAL-SPOT is its more general successor.
- **Links:** [Repo](https://github.com/ChristianBergler/ORCA-SPOT)
- **Popularity:** 30 GitHub stars · licence on record: GPL-3.0

### SurfPerch

**neural-model** · by Google Research / UCL · n/a (about 128 MB download) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-4.0 (Zenodo record) · released 2024-04 · superseded

- **What it does:** Embedding model trained on birds, tropical reef recordings (the ReefSet library) and general audio, for classifying reef sounds and judging reef health with few labels.
- **Good at:** Reef soundscapes and fish or snapping-shrimp style events when you only have a small labelled set; the Zenodo record ships a tutorial notebook.
- **Weak at:** Reef library is small next to bird libraries, and Google's later paper recommends Perch 2.0 embeddings over it for new marine classifiers.
- **Research note (no link, unverified):** UCL and Google presented it as quickly trainable on a handful of examples. No independent forum threads found.
- **Links:** [Repo](https://github.com/google-research/perch) · [Paper](https://arxiv.org/abs/2404.16436) · [Home](https://zenodo.org/records/11060189)
- **Popularity:** 412 GitHub stars · licence on record: Apache-2.0

## Where to watch

- google-research/perch and perch-hoplite on GitHub
- Google Research blog (bioacoustics and whale posts)
- Kaggle Models google/ namespace for Perch, SurfPerch and multispecies whale
- Earth Species Project (AVES, NatureLM-audio)
- Orcasound and ai4orcas.net
- NeurIPS AI for Non-Human Animal Communication workshop
- PAMGuard releases
