# Home statistical sensors (Bayesian, filters)

*Family: [Time series, tabular & classic ML](README.md) · 21 entries · maturity: mature · researched 2026-12-02*

Turns noisy home-automation signals into more reliable states using Bayes' rule, smoothing filters, trend lines and simple statistics, all computed locally.

**Uses:** Room occupancy from motion, TV and door sensors; Smoothing jittery temperature, power and distance readings; Detecting rising or falling trends (humidity, battery, leaks); Indoor positioning from Bluetooth signal strength; Energy and battery planning from forecasts

## State of play

Home Assistant ships the building blocks in core: a Bayesian binary sensor, Statistics, Trend, Filter, Derivative and Threshold helpers, all running in RAM on a Raspberry Pi. Community add-ons build on them: Area Occupancy Detection layers Bayesian fusion with learned priors, Bermuda and ESPresense turn Bluetooth signal strength into room-level presence, and EMHASS and Predbat use forecasting plus optimisation to schedule loads and batteries. Common pain is not the maths but the inputs: Bermuda's most-discussed issues are about presence jumping between rooms with one proxy per room and iOS devices going unknown, and ESPresense issues centre on firmware memory and sensor integration. Kalman and particle filters are available through FilterPy but only a few niche Home Assistant integrations use them. Everything runs on CPU in tens of megabytes; no GPU or cloud is involved.

## What's still missing

Little pretrained or learned machinery exists for home sensors; most are rule-and-formula helpers. Forum and Reddit opinions could not be read in this pass (community.home-assistant.io returned 403, Reddit was blocked, and web search quota ran out), so people_say here rests on GitHub issues and official docs. No packaged, maintained Kalman or particle filter integration for current Home Assistant was found.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Area Occupancy Detection](#area-occupancy-detection) | tool-app | 50 MB | ≤16 GB | cpu | MIT | active |
| [Bermuda BLE Trilateration](#bermuda-ble-trilateration) | tool-app | 50 MB | ≤16 GB | cpu | MIT | active |
| [EMHASS](#emhass) | tool-app | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [ESPresense](#espresense) | tool-app | 10 MB | ≤16 GB | mcu | AGPL-3.0 | active |
| [FilterPy](#filterpy) | library | 50 MB | ≤16 GB | cpu, mcu | MIT | maintained |
| [hmmlearn (hidden Markov models)](#hmmlearn-hidden-markov-models) | library | 0.1 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [Home Assistant Bayesian binary sensor](#home-assistant-bayesian-binary-sensor) | tool-app | 10 MB | ≤16 GB | cpu | Apache-2.0 | active |
| [Home Assistant Compensation sensor](#home-assistant-compensation-sensor) | tool-app | 10 MB | ≤16 GB | cpu | Apache-2.0 | active |
| [Home Assistant Derivative sensor](#home-assistant-derivative-sensor) | tool-app | 10 MB | ≤16 GB | cpu | Apache-2.0 | active |
| [Home Assistant Filter sensor](#home-assistant-filter-sensor) | tool-app | 10 MB | ≤16 GB | cpu | Apache-2.0 | active |
| [Home Assistant Statistics sensor](#home-assistant-statistics-sensor) | tool-app | 10 MB | ≤16 GB | cpu | Apache-2.0 | active |
| [Home Assistant Threshold sensor](#home-assistant-threshold-sensor) | tool-app | 10 MB | ≤16 GB | cpu | Apache-2.0 | active |
| [Home Assistant Trend binary sensor](#home-assistant-trend-binary-sensor) | tool-app | 10 MB | ≤16 GB | cpu | Apache-2.0 | active |
| [Kalman filter and recursive Bayesian estimation (method)](#kalman-filter-and-recursive-bayesian-estimation-method) | classical-method | 1 MB | ≤16 GB | cpu, mcu, browser | n/a (method; open implementations) | active |
| [Low-pass, median (Hampel) and moving-average smoothing (methods)](#low-pass-median-hampel-and-moving-average-smoothing-methods) | classical-method | 1 MB | ≤16 GB | cpu, mcu, browser | n/a (method; open implementations) | active |
| [NILMTK (non-intrusive load monitoring)](#nilmtk-non-intrusive-load-monitoring) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Predbat](#predbat) | tool-app | 0.3 GB | ≤16 GB | cpu | Free for personal use only (custom Software License Agreement) | active |
| [pvlib python](#pvlib-python) | library | 0.5 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | active |
| [room-assistant](#room-assistant) | tool-app | 0.2 GB | ≤16 GB | cpu | MIT | maintained |
| [Versatile Thermostat](#versatile-thermostat) | tool-app | 50 MB | ≤16 GB | cpu | MIT | active |
| [HASS-kalman-filter](#hass-kalman-filter) | tool-app | 1 MB | ≤16 GB | cpu | unknown | stale |

## Entries

### Area Occupancy Detection

**tool-app** · by community (Hankanman) · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2024-11 · active

- **What it does:** A Home Assistant integration that fuses motion, TV, doors, appliances and time of day into a probability that a room is occupied, learning priors from your history and letting the probability decay slowly when motion stops.
- **Good at:** Keeping lights on while you sit still; sleep presence and whole-home context; keeps getting releases (2026.11.1 in November).
- **Weak at:** More moving parts than the core Bayesian sensor; behaviour depends on a learning period.
- **What people say:** No forum thread read; recent pull requests add house-wide context that shifts each room's prior and a closed-door hold, showing active tuning from real use.
- **Links:** [Repo](https://github.com/Hankanman/Area-Occupancy-Detection)
- **Discussion:** [1](https://github.com/Hankanman/Area-Occupancy-Detection/pull/750)
- **Popularity:** 452 GitHub stars · licence on record: MIT

### Bermuda BLE Trilateration

**tool-app** · by community (agittins) · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2023-08 · active

- **What it does:** A Home Assistant integration that tracks Bluetooth devices by room using ESPHome Bluetooth proxies (and Shelly Gen2 devices), creating Area and Distance sensors.
- **Good at:** Room-level presence with ESP32 proxies you may already have; roughly 2,200 GitHub stars.
- **Weak at:** Presence can bounce between rooms or go unknown, and iOS companion-app devices are hard to see.
- **What people say:** The most-commented issues are 'having 1 proxy in each room my presence keeps jumping between 3 rooms', 'bouncing back and forth between correct room and unknown', and 'iOS devices going unknown'; in the first, the maintainer asked for diagnostics, said the Max Radius setting does not work well and suggested setting it high.
- **Links:** [Repo](https://github.com/agittins/bermuda)
- **Discussion:** [1](https://github.com/agittins/bermuda/issues/329) · [2](https://github.com/agittins/bermuda/issues/301) · [3](https://github.com/agittins/bermuda/issues/544)
- **Popularity:** 2,186 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45959953) · [2](https://news.ycombinator.com/item?id=49243815) · [3](https://github.com/agittins/bermuda/issues/21)

### EMHASS

**tool-app** · by community (David Hernandez Torres) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021-09 · active

- **What it does:** Energy Management for Home Assistant: forecasts load and solar with skforecast and uses linear programming to schedule deferrable loads and batteries against prices.
- **Good at:** Local optimisation with forecasts and a documented add-on; active development.
- **Weak at:** Needs tariff, PV and load configuration; recent work adds a more complex coordinated backend.
- **What people say:** Pull requests of 20+ comments on remote solvers and coordinated planning show a busy contributor base.
- **Links:** [Repo](https://github.com/davidusb-geek/emhass)
- **Discussion:** [1](https://github.com/davidusb-geek/emhass/pull/1372)
- **Popularity:** 757 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “EMHASS is a Python module designed to optimize your home energy interfacing with Home Assistant.” “EMHASS (Energy Management for Home Assistant) is an optimization tool designed for residential households.” “The package uses a Linear Programming approach to optimize energy usage while considering factors such as electricity prices, power generation from solar panels, and energy storage from batteries.” [source](https://github.com/davidusb-geek/emhass)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Whether you have solar panels, energy storage, or just a controllable load, EMHASS can provide an optimized daily schedule for your devices, allowing you to save money and minimize your environmental impact.” [source](https://github.com/davidusb-geek/emhass)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47556075) · [2](https://news.ycombinator.com/item?id=44258078) · [3](https://news.ycombinator.com/item?id=44256824) · [4](https://news.ycombinator.com/item?id=43538977)

### ESPresense

**tool-app** · by community · needs about 10 MB of memory (estimate) · runs on mcu · licence: AGPL-3.0 · released 2021-08 · active

- **What it does:** ESP32 firmware that scans Bluetooth devices and publishes distance and room estimates over MQTT for indoor positioning in Home Assistant.
- **Good at:** Dedicated per-room nodes with a web UI and fingerprinting; runs on a few-dollar microcontroller.
- **Weak at:** Needs an ESP32 in every room; AGPL licence; long-run memory leaks have been reported on some boards.
- **What people say:** Busy issues include integration with ESPHome (66 comments), support for mmWave radar distance settings (79 comments) and an ESP32-S3 heap that declines about 50 KB over six hours with a flat fingerprint count.
- **Links:** [Repo](https://github.com/ESPresense/ESPresense)
- **Discussion:** [1](https://github.com/ESPresense/ESPresense/issues/2309) · [2](https://github.com/ESPresense/ESPresense/issues/73)
- **Popularity:** 1,527 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43361224) · [2](https://news.ycombinator.com/item?id=45691331) · [3](https://github.com/ESPresense/ESPresense/issues/490)

### FilterPy

**library** · by community (Roger Labbe) · needs about 50 MB of memory (estimate) · runs on cpu, mcu · licence: MIT · released 2014-07 · maintained

- **What it does:** Python implementations of Kalman filters (linear, extended, unscented), particle filters, smoothers and g-h filters.
- **Good at:** Smoothing and fusing noisy readings with the maths explained in the author's free book.
- **Weak at:** You choose the model and noise settings; pure Python, so not for tight loops.
- **Research note (no link, unverified):** No dedicated community thread read in this pass; the companion open book 'Kalman and Bayesian Filters in Python' has about 19,500 GitHub stars.
- **Links:** [Repo](https://github.com/rlabbe/filterpy) · [Home](https://github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python)
- **Popularity:** 3,908 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/rlabbe/filterpy/issues/172) · [2](https://github.com/rlabbe/filterpy/issues/25) · [3](https://github.com/rlabbe/filterpy/issues/42) · [4](https://github.com/rlabbe/filterpy/issues/283) · [5](https://github.com/rlabbe/filterpy/issues/154)

### hmmlearn (hidden Markov models)

**library** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2015 · maintained

- **What it does:** Gaussian and categorical hidden Markov models in a scikit-learn style API, usable for learning daily routines or occupancy states from sensor sequences.
- **Good at:** Learning latent states (home, away, asleep) from noisy sensor sequences.
- **Weak at:** Requires data collection and tuning; no ready Home Assistant integration found.

### Home Assistant Bayesian binary sensor

**tool-app** · by Home Assistant · needs about 10 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** A virtual binary sensor that combines other sensors by Bayes' rule: you give a prior and, for each observation, the probability it is seen when the event is true and when it is false; it turns on above a probability threshold.
- **Good at:** Fusing several weak signals (cooking, in bed, someone home) into a more reliable on/off state with a transparent formula.
- **Weak at:** You must guess the probabilities by hand; the docs warn against exact 0 or 1 values and against tweaking numbers to force a result; YAML changes need a restart.
- **Research note (no link, unverified):** No forum thread could be read in this pass (the community site blocked automated access); the official page itself warns that probabilities of exactly 0 or 1 distort the maths and that sensors do fail.
- **Links:** [Repo](https://github.com/home-assistant/core) · [Home](https://www.home-assistant.io/integrations/bayesian/)
- **Popularity:** 92,694 GitHub stars · licence on record: Apache-2.0

### Home Assistant Compensation sensor

**tool-app** · by Home Assistant · needs about 10 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** Fits one polynomial (linear by default) to calibration points you give and exposes the corrected value of a source sensor.
- **Good at:** Calibrating a drifting or non-linear sensor against a few reference readings.
- **Weak at:** Single polynomial only; output limits are needed to avoid wild extrapolation outside your data points.
- **Links:** [Repo](https://github.com/home-assistant/core) · [Home](https://www.home-assistant.io/integrations/compensation/)
- **Popularity:** 92,694 GitHub stars · licence on record: Apache-2.0

### Home Assistant Derivative sensor

**tool-app** · by Home Assistant · needs about 10 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** Estimates the rate of change of another sensor, with an optional time-weighted moving-average window and a max sub-interval to recompute when the source goes quiet.
- **Good at:** Rates from counters (bandwidth, rain gauge, energy) and rising/falling detection.
- **Weak at:** No smoothing by default so noisy sources give spiky output; needs total_increasing state class for reset-safe counters.
- **Links:** [Repo](https://github.com/home-assistant/core) · [Home](https://www.home-assistant.io/integrations/derivative/)
- **Popularity:** 92,694 GitHub stars · licence on record: Apache-2.0

### Home Assistant Filter sensor

**tool-app** · by Home Assistant · needs about 10 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** Chains simple filters on a numeric sensor: low-pass (exponential smoothing), outlier replacement by the recent median, time moving average, throttle, time throttle and range clamp.
- **Good at:** Cleaning noisy sensors before they reach automations, with no extra software.
- **Weak at:** Only the last-value moving average is implemented; the UI supports a single filter, so chains need YAML; large window sizes can slow startup.
- **Research note (no link, unverified):** No forum thread could be read in this pass; the page warns that non-time windows above one can make Home Assistant respond poorly during startup.
- **Links:** [Repo](https://github.com/home-assistant/core) · [Home](https://www.home-assistant.io/integrations/filter/)
- **Popularity:** 92,694 GitHub stars · licence on record: Apache-2.0

### Home Assistant Statistics sensor

**tool-app** · by Home Assistant · needs about 10 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** Computes mean, median, standard deviation, variance, change, percentiles, min, max, counts and circular mean over a sliding buffer of recent readings (by count, by age, or both).
- **Good at:** Cheap rolling statistics for dashboards and automations, including binary sensors (percent of time on).
- **Weak at:** Buffer too small for the time window skews results; sensors that rarely change can show unknown or misleading values; mean ignores uneven time gaps.
- **Research note (no link, unverified):** No forum thread could be read in this pass; the official page documents the caveats (stored-sample limits and unknown state when the source stops updating).
- **Links:** [Repo](https://github.com/home-assistant/core) · [Home](https://www.home-assistant.io/integrations/statistics/)
- **Popularity:** 92,694 GitHub stars · licence on record: Apache-2.0

### Home Assistant Threshold sensor

**tool-app** · by Home Assistant · needs about 10 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** Binary sensor that switches on or off when a numeric sensor crosses an upper or lower limit, with hysteresis to stop flicker.
- **Good at:** Simple alerts and combining with Derivative to tell whether a value is rising or falling.
- **Weak at:** Fixed limits only; no learning.
- **Links:** [Repo](https://github.com/home-assistant/core) · [Home](https://www.home-assistant.io/integrations/threshold/)
- **Popularity:** 92,694 GitHub stars · licence on record: Apache-2.0

### Home Assistant Trend binary sensor

**tool-app** · by Home Assistant · needs about 10 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** Fits a trend line to stored samples of a sensor or attribute and turns on when the gradient (units per second) passes a threshold, rising or falling.
- **Good at:** Triggering on gradual changes (temperature dropping, battery fading, humidity rising) instead of fixed thresholds.
- **Weak at:** Needs at least two samples and enough stored samples for the window; gradient is per second so hourly rates must be converted.
- **Research note (no link, unverified):** No forum thread could be read in this pass; the page itself notes the sample-count and gradient-unit pitfalls.
- **Links:** [Repo](https://github.com/home-assistant/core) · [Home](https://www.home-assistant.io/integrations/trend/)
- **Popularity:** 92,694 GitHub stars · licence on record: Apache-2.0

### Kalman filter and recursive Bayesian estimation (method)

**classical-method** · by community · needs about 1 MB of memory (estimate) · runs on cpu, mcu, browser · licence: n/a (method; open implementations) · released 1960 · active

- **What it does:** Blends a model of how a value changes with each noisy measurement to give a smoothed estimate and its uncertainty; the Bayesian sensor is the discrete cousin for on/off states.
- **Good at:** Smooth readings with tiny compute; fusing two sensors measuring the same thing.
- **Weak at:** Needs a sensible model and noise levels; non-linear problems need extended or unscented versions.
- **Research note (no link, unverified):** Only niche Home Assistant projects use it directly, such as a 1D Kalman integration from 2020 and recent experiments for battery charge and water-use estimation.
- **Links:** [Repo](https://github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python)
- **Popularity:** 19,524 GitHub stars
- **Discussions that name it:** [1](https://github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python/issues/185) · [2](https://github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python/issues/138) · [3](https://github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python/issues/176)

### Low-pass, median (Hampel) and moving-average smoothing (methods)

**classical-method** · by community · needs about 1 MB of memory (estimate) · runs on cpu, mcu, browser · licence: n/a (method; open implementations) · released 1950s · active

- **What it does:** Exponential smoothing, median-based outlier rejection and windowed averages that remove spikes and jitter from a sensor with a few lines of code.
- **Good at:** The simplest dependable fix for noisy sensors; what the Home Assistant filter sensor implements.
- **Weak at:** Adds lag; poor for fast real changes without tuning.
- **Research note (no link, unverified):** No dedicated community thread read in this pass.
- **Links:** [Home](https://www.home-assistant.io/integrations/filter/)

### NILMTK (non-intrusive load monitoring)

**library** · by community · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2013-12 · maintained

- **What it does:** Toolkit and benchmark for disaggregating a home's total power into per-appliance usage using statistical and learned models.
- **Good at:** Research baseline for appliance detection from one smart-meter signal.
- **Weak at:** Research-oriented; not a ready Home Assistant integration.
- **Research note (no link, unverified):** No dedicated community thread read in this pass.
- **Links:** [Repo](https://github.com/nilmtk/nilmtk)
- **Popularity:** 964 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/nilmtk/nilmtk/issues/129) · [2](https://github.com/nilmtk/nilmtk/issues/387) · [3](https://github.com/nilmtk/nilmtk/issues/405)

### Predbat

**tool-app** · by community (springfall2008) · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: Free for personal use only (custom Software License Agreement) · released 2023-04 · active

- **What it does:** Predicts home battery state of charge from tariffs, solar forecasts and household load, then plans charging and discharging for many inverter brands.
- **Good at:** Large inverter support list and an active UK tariff community.
- **Weak at:** Personal-use licence; heavy configuration; issue threads with 100 to 160 comments for inverter support.
- **What people say:** Its busiest issues are requests to support specific inverters (Sigenergy, Solax, hybrid clipping buffers), reflecting a large hobbyist user base.
- **Links:** [Repo](https://github.com/springfall2008/batpred)
- **Discussion:** [1](https://github.com/springfall2008/batpred/issues/2077) · [2](https://github.com/springfall2008/batpred/issues/259)
- **Popularity:** 387 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44257375) · [2](https://github.com/springfall2008/batpred/issues/367) · [3](https://github.com/springfall2008/batpred/issues/3051)

### pvlib python

**library** · by pvlib community · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2013 · active

- **What it does:** Documented functions for simulating photovoltaic system output from solar position, irradiance and module models; physics-based rather than learned.
- **Good at:** Turning a weather forecast into expected solar generation, the input that EMHASS-style optimisers need.
- **Weak at:** Needs weather inputs from elsewhere; not a forecaster by itself.
- **Research note (no link, unverified):** Repo page only: about 1.7k stars, 214 open issues, maintained by a core group of PV modelers.
- **Links:** [Repo](https://github.com/pvlib/pvlib-python)
- **Popularity:** 1,743 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39031495)

### room-assistant

**tool-app** · by community (mKeRix) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2016-08 · maintained

- **What it does:** A Node service for Raspberry Pis that tracks Bluetooth and other devices by room and reports to Home Assistant over MQTT.
- **Good at:** Reusing spare Raspberry Pis as room sensors.
- **Weak at:** Heavier than ESP32 nodes; more recent projects (Bermuda, ESPresense) attract more activity.
- **Research note (no link, unverified):** No dedicated community thread read in this pass.
- **Links:** [Repo](https://github.com/mKeRix/room-assistant)
- **Popularity:** 1,360 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40182580) · [2](https://github.com/mKeRix/room-assistant/issues/763) · [3](https://github.com/mKeRix/room-assistant/issues/351)

### Versatile Thermostat

**tool-app** · by community (jmcollin78) · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2022-12 · active

- **What it does:** A Home Assistant thermostat that adds presets, window and motion handling and a time-proportional control algorithm that adapts to your heating system.
- **Good at:** Fuses window, presence and power signals into heating decisions; about 1,300 GitHub stars and frequent updates.
- **Weak at:** Many settings to tune; control algorithm needs calibration.
- **Research note (no link, unverified):** No dedicated community thread read in this pass.
- **Links:** [Repo](https://github.com/jmcollin78/versatile_thermostat)
- **Popularity:** 1,312 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44632761) · [2](https://github.com/jmcollin78/versatile_thermostat/issues/1220)

### HASS-kalman-filter

**tool-app** · by community (Robin Cole) · needs about 1 MB of memory (estimate) · runs on cpu · licence: unknown · released 2020 · stale

- **What it does:** A custom Home Assistant integration adding a one-dimensional Kalman filter sensor.
- **Good at:** A minimal example of filtering a noisy sensor.
- **Weak at:** Not updated since December 2020.
- **Research note (no link, unverified):** No community discussion found; only twelve GitHub stars.
- **Links:** [Repo](https://github.com/robmarkcole/HASS-kalman-filter)
- **Popularity:** 12 GitHub stars · licence on record: MIT

## Where to watch

- home-assistant/core integration docs (bayesian, statistics, trend, filter, derivative, threshold)
- Hankanman/Area-Occupancy-Detection
- agittins/bermuda and ESPresense/ESPresense
- davidusb-geek/emhass
- community.home-assistant.io (blocked to automated reading in this pass)
- r/homeassistant (not reachable in this pass)
