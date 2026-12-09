# Tabular deep learning trained per dataset (TabM, RealMLP, FT-Transformer, pytorch-frame)

*Family: [Time series, tabular & classic ML](README.md) · 11 entries · maturity: moving-fast · researched 2026-12-02*

Trains a small neural network from scratch on one table of rows and columns, as an alternative or partner to gradient-boosted trees.

**Uses:** Predicting a label from a spreadsheet-style dataset (churn, price, risk); Ensembling with LightGBM or XGBoost for competition-grade accuracy; Tables with mixed text, categorical and numeric columns via pytorch-frame; Fast per-dataset baselines on a laptop GPU or plain CPU

## State of play

The recent story is that plain MLPs with good tricks (numerical-feature embeddings, ensembling, tuned defaults) have caught up with attention-based models. TabM (an ensemble of MLPs sharing most weights) and RealMLP (an MLP with strong pre-tuned defaults, shipped in PyTabKit) are the two most-used modern picks, and both train on a modest GPU or CPU in minutes for typical tables. FT-Transformer is still the best-known attention baseline but is slower and heavier. Retrieval-style models (TabR, ModernNCA) look up similar training rows at prediction time. Everything here is trained per dataset, so there is no pretrained download; pretrained in-context tabular foundation models are a different group. Open problems are strong results on very small data, missing values and text columns without hand-made preprocessing, and the setup cost of each library's own data format.

## What's still missing

No single polished, pretrained or turnkey open model; every entry is trained per dataset. Weak spots are tiny datasets, missing values, long text columns and a shared data format. Hugging Face Hub holds almost none of these as downloadable weights.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [FT-Transformer (rtdl-revisiting-models)](#ft-transformer-rtdl-revisiting-models) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [ModernNCA](#modernnca) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [PyTorch Tabular](#pytorch-tabular) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [pytorch-frame](#pytorch-frame) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [RealMLP (via PyTabKit)](#realmlp-via-pytabkit) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [rtdl-num-embeddings](#rtdl-num-embeddings) | library | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [TabM](#tabm) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [TabR](#tabr) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [TALENT](#talent) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [NODE](#node) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | superseded |
| [TabNet (pytorch-tabnet)](#tabnet-pytorch-tabnet) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### FT-Transformer (rtdl-revisiting-models)

**neural-model** · by Yandex Research · n/a (a few million) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2021-06 · maintained

- **What it does:** Turns every column into a token and runs a transformer over them. The repo now offers a clean PyTorch package of FT-Transformer, ResNet and MLP baselines.
- **Good at:** A well-known, readable attention baseline for mixed numeric and categorical data; many tutorials and re-implementations exist.
- **Weak at:** Slower and heavier than tuned MLPs on wide tables; later papers (TabM, RealMLP) report it behind simpler nets; the repo's last push was in late 2024.
- **What people say:** Issues show users struggling to turn their own CSV into the repo's expected format and getting constant predictions on toy binary tasks, which points to setup rather than model problems. No data-preparation helper is provided in the repo.
- **Links:** [Repo](https://github.com/yandex-research/rtdl-revisiting-models) · [Paper](https://arxiv.org/abs/2106.11959) · [Home](https://pypi.org/project/rtdl-revisiting-models/)
- **Discussion:** [1](https://github.com/yandex-research/rtdl-revisiting-models/issues/3) · [2](https://github.com/yandex-research/rtdl-revisiting-models/issues/46)
- **Popularity:** 378 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/yandex-research/rtdl-revisiting-models/issues/22) · [2](https://github.com/yandex-research/rtdl-revisiting-models/issues/27) · [3](https://github.com/yandex-research/rtdl-revisiting-models/issues/28)

### ModernNCA

**neural-model** · by LAMDA (Nanjing University) · n/a (small) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-07 · maintained

- **What it does:** A modernised neighbourhood-components model that learns a distance and predicts from nearest training rows; its code is part of the TALENT toolkit.
- **Good at:** A simple, retrieval-style baseline that does well on several benchmark suites and is cheap to train.
- **Weak at:** Needs the training set at prediction time; the paper's own repo name was not found, so use it through TALENT.
- **What people say:** A TALENT issue asks for the ModernNCA and TALENT datasets to be released on Hugging Face (open); another raises that regression results look weaker than classification in a benchmark wrapper.
- **Links:** [Repo](https://github.com/LAMDA-Tabular/TALENT) · [Paper](https://arxiv.org/abs/2407.03257)
- **Discussion:** [1](https://github.com/LAMDA-Tabular/TALENT/issues/22) · [2](https://github.com/LAMDA-Tabular/TALENT/issues/64)
- **Popularity:** 874 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “ModernNCA: A deep tabular model inspired by traditional Neighbor Component Analysis, which makes predictions based on the relationships with neighbors in a learned embedding space.” [source](https://github.com/LAMDA-Tabular/TALENT)

### PyTorch Tabular

**library** · by community (Manu Joseph and contributors) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2021-01 · maintained

- **What it does:** A Lightning-based framework with a config-driven API over TabNet, NODE, FT-Transformer, GANDALF, category embedding nets and self-supervised pretraining.
- **Good at:** One consistent API for many architectures, with pandas input and built-in training loops.
- **Weak at:** Heavier configuration than a scikit-learn style tool; reports of save/load trouble on its self-supervised models.
- **What people say:** Issues include a request to publish on conda-forge and a bug saving the self-supervised tutorial model. The repo moved to a pytorch-tabular organisation.
- **Links:** [Repo](https://github.com/pytorch-tabular/pytorch_tabular) · [Home](https://pypi.org/project/pytorch-tabular/)
- **Discussion:** [1](https://github.com/pytorch-tabular/pytorch_tabular/issues/280) · [2](https://github.com/pytorch-tabular/pytorch_tabular/issues/167)
- **Popularity:** 1,697 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/pytorch-tabular/pytorch_tabular/pull/387) · [2](https://github.com/pytorch-tabular/pytorch_tabular/pull/106) · [3](https://github.com/pytorch-tabular/pytorch_tabular/pull/181)

### pytorch-frame

**library** · by PyG team (Kumo AI) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-10 · maintained

- **What it does:** A PyTorch library where a table is a TensorFrame with typed columns (numeric, categorical, text, image embeddings), and models like FT-Transformer, TabNet and ExcelFormer plug in.
- **Good at:** Multi-modal tables that mix text and numbers; a clean modular design and a Hugging Face text-embedder hook; plays with PyG graph models.
- **Weak at:** Its own data format; users hit friction with scikit-learn and skorch; the recent release rate is slow.
- **What people say:** A long-running issue asks for a scikit-learn compatible interface because skorch could not handle TensorFrames. As of the thread a contributor had a nearly complete pull request awaiting review.
- **Links:** [Repo](https://github.com/pyg-team/pytorch-frame) · [Home](https://pypi.org/project/pytorch-frame/)
- **Discussion:** [1](https://github.com/pyg-team/pytorch-frame/issues/147)
- **Popularity:** 801 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/pyg-team/pytorch-frame/pull/26)

### RealMLP (via PyTabKit)

**neural-model** · by Holzmueller, Grinsztajn, Steinwart (INRIA / Stuttgart) · n/a (MLP, a few hundred thousand to a few million weights) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-07 · active

- **What it does:** An improved MLP with meta-tuned default settings, delivered through the PyTabKit package with scikit-learn style classes. PyTabKit also wraps tuned LightGBM/XGBoost/CatBoost defaults, TabR, and ensemble and HPO helpers.
- **Good at:** Good results out of the box without a hyperparameter search; scikit-learn API; vectorized cross-validation for faster training.
- **Weak at:** The best settings use a long hyperparameter search plus ensembling that the authors themselves say can take very long; the README steers users to AutoGluon or TabArena for newer models and broader preprocessing.
- **What people say:** Issues show users asking for a time budget on the HPO variants (long fits with a fixed number of rounds) and for multi-target prediction. The README itself recommends AutoGluon when you want the best possible result.
- **Links:** [Repo](https://github.com/dholzmueller/pytabkit) · [Paper](https://arxiv.org/abs/2407.04491) · [Home](https://pypi.org/project/pytabkit/)
- **Discussion:** [1](https://github.com/dholzmueller/pytabkit/issues/26) · [2](https://github.com/dholzmueller/pytabkit/issues/17)
- **Popularity:** 409 GitHub stars · licence on record: Apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Missing numerical values are currently *not* allowed and need to be imputed beforehand.” [source](https://github.com/dholzmueller/pytabkit)
- **Discussions that name it:** [1](https://github.com/dholzmueller/pytabkit/issues/18)

### rtdl-num-embeddings

**library** · by Yandex Research · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2022-03 · maintained

- **What it does:** Drop-in PyTorch modules that turn each numeric column into a richer vector (piecewise-linear encoding, periodic embeddings) before the network. TabM and many recent tabular nets rely on these.
- **Good at:** Often lifts a plain MLP a long way; small and easy to add to your own model.
- **Weak at:** Only a building block, not a full pipeline; needs numeric-column preprocessing and binning choices.
- **Research note (no link, unverified):** It is mainly discussed through the papers that adopt it (TabM, TabR, RealMLP).
- **Links:** [Repo](https://github.com/yandex-research/rtdl-num-embeddings) · [Paper](https://arxiv.org/abs/2203.05556)
- **Popularity:** 424 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/yandex-research/rtdl-num-embeddings/issues/9) · [2](https://github.com/yandex-research/rtdl-num-embeddings/issues/10) · [3](https://github.com/yandex-research/rtdl-num-embeddings/issues/24) · [4](https://github.com/yandex-research/rtdl-num-embeddings/issues/14) · [5](https://github.com/yandex-research/rtdl-num-embeddings/issues/13)

### TabM

**neural-model** · by Yandex Research · n/a (an MLP ensemble sharing most weights; typically well under 10M) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-11 · active

- **What it does:** A parameter-efficient ensemble: many MLPs trained in parallel that share most of their weights, so the whole thing is close to one MLP in size. Ships as a small pip package (tabm) plus the paper's code.
- **Good at:** Strong accuracy on typical medium-size tables with little tuning; cheap to train and serve compared with other tabular deep nets; handles large datasets (the README mentions a run on 100M+ rows).
- **Weak at:** Slower than a plain MLP or a GBDT at inference; needs numeric-feature embeddings and sensible preprocessing; no built-in handling of text columns.
- **What people say:** The README lists several Kaggle solutions that used TabM, including a winning solution in a survival-prediction competition. The few GitHub issues are mostly about reproducing the paper (preprocessing code for Covertype, requests for full evaluation logs).
- **Links:** [Repo](https://github.com/yandex-research/tabm) · [Paper](https://arxiv.org/abs/2410.24210) · [Home](https://pypi.org/project/tabm/)
- **Discussion:** [1](https://github.com/yandex-research/tabm/issues/5) · [2](https://github.com/yandex-research/tabm/issues/14)
- **Popularity:** 1,152 GitHub stars · licence on record: Apache-2.0

### TabR

**neural-model** · by Yandex Research · n/a (a few million) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-07 · maintained

- **What it does:** An MLP with a retrieval step that looks up similar training rows and uses their labels while predicting, a neural take on nearest neighbours.
- **Good at:** Strong on tables where similar rows genuinely share outcomes; code is open and the idea carries into later retrieval models.
- **Weak at:** Has to keep the training set at inference time; the faiss dependency, which PyTabKit says is conda-only, complicates installs; heavier than TabM.
- **What people say:** A user asked how to predict on new data when no labels are available, since the usage example passes a y_test set.
- **Links:** [Repo](https://github.com/yandex-research/tabular-dl-tabr) · [Paper](https://arxiv.org/abs/2307.14338)
- **Discussion:** [1](https://github.com/yandex-research/tabular-dl-tabr/issues/4)
- **Popularity:** 335 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/yandex-research/tabular-dl-tabr/issues/24)

### TALENT

**library** · by LAMDA (Nanjing University) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-07 · active

- **What it does:** A toolbox and benchmark that bundles 35+ tabular deep-learning methods and many datasets behind one training interface.
- **Good at:** Trying many tabular networks quickly on your own data in one framework; reproducing published comparisons.
- **Weak at:** Research-code style; users ask for results on newer compute-hungry methods like TabPFNv2 and TabICL, and the README-level docs are thin for production use.
- **What people say:** An issue from a benchmark user asks for TALENT results on TabPFNv2 and TabICL, noting those are compute-intensive. Another reports regression results trailing classification when wrapped in their benchmark.
- **Links:** [Repo](https://github.com/LAMDA-Tabular/TALENT) · [Paper](https://arxiv.org/abs/2407.04057)
- **Discussion:** [1](https://github.com/LAMDA-Tabular/TALENT/issues/74) · [2](https://github.com/LAMDA-Tabular/TALENT/issues/64)
- **Popularity:** 874 GitHub stars · licence on record: MIT

### NODE

**neural-model** · by Yandex Research (Qwicen) · n/a (tens of millions possible) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2019-09 · superseded

- **What it does:** Neural Oblivious Decision Ensembles: a differentiable version of tree ensembles trained end to end.
- **Good at:** Historically a strong neural rival to boosted trees, and the basis of later GAM-style variants.
- **Weak at:** Large and slow; the original repo has had no push since January 2021, and newer MLP ensembles are simpler.
- **Research note (no link, unverified):** It now mostly lives on inside PyTorch Tabular as one of its model choices.
- **Links:** [Repo](https://github.com/Qwicen/node) · [Paper](https://arxiv.org/abs/1909.06312)
- **Popularity:** 535 GitHub stars · licence on record: MIT

### TabNet (pytorch-tabnet)

**neural-model** · by DreamQuark (community port of Google's TabNet) · n/a (hundreds of thousands to a few million) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019-10 · stale

- **What it does:** Attention-based feature selection at each step, with built-in feature importance. This is the popular PyTorch implementation, last pushed in late 2024.
- **Good at:** Built-in sparse feature importance and self-supervised pretraining; widely documented and easy to run.
- **Weak at:** Typically no better than tuned trees or newer MLPs, and the repo is no longer actively updated.
- **What people say:** A well-read issue found the Forest Cover example scored near the paper after a label-offset bug was fixed, but the reporter still found it weaker than XGBoost, LightGBM and a plain feed-forward net in their runs.
- **Links:** [Repo](https://github.com/dreamquark-ai/tabnet) · [Paper](https://arxiv.org/abs/1908.07442) · [Home](https://pypi.org/project/pytorch-tabnet/)
- **Discussion:** [1](https://github.com/dreamquark-ai/tabnet/issues/70)
- **Popularity:** 2,959 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=30635636) · [2](https://github.com/dreamquark-ai/tabnet/issues/240) · [3](https://github.com/dreamquark-ai/tabnet/issues/136) · [4](https://github.com/dreamquark-ai/tabnet/issues/197)

## Where to watch

- github.com/yandex-research (tabm, rtdl, tabr)
- github.com/dholzmueller/pytabkit
- github.com/LAMDA-Tabular/TALENT
- github.com/autogluon/tabarena (a living comparison of tabular models)
- r/MachineLearning
- Kaggle competition discussion pages
