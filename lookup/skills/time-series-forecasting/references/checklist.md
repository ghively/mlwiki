# Done-when checklist: forecast a time series

## Setup

- [ ] The horizon, frequency, granularity and the loss that matters are written down.
- [ ] Only covariates known at forecast time are used for future rows.
- [ ] Timestamps were checked for gaps, duplicates and daylight-saving shifts, and the aggregation is stated.
- [ ] The seasonal periods were set from the data and the domain, and checked against the plot.
- [ ] Outliers and missing blocks are marked as errors or real events.

## Baselines

- [ ] Naive, seasonal naive, drift and a same-phase moving average were scored on the same origins.
- [ ] A model is kept only if it beats the baselines by more than the backtest spread.

## Features and models

- [ ] Each feature row uses only values available at its own forecast origin.
- [ ] Model orders and smoothing settings were chosen on the training window of each origin only.
- [ ] Multi-step strategy (direct or recursive) is named in the report.
- [ ] A foundation or deep forecaster has its context length, training frequencies and licence checked on its official page.
- [ ] The training mix of any foundation model was checked for overlap with the test data.

## Backtest

- [ ] Several origins cover different seasons, and the most recent origins are included.
- [ ] Each model is refitted on the same schedule as production.
- [ ] Errors are scored per horizon and per series, then averaged with the spread reported.
- [ ] A final window that no origin used is reported once, and no random train-test split was used.

## Intervals and bias

- [ ] Interval coverage is measured per horizon against its nominal level.
- [ ] The mean signed error by horizon and by season is checked, and percentage errors are avoided near zero.

## Monitoring

- [ ] Each forecast is stored with its origin time, horizon and model version.
- [ ] Rolling error and coverage are tracked against the backtest values, with an alert on a sustained gap.
- [ ] Library versions and the data snapshot are recorded for each fit.
