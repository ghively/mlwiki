# Done-when checklist: find the root cause of an incident

## Stabilise

- [ ] One incident lead and one timeline keeper are named.
- [ ] The impact was reduced first, and the state before and after each mitigation is recorded.
- [ ] Evidence (dashboards, log ranges, configuration, deploy history) was copied before retention removed it.
- [ ] A one-line symptom is written: what, for whom, since when, how often.

## Timeline and signals

- [ ] Every event on the timeline has a source, on one clock and one time zone.
- [ ] The first bad moment comes from the data, not from the time someone noticed.
- [ ] Golden signals and RED measures exist for each service on the request path and its dependencies.
- [ ] Latency was compared at the same percentile, and gaps in the series were checked for collector failures.

## First change, logs and traces

- [ ] Each change point was checked against the raw plot and against the same period in an earlier week.
- [ ] Level shifts and single spikes are reported separately.
- [ ] A measurement change (collector, metric name, unit) was ruled out.
- [ ] New log templates were read raw, and the failing span sits in a service whose signal changed first.

## Causes and tests

- [ ] Each candidate cause is written as a statement a test can fail, and ranked.
- [ ] Each candidate was checked against the code diff and the configuration diff.
- [ ] AI triage output, if used, was read only as a suggestion, and each claim was opened.
- [ ] Hypotheses were tested one at a time, with the result of each recorded before the next.
- [ ] The confirmed cause was reproduced, or its removal was shown to remove the symptom, against a comparison group.

## Postmortem

- [ ] Impact, timeline, root cause, trigger and contributing factors are written as separate parts.
- [ ] The report is blameless: it names the process and system gaps, not a person.
- [ ] Every action has one owner, a due date and a type (prevent, detect or mitigate).
- [ ] The charts in the report can be rerun from the data.
