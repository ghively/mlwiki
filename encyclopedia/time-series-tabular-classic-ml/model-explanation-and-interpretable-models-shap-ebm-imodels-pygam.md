# Model explanation and interpretable models (SHAP, EBM, imodels, pyGAM)

*Family: [Time series, tabular & classic ML](README.md) · 12 entries · maturity: mature · researched 2026-12-02*

Either explains why a trained model made a prediction (post-hoc), or uses models that are readable by design, such as additive models and rule lists.

**Uses:** Showing which columns drove a loan, risk or churn score; Checking a model for leakage or odd behaviour before deployment; Regulated settings that need a model a human can read; What-if counterfactuals ('what would change the decision'); Feature importance for reports

## State of play

SHAP is the near-universal explanation tool for tabular models and is very actively developed, with exact fast algorithms for tree ensembles. For models that are readable from the start, Explainable Boosting Machines (EBM, in InterpretML) are the practical favourite: they train like boosted trees but give additive per-feature curves. imodels collects rule lists, rule sets and similar models behind a scikit-learn API; pyGAM does classic generalised additive models. LIME is still cited but its repo has had no push since 2024. Everything runs on a CPU and fits in a few GB. Open problems include explanations that disagree between methods, slow Kernel SHAP on wide data, and correct statistics (p-values) on additive models.

## What's still missing

No standard way to agree on whose explanation to trust; few options for explaining tabular foundation models; GAM statistics in Python lag behind R's mgcv.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Alibi](#alibi) | library | 2 GB | ≤16 GB | cpu, nvidia | Business Source License 1.1 (not open source; non-profit education production use only, converts to Apache-2.0 four years after each release) | maintained |
| [Captum](#captum) | library | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | BSD-3-Clause | active |
| [DALEX](#dalex) | library | 1 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [DiCE](#dice) | library | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [imodels](#imodels) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [InterpretML (Explainable Boosting Machine)](#interpretml-explainable-boosting-machine) | library | 2 GB | ≤16 GB | cpu | MIT | active |
| [pyGAM](#pygam) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [SHAP](#shap) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [Shapash](#shapash) | library | 2 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [LIME](#lime) | library | 1 GB | ≤16 GB | cpu | BSD-2-Clause | stale |
| [OmniXAI](#omnixai) | library | 2 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | stale |
| [RuleFit](#rulefit) | classical-method | 1 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### Alibi

**library** · by Seldon · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Business Source License 1.1 (not open source; non-profit education production use only, converts to Apache-2.0 four years after each release) · released 2019-05 · maintained

- **What it does:** Black-box explanation algorithms (anchors, counterfactuals, integrated gradients, kernel SHAP) with a consistent API.
- **Good at:** Anchors and counterfactual methods with a clean API.
- **Weak at:** The licence changed to Business Source, which limits commercial production use without a Seldon agreement; last PyPI release April 2024.
- **Research note (no link, unverified):** The licence change is the main thing practitioners should note.
- **Links:** [Repo](https://github.com/SeldonIO/alibi) · [Home](https://pypi.org/project/alibi/)
- **Popularity:** 2,647 GitHub stars

### Captum

**library** · by Meta (PyTorch) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: BSD-3-Clause · released 2019 · active

- **What it does:** Attribution methods for PyTorch models (integrated gradients, layer and neuron attributions, saliency) for vision, text and tabular networks.
- **Good at:** The standard toolkit for explaining PyTorch networks; works with the tabular deep nets above.
- **Weak at:** Deep-model attribution only; explanations can be hard to validate.
- **What people say:** One thread reports an error when using Captum integrated gradients to find influential words in a BERT text classifier.
- **Links:** [Repo](https://github.com/meta-pytorch/captum)
- **Discussion:** [1](https://stackoverflow.com/questions/79247672)
- **Popularity:** 5,728 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Captum is a model interpretability and understanding library for PyTorch.” “Captum helps ML researchers more easily implement interpretability algorithms that can interact with PyTorch models.” [source](https://github.com/meta-pytorch/captum)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=31563314) · [2](https://news.ycombinator.com/item?id=29554620)

### DALEX

**library** · by MI2.AI (Warsaw University of Technology) · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2020-03 · maintained

- **What it does:** A model-agnostic toolbox for exploring a model: variable importance, partial dependence, break-down plots, fairness checks, with a Python and an R version.
- **Good at:** A coherent explanation workflow with a book-length guide from the authors; also an R twin.
- **Weak at:** GPL licence; less mindshare than SHAP.
- **What people say:** Two threads ask how to get SHAP beeswarm-style contribution plots for ranger random forest models in R. The askers say DALEX and related packages produced only simpler plots.
- **Links:** [Repo](https://github.com/ModelOriented/DALEX) · [Home](https://pypi.org/project/dalex/)
- **Discussion:** [1](https://stackoverflow.com/questions/65391767) · [2](https://stackoverflow.com/questions/65005700)
- **Popularity:** 1,490 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “DALEX is a set of tools that help to understand how complex models are working.” [source](https://github.com/ModelOriented/DALEX)
- **Discussions that name it:** [1](https://github.com/ModelOriented/DALEX/issues/8) · [2](https://github.com/ModelOriented/DALEX/issues/367) · [3](https://github.com/ModelOriented/DALEX/pull/461) · [4](https://github.com/ModelOriented/DALEX/pull/210) · [5](https://github.com/ModelOriented/DALEX/pull/352)

### DiCE

**library** · by Microsoft Research (interpretml) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · maintained

- **What it does:** Generates diverse counterfactual explanations that show what minimal changes to a record would flip a model's decision.
- **Good at:** Actionable 'what would need to change' explanations with feasibility constraints.
- **Weak at:** Slower on wide data; last push July 2025.
- **Links:** [Repo](https://github.com/interpretml/DiCE)
- **Popularity:** 1,533 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/interpretml/DiCE/pull/362) · [2](https://github.com/interpretml/DiCE/pull/175) · [3](https://github.com/interpretml/DiCE/pull/25)

### imodels

**library** · by community (Chandan Singh, UC Berkeley) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020-09 · active

- **What it does:** A scikit-learn-style collection of simple, readable models: rule lists, rule sets, RuleFit, greedy and optimal trees, hierarchical shrinkage, Bayesian rule lists and more.
- **Good at:** Compact, human-readable models and a single place to compare several of them; good for teaching and for science.
- **Weak at:** Several methods have unmet dependencies (an optimal rule list import can fail silently and fall back to a greedy one); limited support for categorical inputs.
- **What people say:** Issues ask for sample weights and native categorical support, and one reports a binary-compatibility failure with the CORELS dependency. Maintainers respond but the package leans on research code.
- **Links:** [Repo](https://github.com/csinva/imodels) · [Home](https://pypi.org/project/imodels/)
- **Discussion:** [1](https://github.com/csinva/imodels/issues/77) · [2](https://github.com/csinva/imodels/issues/214)
- **Popularity:** 1,630 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Python package for concise, transparent, and accurate predictive modeling.” [source](https://github.com/csinva/imodels)
- **Discussions that name it:** [1](https://github.com/csinva/imodels/pull/154) · [2](https://github.com/csinva/imodels/pull/134) · [3](https://github.com/csinva/imodels/issues/89)

### InterpretML (Explainable Boosting Machine)

**library** · by Microsoft Research and community · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019-05 · active

- **What it does:** The interpret package contains the Explainable Boosting Machine, a boosted additive model that is trained like a gradient-boosted tree but gives one readable curve per feature plus selected pairwise interactions, along with glassbox models and explanation dashboards.
- **Good at:** Accuracy near boosted trees while remaining fully inspectable, which suits regulated work; edits to the model are possible after fitting.
- **Weak at:** Slower to train than LightGBM on wide data; a purely additive structure cannot capture high-order interactions.
- **What people say:** A popular issue asks for monotone constraints like LightGBM supports, a common requirement in credit and insurance. Another asks whether the link function can be set by hand.
- **Links:** [Repo](https://github.com/interpretml/interpret) · [Paper](https://arxiv.org/abs/1909.09223) · [Home](https://pypi.org/project/interpret/)
- **Discussion:** [1](https://github.com/interpretml/interpret/issues/184) · [2](https://github.com/interpretml/interpret/issues/137)
- **Popularity:** 6,998 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=23268814)

### pyGAM

**library** · by community (Daniel Servén and contributors) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2017-05 · maintained

- **What it does:** Generalised additive models in Python: smooth splines per feature, many link functions, grid search, partial dependence plots.
- **Good at:** Classic, readable curves per feature with confidence intervals; a lighter-weight GAM tool than R's mgcv.
- **Weak at:** Reported p-values are known to be too small; the project calls for contributors and updates are slow.
- **What people say:** A long thread says the p-values for smooth terms come out far too small; the maintainer attributes it to an older approximation known to reject too readily, and a proposed fix consistent with mgcv had not been merged. Another issue shows Poisson GAM fits failing for some spline counts.
- **Links:** [Repo](https://github.com/dswah/pyGAM) · [Home](https://pypi.org/project/pygam/)
- **Discussion:** [1](https://github.com/dswah/pyGAM/issues/163) · [2](https://github.com/dswah/pyGAM/issues/150)
- **Popularity:** 1,026 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The feature functions $f_i$ are built using penalized B-splines, which allow us to automatically model non-linear relationships without having to manually try out many different transformations on each variable.” [source](https://github.com/dswah/pyGAM)
- **Discussions that name it:** [1](https://github.com/dswah/pyGAM/pull/189)

### SHAP

**library** · by community (Scott Lundberg and contributors) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2016-12 · active

- **What it does:** Assigns each feature a Shapley value for each prediction, with fast exact algorithms for tree models and approximations for deep and arbitrary models, plus plotting.
- **Good at:** The de facto standard for explaining tree ensembles; excellent plots; huge community.
- **Weak at:** Kernel SHAP is slow on many features; explainers are awkward to save and load; values depend on the background data you pick.
- **What people say:** A long-lived issue asks how to save a fitted explainer: pickling works for simple cases but fails for TreeExplainer on boosted models and deep explainers, and most people just save the computed SHAP values. The maintainers closed it as not planned in 2026 and have since been working on test coverage.
- **Links:** [Repo](https://github.com/shap/shap) · [Paper](https://arxiv.org/abs/1705.07874) · [Home](https://pypi.org/project/shap/)
- **Discussion:** [1](https://github.com/shap/shap/issues/295) · [2](https://github.com/shap/shap/issues/3690)
- **Popularity:** 25,910 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “SHAP (SHapley Additive exPlanations) is a game theoretic approach to explain the output of any machine learning model.” [source](https://github.com/shap/shap)
- **Discussions that name it:** [1](https://github.com/shap/shap/pull/5059)

### Shapash

**library** · by MAIF · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021-01 · active

- **What it does:** Wraps SHAP and LIME into a web app and report that business users can read, with plain-language labels for features.
- **Good at:** Presenting explanations to non-technical users with minimal code.
- **Weak at:** Depends on SHAP underneath; opinionated layout.
- **What people say:** Users ask how to export SHAP local explanations to a DataFrame and how to publish a Shapash web app on the public internet. A pip install on Windows fails with an access-denied (WinError 5) error on permissions.
- **Links:** [Repo](https://github.com/MAIF/shapash) · [Home](https://pypi.org/project/shapash/)
- **Discussion:** [1](https://stackoverflow.com/questions/73339138) · [2](https://stackoverflow.com/questions/71599628) · [3](https://stackoverflow.com/questions/76565782)
- **Popularity:** 3,299 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Shapash is a Python library designed to make machine learning interpretable and comprehensible for everyone.” [source](https://github.com/MAIF/shapash)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Shapash is suitable for Regression, Binary Classification and Multiclass problems.” [source](https://github.com/MAIF/shapash)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44656721)

### LIME

**library** · by community (Marco Tulio Ribeiro) · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2016-03 · stale

- **What it does:** Explains one prediction by fitting a simple local model around it, for tables, text and images.
- **Good at:** Quick, model-agnostic explanations; very widely cited and taught.
- **Weak at:** Explanations can change between runs; last PyPI release 2020 and last push 2024.
- **What people say:** Issues are about how to read its output and getting empty explanations with wrapped data frames. Users commonly try SHAP instead.
- **Links:** [Repo](https://github.com/marcotcr/lime) · [Paper](https://arxiv.org/abs/1602.04938) · [Home](https://pypi.org/project/lime/)
- **Discussion:** [1](https://github.com/marcotcr/lime/issues/113) · [2](https://github.com/marcotcr/lime/issues/243)
- **Popularity:** 12,181 GitHub stars · licence on record: BSD-2-Clause

### OmniXAI

**library** · by Salesforce · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2022-06 · stale

- **What it does:** One interface to many explainers for tabular, image, text and time-series models, with a dashboard.
- **Good at:** A single entry point to many methods across data types.
- **Weak at:** Last PyPI release in July 2023, so expect version pinning.
- **Links:** [Repo](https://github.com/salesforce/OmniXAI) · [Home](https://pypi.org/project/omnixai/)
- **Popularity:** 975 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/salesforce/OmniXAI/issues/68) · [2](https://github.com/salesforce/OmniXAI/issues/47) · [3](https://github.com/salesforce/OmniXAI/pull/49) · [4](https://github.com/salesforce/OmniXAI/issues/79)

### RuleFit

**classical-method** · by community (Christoph Molnar) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2008 · stale

- **What it does:** Fits a sparse linear model over rules extracted from a tree ensemble, giving a short list of readable if-then rules.
- **Good at:** Readable rule sets with decent accuracy; also available inside imodels.
- **Weak at:** No push since 2023; imodels is the maintained route.
- **What people say:** Users ask how to read the rules and linear terms that RuleFit outputs for a binary classifier, and how to get per-rule interpretations and variable importance from the H2O implementation.
- **Links:** [Repo](https://github.com/christophM/rulefit)
- **Discussion:** [1](https://stackoverflow.com/questions/75089762) · [2](https://stackoverflow.com/questions/79557805)
- **Popularity:** 445 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/christophM/rulefit/pull/15) · [2](https://github.com/christophM/rulefit/pull/36) · [3](https://github.com/christophM/rulefit/pull/51) · [4](https://github.com/christophM/rulefit/issues/19)

## Where to watch

- github.com/shap/shap
- github.com/interpretml/interpret
- github.com/csinva/imodels
- r/MachineLearning
- r/datascience
- Interpretable Machine Learning book by Christoph Molnar
