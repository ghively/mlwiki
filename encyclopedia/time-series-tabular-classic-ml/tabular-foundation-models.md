# Tabular foundation models

*Family: [Time series, tabular & classic ML](README.md) · 19 entries · maturity: moving-fast · researched 2026-12-02*

Pretrained transformers that take your labelled table as context and predict new rows in one forward pass, with no training or hyperparameter search on your data.

**Uses:** Small and medium classification or regression tables; Quick strong baselines with no tuning; Missing-value imputation and outlier scoring on tables; Cold-start problems with few labelled rows; Drug and materials property tables

## State of play

Since TabPFN v2 appeared in Nature in January 2025 the category has exploded: Prior Labs has shipped 2.5, 2.6, 3 and 3.5; Inria's TabICL v2 (BSD-3, 27.5M parameters), Amazon's Mitra v2, Layer 6's TabDPT, SAP's RPT-1, Google's TabFM, LG's EXAONE Tabular, Synthefy's Nori, Nums AI's Causilo, Neuralk's Seldon and Nanjing's Lattice all arrived within about 18 months. Most are small (tens to hundreds of millions of parameters, under 5 GB on disk) and run well on an 8 to 16 GB GPU, though CPU use is limited to a few thousand rows. Licences are the main trap: the newest TabPFN versions, TabFM, EXAONE Tabular, Lattice and Causilo are non-commercial, while TabICL, TabDPT, Mitra, Nori and TabSTAR are permissive. HN practitioners say these shine on small data, that boosted trees still win on very large tables, and that benchmark posts often under-tune the booster.

## What's still missing

Open weights with a commercial-friendly licence are limited to TabPFN-2, TabICL, Mitra, TabDPT, TabSTAR, Nori and SAP RPT-1 OSS; the strongest newest checkpoints (TabPFN-3.5, TabFM, EXAONE, Lattice, Causilo) are non-commercial. No independent practitioner comparison on large (over 1M row) industrial tables was found.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Causilo (1.0, 1.5)](#causilo-10-15) | neural-model | 6 GB | ≤16 GB | nvidia, cpu | Nums AI Model License (non-commercial research and evaluation) | active |
| [EXAONE Tabular](#exaone-tabular) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | Code BSD-3-LG; weights EXAONE AI Model License (non-commercial) | active |
| [FoMo-0D](#fomo-0d) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Lattice (and Lattice-tiny)](#lattice-and-lattice-tiny) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-4.0 (weights); Apache-2.0 (code) | active |
| [LimiX (2M, 16M)](#limix-2m-16m) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | LimiX licence v1.0 (see model card; paper states Apache-2.0 for the original) | maintained |
| [Mitra (v1 and v2)](#mitra-v1-and-v2) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [Nori (6M, 30M, 100M)](#nori-6m-30m-100m) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [SAP RPT-1 OSS](#sap-rpt-1-oss) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 (gated download) | maintained |
| [Seldon and Seldon-mini](#seldon-and-seldon-mini) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | Other / gated (terms on Hugging Face) | active |
| [TabDPT](#tabdpt) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [TabFM 1.0 / 1.1](#tabfm-10--11) | neural-model | 8 GB | ≤16 GB | nvidia, cpu | TabFM Non-Commercial License v1.0 (source code Apache-2.0) | active |
| [TabICL v1 / v2](#tabicl-v1--v2) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | BSD-3-Clause | active |
| [TabPFN v2](#tabpfn-v2) | neural-model | 4 GB | ≤16 GB | nvidia, apple, amd, cpu | Prior Labs License (Apache-2.0 with attribution) | maintained |
| [TabPFN-2.5 / 2.6](#tabpfn-25--26) | neural-model | 6 GB | ≤16 GB | nvidia, apple, amd, cpu | Non-commercial (TabPFN-2.5 licence) | maintained |
| [TabPFN-3 and TabPFN-3.5](#tabpfn-3-and-tabpfn-35) | neural-model | 10 GB | ≤16 GB | nvidia, apple, amd, cpu | Non-commercial research and internal evaluation only (gated on Hugging Face) | active |
| [TabSTAR](#tabstar) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | CC-BY-4.0 | maintained |
| [TabTune and tabpfn-extensions](#tabtune-and-tabpfn-extensions) | library | 2 GB | ≤16 GB | nvidia, cpu | MIT (TabTune); Apache-2.0 (tabpfn-extensions) | active |
| [CARTE](#carte) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | BSD-3-Clause | stale |
| [TabuLa-8B (and GGUF quants)](#tabula-8b-and-gguf-quants) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | Llama 3 community licence (derivative) | stale |

## Entries

### Causilo (1.0, 1.5)

**neural-model** · by Nums AI · unknown (2.2 GB) params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu · licence: Nums AI Model License (non-commercial research and evaluation) · released 2026-09 · active

- **What it does:** A pretrained tabular model with scikit-learn interface and a light mode; defaults to using all eligible training rows as context.
- **Good at:** Claims a top rank on the ScoringBench leaderboard (vendor-reported); light mode reduces cost.
- **Weak at:** Non-commercial; context can be capped at 200,000 rows to save memory.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/nums-ai/causilo-1.5)
- **Popularity:** 16 Hugging Face likes · 1,886 recent downloads · licence on record: other

### EXAONE Tabular

**neural-model** · by LG AI Research · unknown (1 GB checkpoints) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Code BSD-3-LG; weights EXAONE AI Model License (non-commercial) · released 2026-07 · active

- **What it does:** A scikit-learn-style in-context tabular transformer for classification and regression released as an inference runtime plus checkpoints.
- **Good at:** Drop-in estimator API; permissively licensed code.
- **Weak at:** Non-commercial weights.
- **What people say:** A reader called the new architecture amazing work while studying the code, and asked how many summary tokens are used for features and for items.
- **Links:** [Hugging Face](https://huggingface.co/LG-AI-Research/EXAONE-Tabular) · [Repo](https://github.com/LGAI-Research/EXAONE-Tabular)
- **Discussion:** [1](https://github.com/LGAI-Research/EXAONE-Tabular/issues/3)
- **Popularity:** 73 GitHub stars · 14 Hugging Face likes · 231,317 recent downloads · licence on record: other

### FoMo-0D

**neural-model** · by academic (Chicharito-S) · 4.9M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2025-10 · maintained

- **What it does:** A foundation model for zero-shot tabular outlier detection, trained on synthetic data so it scores outliers in a new table without training.
- **Good at:** Training-free anomaly scoring on tables.
- **Weak at:** Small community; unsupervised evaluation is hard.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/YuchenShen/FoMo-0D)
- **Popularity:** 1 Hugging Face likes · 6,774 recent downloads · licence on record: mit

### Lattice (and Lattice-tiny)

**neural-model** · by Nanjing University (Hachure AI) · 38M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-4.0 (weights); Apache-2.0 (code) · released 2026-11 · active

- **What it does:** A family of in-context tabular predictors with separate classification and regression checkpoints and a scikit-learn API.
- **Good at:** Small checkpoints; handles mixed types and missing values.
- **Weak at:** Non-commercial weights; brand new.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/hachure-ai/Lattice) · [Repo](https://github.com/hachure-ai/Lattice)
- **Popularity:** 12 GitHub stars · 5 Hugging Face likes · 51,491 recent downloads · licence on record: cc-by-nc-4.0

### LimiX (2M, 16M)

**neural-model** · by Stable AI (LimiX team) · 2M, 16M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: LimiX licence v1.0 (see model card; paper states Apache-2.0 for the original) · released 2025-08 · maintained

- **What it does:** A structured-data foundation model that models joint distributions, covering classification, regression, missing-value imputation and tabular data generation with one network.
- **Good at:** Tiny checkpoints (20 to 70 MB) for a multi-task tabular model.
- **Weak at:** Licence wording differs between paper and model card; limited tooling.
- **Research note (no link, unverified):** The 16M checkpoint has 53 likes on Hugging Face.
- **Links:** [Hugging Face](https://huggingface.co/stable-ai/LimiX-16M) · [Paper](https://arxiv.org/abs/2509.03505)
- **Popularity:** 53 Hugging Face likes · 108 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “Focused on joint distribution modeling of variables and missing values, one single model covers the full suite of tabular tasks: classification, regression, missing value imputation and tabular generation, with no need for task-specific network design.” [source](https://huggingface.co/stable-ai/LimiX-16M)

### Mitra (v1 and v2)

**neural-model** · by Amazon (AutoGluon team) · 72M (v1), 75.7M (v2) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** A 12-layer two-dimensional transformer (attention across rows and columns) pretrained on synthetic tables including a hybrid structural-causal prior; v2 has ten times the context and three times the feature capacity.
- **Good at:** Permissive licence; integrates into AutoGluon; hundreds of thousands of downloads.
- **Weak at:** Needs the AutoGluon or mitra-finetune stack to use comfortably.
- **Research note (no link, unverified):** Downloads (about 280k for the classifier, 490k for the regressor) show heavy adoption through AutoGluon.
- **Links:** [Hugging Face](https://huggingface.co/autogluon/mitra-classifier-2) · [Repo](https://github.com/autogluon/autogluon)
- **Popularity:** 10,856 GitHub stars · 11 Hugging Face likes · 278,577 recent downloads · licence on record: apache-2.0

### Nori (6M, 30M, 100M)

**neural-model** · by Synthefy · 5.9M, 30M, 98M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** Regression-only in-context models trained entirely on synthetic data that return a predictive distribution, not just a mean.
- **Good at:** Tiny sizes (5.9M base) that run on CPU; permissive licence; uncertainty output.
- **Weak at:** Regression only; young project (about 80 GitHub stars).
- **Research note (no link, unverified):** Downloads of 73k for the base model suggest early adoption.
- **Links:** [Hugging Face](https://huggingface.co/Synthefy/Nori) · [Repo](https://github.com/Synthefy/synthefy-nori)
- **Popularity:** 80 GitHub stars · 15 Hugging Face likes · 71,652 recent downloads · licence on record: apache-2.0

### SAP RPT-1 OSS

**neural-model** · by SAP · unknown (70 MB checkpoint) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 (gated download) · released 2025-06 · maintained

- **What it does:** A semantics-aware in-context tabular model from SAP, aimed at business-data tables.
- **Good at:** Tables with meaningful column names; permissive licence.
- **Weak at:** Gated weights require accepting terms on Hugging Face.
- **What people say:** Users benchmarking SAP RPT-1 OSS on TabArena hit a crash in its LRU cache, which pull requests address. Others running it on a SLURM cluster found the async ZMQ server awkward because jobs share ports, and the Hugging Face checkpoint loading was moved out of git LFS.
- **Links:** [Hugging Face](https://huggingface.co/SAP/sap-rpt-1-oss) · [Repo](https://github.com/SAP-samples/sap-rpt-1-oss)
- **Discussion:** [1](https://github.com/SAP-samples/sap-rpt-1-oss/pull/19) · [2](https://github.com/SAP-samples/sap-rpt-1-oss/issues/16) · [3](https://github.com/SAP-samples/sap-rpt-1-oss/pull/4)
- **Popularity:** 197 GitHub stars · 116 Hugging Face likes · 37,602 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/SAP-samples/sap-rpt-1-oss/pull/20)

### Seldon and Seldon-mini

**neural-model** · by Neuralk AI · unknown (1.7 GB and 0.2 GB) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Other / gated (terms on Hugging Face) · released 2026-10 · active

- **What it does:** In-context tabular classification models offered in a full and a mini size, distributed behind a gated download.
- **Good at:** A mini variant small enough for modest GPUs.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Neuralk-AI/seldon)
- **Popularity:** 13 Hugging Face likes · 10,657 recent downloads · licence on record: other

### TabDPT

**neural-model** · by Layer 6 · unknown (0.8 GB checkpoint) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-06 · maintained

- **What it does:** An in-context tabular model trained on real-world data rather than only synthetic tables.
- **Good at:** Real-data pretraining and permissive licence for classification and regression without tuning.
- **Weak at:** Python 3.10 to 3.11 pinned in install notes; modest community.
- **What people say:** Recent TabDPT-inference pull requests add integrated gradients explanations, a distribution class for regression outputs such as quantiles, and few-shot classification through a self-training wrapper.
- **Links:** [Hugging Face](https://huggingface.co/Layer6/TabDPT) · [Repo](https://github.com/layer6ai-labs/TabDPT) · [Paper](https://huggingface.co/papers/2410.18164)
- **Discussion:** [1](https://github.com/layer6ai-labs/TabDPT-inference/pull/80) · [2](https://github.com/layer6ai-labs/TabDPT-inference/pull/75) · [3](https://github.com/layer6ai-labs/TabDPT-inference/pull/81)
- **Popularity:** 131 GitHub stars · 8 Hugging Face likes · 638 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TabDPT is an open-source foundation model for tabular data based on in-context learning (ICL).” “TabDPT performs zero-shot prediction on new tabular datasets.” [source](https://huggingface.co/Layer6/TabDPT)

### TabFM 1.0 / 1.1

**neural-model** · by Google Research · unknown (4.9 GB checkpoint) params · needs about 8 GB of memory (estimate) · runs on nvidia, cpu · licence: TabFM Non-Commercial License v1.0 (source code Apache-2.0) · released 2026-06 · active

- **What it does:** A zero-shot tabular model using column attention and induced row attention with Fourier-feature cell embeddings, trained on a structural-causal-model prior.
- **Good at:** Strong zero-shot classification and regression; PyTorch and JAX weights; about 2,900 GitHub stars within months.
- **Weak at:** Non-commercial weights; memory grows with every training row; tuned for up to about 500 columns.
- **What people say:** A user who installed with uv reported a 'Weights not found' FileNotFoundError when running the examples, and a docs pull request was added to explain context caching options in the quick starts.
- **Links:** [Hugging Face](https://huggingface.co/google/tabfm-1.1.0-pytorch) · [Repo](https://github.com/google-research/tabfm)
- **Discussion:** [1](https://github.com/google-research/tabfm/issues/53) · [2](https://github.com/google-research/tabfm/pull/101)
- **Popularity:** 2,868 GitHub stars · 19 Hugging Face likes · 1,536 recent downloads · licence on record: other

### TabICL v1 / v2

**neural-model** · by Inria (SODA team) · 27.5M (v2) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: BSD-3-Clause · released 2025-02 · active

- **What it does:** A column-then-row attention model with in-context learning for classification and regression that scales to large tables with modest memory; v2 adds regression and larger scale.
- **Good at:** Permissive licence with competitive results; small weights; ONNX and Rust ports exist.
- **Weak at:** Classification output capped at 10 classes in the base head; less polished tooling.
- **What people say:** The late-2026 HN comparison tested TabPFN and TabICL against tuned XGBoost; reaction focused on the writing style and fairness of tuning rather than the model.
- **Links:** [Hugging Face](https://huggingface.co/jingang/TabICL) · [Repo](https://github.com/soda-inria/tabicl)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49872864)
- **Popularity:** 1,524 GitHub stars · 26 Hugging Face likes · licence on record: bsd-3-clause
- **Discussions that name it:** [1](https://github.com/soda-inria/tabicl/pull/179) · [2](https://github.com/soda-inria/tabicl/pull/144) · [3](https://github.com/soda-inria/tabicl/pull/173)

### TabPFN v2

**neural-model** · by Prior Labs · unknown (0.3 GB checkpoint) params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Prior Labs License (Apache-2.0 with attribution) · released 2025-01 · maintained

- **What it does:** A transformer pretrained on synthetic tables that does classification and regression on up to roughly 10,000 rows in one pass, handling missing values and categoricals.
- **Good at:** Excellent on small tables with no tuning; permissive-with-attribution weights; published in Nature.
- **Weak at:** Row and feature limits; slower than a booster at scale; the local version encodes text as plain categories.
- **What people say:** On HN, one tester said it works surprisingly well on CARTE benchmark datasets, another found a plain SVM beat it on the README's breast-cancer example, and several asked if it truly beats tuned CatBoost.
- **Links:** [Hugging Face](https://huggingface.co/Prior-Labs/TabPFN-v2-clf) · [Repo](https://github.com/PriorLabs/TabPFN) · [Paper](https://www.nature.com/articles/s41586-024-08328-6)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42647343)
- **Popularity:** 8,574 GitHub stars · 98 Hugging Face likes · 33,858 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50398420) · [2](https://news.ycombinator.com/item?id=50297060)

### TabPFN-2.5 / 2.6

**neural-model** · by Prior Labs · unknown (0.6 GB checkpoint) params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Non-commercial (TabPFN-2.5 licence) · released 2025-11 · maintained

- **What it does:** Scales TabPFN to larger tables and more features and adds a fast variant; 2.6 followed in March 2026.
- **Good at:** Big accuracy jump over v2 according to users; a local package plus a free hosted client.
- **Weak at:** Non-commercial; text features get semantic handling only through the paid API.
- **What people say:** An HN user said they have benchmarked TabPFN for a year and the 2.5 improvements look massive; another asked how the local package handles text, and the FAQ answer says semantic text handling is API-only.
- **Links:** [Hugging Face](https://huggingface.co/Prior-Labs/tabpfn_2_5) · [Repo](https://github.com/PriorLabs/TabPFN) · [Home](https://priorlabs.ai/technical-reports/tabpfn-2-5-model-report)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45838540)
- **Popularity:** 8,574 GitHub stars · 244 Hugging Face likes · 8,672 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “TabPFN-2.5 is a transformer-based foundation model that uses in-context-learning to solve tabular prediction problems in a forward pass.” [source](https://huggingface.co/Prior-Labs/tabpfn_2_5)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Regression and classification tasks with ≤50 000 samples and ≤2000 features in structured tabular format.” [source](https://huggingface.co/Prior-Labs/tabpfn_2_5)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Not suitable for unstructured data (text, images); use API version for textual features.” “Performance can degrade when applied to >50000 data points and/or 2000 features.” [source](https://huggingface.co/Prior-Labs/tabpfn_2_5)
- **Discussions that name it:** [1](https://github.com/PriorLabs/TabPFN/pull/767) · [2](https://github.com/PriorLabs/TabPFN/pull/1055) · [3](https://github.com/PriorLabs/TabPFN/pull/728) · [4](https://github.com/PriorLabs/TabPFN/pull/740) · [5](https://github.com/PriorLabs/TabPFN/pull/747)

### TabPFN-3 and TabPFN-3.5

**neural-model** · by Prior Labs · unknown (2 to 2.5 GB checkpoints) params · needs about 10 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Non-commercial research and internal evaluation only (gated on Hugging Face) · released 2026-05 · active

- **What it does:** Newer generations that extend one-pass prediction to as many as 1 million rows and 2,000 features; 3.5 serves classification and regression from one checkpoint and handles messier real-world tables.
- **Good at:** Largest context of the family; specialised binary, multiclass and regression checkpoints in v3; Apple GPU and AMD ROCm support.
- **Weak at:** Licence forbids commercial or production use and even competitive benchmarking for procurement; needs 8 to 16 GB of VRAM for large tables; CPU limited to about 5,000 rows.
- **What people say:** A Show HN introduced 3.5 for messy real-world tables and a separate thread covered scaling to 1M rows; a late 2026 benchmark post reported TabPFN and TabICL beating tuned XGBoost on every dataset tried, with commenters objecting to the booster not being tuned for AUC.
- **Links:** [Hugging Face](https://huggingface.co/Prior-Labs/tabpfn_3_5) · [Repo](https://github.com/PriorLabs/TabPFN)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49872864)
- **Popularity:** 8,574 GitHub stars · 187 Hugging Face likes · 18,881 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “TabPFN-3.5 is a transformer-based foundation model that uses in-context learning to solve tabular prediction problems in a forward pass.” [source](https://huggingface.co/Prior-Labs/tabpfn_3_5)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Regression and classification tasks on structured tabular data, including string and datetime columns.” [source](https://huggingface.co/Prior-Labs/tabpfn_3_5)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Not suitable for unstructured data such as images.” [source](https://huggingface.co/Prior-Labs/tabpfn_3_5)
- **Discussions that name it:** [1](https://github.com/PriorLabs/TabPFN/pull/767) · [2](https://github.com/PriorLabs/TabPFN/pull/1055) · [3](https://github.com/PriorLabs/TabPFN/pull/728) · [4](https://github.com/PriorLabs/TabPFN/pull/740) · [5](https://github.com/PriorLabs/TabPFN/pull/747)

### TabSTAR

**neural-model** · by academic · 47M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-4.0 · released 2025-05 · maintained

- **What it does:** A tabular model that uses a pretrained text encoder so that column names and text cells carry semantic meaning, with classifier and regressor wrappers.
- **Good at:** Tables with text columns and descriptive headers; open licence; 240k downloads.
- **Weak at:** Needs fine-tuning rather than purely in-context use; mixed-modality only helps when text exists.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/alana89/TabSTAR)
- **Family** (as declared on Hugging Face): fine-tuned from [intfloat/e5-small-v2](https://huggingface.co/intfloat/e5-small-v2)
- **Popularity:** 32 Hugging Face likes · 241,796 recent downloads · licence on record: cc-by-4.0

### TabTune and tabpfn-extensions

**library** · by Lexsi Labs; Prior Labs community · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT (TabTune); Apache-2.0 (tabpfn-extensions) · released 2024-12 · active

- **What it does:** Toolkits that add fine-tuning, many-class handling, SHAP, outlier detection and other extras around tabular foundation models.
- **Good at:** Fine-tuning and adapting these models to your table and extending them beyond plain prediction.
- **Weak at:** Tied to the underlying model licences.
- **Links:** [Repo](https://github.com/PriorLabs/tabpfn-extensions)
- **Popularity:** 346 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/PriorLabs/tabpfn-extensions/pull/152) · [2](https://github.com/PriorLabs/tabpfn-extensions/pull/118) · [3](https://github.com/PriorLabs/tabpfn-extensions/pull/231) · [4](https://github.com/PriorLabs/tabpfn-extensions/pull/143)

### CARTE

**neural-model** · by Inria (SODA team) · unknown params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: BSD-3-Clause · released 2024-05 · stale

- **What it does:** A context-aware representation model that treats each table row as a graph of column-name and value tokens, so it can transfer across tables, including multi-table setups.
- **Good at:** Transfer across tables with different schemas and string-rich columns.
- **Weak at:** No pushes since August 2025; superseded by in-context models for most uses.
- **What people say:** An HN commenter on TabPFN v2 pointed to CARTE as handling multiple tables and wondered how an updated comparison would look.
- **Links:** [Repo](https://github.com/soda-inria/carte) · [Paper](https://arxiv.org/abs/2402.16785)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42647343)
- **Popularity:** 177 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “CARTE is a pretrained model for tabular data by treating each table row as a star graph and training a graph transformer on top of this representation.” [source](https://github.com/soda-inria/carte)

### TabuLa-8B (and GGUF quants)

**neural-model** · by academic (mlfoundations) · 8B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Llama 3 community licence (derivative) · released 2024-06 · stale

- **What it does:** A Llama-3-8B fine-tune on a large corpus of tables for few-shot and zero-shot tabular prediction by prompting with serialised rows.
- **Good at:** Language-model-style tabular prediction with the ability to read text; community GGUF quantisations run in about 5 GB.
- **Weak at:** Much heavier and slower than the in-context tabular transformers; no maintenance.
- **What people say:** One thread reports that the Hugging Face version gave near-random accuracy on a toy classification task, while the llama.cpp GGUF build did well on the same problem. Users ask for example inference code, which the maintainers say is pending. A separate thread concerns the required Llama 3 name prefix in the model name.
- **Links:** [Hugging Face](https://huggingface.co/mlfoundations/tabula-8b)
- **Discussion:** [1](https://huggingface.co/mlfoundations/tabula-8b/discussions/3) · [2](https://huggingface.co/mlfoundations/tabula-8b/discussions/2) · [3](https://huggingface.co/mlfoundations/tabula-8b/discussions/1)
- **Popularity:** 29 Hugging Face likes · 79 recent downloads · licence on record: llama3

## Where to watch

- autogluon/tabarena and tabarena.ai living leaderboard
- Prior-Labs/TabPFN releases
- soda-inria/tabicl
- google-research/tabfm
- Hugging Face tabular-classification and tabular-regression tags
- Hacker News threads on TabPFN
