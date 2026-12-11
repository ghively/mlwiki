# Data visualisation and plotting libraries (Matplotlib, seaborn, Plotly, Vega-Altair, Bokeh, Apache ECharts)

*Family: [Time series, tabular & classic ML](README.md) · 6 entries · maturity: mature · researched 2026-12-11*

Open libraries that turn tables and arrays into charts. They run on a local machine, and they export figures as images or, for some libraries, as HTML pages. Static figures come from the Python plotting stack, while interactive views are drawn in a web browser.

**Uses:** Plotting tables and arrays into publication-style static figures from a script; Exploring a dataframe with statistical plots such as distributions and regression fits; Interactive charts for notebooks and web pages, with hover and zoom; Declarative charts described as data and encodings in a few lines of code; Browser-based dashboards and reports produced from Python; Charts embedded in a JavaScript front end

## State of play

Matplotlib first appeared on PyPI in 2006 and has releases through September 2026, so it remains the base layer that seaborn builds on. Plotly and Bokeh cover interactive browser output, with latest PyPI releases in November and October 2026. Vega-Altair describes charts in the Vega-Lite grammar and has a latest PyPI release from December 2026. Apache ECharts is a JavaScript library with a latest npm release from May 2026, and it is used from the browser rather than from Python. seaborn's latest PyPI release is from January 2024, so it is the least recently updated library in this list.

## What's still missing

Licence variants for Matplotlib, seaborn, Vega-Altair and Bokeh were not confirmed on official pages, so the licence field is left as unknown for them. Static export from Plotly depends on the separate Kaleido package and a Chrome or Chromium install. Each library has its own output model, so a single chart in one tool may need rewriting to appear in another.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Altair (Vega-Altair)](#altair-vega-altair) | library | 0.1 GB | ≤16 GB | cpu, browser | BSD-3-Clause | active |
| [Apache ECharts](#apache-echarts) | library | 50 MB | ≤16 GB | cpu, browser | Apache-2.0 | maintained |
| [Bokeh](#bokeh) | library | 0.1 GB | ≤16 GB | cpu, browser | BSD-3-Clause | active |
| [Matplotlib](#matplotlib) | library | 0.2 GB | ≤16 GB | cpu | Matplotlib License (PSF-based, per PyPI classifier) | active |
| [Plotly (plotly.py)](#plotly-plotlypy) | library | 0.1 GB | ≤16 GB | cpu, browser | MIT | active |
| [seaborn](#seaborn) | library | 0.1 GB | ≤16 GB | cpu | BSD (per PyPI classifier) | stale |

## Entries

### Altair (Vega-Altair)

**library** · by Vega-Altair project (not affiliated with Altair Engineering, Inc.) · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: BSD-3-Clause · released 2016-07 · active

- **What it does:** Declarative visualization library for Python, built on the Vega-Lite grammar. A chart is described by its data and visual encodings rather than by drawing commands.
- **Good at:** Concise chart specifications from dataframes, with the data and the visual encodings kept separate.
- **Weak at:** Charts are expressed in the Vega-Lite grammar, so highly custom graphics that fall outside that grammar usually need a lower-level library.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/vega/altair) · [Home](https://altair-viz.github.io/)

### Apache ECharts

**library** · by Apache Software Foundation (ECharts project) · not applicable params · needs about 50 MB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2015-07 · maintained

- **What it does:** Open source JavaScript visualization library, which its official site describes as a declarative framework for building web-based visualizations from configuration.
- **Good at:** Interactive charts in a web page, built from a declarative configuration object and rendered in the browser.
- **Weak at:** It is a JavaScript library rather than a Python package, so Python code needs a wrapper or a browser step to produce its charts.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/apache/echarts) · [Home](https://echarts.apache.org/en/index.html)

### Bokeh

**library** · by Bokeh project · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: BSD-3-Clause · released 2013-10 · active

- **What it does:** Python library for interactive plots and data applications in modern web browsers, as its official site describes it.
- **Good at:** Interactive plots and data applications served as web pages, with the interactivity defined from Python.
- **Weak at:** Output is rendered in the browser, so very large datasets usually need to be downsampled or aggregated before plotting.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/bokeh/bokeh) · [Home](https://bokeh.org/)

### Matplotlib

**library** · by Matplotlib Development Team · not applicable params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Matplotlib License (PSF-based, per PyPI classifier) · released 2006-01 · active

- **What it does:** Comprehensive Python library for creating static, animated and interactive visualizations. Its official description says it makes easy things easy and hard things possible, and figures can be exported to many file formats through savefig.
- **Good at:** Publication-style static figures built from arrays and dataframes, with fine control over every element of a figure and export to many image formats.
- **Weak at:** Its main focus is figures for documents and analysis rather than web dashboards, so browser-based interactive apps usually need Bokeh, Plotly or another tool from this category.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/matplotlib/matplotlib) · [Home](https://matplotlib.org)

### Plotly (plotly.py)

**library** · by Plotly · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2013-06 · active

- **What it does:** Plotly's Python graphing library, which its official page describes as making interactive, publication-quality graphs. Figures can be shown in notebooks and saved as static images, with an extra package for image export.
- **Good at:** Interactive charts that can be embedded in notebooks and web pages, and can be exported as static images once the export package is installed.
- **Weak at:** Static image export needs the separate Kaleido package, version 1.0.0 or greater, and a Chrome or Chromium install on the machine.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/plotly/plotly.py) · [Home](https://plotly.com/python/)

### seaborn

**library** · by seaborn project · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD (per PyPI classifier) · released 2013-10 · stale

- **What it does:** Python data visualization library based on matplotlib, providing a high-level interface for drawing attractive and informative statistical graphics from dataframes.
- **Good at:** Statistical plots such as distributions, categorical comparisons and regression fits, drawn with few lines of code and styled through matplotlib.
- **Weak at:** The latest PyPI release is from January 2024, so compatibility with recent matplotlib and Python releases should be checked before use. It is not aimed at interactive output, and it depends on matplotlib.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/mwaskom/seaborn) · [Home](https://seaborn.pydata.org/)

## Where to watch

- <https://matplotlib.org/>
- <https://pypi.org/project/plotly/>
- <https://plotly.com/python/static-image-export/>
- <https://seaborn.pydata.org/>
- <https://altair-viz.github.io/>
- <https://bokeh.org/>
- <https://echarts.apache.org/en/changelog.html>
