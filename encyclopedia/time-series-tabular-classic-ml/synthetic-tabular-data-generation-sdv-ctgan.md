# Synthetic tabular data generation (SDV, CTGAN)

*Family: [Time series, tabular & classic ML](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-02*

Learns the patterns in a real table (or set of linked tables) and generates new rows that look statistically similar, without copying real people's records.

**Uses:** Sharing a realistic stand-in for a sensitive dataset; Test data for software and pipelines; Balancing rare classes before training; Filling in or augmenting small datasets; Privacy-aware data release with differential privacy

## State of play

SDV (Synthetic Data Vault) is the best-known Python ecosystem, with Gaussian copula, CTGAN, TVAE and multi-table synthesizers, and it runs locally on CPU or GPU. It and CTGAN are now under a Business Source License, so they are free to use internally but not to resell as a synthetic-data service. Alternatives with permissive licences include Synthcity (a plugin collection with privacy and fairness tools), the MOSTLY AI SDK, SmartNoise Synth (differential privacy) and the ydata/fg-data-synthetic package. Diffusion and language-model generators (TabDDPM, TabSyn, GReaT) give higher fidelity on some data but are heavier and research-grade. Open problems are multi-table consistency, quality evaluation, and genuine privacy guarantees: synthetic does not mean private unless a method says so.

## What's still missing

Few permissively licensed multi-table generators; no widely used pretrained generators on Hugging Face Hub (the Hub search for tabular synthetic models returned almost nothing). Privacy claims of non-DP methods are weak.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [arfpy (Adversarial Random Forests)](#arfpy-adversarial-random-forests) | classical-method | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [CTGAN](#ctgan) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Business Source License 1.1 (source-available; free to use except as a commercial synthetic-data creation service) | maintained |
| [fg-data-synthetic (formerly ydata-synthetic)](#fg-data-synthetic-formerly-ydata-synthetic) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [GReaT (be_great)](#great-be_great) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [MOSTLY AI SDK](#mostly-ai-sdk) | library | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [SDMetrics](#sdmetrics) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [SDV (Synthetic Data Vault)](#sdv-synthetic-data-vault) | library | 2 GB | ≤16 GB | cpu, nvidia | Business Source License 1.1 (source-available; free to use except as a commercial synthetic-data service) | active |
| [SmartNoise Synth](#smartnoise-synth) | library | 2 GB | ≤16 GB | cpu | MIT | maintained |
| [Synthcity](#synthcity) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [gretel-synthetics](#gretel-synthetics) | library | 4 GB | ≤16 GB | cpu, nvidia | Gretel Source Available License (not open source; see the repo LICENSE and gretel.ai/license) | superseded |
| [TabDDPM](#tabddpm) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [TabSyn](#tabsyn) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |

## Entries

### arfpy (Adversarial Random Forests)

**classical-method** · by BIPS (Leibniz Institute) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2022 · maintained

- **What it does:** Uses random forests to estimate the data density and sample from it, giving fast tabular generation without neural nets.
- **Good at:** Fast, CPU-only, tree-based generation that is easy to run and is included in Synthcity.
- **Weak at:** Small project; fidelity on complex data is below deep generators in some comparisons.
- **Links:** [Repo](https://github.com/bips-hb/arfpy) · [Paper](https://arxiv.org/abs/2205.09435)
- **Popularity:** 35 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “This is useful for several unsupervised learning tasks, such as density estimation and data synthesis.” [source](https://github.com/bips-hb/arfpy)
- **Discussions that name it:** [1](https://github.com/bips-hb/arfpy/issues/3) · [2](https://github.com/bips-hb/arfpy/issues/2)

### CTGAN

**neural-model** · by DataCebo (SDV) · n/a (a few million) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Business Source License 1.1 (source-available; free to use except as a commercial synthetic-data creation service) · released 2019-11 · maintained

- **What it does:** A conditional GAN with mode-specific normalisation for tables mixing continuous and categorical columns; also includes the TVAE variational model.
- **Good at:** A simple well-known baseline; trains on a modest GPU or CPU.
- **Weak at:** GAN training is fiddly; newer diffusion and language-model generators beat it on some benchmarks.
- **What people say:** Issues show newcomers asking how to generate a single column and how to start on a small dataset. Most are Windows or beginner problems, which suggests it is popular but not trivially tuned.
- **Links:** [Repo](https://github.com/sdv-dev/CTGAN) · [Paper](https://arxiv.org/abs/1907.00503) · [Home](https://pypi.org/project/ctgan/)
- **Discussion:** [1](https://github.com/sdv-dev/CTGAN/issues/64) · [2](https://github.com/sdv-dev/CTGAN/issues/61)
- **Popularity:** 1,581 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “CTGAN is a collection of Deep Learning based synthetic data generators for single table data, which are able to learn from real data and generate synthetic data with high fidelity.” “Currently, this library implements the CTGAN and TVAE models described in the Modeling Tabular data using Conditional GAN paper, presented at the 2019 NeurIPS conference.” [source](https://github.com/sdv-dev/CTGAN)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39531345)

### fg-data-synthetic (formerly ydata-synthetic)

**library** · by Data-Centric AI Community (YData) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021-01 · maintained

- **What it does:** Synthetic tabular and time-series data with GAN variants and a fast Gaussian-mixture model that needs no GPU, plus a small Streamlit app.
- **Good at:** A low-code start, with a CPU-only Gaussian mixture option and time-series generators.
- **Weak at:** Older GAN implementations; the repo and package were renamed so older tutorials point to the previous name.
- **Links:** [Repo](https://github.com/Data-Centric-AI-Community/fg-data-synthetic) · [Home](https://pypi.org/project/ydata-synthetic/)
- **Popularity:** 1,661 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Data-Centric-AI-Community/fg-data-synthetic/issues/245) · [2](https://github.com/Data-Centric-AI-Community/fg-data-synthetic/issues/353)

### GReaT (be_great)

**neural-model** · by Tabularis AI (original authors Borisov et al.) · 0.3B with the default small distilled model (other language models can be swapped in) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2022-10 · active

- **What it does:** Fine-tunes a pretrained language model on rows written as text, then samples new rows. Can also impute missing values. The README's example uses tabularisai/Qwen3-0.3B-distil, which is Apache-2.0 on Hugging Face.
- **Good at:** Handles mixed columns and conditional sampling by prompting; can fill in missing values.
- **Weak at:** Slow to sample compared with copulas or GANs; language-model training cost; row length limits.
- **What people say:** One user reports that generation fails after fitting a GReaT model on a tiny 11-row, 25-column table with distilgpt2, with a 'Breaking the generation' error.
- **Links:** [Hugging Face](https://huggingface.co/tabularisai/Qwen3-0.3B-distil) · [Repo](https://github.com/tabularis-ai/be_great) · [Paper](https://arxiv.org/abs/2210.06280) · [Home](https://pypi.org/project/be-great/)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Discussion:** [1](https://github.com/tabularis-ai/be_great/issues/45)
- **Popularity:** 377 GitHub stars · 2 Hugging Face likes · 1,308 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/tabularis-ai/be_great/issues/40) · [2](https://github.com/tabularis-ai/be_great/issues/18)

### MOSTLY AI SDK

**library** · by MOSTLY AI · n/a (TabularARGN, small) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-12 · active

- **What it does:** An SDK that trains generators locally on tables, multi-table and time-series data, with optional differential privacy, and also can fine-tune a Hugging Face language model for text columns. It can also connect to a remote server.
- **Good at:** Permissive licence, local mode by default, differential privacy, quality reports.
- **Weak at:** Vendor-led; remote mode connects to the company's platform (the local mode is the one that fits this catalog).
- **Links:** [Repo](https://github.com/mostly-ai/mostlyai) · [Home](https://pypi.org/project/mostlyai/)
- **Popularity:** 805 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/mostly-ai/mostlyai/pull/317) · [2](https://github.com/mostly-ai/mostlyai/pull/376)

### SDMetrics

**library** · by DataCebo (SDV) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** Quality and privacy metrics for synthetic datasets (column shapes, pair trends, detection by a classifier).
- **Good at:** Quickly checking how closely a synthetic table matches the real one, with any generator.
- **Weak at:** Metrics are no proof of privacy or usefulness.
- **Links:** [Repo](https://github.com/sdv-dev/SDMetrics)
- **Popularity:** 266 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The SDMetrics library evaluates synthetic data by comparing it to the real data that you're trying to mimic.” [source](https://github.com/sdv-dev/SDMetrics)
- **Discussions that name it:** [1](https://github.com/sdv-dev/SDMetrics/pull/368) · [2](https://github.com/sdv-dev/SDMetrics/pull/411) · [3](https://github.com/sdv-dev/SDMetrics/pull/366)

### SDV (Synthetic Data Vault)

**library** · by DataCebo · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Business Source License 1.1 (source-available; free to use except as a commercial synthetic-data service) · released 2018-06 · active

- **What it does:** A full Python library for single-table, multi-table and sequential synthetic data, with Gaussian copula, CTGAN, TVAE, hierarchical multi-table models, constraints and quality reports.
- **Good at:** The most complete open toolkit with documentation, constraints, and multi-table support.
- **Weak at:** The licence is not open source; multi-table models can emit unrealistic links or missing values; some synthesizers are slow on large tables.
- **What people say:** A well-read issue on a three-table healthcare dataset found NaN values, out-of-range dates and unrealistic links; maintainers traced NaNs to a known multi-table bug and a setting, and said SDV only generates NaNs when the real data has them. Another reports unexpected NaNs in sequence_index after a version update.
- **Links:** [Repo](https://github.com/sdv-dev/SDV) · [Home](https://pypi.org/project/sdv/)
- **Discussion:** [1](https://github.com/sdv-dev/SDV/issues/1755) · [2](https://github.com/sdv-dev/SDV/issues/1808)
- **Popularity:** 3,614 GitHub stars

### SmartNoise Synth

**library** · by OpenDP · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021-10 · maintained

- **What it does:** Differentially private synthetic data synthesizers (MWEM, PATE-CTGAN, AIM and others) with formal privacy budgets.
- **Good at:** Real, formal privacy guarantees rather than just statistical similarity.
- **Weak at:** Privacy budgets cost accuracy; small community.
- **Links:** [Repo](https://github.com/opendp/smartnoise-sdk) · [Home](https://pypi.org/project/smartnoise-synth/)
- **Popularity:** 307 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/opendp/smartnoise-sdk/pull/288)

### Synthcity

**library** · by van der Schaar Lab (Cambridge) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022-12 · maintained

- **What it does:** A plugin library of many generators (CTGAN, TVAE, TabDDPM, PATEGAN, PrivBayes, normalising flows, GReaT) plus metrics for fidelity, privacy and fairness.
- **Good at:** Comparing many generators on one dataset behind one API, including privacy-focused ones.
- **Weak at:** Plugin dependencies can break (one issue reports the GOGGLE plugin missing after a full install); last release May 2025.
- **What people say:** Issues include a missing GOGGLE plugin after a full install and a conditional-sampling error on the diffusion model.
- **Links:** [Repo](https://github.com/vanderschaarlab/synthcity) · [Paper](https://arxiv.org/abs/2301.07573) · [Home](https://pypi.org/project/synthcity/)
- **Discussion:** [1](https://github.com/vanderschaarlab/synthcity/issues/272) · [2](https://github.com/vanderschaarlab/synthcity/issues/175)
- **Popularity:** 703 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=34450810) · [2](https://news.ycombinator.com/item?id=34441861) · [3](https://github.com/vanderschaarlab/synthcity/pull/145) · [4](https://github.com/vanderschaarlab/synthcity/pull/159)

### gretel-synthetics

**library** · by Gretel · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Gretel Source Available License (not open source; see the repo LICENSE and gretel.ai/license) · released unknown · superseded

- **What it does:** Synthetic structured and text data generators with differential privacy; the GitHub repo is archived.
- **Good at:** Historic reference for LSTM and DP-based generators.
- **Weak at:** Archived (last push June 2025); licence is not a standard open source one.
- **Links:** [Repo](https://github.com/gretelai/gretel-synthetics)
- **Popularity:** 682 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “The timeseries DGAN module contains a PyTorch implementation of a DoppelGANger model that is optimized for timeseries data.” [source](https://github.com/gretelai/gretel-synthetics)
- **Discussions that name it:** [1](https://github.com/gretelai/gretel-synthetics/issues/80) · [2](https://github.com/gretelai/gretel-synthetics/issues/22)

### TabDDPM

**neural-model** · by Yandex Research · n/a (tens of millions at most) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2022-09 · stale

- **What it does:** A denoising diffusion model for tabular data, combining Gaussian diffusion for numbers with multinomial diffusion for categories.
- **Good at:** High-fidelity sampling that beat GAN baselines in its paper; good for research use.
- **Weak at:** Research code; slower training and sampling than GAN or copula models; no push since July 2024.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/yandex-research/tab-ddpm) · [Paper](https://arxiv.org/abs/2209.15421)
- **Popularity:** 568 GitHub stars · licence on record: MIT

### TabSyn

**neural-model** · by Amazon Science · n/a (small) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023-10 · stale

- **What it does:** Latent diffusion for mixed-type tables: a VAE embeds rows in a continuous space and a score-based diffusion model generates them.
- **Good at:** Handles mixed columns with a single model and faster sampling than tabular diffusion in pixel space.
- **Weak at:** Research code; no push since July 2024.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/amazon-science/tabsyn) · [Paper](https://arxiv.org/abs/2310.09656)
- **Popularity:** 211 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TabSyn is a deep generative model for the synthesis of mixed-type tabular data (i.e., continuous/numerical and discrete/categorical).” “Tabsyn consists of two parts: 1) A Variational AutoEncoder (VAE) that encodes mixed-type of tabular data into the continuous latent space. 2) A score-based diffusion model for learning the densities of the latent embeddings.” [source](https://github.com/amazon-science/tabsyn)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Currently, TabSyn only supports imputing multiple numerical columns and/or a single categorical column.” [source](https://github.com/amazon-science/tabsyn)

## Where to watch

- github.com/sdv-dev
- github.com/vanderschaarlab/synthcity
- github.com/mostly-ai/mostlyai
- r/MachineLearning
- r/datascience
