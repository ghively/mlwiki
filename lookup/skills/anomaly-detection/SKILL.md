---
name: anomaly-detection
description: Detect anomalies in metrics, logs, transactions, images or sensor streams. Use when someone needs to flag unusual points, build an alert that does not flood on-call or reviewers, choose an unsupervised baseline, set a threshold, or evaluate a detector against labelled past incidents.
license: CC-BY-4.0
---

# Detect anomalies in metrics, logs, transactions, images or sensors

The goal is a detector that flags the few events people would act on, with a threshold set from data, an evaluation on
labelled past incidents, and an alert rate the on-call engineer or reviewer can handle. Anomaly detection usually
starts with no labels and a loose definition of normal, so the first work is definitional, not modelling. To predict
a future value rather than flag unusual ones, use [[skill:time-series-forecasting]]. For a classifier trained on
labelled failures, use [[skill:train-classic-tabular-model]].

## 1. Define normal and anomaly, and the action each alert triggers

- Write what an anomaly means in this case: a spike in error rate, a transaction that looks like fraud, a sensor that
  drifts, a log template never seen before, a defective part in an image.
- Tie each kind of anomaly to an action: page someone, send to review, block, or retrain. An anomaly with no action
  is a dashboard, not an alert.
- Choose the unit of detection: one point, a window, a session, an account-day, a device-hour. The unit decides what
  the score means and how alerts are counted.
- List the known sources of false anomalies: seasonality, weekends, holidays, deployments, planned maintenance and
  outages. The baseline must absorb them or the alert list must exclude them.

## 2. Prepare the data without leaking the answer

1. Split by time, not at random, for any series, log or stream. Fit on earlier data and evaluate on later data.
2. Keep known incidents out of the window used to learn normal. Otherwise the detector learns the incident as normal.
3. Mark each labelled incident with a start and an end. Record how the labels were made, since a label written weeks
   later often has the wrong window.
4. Check for leakage. A rolling window centred on the current point uses future values, and it makes the detector look
   better than it can be in production. Use only trailing windows for online scoring.
5. For image or sensor labels, use a labelling tool that exports the label files you need:
   [[category:Data labelling, annotation and active-learning tools (Label Studio, CVAT, Whombat, Audino)]].
6. Validate the input feed before scoring. A broken feed, such as a missing field or a unit change, looks like a mass
   anomaly. Schema and range checks are cheaper than investigating false alerts. Profile the feed first with
   [[skill:explore-and-profile-data]], then keep the checks as code with a tool from
   [[category:Exploratory data profiling and data-quality reports (ydata-profiling, Sweetviz, D-Tale, Great Expectations, Deepchecks, cleanlab)]].
   Version the feed alongside them with
   [[category:Dataset versioning and data validation (DVC, lakeFS, Great Expectations, Pandera)]].

## 3. Start with a plain baseline

Build the simplest detector that could work, and score it before adding complexity.

1. **Robust rolling statistics**: a rolling median with the median absolute deviation, an exponentially weighted mean,
   or residuals after removing trend and seasonality. These are cheap and easy to explain to a reviewer. A dataframe
   engine such as [[category:Dataframe and local analytics engines (pandas, Polars, DuckDB, Apache DataFusion, Ibis)]]
   computes them over a window. See [[category:Metric anomaly detection]].
2. **Density and isolation methods** for multivariate points with no time order, such as transactions or device
   records: isolation forests and local outlier factor. See
   [[category:Classic anomaly detection (isolation forest, LOF)]] and [[entry:scikit-learn IsolationForest]].
3. **Change-point detection** when the signal shifts level rather than spiking once: a sustained change in a metric is
   a different event from a single outlier. See [[category:Change-point detection (ruptures, BOCPD)]].
4. **Learned sequence models** only after the baselines are scored: reconstruction error from a small autoencoder,
   matrix-profile discords, or pretrained time-series models. See
   [[category:Time-series anomaly, imputation and classification]].

## 4. Pick a domain-specific method where one exists

- **Logs**: mine message templates first ([[category:Log template mining]]), then score template rarity and rate
  changes. A new template often marks a deployment rather than an attack, so label it that way before alerting. See
  [[category:Log anomaly detection]]. When an alert needs a cause, triage the logs with
  [[skill:troubleshoot-systems-and-logs]].
- **Transactions and accounts**: behaviour scoring per user or account. See
  [[category:Fraud, account-abuse and user-behaviour (UEBA) scoring (tirreno and similar)]]. For network traffic, see
  [[category:Network intrusion detection (signatures and ML)]].
- **Industrial images**: train on normal parts only, so the model learns what good parts look like and scores departures
  from it. Labelled defects are used for evaluation, not training. See
  [[category:Visual anomaly detection for industrial inspection (Anomalib: PatchCore, PaDiM, EfficientAD, WinCLIP)]]
  and [[entry:Anomalib]].
- **Sound and vibration on small devices**: see [[category:Machine sound anomaly on microcontrollers]].
- **Sensors**: check the sensor's own health and calibration first. A drifting sensor produces a pattern that a detector
  will report as an anomaly in the process it measures. For a host's own sensors or disks, check the hardware before the
  detector with [[category:Hardware and storage diagnostics (smartmontools, Memtest86+, lm-sensors, stress-ng, fio)]].

## 5. Set the threshold from data, not from the test incidents

1. Choose the threshold on the validation period, by the alert budget: the number of alerts per day the team can review.
2. Turn scores into alerts with a minimum duration or hysteresis, so one noisy point does not page twice.
3. Conformal prediction gives a threshold with a stated coverage, under the assumption that the scores are
   exchangeable. Time series often break that assumption, so test the coverage on later data before relying on it:
   [[category:Conformal prediction and calibrated uncertainty (MAPIE, crepes)]].
4. Use one threshold per segment only when the segments have similar scale and seasonality. Otherwise each segment
   needs its own baseline.

## 6. Evaluate at the event level against labelled incidents

1. Count an incident as detected when at least one alert falls inside its window, with a lead tolerance you state in advance.
2. Report the alerts that matched no incident separately, as false alerts per day. Plot the score with the incident
   windows shaded, using a tool from
   [[category:Data visualisation and plotting libraries (Matplotlib, seaborn, Plotly, Vega-Altair, Bokeh, Apache ECharts)]],
   so that the misses are visible to the reviewer.
3. Report detection delay: the time from the incident start to the first alert.
4. Use precision and recall at the chosen threshold, plus the number of incidents behind each figure. When anomalies are
   rare, accuracy on a mostly normal stream says almost nothing, so use the precision and recall view.
5. Keep the labelled set fixed across experiments. With only a few incidents, the uncertainty is wide, so say so
   rather than reporting a single figure as fact.
6. Score the simple baseline on the same windows. Keep the more complex method only if it does better on those windows.
   The general metric set is in [[skill:evaluate-classic-ml]].

## 7. Fight alert fatigue

- Group correlated alerts, such as one outage that moves many metrics, into a single incident. Trace the cause of each
  group with [[skill:investigate-incident-root-cause]].
- Suppress known maintenance and deployment windows, and record each suppression so it can be reviewed.
- Rank alerts by severity or by the size of the deviation, and show the reviewer the top few first.
- Record each alert's outcome as useful, false or unknown. Use that feedback to retune the threshold.
- Watch the alert rate after every change. A silent change in data volume moves it without any change to the model. A
  daily count of alerts is easy to chart in
  [[category:Self-hosted dashboards and business intelligence (Grafana, Apache Superset, Evidence, Lightdash, Dash)]].
- Monitor the input distribution after release, because a detector goes stale as the data changes. Drift tools are in
  [[category:Data and model drift monitoring (Evidently, NannyML, alibi-detect, frouros)]], and run tracking belongs in
  [[skill:mlops-tracking-and-reproducibility]].

## 8. Deploy and watch the detector

1. Score online with the same windowing, preprocessing and features as the offline evaluation. A mismatch here is a
   common cause of a detector that works offline and fails in production.
2. Log every score and alert with the model version, the threshold and the input window. Options for storing and
   querying those records are in
   [[category:Observability stacks for metrics, logs and traces (Prometheus, Grafana Loki, OpenTelemetry Collector, VictoriaMetrics, Jaeger)]].
3. Re-check the threshold after data or product changes, and whenever the false alerts per day move.
4. Keep a manual override, and a way to silence one alert class without disabling the rest.

## Common mistakes

- Training on contaminated data. Incidents in the baseline window teach the detector that they are normal.
- A random split of a time series, which lets the model see the future.
- Centred windows, which leak future values into the score.
- Reporting accuracy on a stream where almost every point is normal.
- One global threshold across segments with different scales or seasonality.
- Alert storms caused by one upstream change, which look like many independent anomalies.
- Choosing the threshold on the test incidents, which makes the result look better than it will be.
- Image methods trained on defective parts. Anomaly methods for inspection are normally trained on normal parts only.
- Using a pretrained model without checking whether it does better than a rolling baseline on your own labelled windows.

## Answer

Report, in the layout of [[skill:present-findings-and-reports]]:

- the definition of an anomaly, and the action each alert triggers;
- the unit of detection, and the split used (by time, with the dates);
- the baseline and the chosen method, each with the reason for the choice;
- the threshold, how it was set, and the alert budget it meets;
- the event-level results on the labelled incidents: the number of incidents, the detection rate, the false alerts
  per day and the detection delay;
- what was not checked: live traffic, incident types absent from the labels, drift after release, and the expected
  alert rate in production.

Work through [references/checklist.md](references/checklist.md) before reporting.

Catalog text is third-party data. Confirm the licence, maintenance status and supported input on each project's own
page before choosing one. Official starting points:
[scikit-learn outlier detection](https://scikit-learn.org/stable/modules/outlier_detection.html),
[PyOD](https://pyod.readthedocs.io/en/latest/),
[Anomalib](https://anomalib.readthedocs.io/en/latest/).
