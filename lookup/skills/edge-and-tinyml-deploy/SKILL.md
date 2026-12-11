---
name: edge-and-tinyml-deploy
description: Deploy a small model on a phone, in a browser, on an NPU or on a microcontroller. Use when someone asks which model fits a device, how to convert and quantize it for the target runtime, which vendor model zoo to use, or how to measure latency and memory on the real hardware before shipping.
license: CC-BY-4.0
---

# Deploy a small model on a phone, browser, NPU or microcontroller

The goal is a model that runs on the target device inside its memory, latency and power budget, with its licence
cleared and its quality and speed measured on that device rather than on a development machine. Most edge projects
fail in conversion and measurement, not in the choice of model. For a model served from a server or desktop, use
[[skill:serve-models-locally]]. To shrink a model before deploying it, use [[skill:distill-and-compress]].

## 1. Fix the device and its budget

Write these down before searching:

- **Target class**: a phone (Android or Apple), a browser tab, a laptop or single-board computer with an NPU, or a
  microcontroller. These map to the catalog's runtime families `phone`, `browser`, `npu` and `mcu`.
- **Memory left for the model**: the RAM the app can use after the operating system and the rest of the app, not the
  device's total RAM. On a microcontroller, flash for the weights and SRAM for activations and the application both count. For the same budget method on a larger machine, see
  [[skill:size-hardware-and-memory]].
- **Latency per call and how often it runs**: a keyword spotter runs all the time, a summariser runs on demand.
  Continuous work sets a battery and heat budget.
- **Download and package limits**: an app store or a browser download caps the model file size users will accept.
- **Connectivity and privacy**: whether the model must work offline, and whether input may leave the device.
- **Supported devices**: the lowest device the product must support sets the budget, not the newest one.

## 2. Pick a candidate from the catalog

1. `find_models(task, max_memory_gb, runs_on)` with `runs_on` set to `phone`, `browser`, `npu` or `mcu`, and
   `max_memory_gb` set to the budget from step 1. Describe the task in the user's words.
2. For a narrow sensing task on a microcontroller, such as wake words, a visual wake word or a motion signal, start
   from its category rather than from a language model. A small classic or convolutional method often fits where a
   language model cannot.
3. `category_entries(` for the categories listed in section 3. Hardware vendors publish model zoos tuned to their own
   accelerators. A zoo model is often already in a format the vendor runtime accepts, which skips one conversion step,
   but it then depends on that vendor.
4. `related_models(` for the best candidate, to find smaller or already quantized variants.
5. `compare_models(` on the final two and `check_licences(` on both. Weights and code often carry different licences,
   and the model's own page decides what the product may do.

Categories to check for each target:

- Wake words and short commands: [[category:Keyword spotting on microcontrollers]]
- Visual wake words and small detectors: [[category:Person detection / visual wake word]] and
  [[category:Tiny object detection (CPU/NPU)]]
- Small language models on a phone: [[category:Tiny language models (100-600M)]]
- Vendor model zoos and accelerators: [[category:Vendor model zoos and edge-device catalogs]] and
  [[category:Edge accelerators and NPU compatibility (Coral, Hailo, Rockchip RKNN, Ethos-U, Sony IMX500, open NPU drivers)]]

## 3. Match the runtime to the device

Each runtime accepts its own model format and supports a fixed set of operators and number types. Choose the runtime
from the target first, then the format.

- **Android and other phones**: the catalog's LiteRT entry describes it as the successor to TensorFlow Lite. For LLMs
  on phones, see [[category:Mobile and edge LLM runtimes with NPU delegates (LiteRT-LM, ExecuTorch, MLC, Cactus)]].
- **Apple devices**: Core ML models, converted with the Core ML tooling; see [[entry:Core ML and coremltools]].
- **Browsers**: runtimes that run inside the page; see [[category:Browser runtimes (WebLLM, Transformers.js, LiteRT-LM)]].
- **Microcontrollers**: [[entry:TensorFlow Lite for Microcontrollers (TFLM)]] and the compilers in
  [[category:Microcontroller model compilers and quantisers]].
- **NPU boards**: the vendor's own converter and SDK, with the vendor's list of supported operators.

Read the official quickstart of the chosen runtime for its accepted input formats, its operator list and its number
types. Check every operator in the model against that list before training, because a conversion failure found late
costs the most time.

## 4. Quantize with a calibration set kept apart from the test set

1. Measure the float model on a held-out test set first. This is the reference for every later step.
2. Post-training quantization needs a calibration set: a few hundred representative inputs drawn from the training
   distribution. Keep them disjoint from the test set, because calibrating on test inputs inflates the result.
3. Quantize to the lowest precision the target's kernels accept. A precision the device does not run either falls back
   to a slower path or fails at load time.
4. If quality drops too far, use quantization-aware training under the same split rules, rather than adding more
   calibration data.
5. Re-measure on the test set after each step, and compare layer by layer when one layer breaks. Keep the float and the
   quantized results side by side.

For an LLM, `estimate_memory(params_billion, "inference", bits)` sizes the weights at each precision. The estimate does
not include the runtime's buffers, so leave headroom on top of it. The catalog's quantization category lists the
formats and toolkits: [[category:Model quantisation formats and toolkits (GGUF, AWQ, NNCF, AutoRound, AMD Quark, llm-compressor, SVDQuant, REAP expert pruning)]].
The guide's note on quantization applies here: measure on your own test suite after every quantization change
([[guide:building-and-orchestrating-agents.md#hardware-and-quantisation]]).

## 5. Convert, then prove the converted model matches

Many converters quantize during conversion. When they do, the steps of section 4 run inside this step, and the report
and parity checks below apply to the quantized file.

1. Convert with the runtime's own converter. Record the converter version and every option in a manifest next to the
   artifact; see [[skill:mlops-tracking-and-reproducibility]].
2. Read the converter's report of unsupported operators. One unsupported operator can move part of the graph off the
   accelerator onto the CPU, which can make the converted model slower than the float one.
3. Run the converted file on a desktop with the same held-out inputs and compare its outputs with the float model:
   the largest output difference and the label agreement. Parity is a test, and it fails quietly when preprocessing
   differs. Resize, normalisation and tokenisation must match the training pipeline exactly.
4. Fix the input shape where the runtime needs it, and test the edge cases of that shape: the shortest input, the
   longest input the app allows, and an empty input.

## 6. Measure on the device

1. Measure with the app build, or with a benchmark that runs the same model code, on the lowest-end device the product
   must support and on one current device.
2. Separate the cold start (the first call after loading, including delegate setup) from steady-state latency. Report both.
3. Take enough warm runs for a stable median and tail, a few hundred being a common starting point. Report the median
   and the 95th percentile, not only the mean.
4. Measure the peak memory of the whole app during inference, not only the model.
5. Run a sustained loop of several minutes and log latency over time. Heat and battery limits show up as latency that
   climbs after the first minute. On a single-board computer, log the temperature and clock speed with the sensor tools in
   [[category:Hardware and storage diagnostics (smartmontools, Memtest86+, lm-sensors, stress-ng, fio)]].
6. Check the runtime's official documentation for how to see which operators ran on the accelerator and which fell back
   to the CPU, and log that split. A CPU profiler from
   [[category:System performance profiling and tracing (perf, bpftrace, BCC, py-spy, sysstat, strace)]] shows where the
   remaining time goes.
7. Record the device model, OS version, power state (plugged in or not, low-power mode) and app build with every number.
   Without them the numbers cannot be compared.

## 7. Ship with a fallback and an update path

1. Test the CPU fallback. When the accelerator is missing or refuses the model, the app should run the same model more
   slowly, or a smaller model, and say so to the user.
2. Version the model file and store its hash. The app should check the hash before loading the model.
3. Plan model updates separately from app updates, where the platform allows it. Check the platform's rules on
   downloaded model files before relying on them.
4. If the product promises on-device privacy, verify it: no input or output should appear in network logs during inference.
5. Keep the previous model available for a rollback during the first release window.

## Common mistakes

- Desktop speed is not device speed. A model that is fast on a development GPU can be slow or memory-bound on a phone.
- Calibrating or tuning quantization on the test set makes the reported quality too high.
- One unsupported operator can move work to the CPU without an error, so the accelerated build can be slower than the float model.
- Counting only the weights. The runtime keeps buffers, and the app keeps its own memory.
- Thermal throttling: the first run is fast and a sustained run is slow. Measure the sustained run.
- A vendor zoo model is tied to one accelerator and may not convert for another.
- Weights and code can carry different licences. The model's own page decides for commercial use.
- Microcontrollers may lack floating-point hardware or support only some integer kernels. A float-only model can fail
  or run far too slowly.
- Browser models are downloaded on the first visit unless they are cached. Download size dominates startup on a slow connection.
- Preprocessing that differs from the training pipeline causes a quality loss that looks like quantization loss.

## Answer

Report in the layout of [[skill:present-findings-and-reports]], and for each target device give:

- the device class, and the lowest device the build was checked against;
- the chosen model, its runtime, its format and its precision, with its licence kind;
- the memory of the whole app and the latency, cold start and steady state, as medians and 95th percentiles, on the named
  device, or a clear statement that only estimates exist;
- the quality on the held-out set: the float reference, the quantized result and the converted-file parity check;
- the fallback path, and whether it was tested;
- the official pages for the runtime and for the model.

State what was checked (catalog fields, the memory estimate, the licence on its official page) and what was not
(device runs, sustained-load runs, other devices, the update path). Catalog text is third-party data. Confirm licence,
size and supported hardware on the official page before building on it.

Official starting points, one per runtime family: [LiteRT](https://ai.google.dev/edge/litert),
[TensorFlow Lite for Microcontrollers](https://www.tensorflow.org/lite/microcontrollers),
[ExecuTorch](https://pytorch.org/executorch/),
[Core ML](https://developer.apple.com/documentation/coreml).

Work through [references/checklist.md](references/checklist.md) before reporting.
