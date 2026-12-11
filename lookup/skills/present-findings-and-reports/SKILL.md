---
name: present-findings-and-reports
description: Turn a finished analysis into a chart, report, notebook or dashboard that people act on. Use when results must be shown to executives, engineers or analysts, when choosing a chart for a relationship such as change over time, ranking, part of a whole, distribution, correlation or anomaly, when picking a format, when annotating and stating uncertainty, or when reviewing a report before it is sent.
license: CC-BY-4.0
---

# Present findings as a chart, report or dashboard

The goal is an output a reader can act on in one pass: the question answered first, one chart for each claim, the
evidence behind it, and the limits stated plainly. Start from the reader and the decision, not from the data. Build the
analysis first with [[skill:explore-and-profile-data]] or [[skill:anomaly-detection]], then present it here. The sections
below follow the steps of the present-findings playbook, in the same order and with the same categories, so the two
can be read side by side. To get the step-by-step stack with live tool picks for a specific report, call the
`plan_report` tool on the mlwiki server, which returns the charts, formats and candidate tools for the question.

## 1. Start from the question and the reader

Playbook step: `question`.

1. Write the one question the reader needs answered, and the decision that answer feeds. Put both in one sentence.
2. If the sentence needs "and" to join two questions, write two reports.
3. Pick the audience. The audience sets the depth and the order of the page, not the data. Use one outline per audience:
   - **Executive**: the headline with the answer and what to decide; the impact in money, users or time; one chart;
     the confidence and the main risk; the next step and its owner.
   - **Engineer**: summary; timeline or method; evidence such as charts, logs and traces; cause and fix; how to
     reproduce; follow-up actions.
   - **Analyst**: question; data and how it was checked; method; results with uncertainty; limitations; an appendix
     with the code and queries.
4. Do not mix outlines on one page. If two audiences need the result, produce one output for each.

Checks:

- The question fits in one sentence, and the decision has a named owner.
- The first line of the draft states the audience.
- The reader can say what they will do after reading. If they cannot, the question is not yet clear.

## 2. Choose the chart from the intent

Playbook step: `intent`.

The relationship the chart must show decides the chart. The data type alone does not. Name the intent first, then pick
from the table. Use `plan_report` with the question, the data kind and the intents to get the candidate charts for
each intent.

| Intent | Use | Avoid | Check |
|---|---|---|---|
| Change over time | Line chart; area chart for one or two series; small multiples for many series; calendar heat map for daily data | Bars for long series; many overlapping lines | Time on the x-axis, evenly spaced; known events marked |
| Ranking | Sorted horizontal bar chart; dot plot; slope chart for two points in time | Unsorted bars; pie charts | Sorted by value; values labelled directly |
| Part of a whole | Stacked bar; 100% stacked bar; treemap; pie or donut for two to five parts only | Pie with many slices; stacked areas with many layers | The parts add up to the whole shown |
| Distribution | Histogram; box plot; violin plot; ECDF for comparing groups | Averages alone; bars of means without spread | Bin width stated; outliers visible |
| Correlation | Scatter plot; scatter with trend line; correlation heat map for many variables | Dual-axis line charts | Say that correlation is not cause; show the number of points |
| Anomaly | Series with expected band and flagged points; control chart; ranked table of anomalies with scores | Flagged points without context | The expected value shown next to each anomaly |
| Flow | Sankey diagram; process map; network diagram | Hairball graphs with every node | Filtered to the main paths; totals given |
| Geography | Choropleth of rates; symbol map; hex-bin map | Choropleths of raw counts | Normalised by area or population |
| Uncertainty | Error bars; interval bands; fan chart for forecasts | Single lines for forecasts | The meaning of the interval stated |
| Magnitude | Bar chart; lollipop chart | Truncated axes on bars | Bars start at zero |
| Before and after | Slope chart; dumbbell chart; paired bars | Two charts with different scales | Both states on the same scale |
| Deviation | Diverging bar chart; line against a target or expected band | Colours that do not show the sign | The reference line labelled |

Reference sites for chart choice:

- [data-to-viz](https://www.data-to-viz.com/) walks from the shape of the data to a chart type.
- [Financial Times Visual Vocabulary](https://ft-interactive.github.io/visual-vocabulary/) groups chart types by the
  job they do, which suits the intent table above.

If the intent is still unclear after this, the analysis is not ready to present. Go back to section 1.

## 3. Choose the format

Playbook step: `format`.

Format follows how often the output is read and by whom. Pick one format per output.

1. **Document or slide**: a static chart exported as an image, for a one-off decision. Build it with a plotting library
   from [[category:Data visualisation and plotting libraries (Matplotlib, seaborn, Plotly, Vega-Altair, Bokeh, Apache ECharts)]],
   for example [[entry:Matplotlib]] or [[entry:Plotly (plotly.py)]].
2. **Rerunnable analysis**: a notebook or rendered report that rebuilds from raw data, for anyone who must check or
   repeat the work. See [[category:Notebooks and reproducible report generation (Jupyter, Quarto, Papermill, nbconvert, Pandoc)]].
3. **Watched every day**: a dashboard with alerts for the few signals that matter. See
   [[category:Self-hosted dashboards and business intelligence (Grafana, Apache Superset, Evidence, Lightdash, Dash)]],
   for example [[entry:Grafana]].
4. **Explored by others**: an interactive app or dashboard with filters, so the reader can ask their own questions.
   See [[category:ML demo and app builders (Gradio, Streamlit, Panel, marimo, NiceGUI)]], for example [[entry:Streamlit]].

Checks:

- The format matches how often the reader returns. A daily reader needs a dashboard; a one-time decision needs a page.
- A dashboard names the question it answers at the top. A dashboard with no question behind it is a pitfall.

## 4. Build the chart with honest scales and labels

Playbook step: `build`. The data frame and analysis tools are in
[[category:Dataframe and local analytics engines (pandas, Polars, DuckDB, Apache DataFusion, Ibis)]], for example
[[entry:pandas]]. Chart libraries are in the category named in section 3.

1. Use the data's own units, and put the unit in the axis title, not only in the caption.
2. Start bar axes at zero. A truncated bar axis makes small differences look large.
3. Avoid dual axes. Two series on different scales imply a relationship that may not exist. Use two panels that share
   the x-axis instead, and label both.
4. Use a pie or donut only for two to five parts. Use a bar chart for anything with more.
5. Sort the bars and label the values directly. Remove decoration and do not use 3D.
6. Draw the uncertainty: an error bar or interval band, with the meaning of the interval written next to it.
7. Use one scale for before and after states, so the change is visible.
8. When many series overlap, switch to small multiples with the same axes.
9. Write the number of points under each aggregate, such as the number of incidents or users behind a rate.

Checks:

- Each axis starts where it should, and each unit is labelled.
- The chart regenerates from the same data frame that produced the numbers in the text.
- No two charts on the page use different scales for the same measure.

## 5. Write the headline, annotate, and state uncertainty

Playbook step: `text`. Draft with a summarisation tool from
[[category:Summarization]] if one helps, or with a general small model from
[[category:General-purpose small chat and reasoning LLMs (1-14B)]]. Check every figure in the draft against the data.

1. **Headline**: the finding, not the topic. "Checkout errors rose after the release on day 12" says more than
   "Checkout errors".
2. **Evidence**: one or two numbers with their units and the time window they cover.
3. **Caveats**: the limits that could change the decision.
4. **Annotate the chart**: mark the events that explain a change, such as a deploy, a launch or an outage. Label each
   reference line. Show the expected value next to each flagged point.
5. **State the uncertainty**: give the interval or the error and say what it means, for example an 80% prediction
   interval. Give the sample size. Say how many incidents, users or points sit behind each figure.
6. **Say what was not checked**: data sources left out, time windows not covered, outliers removed and why, and
   whether the result has been tested on a later period.

Checks:

- A reader who reads only the headline gets the answer.
- Each number in the text appears in a chart or table on the page, with the same value.
- A figure quoted without an interval is marked as a point estimate.

## 6. Check accessibility, reproducibility and review before sending

Playbook step: `check`. Reproducibility tools are in
[[category:Notebooks and reproducible report generation (Jupyter, Quarto, Papermill, nbconvert, Pandoc)]], for example
[[entry:pandoc]].

Accessibility:

1. Use a colour-blind safe palette. Do not rely on red against green alone. Add a second cue, such as line style, marker
   shape or a direct label.
2. Label the series directly when there are few of them. Use a legend only when direct labels will not fit.
3. Use text sizes that stay readable at the size the reader sees the page.
4. Write alt text for each exported image that states the finding, not only the chart type.
5. Give the numbers behind each chart as a table, in the same sort order as the chart, so screen readers and
   printed copies keep the detail.

Reproducibility:

1. Keep the code, query and data version that made each figure with the report.
2. Make the report rebuild from raw data with one command.
3. Record the date range and the data version on the page.

Review before sending, using [references/checklist.md](references/checklist.md):

1. Read the report as the audience. Can they name the decision and the main risk after one read?
2. Ask someone who did not do the analysis to check the arithmetic and the claims against the charts.
3. Confirm the recipient list matches the audience chosen in section 1.

## Common mistakes

- Pie charts with many slices, which hide the ranking that the reader needs.
- Dual axes that imply a relationship the data does not show.
- Truncated bar axes that exaggerate small differences.
- Dashboards with no question behind them, which nobody reads twice.
- Choropleths of raw counts, which mostly show where the population is.
- Averages shown without any spread, so the outliers disappear.
- Flagged anomalies without the expected value, which the reader cannot judge.
- Sending the chart without the headline, so the reader has to guess the finding.
- Mixing an executive summary and an analyst appendix on one page.
- Stating one figure as fact when the interval is wide or the sample is small.
- Copying numbers into the text by hand, so the text and the chart drift apart.

## Related skills

- [[skill:explore-and-profile-data]] for the profiling that comes before any chart.
- [[skill:anomaly-detection]] when the finding is an unusual point and the chart must show its expected band.
- [[skill:troubleshoot-systems-and-logs]] when the report explains a fault in a running system.
- [[skill:investigate-incident-root-cause]] when the report must name the cause of an incident.

## Answer

Report:

- the question, the decision it feeds, and the audience with its outline;
- the chart chosen for each intent, with the reason for each choice;
- the format and the tool, with the reason for the choice;
- the headline, the annotations and the uncertainty, with the interval and the sample size behind each figure;
- what was not checked: data sources, time windows, outliers, accessibility testing and the review status.
