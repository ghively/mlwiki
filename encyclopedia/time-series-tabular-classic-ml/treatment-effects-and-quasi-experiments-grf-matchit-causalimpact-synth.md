# Treatment effects and quasi-experiments (grf, MatchIt, CausalImpact, synthetic control)

*Family: [Time series, tabular & classic ML](README.md) · 14 entries · maturity: mature · researched 2026-12-03*

Tools that estimate how much a change caused, from experiments or from observational data with a suitable design.

**Uses:** Measuring the effect of a launch or campaign without a randomised test; Matching treated and untreated cases; Effects that differ between groups; Checking how sensitive a result is to hidden confounders

## State of play

Many of the standard methods have long-standing implementations, particularly in R. Python options are listed here and under causal inference and uplift modelling.

## What's still missing

Every estimate rests on assumptions about the design that software cannot verify.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CausalImpact](#causalimpact) | library | 2 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [causallib](#causallib) | library | 2 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [CausalPFN](#causalpfn) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [did (difference-in-differences)](#did-difference-in-differences) | library | 2 GB | ≤16 GB | cpu | GPL-3 | active |
| [grf (generalized random forests)](#grf-generalized-random-forests) | library | 2 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [linearmodels](#linearmodels) | library | 2 GB | ≤16 GB | cpu | NCSA | active |
| [MatchIt](#matchit) | library | 2 GB | ≤16 GB | cpu | GPL (>=2) | active |
| [rdrobust](#rdrobust) | library | 2 GB | ≤16 GB | cpu | GPL-3 | active |
| [sensemakr](#sensemakr) | library | 2 GB | ≤16 GB | cpu | GPL-3 | active |
| [StatsPAI](#statspai) | library | 2 GB | ≤16 GB | cpu | MIT | active |
| [tfcausalimpact](#tfcausalimpact) | library | 2 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [synthdid](#synthdid) | library | 2 GB | ≤16 GB | cpu | BSD-3-Clause | stale |
| [SyntheticControlMethods](#syntheticcontrolmethods) | library | 2 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [zEpid](#zepid) | library | 2 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### CausalImpact

**library** · by Google · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2014-08 · maintained

- **What it does:** An R package that estimates the causal effect of a designed intervention on a time series using a Bayesian structural time-series model. It predicts how the response metric would have evolved after the intervention had it not occurred, using control series as predictors.
- **Good at:** Useful when a randomized experiment is not available, such as measuring extra daily clicks from an advertising campaign. It builds the counterfactual from control time series that were not affected by the intervention.
- **Weak at:** Valid results depend on strong assumptions: the control series must be unaffected by the intervention, and their relation to the treated series must stay stable after it. It is built for a single treated time series with a pre/post intervention, so it fits poorly for many treated units or settings with no good control series.
- **What people say:** Users report install problems for the R package, including the Boom 0.9 dependency failing to compile on Ubuntu 18.04, and ask how to get R working from a Windows command prompt. Other questions ask how to constrain predictions from the model, and why summary() raises an AttributeError in a Python run on a grouped time series.
- **Links:** [Repo](https://github.com/google/CausalImpact)
- **Discussion:** [1](https://stackoverflow.com/questions/26020334) · [2](https://stackoverflow.com/questions/56636975) · [3](https://stackoverflow.com/questions/30303680) · [4](https://stackoverflow.com/questions/73021255)
- **Popularity:** 1,868 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google/CausalImpact/issues/22) · [2](https://github.com/google/CausalImpact/issues/32) · [3](https://github.com/google/CausalImpact/issues/11) · [4](https://github.com/google/CausalImpact/pull/29)

### causallib

**library** · by IBM Research · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019-04 · maintained

- **What it does:** A Python package for estimating causal effects from observational data using a scikit-learn-style fit/predict API. It provides weighting models such as IPW and direct outcome (standardization) models that wrap any sklearn-like ML model, plus an evaluation suite.
- **Good at:** Modular meta-algorithms let you plug in arbitrary ML models, and out-of-bag estimation allows more honest effect estimates and user-chosen target populations (ATE, ATT). It separates potential-outcome prediction from effect estimation, which suits multi-treatment problems, and includes diagnostics that reinterpret ML evaluations causally.
- **Weak at:** It assumes you have already chosen the right rows and confounders, so it does not automate that domain-driven step.
- **Links:** [Repo](https://github.com/BiomedSciAI/causallib)
- **Popularity:** 837 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/BiomedSciAI/causallib/issues/42) · [2](https://github.com/BiomedSciAI/causallib/issues/5) · [3](https://github.com/BiomedSciAI/causallib/issues/67) · [4](https://github.com/BiomedSciAI/causallib/issues/55)

### CausalPFN

**neural-model** · by CausalPFN authors · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** A Python library that uses a pretrained transformer with in-context learning to estimate causal effects, giving both conditional (CATE) and average (ATE) treatment effects from observational or experimental data. A new dataset is fit without retraining the model.
- **Good at:** Fast inference with no per-dataset training, built-in uncertainty and calibration estimates, and support for uplift modelling such as marketing treatment-effect use cases.
- **Weak at:** It assumes the usual causal conditions, such as no unmeasured confounding, and does not cover panel or time-series designs like synthetic control or CausalImpact. As a transformer model it is best run on a GPU, and tools like grf or MatchIt are easier to inspect and interpret.
- **Links:** [Repo](https://github.com/vdblm/CausalPFN)
- **Popularity:** 152 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/vdblm/CausalPFN/issues/2) · [2](https://github.com/vdblm/CausalPFN/issues/12) · [3](https://github.com/vdblm/CausalPFN/issues/1)

### did (difference-in-differences)

**library** · by Callaway and Sant'Anna · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-3 · released 2018-02 · active

- **What it does:** An R package that estimates group-time average treatment effects in difference-in-differences designs with multiple time periods and staggered treatment timing. It can aggregate them into event-study, group-level, or overall ATT summaries and plot them.
- **Good at:** Handles staggered adoption, treatment effect heterogeneity, and parallel trends that hold only after conditioning on covariates. It provides simultaneous confidence bands, a Wald pre-test of parallel trends, and aggregation into event-study and overall effects.
- **Weak at:** It relies on the parallel trends assumption, and the pre-test only checks pre-treatment periods, so it cannot confirm the assumption holds afterward. For a single treated unit or few units, synthetic control or CausalImpact is a better fit.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/bcallaway11/did)
- **Popularity:** 430 GitHub stars

### grf (generalized random forests)

**library** · by GRF Labs · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2016-08 · active

- **What it does:** An R package for forest-based statistical estimation and inference. It estimates heterogeneous treatment effects (with optional censored outcomes, multiple arms or outcomes, or instrumental variables) and also fits least-squares, quantile and survival regression forests.
- **Good at:** Handles many causal and regression tasks in one framework, supports missing covariates, and offers honest estimation with confidence intervals for regression and treatment effects. It also includes tools to check whether heterogeneity was captured, and lets you build custom forests for new statistical tasks.
- **Weak at:** Forests may struggle when trained on very few variables (about 1 to 3 columns), so aggressive variable selection is discouraged. Confidence intervals need many trees, and it is R-only with a C++17 compiler needed to build from source.
- **Links:** [Repo](https://github.com/grf-labs/grf) · [Home](https://grf-labs.github.io/grf/)
- **Popularity:** 1,123 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/grf-labs/grf/pull/418) · [2](https://github.com/grf-labs/grf/pull/388) · [3](https://github.com/grf-labs/grf/pull/647) · [4](https://github.com/grf-labs/grf/pull/603)

### linearmodels

**library** · by Kevin Sheppard · needs about 2 GB of memory (estimate) · runs on cpu · licence: NCSA · released 2017-02 · active

- **What it does:** A Python library that extends statsmodels with panel data regression, instrumental variable estimators, system regression and linear factor asset pricing models. It works with NumPy, pandas or xarray data and supports formula-based model specification.
- **Good at:** Covers a wide set of econometric estimators in one package: fixed and random effects panels, 2SLS, LIML, GMM and JIVE, and SUR/3SLS. It also includes specification tests such as Hausman and Cragg-Donald, and clustered covariance options.
- **Weak at:** It only fits linear models, so it is not suited to flexible nonparametric or machine-learning estimation of heterogeneous treatment effects (grf-style). It also does not cover IV panel models or dynamic panel models, which are listed as not started.
- **What people say:** Users ask how to export linearmodels panel regression results to LaTeX with significance stars and without confidence intervals. One thread reports that stargazer rejects linearmodels fitted models with a 'Please use trained OLS models' error.
- **Links:** [Repo](https://github.com/bashtage/linearmodels) · [Home](https://bashtage.github.io/linearmodels/)
- **Discussion:** [1](https://stackoverflow.com/questions/46279576) · [2](https://stackoverflow.com/questions/60620142)
- **Popularity:** 1,087 GitHub stars · licence on record: NCSA
- **Discussions that name it:** [1](https://github.com/bashtage/linearmodels/issues/130) · [2](https://github.com/bashtage/linearmodels/issues/176) · [3](https://github.com/bashtage/linearmodels/issues/477)

### MatchIt

**library** · by Kosuke Imai and colleagues · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL (>=2) · released 2017-02 · active

- **What it does:** An R package that matches treated and control units in observational studies so covariates are balanced before estimating treatment effects. It offers many matching methods, including nearest neighbor, optimal, full, genetic, exact, coarsened exact and cardinality matching, plus subclassification.
- **Good at:** Gives one simple interface to many matching methods and several propensity score estimators. It includes balance summaries and Love plots to check covariate balance before and after matching.
- **Weak at:** It only preprocesses data to reduce confounding, so a separate outcome analysis is still needed, and it cannot adjust for unmeasured confounders. It is limited to R and is not built for time-series or panel designs, where tools like CausalImpact or synthetic control fit better.
- **Links:** [Repo](https://github.com/kosukeimai/MatchIt)
- **Popularity:** 240 GitHub stars
- **Discussions that name it:** [1](https://github.com/kosukeimai/MatchIt/issues/163) · [2](https://github.com/kosukeimai/MatchIt/issues/185) · [3](https://github.com/kosukeimai/MatchIt/issues/184) · [4](https://github.com/kosukeimai/MatchIt/issues/128)

### rdrobust

**library** · by rdpackages · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-3 · released 2020-08 · active

- **What it does:** rdrobust is a package for Python, R and Stata that estimates and runs inference for regression discontinuity designs using local polynomial methods. It also includes data-driven bandwidth selection and RD plots based on binned means and local polynomial fits.
- **Good at:** It offers robust bias-corrected inference and data-driven bandwidth selection, and it supports covariates in RD designs. It is available in three languages and comes with replication examples and sample data.
- **Weak at:** It only covers regression discontinuity designs, so it does not suit other quasi-experimental settings such as synthetic control or matching. Its results depend on the RD assumptions holding, and it works best with enough observations near the cutoff.
- **What people say:** One thread reports a 'leading minor ... not positive definite' Cholesky error when state dummy variables are passed as covariates to rdrobust.
- **Links:** [Repo](https://github.com/rdpackages/rdrobust) · [Home](https://rdpackages.github.io)
- **Discussion:** [1](https://stackoverflow.com/questions/64520211)
- **Popularity:** 100 GitHub stars
- **Discussions that name it:** [1](https://github.com/rdpackages/rdrobust/issues/20) · [2](https://github.com/rdpackages/rdrobust/pull/11)

### sensemakr

**library** · by Carlos Cinelli and colleagues · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-3 · released 2017-07 · active

- **What it does:** An R package (with Stata and Python versions) that runs sensitivity analysis for OLS regression estimates, extending the omitted variable bias framework to show how much unobserved confounders could change a result.
- **Good at:** Reports robustness values, partial R2 and bounds benchmarked against observed covariates, plus bias contour plots and ready-made LaTeX or HTML tables for reporting.
- **Weak at:** It only covers linear regression (OLS) and does not estimate treatment effects or build comparison groups itself, so for matching, synthetic control or flexible effect estimation use MatchIt, grf or CausalImpact.
- **What people say:** One question asks how to run sensemakr's sensitivity analysis on a model fitted with fixest's feols rather than lm.
- **Links:** [Repo](https://github.com/carloscinelli/sensemakr) · [Home](https://carloscinelli.com/sensemakr/)
- **Discussion:** [1](https://stackoverflow.com/questions/78363310)
- **Popularity:** 100 GitHub stars
- **Discussions that name it:** [1](https://github.com/carloscinelli/sensemakr/issues/8) · [2](https://github.com/carloscinelli/sensemakr/pull/53) · [3](https://github.com/carloscinelli/sensemakr/issues/3) · [4](https://github.com/carloscinelli/sensemakr/issues/51) · [5](https://github.com/carloscinelli/sensemakr/issues/14)

### StatsPAI

**library** · by Bryce Wang · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2025-07 · active

- **What it does:** StatsPAI is a Python library for causal inference and applied econometrics with one unified API covering regression, IV, high-dimensional fixed effects, difference-in-differences, regression discontinuity, synthetic control, matching and double machine learning. It returns structured result objects, exports tables, and exposes machine-readable function schemas and an MCP server for agents.
- **Good at:** It brings many Stata and R-style workflows (reghdfe, csdid, rdrobust, synth, MatchIt-style matching) into a single Python API, with Stata-style standard-error conventions and tools to translate or run Stata commands. Its outputs are built for notebooks and agents, with summaries, tidy tables, plots, and LaTeX/Word export.
- **Weak at:** Numerical parity with R and Stata is uneven: only some estimators are checked against them, and many are only API-stable. For a publication-critical number, a focused and longer-established package such as pyfixest, or the original R/Stata implementation, may be the safer choice.
- **Links:** [Repo](https://github.com/brycewang-stanford/StatsPAI) · [Home](https://brycewang-stanford.github.io/StatsPAI/)
- **Popularity:** 395 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/brycewang-stanford/StatsPAI/issues/57) · [2](https://github.com/brycewang-stanford/StatsPAI/issues/54) · [3](https://github.com/brycewang-stanford/StatsPAI/issues/53) · [4](https://github.com/brycewang-stanford/StatsPAI/issues/52) · [5](https://github.com/brycewang-stanford/StatsPAI/issues/51)

### tfcausalimpact

**library** · by William Fuks · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-08 · active

- **What it does:** A Python implementation of Google's CausalImpact built on TensorFlow Probability. It fits a Bayesian structural time-series model on pre-intervention data, predicts the counterfactual for the post-period, and compares it with what was observed to estimate the intervention's effect.
- **Good at:** Gives a summary, a written report and a plot of absolute and relative effects with credible intervals from a simple call using the series, covariates and pre/post periods. Defaults to faster variational inference, with Hamiltonian Monte Carlo available when precision matters, and it produces results the authors describe as equivalent to the R package.
- **Weak at:** Fitting can be slow: complex series can take minutes with variational inference, and HMC on long or seasonal series can take an hour or more even on a GPU. It also needs TensorFlow and TensorFlow Probability, which is heavy for a single analysis, and like any CausalImpact method it relies on covariates unaffected by the intervention and on stable pre-period relationships.
- **What people say:** Users ask how to make tfcausalimpact results reproducible across runs, how to save its plot from the Python package, and how to read the p-value as a variable rather than from the text summary.
- **Links:** [Repo](https://github.com/WillianFuks/tfcausalimpact)
- **Discussion:** [1](https://stackoverflow.com/questions/69257795) · [2](https://stackoverflow.com/questions/71168478) · [3](https://stackoverflow.com/questions/77872291)
- **Popularity:** 683 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/WillianFuks/tfcausalimpact/issues/98) · [2](https://github.com/WillianFuks/tfcausalimpact/issues/55) · [3](https://github.com/WillianFuks/tfcausalimpact/issues/21)

### synthdid

**library** · by synth-inference · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2019-02 · stale

- **What it does:** An R package that estimates the average treatment effect in panel data with the synthetic difference in differences estimator. It takes an outcome matrix plus counts of control units and pre-treatment periods, and returns a point estimate, standard errors and plots.
- **Good at:** Handles settings with a single treated unit or period, or a block of units treated at the same time, such as the California Proposition 99 example. It includes placebo-based variance estimates and plotting tools.
- **Weak at:** Requires all treated units to start treatment simultaneously, so staggered adoption is not supported. The package is in beta and its interface may change; for other designs, other tools such as CausalImpact or grf may fit better.
- **Links:** [Repo](https://github.com/synth-inference/synthdid) · [Home](https://synth-inference.github.io/synthdid)
- **Popularity:** 318 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/synth-inference/synthdid/pull/42) · [2](https://github.com/synth-inference/synthdid/issues/70) · [3](https://github.com/synth-inference/synthdid/issues/91) · [4](https://github.com/synth-inference/synthdid/issues/78)

### SyntheticControlMethods

**library** · by Oscar Engelbrektson · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-06 · stale

- **What it does:** A Python package that estimates the causal effect of an intervention on panel or time-series data using synthetic controls. It builds a weighted average of untreated control units that mimics the treated unit before the intervention, then treats it as the counterfactual afterward.
- **Good at:** Gives a systematic way to choose comparison units when a randomized experiment is unavailable, as in the German reunification example. It plots the observed vs. synthetic outcome, the pointwise effect and the cumulative effect, and uses a convex optimizer (cvxpy) for the weights.
- **Weak at:** Valid results depend on strong assumptions: the control units must be unaffected by the intervention and their relationship to the treated unit must stay stable afterward. The search for the covariate-importance matrix is non-convex, so the global optimum is not guaranteed, and the setup centers on a single treated unit.
- **Links:** [Repo](https://github.com/OscarEngelbrektson/SyntheticControlMethods)
- **Popularity:** 197 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/OscarEngelbrektson/SyntheticControlMethods/issues/15) · [2](https://github.com/OscarEngelbrektson/SyntheticControlMethods/issues/3) · [3](https://github.com/OscarEngelbrektson/SyntheticControlMethods/issues/2) · [4](https://github.com/OscarEngelbrektson/SyntheticControlMethods/issues/25) · [5](https://github.com/OscarEngelbrektson/SyntheticControlMethods/issues/27)

### zEpid

**library** · by Paul Zivich · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2017-10 · stale

- **What it does:** A Python epidemiology analysis package that works on pandas data frames. It computes basic epidemiologic measures, draws plots, and implements causal inference estimators such as IPTW, AIPTW, g-formula, TMLE and generalizability/transportability methods.
- **Good at:** Covers a wide range of epidemiology and causal estimators in one package, including g-formula variants, doubly robust AIPTW and TMLE with optional sklearn learners, plus handy measures, forest plots and Table 1 tools. It has tutorials for epidemiologists.
- **Weak at:** It is not built for quasi-experimental designs such as synthetic control, matching or causal forests, so grf, MatchIt or CausalImpact fit those better. Its scope is aimed at classic epidemiology workflows rather than general-purpose machine learning.
- **What people say:** One thread asks how to compute a p-value for a risk ratio from zEpid's RiskRatio results in Python, using the package's standard error output.
- **Links:** [Repo](https://github.com/pzivich/zEpid) · [Home](http://zepid.readthedocs.org)
- **Discussion:** [1](https://stackoverflow.com/questions/70778082)
- **Popularity:** 160 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/pzivich/zEpid/issues/101) · [2](https://github.com/pzivich/zEpid/pull/131)

## Where to watch

- github.com/grf-labs/grf
- r/statistics
- r/AskStatistics
