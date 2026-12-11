# Model merging toolkits (mergekit, evolutionary and task-arithmetic merges)

*Family: [Runtimes, tooling & serving](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-10*

Combines the weights of two or more models, usually fine-tunes of one base model, into a single checkpoint with no further gradient training, using averaging, sign-aware or sparse task-vector arithmetic, or evolutionary search over merge recipes.

**Uses:** Average two or three same-base chat fine-tunes into one checkpoint that runs on the same runtime; Apply a TIES or DARE merge that keeps the strongest deltas from several domain fine-tunes; Add or remove a single behaviour from a model with task-vector arithmetic; Search merge recipes with an evolutionary loop and check each candidate on a target task; Build a small mixture-of-experts model from dense checkpoints with the same architecture; Blend two models of different architecture by training a target model on their outputs (knowledge fusion)

## State of play

Weight-space merging is now a routine step in open-model work, and mergekit is the most used toolkit for it; it supports linear averaging, SLERP, TIES, DARE and task-arithmetic recipes from one YAML file. Merges run on a CPU or a single GPU, which makes them much cheaper than training, but the quality of a merge depends heavily on the recipe and on how close the source models are to one base. Evolutionary search, from Sakana AI's 2024 release and smaller packages such as Mergenetic, automates the recipe choice at the cost of many evaluation runs. Knowledge-fusion methods such as FuseLLM and FuseChat go further by training on the outputs of models with different architectures, which needs real compute. The licence of mergekit changed: it moved to a Business Source License for a period and returned to LGPL-3.0 in October 2025, so older tags and forks carry different terms.

## What's still missing

There is no reliable way to predict from the recipe alone whether a merge will keep the abilities users need, so each merge needs a test on the target tasks. Evolutionary search is costly and its repositories are mostly research releases. Merging models from different base families is limited to methods that train, and the merged model inherits the restrictive licence of any source model. Several community packages are old or unmaintained, and the notebook wrappers depend on upstream code that moves quickly.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [DARE (Drop And REscale)](#dare-drop-and-rescale) | classical-method | ? | ? | cpu, nvidia, apple | method (published); licence follows the implementation used | maintained |
| [Evolutionary Model Merge (Sakana AI)](#evolutionary-model-merge-sakana-ai) | classical-method | ? | ? | nvidia | Repository licence not confirmed from the top-level file; included model licences vary | maintained |
| [FuseChat](#fusechat) | classical-method | ? | ? | nvidia | Apache-2.0 (model cards; repository file not opened) | maintained |
| [FuseLLM (knowledge fusion of LLMs)](#fusellm-knowledge-fusion-of-llms) | classical-method | ? | ? | nvidia | Apache-2.0 (model cards; repository file not opened) | maintained |
| [LazyMergekit](#lazymergekit) | tool-app | ? | ? | cpu, nvidia | unknown (notebook; check the notebook's terms) | maintained |
| [mergekit](#mergekit) | library | ? | ? | cpu, nvidia, apple | LGPL-3.0 (returned to LGPL-3.0 in October 2025 after a period under the Business Source License) | active |
| [mergekitty](#mergekitty) | library | ? | ? | cpu, nvidia, apple | LGPL-3.0-or-later | maintained |
| [Model soups](#model-soups) | classical-method | ? | ? | cpu, nvidia, apple | method (published); licence follows the implementation used | maintained |
| [Model Stock](#model-stock) | classical-method | ? | ? | cpu, nvidia, apple | method (published); licence follows the implementation used | maintained |
| [Task arithmetic](#task-arithmetic) | classical-method | ? | ? | cpu, nvidia, apple | method (published); licence follows the implementation used | maintained |
| [TIES-Merging](#ties-merging) | classical-method | ? | ? | cpu, nvidia, apple | method (published); licence follows the implementation used | maintained |
| [Mergenetic](#mergenetic) | library | ? | ? | cpu, nvidia | Apache-2.0 | stale |
| [mergoo](#mergoo) | library | ? | ? | cpu, nvidia | LGPL (version not confirmed on the PyPI page) | stale |

## Entries

### DARE (Drop And REscale)

**classical-method** · by Yu et al. (academic) · memory need unknown · runs on cpu, nvidia, apple · licence: method (published); licence follows the implementation used · released 2023-11 · maintained

- **What it does:** Merging step that randomly drops most delta parameters of a fine-tune and rescales the rest before adding them to the base, often used together with TIES.
- **Good at:** Adding a second fine-tune's abilities to a base model with a sparse delta.
- **Weak at:** Random dropping can remove needed detail, so results depend on the drop rate and on the models chosen.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2311.03099)

### Evolutionary Model Merge (Sakana AI)

**classical-method** · by Sakana AI · memory need unknown · runs on nvidia · licence: Repository licence not confirmed from the top-level file; included model licences vary · released 2024-03 · maintained

- **What it does:** Method and release that searches over merge recipes, such as layer mixes and blend weights, with an evolutionary algorithm and then scores candidate merges on target tasks.
- **Good at:** Finding a merge that does well on a chosen task without gradient training of the merged model.
- **Weak at:** The search needs repeated evaluation runs, so cost grows quickly; the repository is a research release tied to the 2024 paper.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/SakanaAI/evolutionary-model-merge) · [Paper](https://arxiv.org/abs/2403.13187)
- **Popularity:** 1,440 GitHub stars · licence on record: Apache-2.0

### FuseChat

**classical-method** · by FuseAI · memory need unknown · runs on nvidia · licence: Apache-2.0 (model cards; repository file not opened) · released 2024-02 · maintained

- **What it does:** Knowledge-fusion approach for chat models of different sizes, with later FuseChat releases using preference optimisation to fuse responses.
- **Good at:** Building a chat model from several chat sources of unequal size.
- **Weak at:** Like FuseLLM it needs a training pass, and the published models are tied to specific base families.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/fanqiwan/FuseAI) · [Paper](https://arxiv.org/abs/2402.16107) · [Home](https://huggingface.co/FuseAI)

### FuseLLM (knowledge fusion of LLMs)

**classical-method** · by FuseAI · memory need unknown · runs on nvidia · licence: Apache-2.0 (model cards; repository file not opened) · released 2024-01 · maintained

- **What it does:** Knowledge-fusion method that trains a target model to absorb the output distributions of several source LLMs with different architectures.
- **Good at:** Combining the strengths of differently built source models into one target model.
- **Weak at:** Training is needed, so it costs far more than a weight average, and the result depends on the source models chosen.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/fanqiwan/FuseLLM) · [Paper](https://arxiv.org/abs/2401.10491) · [Home](https://huggingface.co/FuseAI)

### LazyMergekit

**tool-app** · by Maxime Labonne (community) · memory need unknown · runs on cpu, nvidia · licence: unknown (notebook; check the notebook's terms) · released 2024-01 · maintained

- **What it does:** Notebook wrapper that runs mergekit merges and mixture-of-experts merges from a Colab or local Python session with a few form fields.
- **Good at:** Trying a merge without writing a recipe file by hand.
- **Weak at:** It depends on mergekit's behaviour, and notebook dependencies drift over time.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://huggingface.co/blog/mlabonne/merge-models)

### mergekit

**library** · by Arcee AI · memory need unknown · runs on cpu, nvidia, apple · licence: LGPL-3.0 (returned to LGPL-3.0 in October 2025 after a period under the Business Source License) · released 2023-10 · active

- **What it does:** Toolkit that combines the weights of several same-architecture language models, with methods such as linear averaging, SLERP, TIES, DARE and task arithmetic, driven by a YAML recipe.
- **Good at:** Producing a merged model from a short recipe on a CPU or one GPU, and building mixture-of-experts merges from dense models.
- **Weak at:** Merges need the source models in full precision or large memory during the run, and results vary widely with the chosen recipe; the licence history means older tags carry different terms.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/arcee-ai/mergekit) · [Paper](https://arxiv.org/abs/2403.13257) · [Home](https://pypi.org/project/mergekit/)
- **Popularity:** 7,500 GitHub stars · licence on record: LGPL-3.0

### mergekitty

**library** · by allura-org (community) · memory need unknown · runs on cpu, nvidia, apple · licence: LGPL-3.0-or-later · released 2025-02 · maintained

- **What it does:** Community fork of mergekit created from the last LGPL-licensed commit before the Business Source License period, kept as an installable package.
- **Good at:** Users who want the LGPL-licensed mergekit codebase with a separate release history.
- **Weak at:** It is a fork, so features and fixes can drift from the upstream project.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/allura-org/mergekitty) · [Home](https://pypi.org/project/mergekitty/)

### Model soups

**classical-method** · by Wortsman et al. (academic) · memory need unknown · runs on cpu, nvidia, apple · licence: method (published); licence follows the implementation used · released 2022-03 · maintained

- **What it does:** Averaging the weights of several fine-tunes that start from the same pretrained model, keeping inference cost equal to a single model.
- **Good at:** Combining runs that differ only in hyperparameters or data order into one checkpoint.
- **Weak at:** Averaging works best for fine-tunes from one starting point, and it does not combine different base models.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2203.05482)

### Model Stock

**classical-method** · by Jang et al. (academic) · memory need unknown · runs on cpu, nvidia, apple · licence: method (published); licence follows the implementation used · released 2024-03 · maintained

- **What it does:** Weight-averaging method that uses the geometry of a few fine-tuned models to pick a merge that stays close to the pretrained weights.
- **Good at:** Producing a strong merged checkpoint from only a handful of fine-tunes.
- **Weak at:** It needs several fine-tunes from one base, and its benefit over simple averaging depends on the task mix.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2403.19522)

### Task arithmetic

**classical-method** · by Ilharco et al. (academic) · memory need unknown · runs on cpu, nvidia, apple · licence: method (published); licence follows the implementation used · released 2022-12 · maintained

- **What it does:** Method that forms a task vector as the difference between a fine-tuned model and its base, then adds, subtracts or scales these vectors to edit model behaviour.
- **Good at:** Adding or removing a single skill from a model by weight arithmetic, and building multi-task models with simple sums.
- **Weak at:** Vectors from unrelated tasks can interfere, and negation edits can damage general ability.
- **What people say:** One commenter suggests task arithmetic as a way to combine task-specific models after training, pointing to the NeurIPS 2023 paper.
- **Links:** [Paper](https://arxiv.org/abs/2212.04089)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42294516)

### TIES-Merging

**classical-method** · by Yadav et al. (academic) · memory need unknown · runs on cpu, nvidia, apple · licence: method (published); licence follows the implementation used · released 2023-06 · maintained

- **What it does:** Merging method that trims small task-vector entries, resolves sign conflicts between fine-tunes and then averages the rest, to reduce interference between merged tasks.
- **Good at:** Combining several fine-tunes of one base model without retraining.
- **Weak at:** Gains depend on the task mix; it is a weight-space method with no guarantee that all skills survive.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2306.01708)

### Mergenetic

**library** · by Tommaso Mencattini (community) · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-05 · stale

- **What it does:** Python library for evolutionary search over model merges, offering a simple way to run such searches on Hugging Face models.
- **Good at:** Trying evolutionary merge searches with a small Python API.
- **Weak at:** Latest PyPI release is from 2025-05, and the search cost is the same as for other evolutionary methods.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/tommasomncttn/mergenetic) · [Home](https://pypi.org/project/mergenetic/)

### mergoo

**library** · by Leeroo AI · memory need unknown · runs on cpu, nvidia · licence: LGPL (version not confirmed on the PyPI page) · released 2024-04 · stale

- **What it does:** Library that composes several fine-tuned experts into one mixture-of-experts model, with a routing layer trained or selected for the merged model.
- **Good at:** Building a small mixture-of-experts model from existing fine-tuned checkpoints.
- **Weak at:** The latest PyPI release is from 2024-06, and routing layers add training that a pure weight merge does not need.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Leeroo-AI/mergoo) · [Home](https://pypi.org/project/mergoo/)

## Where to watch

- <https://pypi.org/project/mergekit/>
- <https://arxiv.org/abs/2403.13257>
- <https://arxiv.org/abs/2403.13187>
- <https://huggingface.co/blog/mlabonne/merge-models>
- <https://pypi.org/project/mergenetic/>
