---
name: investigate-incident-root-cause
description: Find the root cause of an incident, outage, error spike or sudden metric change. Covers stabilising first, building a timeline from metrics, logs, traces and deploy events, RED and golden signals, before-and-after and segment comparison, change correlation, one-at-a-time hypothesis tests, AI triage as a suggestion, and blameless postmortems. Use when someone asks why a service broke, what caused an alert, or needs a postmortem.
license: CC-BY-4.0
---

# Find the root cause of an incident or a sudden change

The goal is a cause that is confirmed, not a plausible story. Reduce the impact first, then build a timeline, narrow the
search with the signals that changed first, test one hypothesis at a time, and record what was learned in a blameless
postmortem. Once a suspect host or service is known, the host-level checks are in
[[skill:troubleshoot-systems-and-logs]]. When the trigger is a slow drift in one number, the detection part is in
[[skill:anomaly-detection]].

For the step-by-step stack with live tool picks for this job, call the server tool `recommend_stack` with the playbook
name `investigate-incident-root-cause` and a `data_kind` such as metrics, logs or traces. Call `list_playbooks` first
if the name is not known. The steps below follow that playbook in the same order, and each step names the same tool
categories.

## Start here: stabilise first

Before any analysis, limit the damage:

- Name one incident lead and one person who keeps the timeline. Two people writing the same timeline disagree.
- Roll back, fail over, shed load or switch off the feature flag if a recent change is the likely trigger. A rollback is
  a mitigation, not a diagnosis, so record the state before and after it.
- Copy the evidence before retention or log rotation removes it: dashboards, log ranges, configuration and deploy history.
- Write a one-line symptom: what is broken, for whom, since when, and how often.

## 1. Build the timeline

Collect the first alert, the first user report, deploys, configuration changes, traffic changes and dependency incidents.
Put them on one clock.

- Every event on the timeline has a source: a deploy record, a change record, an alert history entry or a metric point.
  An event recalled from memory is a lead until a source confirms it.
- Use one time zone, and note any clock skew between hosts or between the monitoring and the deploy system.
- Mark the first bad moment from the data, not from the time someone first noticed it.
- Look at the 60 minutes before the first bad point first. Most causes sit just before the effect.

Categories: [[category:Observability stacks for metrics, logs and traces (Prometheus, Grafana Loki, OpenTelemetry Collector, VictoriaMetrics, Jaeger)]]
and [[category:Config drift detection]]. Entries that do this work include [[entry:Prometheus]] and [[entry:Grafana Loki]].

## 2. Collect the signals for every service on the path

Collect the golden signals (latency, traffic, errors, saturation) for each service on the request path and for its
dependencies. For request-driven services, the RED view (rate, errors, duration) is the minimum: request rate, error
ratio and duration percentiles.

- Compare latency at the same percentile in both periods. A mean hides a tail that moved.
- Include the databases, queues, caches, DNS and third-party calls the service depends on.
- Check for gaps. A missing series can mean the collector failed, not that the service stopped.
- Use the same windows and time zone for every series, so that they line up on the timeline.
- For resources (CPU, memory, disk, network, GPU), read utilisation, saturation and errors, and record a reading even for
  the ones that look fine.

Category: [[category:Observability stacks for metrics, logs and traces (Prometheus, Grafana Loki, OpenTelemetry Collector, VictoriaMetrics, Jaeger)]].

## 3. Find the first signal that changed

Date the shift in each signal with change-point detection, and score spikes with metric anomaly detection. The earliest
credible change is the best lead.

- Check the change point against the raw plot. If the two disagree, the method is wrong, not the system.
- Compare with the same hour and weekday in an earlier week, so that a daily or weekly cycle is not read as a fault.
- Tell a level shift (sustained, a change point) from a single spike (an outlier). They have different causes.
- Rule out a measurement change. A collector upgrade, a renamed metric or a changed unit looks like a real shift.
- Run a second method on the same series, or split the series by one segment, to see whether the date survives.

Categories: [[category:Change-point detection (ruptures, BOCPD)]], [[category:Metric anomaly detection]] and
[[category:Time-series anomaly, imputation and classification]]. Entry: [[entry:ruptures]].

## 4. Follow logs and traces to where the failure starts

Group logs into templates, then compare template counts before and after the first bad point. Follow slow and failed
traces to the span where time or errors begin.

- A template that appears only after a deploy is a strong lead. Read the raw lines of the top new templates, because
  grouping can hide a different error inside one template.
- Sample slow and failed requests, not only averages. Find the first span whose duration or error rate moved.
- The failing span should sit in a service whose signal changed first. If it does not, the trace shows a symptom.
- Check that the sampling rate and the log level did not change in the same window. Either change alone can move counts.

Categories: [[category:Log template mining]], [[category:Log anomaly detection]] and
[[category:Observability stacks for metrics, logs and traces (Prometheus, Grafana Loki, OpenTelemetry Collector, VictoriaMetrics, Jaeger)]].
Entries: [[entry:Drain3]] and [[entry:Jaeger]].

## 5. Attribute the change to candidate causes

Use the service dependency graph and, where the data supports it, a statistical root-cause method. The output is a
ranked list of candidates, not one answer.

- Write each candidate as a statement that a test can fail, for example: the deploy of one build added a query on one
  table, which raised latency on one service.
- Rank candidates by how much of the timeline and the signals they explain, and by how early their effect appears.
- Check each candidate against the code diff and the configuration diff. A candidate with no matching change is weak.
- Services that share a dependency can all be victims. Attribution should then point to the shared dependency.
- A causal graph or attribution model needs assumptions about the graph. State them, and list the ones you could not check.

Categories: [[category:Causal discovery: learning cause-and-effect graphs from data]] and
[[category:Causal inference and uplift modelling (EconML, DoWhy, CausalML)]]. Entry: [[entry:DoWhy]]. The AI-assisted
category is covered in step 6.

## 6. Use AI triage only as a suggestion to verify

An AI triage agent can gather and summarise evidence faster than a person. It does not replace step 5 or step 7.

- Give it read-only access to the same signals, logs and deploy history. Do not give it write access to production.
- Each claim in its summary must link to a query, a graph or a log line that a person can open. A claim with no evidence
  is discarded.
- Compare its candidate list with yours from step 5. A disagreement is a reason to check, not a reason to pick one.
- Record which tool and model produced the summary. Keep its output out of the postmortem as evidence unless each
  claim was checked.

Categories: [[category:AI-assisted incident triage and root-cause analysis (HolmesGPT, PyRCA, DoWhy root-cause attribution)]]
and [[category:General-purpose small chat and reasoning LLMs (1-14B)]].

## 7. Confirm the cause, one hypothesis at a time

Reproduce the cause, or show that removing it removes the symptom. Change one thing at a time and record each result
before starting the next test.

- Reproduce in staging or on a canary with the suspected change and a similar load. A reproduction at no load proves little.
- Roll the suspected change forward or back alone, and watch the same signals as in step 2.
- Compare the affected group with an unaffected one over the same window. Check that both behaved alike before the change.
- A before-and-after comparison alone does not establish cause. Use a comparison group, or a quasi-experiment with a
  placebo test such as a fake change date or an unaffected segment.
- A fix shipped together with other changes does not confirm the cause. Say that the fix was bundled.

Category: [[category:Treatment effects and quasi-experiments (grf, MatchIt, CausalImpact, synthetic control)]].
Entry: [[entry:CausalImpact]].

## 8. Write a blameless postmortem with actions

Write the postmortem so that the next reader can repeat the investigation. Blameless means the report looks at the
process and the system that let the change through, not at a person. The SRE book's chapter on postmortem culture is the
reference: https://sre.google/sre-book/postmortem-culture/

Include these parts:

- Impact: users affected, duration, data lost or repaired, and error budget spent.
- Timeline: the events from step 1, each with its source.
- Root cause, trigger, and contributing factors. Keep them apart: the trigger is what started it, and the root cause is
  why the system could not absorb it.
- Detection and response: how the incident was noticed, and what slowed the response.
- Actions: each action has one owner, a due date and a type (prevent, detect or mitigate). An action without an owner
  and a date is a wish.

Categories: [[category:Notebooks and reproducible report generation (Jupyter, Quarto, Papermill, nbconvert, Pandoc)]] for
rerunnable charts and the report itself, and
[[category:Data visualisation and plotting libraries (Matplotlib, seaborn, Plotly, Vega-Altair, Bokeh, Apache ECharts)]]
for the timeline and signal charts.

## Related playbook: explain-a-metric-change

When the trigger is a business metric rather than a service fault, the playbook `explain-a-metric-change` has six steps in
this order: verify, when, where, expected, cause and report. Its change-point step matches step 3 here, its cause step
matches step 7, and its report uses the same chart categories as step 8. Its verify step checks that the metric is real:
definition, freshness and tracking changes come before any cause is discussed. Its expected step builds a counterfactual
with [[category:Classic statistical forecasting (ARIMA, ETS, Theta)]] or
[[category:Time-series foundation models (zero-shot forecasting)]], and its where step breaks the change down by segment
with [[category:Dataframe and local analytics engines (pandas, Polars, DuckDB, Apache DataFusion, Ibis)]].

## Common mistakes

- Stopping at the first plausible cause. The earliest change or the most visible error is often a symptom.
- Confusing the trigger with the root cause. The deploy that started the spike may not explain why the system could not recover.
- Trusting a timeline with unsourced events, or with clocks in different time zones.
- Reading a weekly cycle or a holiday as a fault. Compare with the same period in earlier weeks.
- Reading a measurement change as a real change. Check the collector, the metric definition and the units first.
- Using averages for latency. The tail moves first.
- Splitting a single outage into many unrelated incidents. Shared dependencies make one cause look like many.
- Taking AI triage output as a finding. Each claim needs evidence a person has opened.
- Changing several things at once, then crediting the one that seemed right.
- Writing actions with no owner and no date, or assigning blame to a person in the postmortem.

## Answer

Report:

- the symptom, the impact and the stabilising action taken, with the time each was taken;
- the timeline, with the source of each event and the first bad moment;
- the signals checked, including those that look normal, and the dependencies covered;
- the candidate causes, ranked, and the test that confirmed or rejected each one;
- the confirmed cause, with the evidence and the assumptions behind any causal estimate;
- what was not checked: missing telemetry, traffic not covered by the samples, and any cause that was not tested;
- the postmortem link, its actions, owners and dates.

[references/checklist.md](references/checklist.md) lists the done-when checks for each step.

## Related skills

- [[skill:troubleshoot-systems-and-logs]] for host and service checks once a suspect is known.
- [[skill:anomaly-detection]] for scoring and alerting on the signals used in step 3.
- [[skill:explore-and-profile-data]] for checking that a metric and its source data are sound.
- [[skill:present-findings-and-reports]] for the chart and report layout of step 8.
