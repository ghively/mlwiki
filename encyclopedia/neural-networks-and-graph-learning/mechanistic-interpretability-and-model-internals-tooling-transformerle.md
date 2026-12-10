# Mechanistic interpretability and model-internals tooling (TransformerLens, nnsight, SAELens, Gemma Scope, Netron)

*Family: [Neural networks and graph learning](README.md) · 16 entries · maturity: moving-fast · researched 2026-12-10*

Software and pretrained artefacts that let people read, record, edit and trace the activations and internal features of a neural network, along with viewers for model files.

**Uses:** Recording residual-stream activations of a small open model at chosen layers and patching them to test a hypothesis; Training or loading sparse autoencoders on a model's activations to find candidate features; Running causal interventions on a model's internal states with a tracing API on a single machine; Tracing which earlier features contribute to a given output token with attribution graphs; Inspecting a model's graph, layers and tensor shapes in a viewer before conversion or deployment; Comparing the layer-by-layer predictions of a model with a tuned lens

## State of play

Mechanistic interpretability has settled on a few open libraries that run on one machine. TransformerLens gives hook-level access to many open transformer architectures, while nnsight and pyvene offer tracing and intervention APIs that can run locally or against shared inference. Sparse autoencoders are the most common feature-finding method, and SAELens loads and trains them and includes support for Google's Gemma Scope releases. Public SAE sets now cover Gemma 2 and Gemma 3, Llama 3.1 and Llama 3.3, and circuit tracing uses transcoders published for Gemma-family models. Neuronpedia offers a browser front end for feature and attribution-graph exploration, and Netron remains the standard viewer for inspecting saved model graphs. Much of the recent activity concerns making attribution graphs and SAE features reproducible across model versions.

## What's still missing

Pretrained SAEs exist only for a limited set of models, and each release covers its own layers and widths, so results do not transfer between models. Some public SAE sets come with restrictive model licences, and Goodfire's demo tools and API are reported as deprecated. Circuit-tracing workflows need transcoders and enough memory for attribution passes, which pushes larger models out of reach on one machine. Several interpretability libraries have uneven maintenance, so check the latest release date before depending on one.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Captum](#captum) | library | ? | ? | cpu, nvidia, apple | BSD-3-Clause | active |
| [circuit-tracer](#circuit-tracer) | library | ? | ? | nvidia | unknown (check the package repository) | active |
| [Gemma Scope (Gemma 2 SAEs)](#gemma-scope-gemma-2-saes) | neural-model | ? | ? | nvidia, cpu | CC-BY-4.0 | maintained |
| [Gemma Scope 2 (Gemma 3 SAEs and transcoders)](#gemma-scope-2-gemma-3-saes-and-transcoders) | neural-model | ? | ? | nvidia, cpu | CC-BY-4.0 | active |
| [Goodfire open SAEs for Llama 3](#goodfire-open-saes-for-llama-3) | neural-model | ? | ? | nvidia, cpu | Llama community licence (see each model card) | maintained |
| [Inseq](#inseq) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Llama Scope](#llama-scope) | neural-model | ? | ? | nvidia, cpu | Apache-2.0 | maintained |
| [Netron](#netron) | tool-app | ? | ? | cpu, browser, apple, nvidia | MIT | active |
| [Neuronpedia](#neuronpedia) | tool-app | ? | ? | cpu, nvidia, browser | MIT (per the project's reported licence; check the repository) | active |
| [nnsight](#nnsight) | library | ? | ? | cpu, nvidia, apple | MIT | active |
| [pyvene](#pyvene) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 | maintained |
| [SAELens](#saelens) | library | ? | ? | nvidia, cpu, apple | MIT | active |
| [TensorBoard](#tensorboard) | tool-app | ? | ? | cpu, nvidia, apple | Apache-2.0 | active |
| [TransformerLens](#transformerlens) | library | ? | ? | cpu, nvidia, apple | MIT | active |
| [Tuned lens](#tuned-lens) | library | ? | ? | cpu, nvidia, apple | MIT | stale |
| [vit-prisma](#vit-prisma) | library | ? | ? | cpu, nvidia | MIT | stale |

## Entries

### Captum

**library** · by PyTorch · memory need unknown · runs on cpu, nvidia, apple · licence: BSD-3-Clause · released 2019-09 · active

- **What it does:** A PyTorch library implementing attribution methods such as integrated gradients and layer-wise relevance for model interpretability.
- **Good at:** Feature-attribution baselines for classification and tabular or vision models in PyTorch.
- **Weak at:** Attribution methods are not circuit-level; results need careful interpretation for generative models.
- **What people say:** One thread reports an error when using Captum integrated gradients to find influential words in a BERT text classifier.
- **Links:** [Repo](https://pypi.org/project/captum/) · [Home](https://captum.ai)
- **Discussion:** [1](https://stackoverflow.com/questions/79247672)

### circuit-tracer

**library** · by Anthropic (with Decode Research and Neuronpedia) · memory need unknown · runs on nvidia · licence: unknown (check the package repository) · released 2025-05 · active

- **What it does:** A library for building attribution graphs of cross-layer transcoder features that explain how a model reached a particular output.
- **Good at:** Producing and sharing attribution graphs for supported open-weight models, including Gemma-family transcoders.
- **Weak at:** Needs enough GPU memory for attribution passes; graphs are tied to the transcoders available for each model.
- **What people say:** One commenter links an arXiv paper that applies Circuit Tracer to Gemma-2-2b to analyse how a model detects software vulnerabilities.
- **Links:** [Repo](https://pypi.org/project/circuit-tracer/) · [Home](https://www.anthropic.com/research/open-source-circuit-tracing)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48666585)

### Gemma Scope (Gemma 2 SAEs)

**neural-model** · by Google DeepMind · memory need unknown · runs on nvidia, cpu · licence: CC-BY-4.0 · released 2024-08 · maintained

- **What it does:** A public suite of JumpReLU sparse autoencoders trained on the layers of Gemma 2 base models.
- **Good at:** Feature analysis on Gemma 2 without training SAEs from scratch.
- **Weak at:** Covers Gemma 2 models only, so it does not transfer to other architectures.
- **What people say:** Users ask which SAE checkpoint to use, since the canonical default folder was removed and file names are hard to match to a configuration. One thread asks for release IDs or hashes so that a downloaded params file can be traced to its variant.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-scope) · [Paper](https://arxiv.org/abs/2408.05147) · [Home](https://deepmind.google/models/gemma/gemma-scope/)
- **Discussion:** [1](https://huggingface.co/google/gemma-scope/discussions/9) · [2](https://huggingface.co/google/gemma-scope/discussions/10)

### Gemma Scope 2 (Gemma 3 SAEs and transcoders)

**neural-model** · by Google DeepMind · memory need unknown · runs on nvidia, cpu · licence: CC-BY-4.0 · released 2025-12 · active

- **What it does:** SAEs and transcoders for Gemma 3 base and instruction-tuned models at several sizes, with skip and cross-layer transcoders.
- **Good at:** Analysis of Gemma 3 internals with a SAELens-compatible format.
- **Weak at:** The repository holds metadata and links rather than model weights for every variant; check the model card for exact file layouts.
- **What people say:** One thread reports that the example release name for Gemma SAEs in the documentation fails, and says the correct name differs.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-scope-2) · [Home](https://ai.google.dev/gemma/docs/gemma_scope)
- **Discussion:** [1](https://huggingface.co/google/gemma-scope-2/discussions/2)
- **Popularity:** 97 Hugging Face likes · licence on record: cc-by-4.0

### Goodfire open SAEs for Llama 3

**neural-model** · by Goodfire · memory need unknown · runs on nvidia, cpu · licence: Llama community licence (see each model card) · released 2025-01 · maintained

- **What it does:** Released sparse autoencoders for Llama 3.1 8B Instruct and Llama 3.3 70B Instruct, hosted on Hugging Face.
- **Good at:** Feature analysis on instruction-tuned Llama 3 models without training an SAE.
- **Weak at:** The company's demo tool and API are reported as deprecated, so the weights are the main remaining artefact; licence terms follow Llama.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Goodfire/Llama-3.1-8B-Instruct-SAE-l19) · [Home](https://www.goodfire.ai/blog/sae-open-source-announcement)

### Inseq

**library** · by Inseq team · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2022-12 · maintained

- **What it does:** A library for attributing the output tokens of sequence-generation models to their input tokens with several attribution methods.
- **Good at:** Token-level attribution for translation and text generation models on a single machine.
- **Weak at:** Attribution quality depends on the method chosen; interpretation still requires expertise.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/inseq-team/inseq) · [Home](https://inseq.org)

### Llama Scope

**neural-model** · by OpenMOSS-Team (Fudan University) · memory need unknown · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-10 · maintained

- **What it does:** A set of top-k sparse autoencoders covering the residual stream and sublayers of Llama-3.1-8B, at two feature widths.
- **Good at:** Reusing published features for Llama-3.1-8B without training a full SAE suite.
- **Weak at:** Covers one base model; the model card advises against some attention-output checkpoints.
- **What people say:** One thread asks whether SAELens supports Llama Scope; the reply points to the pretrained names list and says SAE.from_pretrained should work.
- **Links:** [Hugging Face](https://huggingface.co/OpenMOSS-Team/Llama-Scope) · [Paper](https://huggingface.co/papers/2410.20526)
- **Discussion:** [1](https://huggingface.co/OpenMOSS-Team/Llama-Scope/discussions/1)

### Netron

**tool-app** · by Lutz Roeder (community) · memory need unknown · runs on cpu, browser, apple, nvidia · licence: MIT · released 2024-09 · active

- **What it does:** A viewer that draws the graph, layers, tensors and attributes of saved neural network model files in many formats.
- **Good at:** Inspecting exported ONNX, TensorFlow, PyTorch and other model files without writing code.
- **Weak at:** Shows structure rather than activations; large graphs can be slow to render.
- **What people say:** Users ask how to read the input and output node names and shapes of converted TFLite, ONNX and TensorFlow files, and Netron is often named as the way to see them. One thread reports that the graph Netron displays changes with the save method used for a TensorFlow model.
- **Links:** [Repo](https://pypi.org/project/netron/) · [Home](https://netron.app)
- **Discussion:** [1](https://stackoverflow.com/questions/65824714) · [2](https://stackoverflow.com/questions/50646958) · [3](https://stackoverflow.com/questions/64794378) · [4](https://stackoverflow.com/questions/57264865)

### Neuronpedia

**tool-app** · by Decode Research · memory need unknown · runs on cpu, nvidia, browser · licence: MIT (per the project's reported licence; check the repository) · released 2024-11 · active

- **What it does:** A web platform for exploring SAE features and attribution graphs, which can also be self-hosted with your own models and data.
- **Good at:** Browsing feature explanations and interactive attribution graphs without local setup; self-hosting for private work.
- **Weak at:** Self-hosting needs a server and GPU for model inference; the hosted service has its own limits.
- **What people say:** One commenter lists Neuronpedia as the hosting site for interactive demos of an explanation method and an attribution-graph tool.
- **Links:** [Repo](https://pypi.org/project/neuronpedia/) · [Home](https://docs.neuronpedia.org/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49761900)

### nnsight

**library** · by NDIF (National Deep Inference Fabric) · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2023-10 · active

- **What it does:** A tracing API for reading and editing the internals of PyTorch models, usable on a local model or against remote inference through NDIF.
- **Good at:** Local runs with a simple context-manager syntax; the same code can later target larger hosted models.
- **Weak at:** Remote mode depends on an external service; local runs are limited by the machine's memory.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://pypi.org/project/nnsight/) · [Paper](https://ndif.us) · [Home](https://nnsight.net/)

### pyvene

**library** · by Stanford NLP group · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-01 · maintained

- **What it does:** A library for defining causal interventions on model internals and for saving and reusing intervention configurations.
- **Good at:** Structured causal-abstraction experiments and reusable intervention setups.
- **Weak at:** Steeper learning curve than TransformerLens for simple activation edits; release cadence has slowed.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/stanfordnlp/pyvene.git) · [Home](https://stanfordnlp.github.io/pyvene)

### SAELens

**library** · by Decode Research · memory need unknown · runs on nvidia, cpu, apple · licence: MIT · released 2024-04 · active

- **What it does:** A library for training, loading and analysing sparse autoencoders on transformer activations, with a registry of pretrained SAEs.
- **Good at:** Loading published SAEs such as Gemma Scope and training new ones with standard settings.
- **Weak at:** Training SAEs on larger models needs substantial GPU memory and storage for activations.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://pypi.org/project/sae-lens/) · [Home](https://decoderesearch.github.io/SAELens)

### TensorBoard

**tool-app** · by Google (TensorFlow team) · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2017-02 · active

- **What it does:** A local dashboard for scalars, histograms, graphs and embeddings logged during training.
- **Good at:** Logging and comparing training runs and inspecting embedding projections on one machine.
- **Weak at:** Not designed for activation-level interpretability; the graph view is for training graphs.
- **What people say:** Commenters find TensorBoard dated: one says it seems to be on life support and has been extending their own log reader with Claude. Another, the author of a competing tracker, says that past a few hundred experiments the limit is structure for managing many runs, not speed.
- **Links:** [Home](https://pypi.org/project/tensorboard/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50214501) · [2](https://news.ycombinator.com/item?id=47076503)

### TransformerLens

**library** · by community · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2022-12 · active

- **What it does:** A transformer implementation that exposes every internal activation through named hooks so that activations can be read, cached and edited.
- **Good at:** Activation caching and patching on the open architectures it supports; a common starting point for interpretability notebooks.
- **Weak at:** Model support is limited to implemented architectures; it is not built for sharded or very large models.
- **What people say:** One commenter calls TransformerLens the leading open-source tool for model-internals work, noting it loads dozens of models and supports hooks for activations. Another paper author notes their attribution-graph tool builds on similar introspection libraries such as TransformerLens.
- **Links:** [Repo](https://pypi.org/project/transformer-lens/) · [Home](https://transformerlensorg.github.io/TransformerLens/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40107782) · [2](https://news.ycombinator.com/item?id=44131329)

### Tuned lens

**library** · by community (AlignmentResearch repository) · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2023-03 · stale

- **What it does:** Learned affine probes that decode a transformer's intermediate residual stream into vocabulary predictions layer by layer.
- **Good at:** Following how predictions form across layers, with fewer distortions than raw unembedding.
- **Weak at:** Probes must be trained per model; the PyPI release is from 2023-07.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2303.08112) · [Home](https://pypi.org/project/tuned-lens/)

### vit-prisma

**library** · by community (Sonia Joseph and collaborators) · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2024-02 · stale

- **What it does:** A vision-transformer library that exposes activation hooks in the style of TransformerLens for interpretability work.
- **Good at:** Hook-based activation access for ViT models in research notebooks.
- **Weak at:** The PyPI release is from 2024-03 and coverage of newer ViT variants is limited.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/vit-prisma/)

## Where to watch

- <https://pypi.org/project/transformer-lens/>
- <https://pypi.org/project/sae-lens/>
- <https://pypi.org/project/circuit-tracer/>
- <https://huggingface.co/google/gemma-scope-2>
- <https://pypi.org/project/nnsight/>
- <https://nnsight.net/>
- <https://www.anthropic.com/research/open-source-circuit-tracing>
- <https://docs.neuronpedia.org/>
