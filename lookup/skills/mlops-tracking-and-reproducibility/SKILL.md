---
name: mlops-tracking-and-reproducibility
description: Track experiments, version data and models, make runs reproducible, register and promote models through explicit gates, and monitor them in production for drift and failure. Use when someone asks how to keep a record of training runs, how to reproduce a result, how to version a dataset or a model file, how to decide which model to release, or how to detect that a deployed model has gone wrong.
license: CC-BY-4.0
---

# Track, reproduce, promote and monitor models

The goal is that any model in use can be traced back to the exact code, data, configuration and environment that
made it, that a new model is promoted only by a rule written before the comparison, and that a deployed model is
watched for the failures that matter. Many ML projects fail this not in training but in the months afterwards, when
nobody can say which run produced the model in production. For the building of the service that serves the model,
see [[skill:build-ai-backend-api]]; for the evaluation design itself, see [[skill:evaluate-classic-ml]] and
[[skill:evaluate-llm-and-rag]].

## 1. Record every run automatically

1. Log each training or evaluation run with a unique run identifier, the start and end time, the git commit of the
   code, the full configuration, the metrics per epoch or step, and the output artefacts. Do this in code, not from
   memory afterwards.
2. Log the dataset version (see section 2) and the random seeds for every library that uses one.
3. Log the hardware, the driver and library versions, and the container image digest or the lockfile hash. Two runs on
   different GPUs can differ, and this is often the reason a result does not reproduce.
4. Choose a tracker that fits the team's hosting rules. The categories to compare are
   [[category:Experiment tracking, model registries and ML pipelines (MLflow, Aim, ClearML, ZenML, Metaflow, Kedro)]]
   and [[category:LLM application tracing and observability (Langfuse, Arize Phoenix, Opik)]] for generative apps.
   [[entry:MLflow]] is one entry in the first category. Check its licence and hosting model on the official page.
5. Keep the tracker's record as the source of truth for comparisons. A metric copied into a spreadsheet by hand is
   not a record.

## 2. Version the data and the splits

1. Give each dataset a content hash or a version tag, and store the hash with every run that used it. A file that
   changed in place is a different dataset, even when the name is the same.
2. Store the train, validation and test splits as files with their identifiers, not as a random seed alone. A
   re-split that happens silently moves the test set and invalidates every earlier comparison.
3. For time-ordered data, split by time and record the cut-off dates. A random split leaks future information into
   training.
4. Keep the raw data read-only and derive the cleaned data by a script that is itself versioned. Preprocessing
   changes are model changes.
5. Validate each new data version against a schema and expected ranges before any run uses it. Profile the version
   first with [[skill:explore-and-profile-data]], and use a tool from
   [[category:Exploratory data profiling and data-quality reports (ydata-profiling, Sweetviz, D-Tale, Great Expectations, Deepchecks, cleanlab)]]
   to turn the findings into checks. Tools for the checks and the versions are in
   [[category:Dataset versioning and data validation (DVC, lakeFS, Great Expectations, Pandera)]]; the
   [[entry:DVC (Data Version Control)]] entry is one to compare. Confirm its features and licence on its official page,
   such as the [DVC start guide](https://dvc.org/doc/start).
6. Check for leakage before trusting a metric: duplicate rows across splits, features computed from the full dataset
   including the test rows, and labels that were known only after the prediction time.

## 3. Make a result reproducible

1. Write the reproduction recipe as one command that takes a run identifier and rebuilds the environment, data and
   configuration from the record in section 1.
2. Before calling a result reproducible, run the same configuration several times with different seeds, and compare
   the spread with the difference you want to claim. Report the mean and the spread, not one lucky run.
3. Expect GPU kernels to be non-deterministic unless you set the library's deterministic options and accept the slowdown.
   Record which setting you used. Fixing seeds alone does not guarantee identical floats.
4. Pin dependencies with a lockfile. At least once per release, rebuild from the lockfile in a clean environment,
   rerun the recipe and compare the headline metric with the stored record. Fail the release if the difference is
   larger than the spread from step 2. A result that only reproduces on one workstation is a failure of this step.
5. For a model file, store its checksum next to the run record. For a downloaded base model, store the source and the
   revision identifier, so a later re-download can be verified.
6. When a report is generated from a notebook, run the notebook from top to bottom in the clean environment as part
   of the recipe. Tools for this are in
   [[category:Notebooks and reproducible report generation (Jupyter, Quarto, Papermill, nbconvert, Pandoc)]].

## 4. Compare candidates fairly

1. Fix the comparison before the runs: the metric, the test set, the slices that matter (for example, by language,
   region or device), and the minimum difference that would change the decision.
2. Compare candidates on the same frozen evaluation set and the same preprocessing. A candidate that saw different data
   is not a fair comparison.
3. Use a simple baseline first: a majority class, a rules-based system or a linear model. A complex model that does not
   beat the baseline on the slices that matter should not be promoted.
4. Use the test set once, for the final decision. Tuning on it makes its numbers optimistic.
5. For LLM outputs judged by another model, check the judge against human labels before using its scores, and keep
   the judge model and prompt fixed across candidates. The judging pitfalls are in
   [[guide:building-and-orchestrating-agents.md#llm-as-judge-pitfalls]].
6. Judge agent runs by their outcome first, and read the transcripts of failures before trusting the score. See
   [[guide:building-and-orchestrating-agents.md#trajectory-versus-outcome]].

## 5. Register and promote through gates

1. Register each model that passes the baseline with its run identifier, data version, evaluation report and licence
   kind. A model without its licence is not promotable, since it may not be allowed in the product. Check each licence
   with [[skill:check-licences-for-deployment]].
2. Define the stages you use, such as candidate, staging and production, and the rule that moves a model between
   them. Registries differ in what they call stages; the names and the rule are your convention.
3. Promotion gates are written down before the run: the metric and slices that must pass, the latency and memory
   limits from the deployment target, the safety checks, and a named person who signs off.
4. Shadow the candidate on live inputs without serving its answers, then compare its outputs with the current model
   on the same inputs. Only then serve it to a small share of traffic.
5. Keep the previous production model deployable. A rollback that needs a rebuild is not a rollback.
6. Record every promotion and rollback with the reason, the date and the person who decided.

## 6. Monitor in production

1. Watch the inputs: distribution of key features, input length, language mix and the share of requests rejected by
   validation. A drift check compares a recent window with the reference data the model was evaluated on.
2. Watch the outputs: label distribution, confidence distribution and the rate of refusals, fallbacks or validation
   failures. For generative models, track the rate of answers flagged by grounding or safety checks.
3. Watch performance when labels arrive. Labels often come late, so define the delay and compare the model on the
   labelled subset, not on the most recent traffic alone.
4. Watch the system: latency percentiles, error rate, queue wait, memory and cost per request. A model that is accurate
   but too slow in production has failed. Collect these with a stack from
   [[category:Observability stacks for metrics, logs and traces (Prometheus, Grafana Loki, OpenTelemetry Collector, VictoriaMetrics, Jaeger)]]
   and show them on a dashboard from
   [[category:Self-hosted dashboards and business intelligence (Grafana, Apache Superset, Evidence, Lightdash, Dash)]].
5. Use drift tools from [[category:Data and model drift monitoring (Evidently, NannyML, alibi-detect, frouros)]].
   [[entry:Evidently]] and [[entry:NannyML]] are two entries to compare; check which statistical tests each one uses and
   what it needs in terms of labels on its official page.
6. Set alert thresholds from the reference period, and alert on a sustained change over a window. A single spike
   trains people to ignore the alert. When an alert fires, investigate it with
   [[skill:investigate-incident-root-cause]] before changing the model.
7. Sample a fixed share of live outputs for human review, and record the reviewer's verdict against the model version,
   so review results feed the next evaluation set.
8. Use calibrated uncertainty where the decision depends on it. For prediction sets with a coverage guarantee, see
   [[category:Conformal prediction and calibrated uncertainty (MAPIE, crepes)]].

## 7. Retrain without breaking the record

1. Retrain on a schedule or on a trigger, and treat each retrain as a new run that goes through sections 1 to 5.
2. Never overwrite a registered model. Each version keeps its own record, even when the code is the same.
3. Keep a model card per registered model: intended use, data, evaluation results, known failure slices and the
   licence kind of its weights and its training data.
4. Review the monitoring thresholds after each retrain. A threshold set for the old model can be wrong for the new one.

## Common mistakes

- Logging metrics but not the commit, the data version and the configuration, so a result cannot be rebuilt.
- Fixing a seed and calling the run reproducible without measuring the spread across seeds.
- Re-splitting data silently, which moves the test set.
- Comparing models on different preprocessing or different evaluation sets.
- Tuning on the test set and then reporting it as held out.
- Promoting a model with no baseline comparison.
- Monitoring only accuracy, which arrives too late to catch a failure early.
- Drift alerts on every fluctuation, with no window and no threshold agreed in advance.
- Deleting or overwriting an old model file that a past result depends on.
- Ignoring the licence of the weights and the training data when a model is registered.

## Answer

Report what was set up and what was tested, in the layout of [[skill:present-findings-and-reports]]:

- the record kept for each run, and a sample run that was rebuilt from it, if it was actually done;
- the data versions, split identifiers and leakage checks, with what was found;
- the variation across repeated runs, and the comparison rule written before the runs;
- the promotion gates, the stages, and the rollback procedure, and whether a rollback was rehearsed;
- the monitors in place and their thresholds, with what each one would have caught;
- what was not checked: real traffic, real labels, and any tool not installed or run; the licence, hosting and feature
  claims for each tracker, registry and monitor are to be confirmed on the official page, since catalog text is
  third-party data;
- what the catalog does not cover, so the reader knows where to look next.

Work through [references/checklist.md](references/checklist.md) before reporting.
