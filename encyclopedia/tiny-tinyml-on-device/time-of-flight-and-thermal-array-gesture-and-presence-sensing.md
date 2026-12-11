# Time-of-flight and thermal-array gesture and presence sensing

*Family: [Tiny, TinyML & on-device](README.md) · 9 entries · maturity: early · researched 2026-12-02*

Turns a tiny depth grid (for example 8x8 ToF zones) or low-resolution thermal image (8x8 to 32x24) into hand gestures, people presence or counts using small CNNs or plain signal processing on a microcontroller or Pi.

**Uses:** hand-posture and swipe gestures on a microcontroller; privacy-friendly room presence and people counting; touchless controls; low-resolution room mapping with a ToF sensor plus IMU

## State of play

The sensors are mature and cheap (ST VL53L5CX/L8CX multizone ToF, Melexis MLX90640, Panasonic Grid-EYE) with open drivers, but almost no pretrained models exist. The one vendor-supported ML path is the STM32 model zoo's hand-posture service for ST's multizone ToF sensors, which trains a small CNN on an 8x8 distance-and-signal frame. Everything else is hobbyist code: thresholding, background subtraction and blob tracking with OpenCV or NumPy on thermal frames, often written per project. Community issue threads mostly concern driver and wiring problems (refresh rate limits, calibration garbage values) rather than model quality. Practical open problems are the lack of shared datasets and the generalisation of any trained gesture model to a different mounting angle or room.

## What's still missing

No open pretrained gesture or people-counting models for MLX90640/AMG8833, and no shared labelled datasets outside ST's own gesture recordings. Most presence-from-thermal work is bespoke.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Adafruit CircuitPython MLX90640](#adafruit-circuitpython-mlx90640) | library | 10 MB | ≤16 GB | mcu, cpu | MIT | maintained |
| [Melexis MLX90640 library](#melexis-mlx90640-library) | library | 10 MB | ≤16 GB | mcu, cpu | Apache-2.0 | maintained |
| [OpenCV (thermal blob, contour and background-subtraction pipeline)](#opencv-thermal-blob-contour-and-background-subtraction-pipeline) | classical-method | 0.1 GB | ≤16 GB | cpu, apple, nvidia, phone, browser | Apache-2.0 | active |
| [STM32 Model Zoo hand_posture service (st_cnn2d_handposture)](#stm32-model-zoo-hand_posture-service-st_cnn2d_handposture) | neural-model | 0 MB | ≤16 GB | mcu, cpu | Apache-2.0 for the service code; check ST's terms for pretrained models and the Gesture EVK data-logger | active |
| [TensorFlow Lite for Microcontrollers](#tensorflow-lite-for-microcontrollers) | library | 0 MB | ≤16 GB | mcu | Apache-2.0 | active |
| [Adafruit AMG88xx (Grid-EYE 8x8) library](#adafruit-amg88xx-grid-eye-8x8-library) | library | 1 MB | ≤16 GB | mcu | no licence file detected | stale |
| [Pimoroni mlx90640-library](#pimoroni-mlx90640-library) | library | 50 MB | ≤16 GB | cpu | Apache-2.0 | stale |
| [SparkFun VL53L5CX Arduino Library](#sparkfun-vl53l5cx-arduino-library) | library | 0 MB | ≤16 GB | mcu | not clearly stated (repo reports no SPDX id; ST driver parts carry ST's own terms) | stale |
| [stm32duino VL53L5CX driver](#stm32duino-vl53l5cx-driver) | library | 0 MB | ≤16 GB | mcu | BSD-3-Clause | stale |

## Entries

### Adafruit CircuitPython MLX90640

**library** · by Adafruit · needs about 10 MB of memory (estimate) · runs on mcu, cpu · licence: MIT · released 2019 · maintained

- **What it does:** Pure-Python driver for the MLX90640 on CircuitPython and Linux boards, handy for prototyping thermal presence logic.
- **Good at:** Easy to read and combine with NumPy or ulab for blob and threshold logic.
- **Weak at:** Pure Python is slow for high frame rates on small MCUs.
- **Links:** [Repo](https://github.com/adafruit/Adafruit_CircuitPython_MLX90640)
- **Popularity:** 74 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/adafruit/Adafruit_CircuitPython_MLX90640/issues/33) · [2](https://github.com/adafruit/Adafruit_CircuitPython_MLX90640/issues/22) · [3](https://github.com/adafruit/Adafruit_CircuitPython_MLX90640/issues/20) · [4](https://github.com/adafruit/Adafruit_CircuitPython_MLX90640/issues/15)

### Melexis MLX90640 library

**library** · by Melexis · needs about 10 MB of memory (estimate) · runs on mcu, cpu · licence: Apache-2.0 · released 2019 · maintained

- **What it does:** Vendor C library that reads the 32x24 thermal array's EEPROM calibration and converts raw frames into temperatures; the base for most other drivers.
- **Good at:** Correct per-pixel temperature calibration across the 32x24 array.
- **Weak at:** Needs care with sync/frame handling; users report garbage temperatures when constants or EEPROM data are wrong.
- **What people say:** In an issue a user got nonsense temperatures from the calibration calls and the vendor replied with advice on frame sync and EEPROM dumps; porting threads to mbed on STM32 are among the longest.
- **Links:** [Repo](https://github.com/melexis/mlx90640-library)
- **Discussion:** [1](https://github.com/melexis/mlx90640-library/issues/80)
- **Popularity:** 318 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/melexis/mlx90640-library/issues/46) · [2](https://github.com/melexis/mlx90640-library/issues/8) · [3](https://github.com/melexis/mlx90640-library/issues/77) · [4](https://github.com/melexis/mlx90640-library/issues/29)

### OpenCV (thermal blob, contour and background-subtraction pipeline)

**classical-method** · by OpenCV · needs about 0.1 GB of memory (estimate) · runs on cpu, apple, nvidia, phone, browser · licence: Apache-2.0 · released 2000 · active

- **What it does:** The standard toolbox for classic presence and counting on thermal frames: upscaling, thresholding, background subtraction, connected components and tracking, with no training data needed.
- **Good at:** Fixed-camera people counting and presence with a few lines of code; transparent behaviour.
- **Weak at:** Struggles when ambient temperature approaches body temperature or the scene has hot appliances; needs per-site tuning.
- **Research note (no link, unverified):** The common pattern in thermal-sensor issues is hobbyists doing this by hand.
- **Links:** [Repo](https://github.com/opencv/opencv) · [Home](https://opencv.org)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9965307) · [2](https://news.ycombinator.com/item?id=9979019)

### STM32 Model Zoo hand_posture service (st_cnn2d_handposture)

**neural-model** · by STMicroelectronics · small CNN, input 8x8x2 params · needs about 0 MB of memory (estimate) · runs on mcu, cpu · licence: Apache-2.0 for the service code; check ST's terms for pretrained models and the Gesture EVK data-logger · released 2023 · active

- **What it does:** Trains, evaluates and deploys a tiny 2D CNN that classifies static hand postures (like, dislike, love sign and others) from VL53L5CX/VL53L8CX multizone ToF frames, with a NUCLEO-F401RE reference board and dataset recorded with ST's gesture EVK.
- **Good at:** A complete, supported pipeline from recording to MCU deployment for ToF hand gestures.
- **Weak at:** Locked to ST's sensors and tooling; the Model Zoo's wider issue list shows deployment and environment friction on other boards.
- **What people say:** The zoo's issue tracker is mostly about setup and board support questions.
- **Links:** [Repo](https://github.com/STMicroelectronics/stm32ai-modelzoo-services/tree/main/hand_posture) · [Home](https://www.st.com/en/imaging-and-photonics-solutions/vl53l5cx.html)
- **Discussion:** [1](https://github.com/STMicroelectronics/stm32ai-modelzoo/issues/25)
- **Popularity:** 174 GitHub stars
- **Discussions that name it:** [1](https://github.com/STMicroelectronics/stm32ai-modelzoo-services/issues/9) · [2](https://github.com/STMicroelectronics/stm32ai-modelzoo-services/issues/46) · [3](https://github.com/STMicroelectronics/stm32ai-modelzoo-services/pull/12)

### TensorFlow Lite for Microcontrollers

**library** · by Google / community · needs about 0 MB of memory (estimate) · runs on mcu · licence: Apache-2.0 · released 2019 · active

- **What it does:** The runtime most ToF/thermal gesture CNNs are exported to when not using a vendor SDK; runs int8 models in tens of kilobytes of RAM.
- **Good at:** Deploying small quantized CNNs trained on 8x8 or 32x24 frames to Cortex-M and ESP32 boards.
- **Weak at:** Limited operator set; no training tooling of its own.
- **What people say:** Users ask how to convert a .tflite file into a C source array on Windows without xxd, whether ops such as Flatten are supported, and how to create interpreter objects without a default constructor. One thread reports a crash when running a custom model.
- **Links:** [Repo](https://github.com/tensorflow/tflite-micro)
- **Discussion:** [1](https://stackoverflow.com/questions/73301347) · [2](https://stackoverflow.com/questions/57885835) · [3](https://stackoverflow.com/questions/62580548)
- **Popularity:** 3,174 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TensorFlow Lite for Microcontrollers is designed to run deep learning models on bare-metal systems, DSPs, and microcontrollers with limited memory (tens to hundreds of kilobytes).” [source](https://github.com/tensorflow/tflite-micro)
- **When to use it, from the project's page** (picked by a model, not rewritten): “TensorFlow Lite for Microcontrollers is designed to run deep learning models on bare-metal systems, DSPs, and microcontrollers with limited memory (tens to hundreds of kilobytes).” [source](https://github.com/tensorflow/tflite-micro)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39020641) · [2](https://news.ycombinator.com/item?id=34634098) · [3](https://news.ycombinator.com/item?id=27174812)

### Adafruit AMG88xx (Grid-EYE 8x8) library

**library** · by Adafruit · needs about 1 MB of memory (estimate) · runs on mcu · licence: no licence file detected · released 2016 · stale

- **What it does:** Arduino driver for the 8x8 Panasonic Grid-EYE thermal sensor commonly used for coarse presence and motion. Last push Nov 2022.
- **Good at:** Dirt-cheap coarse people presence and direction-of-motion hacks.
- **Weak at:** Only 64 pixels; user questions show people expecting body-temperature measurement it does not support well.
- **What people say:** An issue asks about reading body temperature and another contributor proposed adding temporal smoothing and automatic temperature scaling.
- **Links:** [Repo](https://github.com/adafruit/Adafruit_AMG88xx)
- **Discussion:** [1](https://github.com/adafruit/Adafruit_AMG88xx/issues/15)
- **Popularity:** 98 GitHub stars
- **Discussions that name it:** [1](https://github.com/adafruit/Adafruit_AMG88xx/pull/2) · [2](https://github.com/adafruit/Adafruit_AMG88xx/pull/6) · [3](https://github.com/adafruit/Adafruit_AMG88xx/issues/13)

### Pimoroni mlx90640-library

**library** · by Pimoroni · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019 · stale

- **What it does:** Raspberry Pi C++/Python wrapper and examples for the MLX90640 thermal camera, including GIF/video output.
- **Good at:** Quick thermal camera demos and frame capture on a Pi.
- **Weak at:** Frame rate on older Pis is limited by I2C and wiring; last push July 2024.
- **What people say:** A user could not exceed 4 Hz on a Pi 3 B+ at 1 MHz I2C and maintainers pointed to wiring sensitivity; another thread notes a checkerboard artefact in GIF output.
- **Links:** [Repo](https://github.com/pimoroni/mlx90640-library)
- **Discussion:** [1](https://github.com/pimoroni/mlx90640-library/issues/60)
- **Popularity:** 143 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/pimoroni/mlx90640-library/issues/16) · [2](https://github.com/pimoroni/mlx90640-library/issues/22) · [3](https://github.com/pimoroni/mlx90640-library/issues/36)

### SparkFun VL53L5CX Arduino Library

**library** · by SparkFun · needs about 0 MB of memory (estimate) · runs on mcu · licence: not clearly stated (repo reports no SPDX id; ST driver parts carry ST's own terms) · released 2021 · stale

- **What it does:** Arduino library for the 8x8 ToF sensor with examples for multi-zone readout and range-driven interrupts. Last push Nov 2023.
- **Good at:** Hobbyist-friendly examples for hand-over-sensor tricks.
- **Weak at:** Open issues report examples failing on ESP8266 and two-sensor setups.
- **Research note (no link, unverified):** Issue titles show users hitting problems with ESP8266 and two-sensor examples and asking for missing interrupt API calls.
- **Links:** [Repo](https://github.com/sparkfun/SparkFun_VL53L5CX_Arduino_Library)
- **Popularity:** 47 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Multizone distance measurements are possible up to 8x8 zones with a wide 63° diagonal FoV which can be reduced by software.” [source](https://github.com/sparkfun/SparkFun_VL53L5CX_Arduino_Library)
- **Discussions that name it:** [1](https://github.com/sparkfun/SparkFun_VL53L5CX_Arduino_Library/issues/5) · [2](https://github.com/sparkfun/SparkFun_VL53L5CX_Arduino_Library/issues/4) · [3](https://github.com/sparkfun/SparkFun_VL53L5CX_Arduino_Library/issues/2) · [4](https://github.com/sparkfun/SparkFun_VL53L5CX_Arduino_Library/issues/13) · [5](https://github.com/sparkfun/SparkFun_VL53L5CX_Arduino_Library/issues/3)

### stm32duino VL53L5CX driver

**library** · by STMicroelectronics / stm32duino · needs about 0 MB of memory (estimate) · runs on mcu · licence: BSD-3-Clause · released 2021 · stale

- **What it does:** Arduino driver for the 8x8 multizone ToF ranging sensor with wide field of view, wrapping ST's ultra-light driver. Last push Aug 2023.
- **Good at:** Getting 8x8 distance frames out of the sensor on Arduino/STM32 boards.
- **Weak at:** Not updated since 2023; no ML helpers.
- **Links:** [Repo](https://github.com/stm32duino/VL53L5CX)
- **Popularity:** 20 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/stm32duino/VL53L5CX/issues/10) · [2](https://github.com/stm32duino/VL53L5CX/issues/8) · [3](https://github.com/stm32duino/VL53L5CX/issues/12)

## Where to watch

- STMicroelectronics/stm32ai-modelzoo-services
- Melexis, Pimoroni and Adafruit driver repos
- Hackaday thermal and ToF projects
- r/esp32 and r/homeassistant for thermal presence builds
