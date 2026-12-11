---
name: time-series-forecasting
description: Forecast a time series with seasonal naive baselines, classic statistical models, gradient boosting on lag features, per-dataset deep forecasters or pretrained zero-shot foundation forecasters, validated by rolling-origin backtesting and checked for interval coverage. Use when someone needs to predict future values of demand, energy, sensors, traffic, sales or any series indexed by time, or asks which forecasting method to use.
license: CC-BY-4.0
---

# Forecast a time series

The goal is a forecast whose accuracy is measured on past periods the model had not seen, against a baseline that is
hard to beat, with intervals whose coverage has been checked. Most forecasting mistakes are about the calendar, not the
model: a random split that leaks the future, a feature built from a later value, a seasonal period set wrong, or a test
window that covers one quiet week. Do the setup and the baselines before choosing a model. For a non-time-indexed table,
use [[skill:train-classic-tabular-model]].

## 1. Define the forecast

- Write the **horizon** (how far ahead), the **frequency** (hourly, daily, weekly), and the **granularity** (one series
  per store, per sensor, or a total). Ask which horizons the decision really uses; a model good at one step ahead may
  be poor at day seven.
- List what is **known at forecast time**. Weather forecasts, holidays and planned promotions are often known in
  advance; actual weather, actual sales and actual traffic are not. Only known-in-advance covariates may be used for
  future rows.
- Name the **loss that matters**. Under-forecasting a stockout costs more than over-forecasting leftover stock, which
  points to a quantile forecast, not a mean.
- Decide whether the totals must add up (for example, regional forecasts summing to a national one). If so, plan a
  reconciliation step.

## 2. Inspect the series before modelling

- Check the timestamps: gaps, duplicates, time-zone changes, daylight-saving shifts, and irregular sampling. Resample to
  the target frequency, and say which aggregation was used (sum, mean, last). Profile the series first with
  [[skill:explore-and-profile-data]].
- Find the seasonal periods (daily, weekly, yearly) from the data and the domain. A wrong period breaks every model
  that uses it.
- Look for level shifts, structural breaks and changes in variance. Methods for locating them are in
  [[category:Change-point detection (ruptures, BOCPD)]]. A break in the training window may mean only recent data
  should be used.
- Mark outliers and missing blocks, and decide whether they are errors or real events. Imputation methods are listed
  under [[category:Time-series anomaly, imputation and classification]].

## 3. Set the baselines first

These are the bar. A model that does not beat them by a margin larger than the backtest spread should not be used:

- **Naive**: the last observed value, repeated for every step.
- **Seasonal naive**: the value one season ago, for example the same hour yesterday or the same day last week. For
  strongly seasonal data this is often the hardest baseline to beat.
- **Drift**: a straight line from the first to the last observation, extended.
- **Moving average** of the last few seasons at the same phase.

Compute each baseline with the same backtest in section 7, so that every model is judged on the same origins.

## 4. Try classic statistical models

- Exponential smoothing (ETS), ARIMA and the Theta method are described in
  [[category:Classic statistical forecasting (ARIMA, ETS, Theta)]]. Fast libraries include [[entry:StatsForecast]] and
  [[entry:statsmodels (tsa)]].
- Choose model orders or smoothing settings automatically only on the training window of each backtest origin. Choosing
  them on the full history leaks the future into the selection.
- For a series driven by calendar effects and holidays, an additive model with explicit holiday terms may be easier to
  inspect, for example [[entry:Prophet]].
- Check residuals after fitting: remaining autocorrelation or a pattern by phase means the model has missed a seasonal
  term.

## 5. Gradient boosting with lag features

- Turn the series into a supervised table: lags of the target at useful offsets, rolling means and standard deviations
  that end before the forecast origin, calendar fields, and known-in-advance covariates. Build the table with a dataframe engine, such as
  [[category:Dataframe and local analytics engines (pandas, Polars, DuckDB, Apache DataFusion, Ibis)]]. Automatic feature sets are in
  [[category:Automated feature engineering (featuretools, tsfresh)]].
- Each row must use only values available at its own forecast origin. A rolling window computed over the full series,
  then split, contains the future. Build the features per origin, or check each one for leakage by hand.
- Two strategies for multiple steps: **direct** (one model per horizon) and **recursive** (feed predictions back in).
  Direct avoids compounding error but needs more models; recursive is cheaper but errors grow with the horizon. Report
  which one was used.
- Libraries that build these tables for you include [[entry:MLForecast]] and [[entry:skforecast]]. The learners
  underneath are the gradient-boosted trees in [[category:Gradient-boosted trees for tables]], for example
  [[entry:LightGBM]].
- A single model trained across many related series (a global model) is worth comparing with one model per series when
  each series is short. Include the series identifier as a feature only if it stays meaningful for new series.

## 6. Deep forecasters and pretrained foundation forecasters

- **Per-dataset deep forecasters** are trained on your history: see
  [[category:Deep time-series forecasters trained per dataset (NeuralForecast, PyTorch Forecasting, Time-Series-Library)]]
  and [[entry:NeuralForecast]]. They need many series or a long history to pay off. Train them on the training windows
  only, and compare them with the same baselines.
- **Pretrained zero-shot forecasters** were trained on a large mix of series and need no training on your data. See
  [[category:Time-series foundation models (zero-shot forecasting)]]; examples include [[entry:Chronos-2-small]] and
  [[entry:TimesFM 2.5]]. Before using one:
  - check the maximum context length and whether your history fits it;
  - check the frequencies and horizons it was trained for;
  - read the model card for whether a public dataset that you test on was part of its training mix, since that would
    inflate the score;
  - confirm the licence on the official page. Some foundation forecasters are limited to non-commercial use.
- Use a foundation forecaster as a candidate, not a default. On a series the classic and boosted models already fit well,
  it may add nothing.

## 7. Backtest with rolling origin

1. Choose several forecast origins spread across the history, covering different seasons and at least one known
   disruption if there is one. Use the last origins as the most recent evidence.
2. For each origin, fit every model on data up to that origin only, then forecast the full horizon.
3. Slide the origin forward by a fixed step and repeat. Keep the refit schedule the same for all models: if the
   production system refits monthly, backtest with monthly refits.
4. Score each horizon separately and each series separately, then average across origins. Report the spread. Plot each origin's forecast against the actuals with a tool from
   [[category:Data visualisation and plotting libraries (Matplotlib, seaborn, Plotly, Vega-Altair, Bokeh, Apache ECharts)]],
   so that a failing origin is visible.
5. Keep a final window that no origin used for model choice, and report it once at the end.

A random train-test split of a time series is not a backtest. It shuffles the future into the past.

## 8. Choose the metrics

- Use scaled errors, such as the mean absolute scaled error, which compare each model with the naive forecast on the same
  series. Scaled errors let you average across series with different units.
- For quantile or interval forecasts, use the pinball loss at the quantiles you report, and check interval coverage (the
  share of actual values inside each interval) against its nominal level, per horizon.
- Avoid percentage errors when the actuals can be near zero or zero, because they explode or are undefined there.
- Check bias: the mean signed error by horizon and by season shows systematic over- or under-forecasting that a single
  error number hides.
- Aggregate with care. Averaging errors across series weights large series more when using raw errors; say which you
  used.

## 9. Intervals

- Quick intervals come from the spread of backtest errors at each horizon. Their coverage is only as good as the
  assumption that the future errors look like the past ones.
- Quantile regression and probabilistic outputs from the deep or foundation models give intervals directly; check them
  the same way.
- For a coverage guarantee under changing conditions, conformal methods adapted to sequences are the usual choice. See
  [[category:Conformal prediction and calibrated uncertainty (MAPIE, crepes)]].
- Report the empirical coverage on the final window, per horizon. An interval labelled 90 percent that covers 70 percent
  of outcomes is not a 90 percent interval.

## 10. Domains with their own tools

Where a domain has established methods, start from the domain list before writing custom code:
[[category:Solar PV and home-energy forecasting]], [[category:Air quality, wildfire and ocean-wave forecasting]],
[[category:Predictive maintenance and remaining-useful-life estimation]]. For a pipeline that combines a forecast with
detection and alerts, see [[skill:design-ml-pipeline]].

## 11. Monitor and retrain

- Store every forecast with its origin time, horizon and model version, so that actuals can be scored later.
- Track the rolling error and interval coverage in production against the backtest values. A sustained gap is the
  signal to refit or to revisit the features. Chart the rolling error in a dashboard from
  [[category:Self-hosted dashboards and business intelligence (Grafana, Apache Superset, Evidence, Lightdash, Dash)]], fed by
  the metric stack in [[category:Observability stacks for metrics, logs and traces (Prometheus, Grafana Loki, OpenTelemetry Collector, VictoriaMetrics, Jaeger)]].
- Watch for drift in the inputs, with the tools in [[category:Data and model drift monitoring (Evidently, NannyML, alibi-detect, frouros)]].
- Record the data snapshot and library versions for each fit. See [[skill:mlops-tracking-and-reproducibility]].

## Common mistakes

- A feature built from a value that was not yet known at the forecast origin, including a centred rolling mean.
- Covariates that are known only after the event being forecast, used as if they were forecasts.
- A wrong seasonal period, or daylight-saving shifts that move the peak by an hour and make a model look wrong.
- Tuning the model on the final window, then reporting that window as the test result.
- A backtest with one origin, or with origins that all fall in the same season.
- Comparing models at different horizons, or with different refit schedules.
- Foundation forecasters evaluated on data they may have seen in training, and context windows that silently truncate
  the history.
- Percentage errors on series that touch zero, and aggregated scores that hide one failing series.

## Deliver

Report in the layout of [[skill:present-findings-and-reports]] the horizon, frequency and granularity, the known-in-advance covariates, the loss used, the baselines and each
model's scaled error by horizon with the spread across origins, the backtest design (origins, refit schedule, final
window), the interval method and its measured coverage, the bias check, and what was not checked: for example, whether
the model was run on live data, whether a foundation forecaster's training mix was checked, and how the forecast behaves
during a disruption not present in the history.

Work through [references/checklist.md](references/checklist.md) before reporting.
