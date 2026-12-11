# IMU orientation and AHRS filters (Madgwick, Mahony, complementary)

*Family: [Tiny, TinyML & on-device](README.md) · 12 entries · maturity: mature · researched 2026-12-02*

Fuses gyroscope, accelerometer and optionally magnetometer readings into a stable 3D orientation (quaternion, roll/pitch/yaw) with a few arithmetic operations per sample.

**Uses:** drones and gimbals; robot odometry and ROS pipelines; wearable motion tracking; VR controllers and head tracking; hobby sensor boards (MPU6050, MPU9250, LSM6DS)

## State of play

The classic filters are decades old and cost almost nothing to run on any microcontroller. Madgwick's gradient-descent filter, the Mahony PI complementary filter and plain complementary filters are everywhere, and most issue-tracker pain is not the maths but axis conventions (NED vs ENU), sample timing, calibration and magnetometer disturbance. Fusion (x-io) is a well-maintained embedded C library with a Python wrapper that implements the revised algorithm from Madgwick's thesis with gain ramp-down, gyro bias handling and magnetic rejection; VQF is the main newer filter with bias estimation and disturbance rejection, and RIANN is a neural alternative trained on public IMU data. Practitioner advice repeatedly says to skip the magnetometer indoors because yaw gets worse, not better, near motors and steel.

## What's still missing

The filters are not missing; what is missing is an honest, shared, open comparison on consumer-grade MEMS sensors, and ready-made defaults for common boards that avoid the axis/units mistakes.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Adafruit AHRS](#adafruit-ahrs) | library | 0 MB | ≤16 GB | mcu | no licence file detected | maintained |
| [ahrs (Python)](#ahrs-python) | library | 0.1 GB | ≤16 GB | cpu, apple | MIT | active |
| [Complementary filter (angle-based)](#complementary-filter-angle-based) | classical-method | 0 MB | ≤16 GB | mcu, cpu | algorithm | maintained |
| [Fusion (x-io Technologies)](#fusion-x-io-technologies) | library | 0 MB | ≤16 GB | mcu, cpu, phone | MIT | active |
| [imu_tools (imu_filter_madgwick, imu_complementary_filter)](#imu_tools-imu_filter_madgwick-imu_complementary_filter) | library | 50 MB | ≤16 GB | cpu | mixed (repo reports no single SPDX id) | active |
| [Madgwick filter](#madgwick-filter) | classical-method | 0 MB | ≤16 GB | mcu, cpu, phone | algorithm (implementations vary: GPL, MIT, unlicensed) | maintained |
| [MadgwickAHRS (Arduino library)](#madgwickahrs-arduino-library) | library | 0 MB | ≤16 GB | mcu | no licence file detected | maintained |
| [Mahony filter (PI complementary)](#mahony-filter-pi-complementary) | classical-method | 0 MB | ≤16 GB | mcu, cpu | algorithm (implementations vary) | maintained |
| [RIANN](#riann) | neural-model | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [TinyEKF](#tinyekf) | library | 0 MB | ≤16 GB | mcu, cpu | see repo (no single SPDX id detected) | maintained |
| [VQF (versatile quaternion-based filter)](#vqf-versatile-quaternion-based-filter) | library | 0 MB | ≤16 GB | mcu, cpu | MIT | active |
| [micropython-fusion](#micropython-fusion) | library | 0 MB | ≤16 GB | mcu | MIT | stale |

## Entries

### Adafruit AHRS

**library** · by Adafruit · needs about 0 MB of memory (estimate) · runs on mcu · licence: no licence file detected · released 2014 · maintained

- **What it does:** Arduino AHRS library bundling Madgwick, Mahony and a Kalman option for Adafruit's IMU breakouts.
- **Good at:** Matches Adafruit sensor drivers directly.
- **Weak at:** Units documentation and licence were raised as issues.
- **Research note (no link, unverified):** Issue titles ask about wrong unit documentation and a missing licence.
- **Links:** [Repo](https://github.com/adafruit/Adafruit_AHRS)
- **Popularity:** 263 GitHub stars
- **Discussions that name it:** [1](https://github.com/adafruit/Adafruit_AHRS/issues/21) · [2](https://github.com/adafruit/Adafruit_AHRS/issues/25)

### ahrs (Python)

**library** · by Mario Garcia (Mayitzin) · needs about 0.1 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2019 · active

- **What it does:** A Python package with many attitude estimators in one API (Madgwick, Mahony, complementary, EKF, Davenport/QUEST/FLAE and more) plus quaternion utilities and sample data.
- **Good at:** Comparing several filters on the same recorded IMU data offline.
- **Weak at:** Not for real-time embedded use; initial quaternion and frame conventions trip users.
- **What people say:** One user compared Madgwick, Mahony and EKF on phone data and got near-identical Madgwick/Mahony results but a very different EKF; the maintainer pointed at an invalid all-zero initial quaternion.
- **Links:** [Repo](https://github.com/Mayitzin/ahrs)
- **Discussion:** [1](https://github.com/Mayitzin/ahrs/issues/12)
- **Popularity:** 739 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “AHRS is a collection of functions and algorithms in pure Python used to estimate the orientation of mobile systems.” [source](https://github.com/Mayitzin/ahrs)
- **Discussions that name it:** [1](https://github.com/Mayitzin/ahrs/issues/32) · [2](https://github.com/Mayitzin/ahrs/issues/11)

### Complementary filter (angle-based)

**classical-method** · by community · needs about 0 MB of memory (estimate) · runs on mcu, cpu · licence: algorithm · released unknown · maintained

- **What it does:** Blends integrated gyro angle with accelerometer tilt using a fixed alpha, the simplest roll/pitch estimator; ROS also ships a quaternion version in imu_tools.
- **Good at:** Smallest possible code and compute for tilt on balancing robots.
- **Weak at:** No yaw without a magnetometer; sensitive to linear acceleration.
- **What people say:** See the imu_tools thread where magnetometer-aided complementary yaw proved unstable.
- **Links:** [Repo](https://github.com/CCNYRoboticsLab/imu_tools)
- **Discussion:** [1](https://github.com/CCNYRoboticsLab/imu_tools/issues/148)
- **Popularity:** 1,145 GitHub stars
- **Discussions that name it:** [1](https://github.com/CCNYRoboticsLab/imu_tools/pull/60)

### Fusion (x-io Technologies)

**library** · by x-io Technologies · needs about 0 MB of memory (estimate) · runs on mcu, cpu, phone · licence: MIT · released 2019 · active

- **What it does:** Embedded-optimised C AHRS library (also on PyPI as imufusion) that combines gyro, accelerometer and optional magnetometer using the revised algorithm from Madgwick's PhD thesis, with startup gain ramp, acceleration and magnetic rejection and gyroscope offset correction.
- **Good at:** Drop-in orientation on microcontrollers with sensible defaults and good documentation.
- **Weak at:** You must supply correct axis conventions and a steady sample period; users often debug their own integration rather than the library.
- **What people say:** In issues a team using mass-produced LSM6DSOX boards saw different yaw between devices and the maintainer asked for plots rather than tables and noted gyro offset correction does not interact with the accelerometer; the reporter found a callback timing mistake in their own code.
- **Links:** [Repo](https://github.com/xioTechnologies/Fusion) · [Home](https://x-io.co.uk/open-source-imu-and-ahrs-algorithms/)
- **Discussion:** [1](https://github.com/xioTechnologies/Fusion/issues/66)
- **Popularity:** 1,782 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/xioTechnologies/Fusion/issues/168)

### imu_tools (imu_filter_madgwick, imu_complementary_filter)

**library** · by CCNY Robotics Lab / ROS community · needs about 50 MB of memory (estimate) · runs on cpu · licence: mixed (repo reports no single SPDX id) · released 2012 · active

- **What it does:** ROS packages that turn raw IMU topics into orientation with a Madgwick or a complementary filter, widely used on mobile robots.
- **Good at:** Plugging orientation into a ROS stack in minutes.
- **Weak at:** Magnetometer use can give wild yaw near motors; the filters assume proper unit and frame setup.
- **What people say:** A top issue reports unstable yaw after adding magnetometer data to the complementary filter, and a maintainer answers that static fields can be calibrated out but motors and metal cannot, and that they never use the magnetometer indoors.
- **Links:** [Repo](https://github.com/CCNYRoboticsLab/imu_tools)
- **Discussion:** [1](https://github.com/CCNYRoboticsLab/imu_tools/issues/148)
- **Popularity:** 1,145 GitHub stars
- **Discussions that name it:** [1](https://github.com/CCNYRoboticsLab/imu_tools/pull/60) · [2](https://github.com/CCNYRoboticsLab/imu_tools/pull/32)

### Madgwick filter

**classical-method** · by Sebastian Madgwick · needs about 0 MB of memory (estimate) · runs on mcu, cpu, phone · licence: algorithm (implementations vary: GPL, MIT, unlicensed) · released 2010 · maintained

- **What it does:** Gradient-descent quaternion filter with a single gain (beta) that trades gyro trust against accelerometer/magnetometer correction.
- **Good at:** One tunable parameter, low cost, works at modest sample rates.
- **Weak at:** Yaw drift without magnetometer; implementation licences differ so check before shipping a product.
- **Research note (no link, unverified):** Hobby threads repeat that it is easy to run but hard to get frames and units right.
- **Links:** [Repo](https://github.com/xioTechnologies/Fusion) · [Paper](https://x-io.co.uk/downloads/madgwick-phd-thesis.pdf)
- **Popularity:** 1,782 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The Attitude And Heading Reference System (AHRS) algorithm combines gyroscope, accelerometer, and magnetometer data into a single measurement of orientation relative to the earth.” [source](https://github.com/xioTechnologies/Fusion)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47168797) · [2](https://news.ycombinator.com/item?id=13156585) · [3](https://news.ycombinator.com/item?id=20017701) · [4](https://github.com/xioTechnologies/Fusion/issues/66) · [5](https://github.com/xioTechnologies/Fusion/issues/168) · [6](https://github.com/xioTechnologies/Fusion/issues/167)

### MadgwickAHRS (Arduino library)

**library** · by Arduino · needs about 0 MB of memory (estimate) · runs on mcu · licence: no licence file detected · released 2012 · maintained

- **What it does:** Arduino port of Madgwick's original IMU/AHRS algorithm used with Nano 33 IoT/BLE boards.
- **Good at:** The simplest path to roll/pitch/yaw on an Arduino.
- **Weak at:** The original (initial) Madgwick algorithm lacks the newer gyro-bias and rejection features; yaw drifts without a magnetometer.
- **What people say:** A long thread describes unstable yaw/pitch/roll on a stationary board, with answers pointing to units, axis ordering, sample rate and gimbal lock.
- **Links:** [Repo](https://github.com/arduino-libraries/MadgwickAHRS)
- **Discussion:** [1](https://github.com/arduino-libraries/MadgwickAHRS/issues/14)
- **Popularity:** 588 GitHub stars
- **Discussions that name it:** [1](https://github.com/arduino-libraries/MadgwickAHRS/issues/17)

### Mahony filter (PI complementary)

**classical-method** · by Robert Mahony et al. · needs about 0 MB of memory (estimate) · runs on mcu, cpu · licence: algorithm (implementations vary) · released 2008 · maintained

- **What it does:** A proportional-integral feedback complementary filter on SO(3) that estimates gyro bias; the other classic embedded choice, used in many flight controllers and in popular MPU9250 sketches.
- **Good at:** Light, simple, tunable with two gains, estimates gyro bias.
- **Weak at:** Same magnetometer and frame pitfalls as Madgwick.
- **What people say:** A widely copied MPU9250 sketch repo has hundreds of issues about wrong yaw despite calibration, with the author advising to check biases, sample rate and axis order first.
- **Links:** [Repo](https://github.com/Mayitzin/ahrs)
- **Discussion:** [1](https://github.com/kriswiner/MPU9250/issues/341)
- **Popularity:** 739 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Mayitzin/ahrs/issues/12)

### RIANN

**neural-model** · by Daniel Weber, Gühmann, Seel · small recurrent network (see paper) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021 · maintained

- **What it does:** A neural network that estimates attitude from IMU data without hand-tuned gains, published with weights and a pip package.
- **Good at:** Robust orientation across different IMUs and motions without per-sensor tuning.
- **Weak at:** Heavier than classic filters; research code; no magnetometer yaw correction in its basic form.
- **What people say:** One user reported being unable to reproduce the published results on OxIOD samples and asked whether the uploaded model or their own usage was at fault.
- **Links:** [Repo](https://github.com/daniel-om-weber/riann) · [Paper](https://doi.org/10.3390/ai2030028)
- **Discussion:** [1](https://github.com/daniel-om-weber/riann/issues/1)
- **Popularity:** 33 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/daniel-om-weber/riann/issues/2)

### TinyEKF

**library** · by Simon D. Levy · needs about 0 MB of memory (estimate) · runs on mcu, cpu · licence: see repo (no single SPDX id detected) · released 2015 · maintained

- **What it does:** A small C/C++ extended Kalman filter you configure with your own state and measurement models, usable for IMU fusion and other estimation.
- **Good at:** Embedding a custom EKF on a tiny MCU.
- **Weak at:** You write the model; no ready AHRS model.
- **Links:** [Repo](https://github.com/simondlevy/TinyEKF)
- **Popularity:** 1,225 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=29482320)

### VQF (versatile quaternion-based filter)

**library** · by Daniel Laidig and Thomas Seel · needs about 0 MB of memory (estimate) · runs on mcu, cpu · licence: MIT · released 2022 · active

- **What it does:** A newer orientation filter with gyro bias estimation and magnetic disturbance rejection, in Python, C++ and Matlab, supporting 6D and 9D fusion and an offline mode.
- **Good at:** Long-run accuracy against gyro bias and magnetic disturbance.
- **Weak at:** Heavier than Mahony/Madgwick; double-precision defaults cause friction on single-precision-only MCUs.
- **Research note (no link, unverified):** Issues ask about float-only builds and implicit double promotions on embedded targets.
- **Links:** [Repo](https://github.com/dlaidig/vqf) · [Paper](https://arxiv.org/abs/2203.17024)
- **Popularity:** 329 GitHub stars
- **Discussions that name it:** [1](https://github.com/dlaidig/vqf/issues/32) · [2](https://github.com/dlaidig/vqf/issues/9) · [3](https://github.com/dlaidig/vqf/issues/29) · [4](https://github.com/dlaidig/vqf/issues/12)

### micropython-fusion

**library** · by Peter Hinch · needs about 0 MB of memory (estimate) · runs on mcu · licence: MIT · released 2015 · stale

- **What it does:** Madgwick/Mahony-style sensor fusion in MicroPython for pyboard and ESP boards. Last push Aug 2020.
- **Good at:** Yaw/pitch/roll from MicroPython without writing C.
- **Weak at:** Slow on small MCUs; no recent updates.
- **What people say:** One thread asks how to replace the pyboard timing calls in the fusion code so it runs under plain Python 2.7.
- **Links:** [Repo](https://github.com/micropython-IMU/micropython-fusion)
- **Discussion:** [1](https://stackoverflow.com/questions/33685441)
- **Popularity:** 344 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/micropython-IMU/micropython-fusion/issues/5) · [2](https://github.com/micropython-IMU/micropython-fusion/issues/1) · [3](https://github.com/micropython-IMU/micropython-fusion/issues/12) · [4](https://github.com/micropython-IMU/micropython-fusion/issues/2) · [5](https://github.com/micropython-IMU/micropython-fusion/issues/11)

## Where to watch

- xioTechnologies/Fusion
- dlaidig/vqf
- ROS imu_tools
- PX4/ArduPilot estimator discussions
- r/robotics and r/embedded
