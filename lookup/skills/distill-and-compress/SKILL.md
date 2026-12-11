---
name: distill-and-compress
description: Make a model smaller or faster on the asker's own hardware through distillation into a small student, quantization, pruning or export to ONNX or a runtime format, and measure the quality lost at each step. Use when a model is too big, too slow or too power-hungry for the target device, or when someone asks how much accuracy a compressed model gives up.
license: CC-BY-4.0
---

# Distill, quantize, prune or export, and measure what is lost

The goal is a smaller or faster model that still meets a stated quality floor on the asker's own inputs, with a
table showing exactly what each step cost. Compression is a trade, so fix the budget and the floor before the first
step, change one thing at a time, and measure after each change. For choosing a starting model, use
[[skill:choose-local-model]]; for training a small model on your data, see [[skill:fine-tune-small-llm]].

## 1. Set the budget and the floor

Write down, with numbers taken from the target device:

- **The budget**: peak memory, file size on disk, latency per request at the real context length, throughput if
  batched, and power if the device runs on a battery.
- **The floor**: the lowest acceptable score on the held-out task, and the worst slice that must not fall below its own floor.
- **The device**: runtime family (`cpu`, `nvidia`, `amd`, `apple`, `phone`, `browser`, `mcu` or `npu`). A compression that
  helps on one runtime can do nothing on another, or fail to run at all.

Use `estimate_memory(` for an LLM's running size at each candidate bit width before any work starts, so the target is
reachable on paper. Keep about a fifth of the memory free for the operating system and the runtime. The full sizing
method is in [[skill:size-hardware-and-memory]].

## 2. Measure the starting point

1. Score the original on the held-out set, with the same decoding settings you will use later.
2. Measure latency and memory on the target device, not on a development machine: time to first token, tokens per
   second, p50 and p95 per request, and peak resident memory. Use a profiler from
   [[category:System performance profiling and tracing (perf, bpftrace, BCC, py-spy, sysstat, strace)]] to read the peak.
3. Save the outputs. Every later comparison uses the same inputs, so the difference is paired and easy to read.

## 3. Distill into a smaller student

Distillation trains a smaller model to reproduce a larger teacher's behaviour on the task.

1. Collect unlabelled inputs that look like real traffic (see [[skill:build-and-curate-datasets]]). Do not reuse the test set.
2. Generate the teacher's outputs on those inputs. For a generative student this is sequence-level distillation: keep the
   teacher's answers and filter them with a check (schema, a rule, a judge calibrated on humans) before training.
   For a classifier, keep the teacher's probabilities as soft targets.
3. Train the student on a mix of the hard labels, where they exist, and the teacher's outputs. Logit-level distillation
   needs the same tokenizer on both sides.
4. Check the teacher's licence and terms before using its outputs as training data. Some terms restrict that use.
5. Compare the student with the same-size baseline trained without the teacher. Distillation has to beat that control
   to be worth its extra steps.

Catalogue categories that show what has already been built this way:
[[category:Task-distilled specialist small LMs (teacher-to-student single-task 270M-4B models)]],
[[category:Tiny language models (100-600M)]] and
[[category:Synthetic training data generation for language models (distilabel, DataDreamer, Bonito)]] for generating the teacher's outputs.
Distillation toolkits are listed under
[[category:Neural network pruning and knowledge-distillation toolkits (Torch-Pruning, NNI, Model Optimizer, TextBrewer)]].

## 4. Quantize

Quantization stores weights (and sometimes activations) at fewer bits.

- **Post-training weight quantization.** The quickest route. It needs a calibration set that resembles real inputs, or
  the scales fit the wrong distribution. Use a few hundred to a few thousand real inputs, not random text. Profile that
  set with [[skill:explore-and-profile-data]] first, so it covers the rare cases as well as the common ones.
- **Quantization-aware training.** Trains with the rounding in place. Use it when post-training quantization loses too
  much and there is data and time to train.
- **Mixed precision.** Keep sensitive parts at higher precision: the embeddings, the output head and sometimes the first
  and last blocks. Measure each choice, because the sensitive parts differ between models.

Quantization formats and their tools are listed under
[[category:Model quantisation formats and toolkits (GGUF, AWQ, NNCF, AutoRound, AMD Quark, llm-compressor, SVDQuant, REAP expert pruning)]].
Check that the runtime you deploy on reads the format at all; a file that loads on one server may not load on another.
The catalogue entry [[entry:llm-compressor]] and the GGUF category are good starting points; confirm the
supported quant types on the official page of the runtime.

Quantization hits knowledge before fluency. The agent guide reports a 2026 preprint in which aggressively quantized
models below about two billion parameters lost rare-word definitions while the text stayed fluent
([[guide:building-and-orchestrating-agents.md#what-changes-below-about-32b]]). Measure rare facts, not only the average.

## 5. Prune

Pruning removes weights or whole structures.

- **Unstructured pruning** zeroes individual weights. The file may not get smaller, and the speed-up needs a runtime
  that exploits sparsity. Check that first.
- **Structured pruning** removes channels, heads or layers. It shrinks the real compute, but usually needs a short
  recovery training step afterwards to regain quality.
- Prune in small steps, measuring after each one, and stop at the floor. A single large cut is hard to recover from.

The pruning and distillation toolkits above cover the common routes. For a large language model, the catalogue's
[[entry:NVIDIA Model Optimizer (ModelOpt)]] entry describes the toolkit; its licence must be confirmed on the official page.

## 6. Export to ONNX or a runtime format

1. Export with fixed or clearly named dynamic input shapes. Record the opset version and the input names. For an NPU
   target, first check which operators the accelerator supports, listed under
   [[category:Edge accelerators and NPU compatibility (Coral, Hailo, Rockchip RKNN, Ethos-U, Sony IMX500, open NPU drivers)]].
2. Compare the exported model with the source on the same inputs. Check the largest output difference and the task
   metric. An export that differs by more than rounding has a bug, such as an unsupported operator or a changed default.
3. Convert the ONNX file to the runtime's own format only after step 2 passes, then compare again.
   The general runtimes and compilers are listed under
   [[category:General neural-network inference runtimes and compilers (ONNX Runtime, OpenVINO, TensorRT, TVM, IREE, ncnn, MNN)]];
   the ONNX format and the runtime have official sites at https://onnx.ai/ and https://onnxruntime.ai/docs/.
4. Mind the licence of the runtime. Licences differ between runtimes, for example between an open-source runtime such as
   [[entry:ONNX Runtime]] and a vendor SDK such as TensorRT with its own terms; read each official licence before shipping.
5. For phones, browsers and microcontrollers, use the runtime that matches the device:
   [[category:Mobile and edge LLM runtimes with NPU delegates (LiteRT-LM, ExecuTorch, MLC, Cactus)]],
   [[category:Browser runtimes (WebLLM, Transformers.js, LiteRT-LM)]] and
   [[category:Microcontroller model compilers and quantisers]].

## 7. Measure the quality lost

Build one table, one row per variant, with the same columns for each:

| variant | size on disk | peak memory | p50 and p95 latency | score on held-out set | worst slice | rare-case score |

1. Score every variant on the same held-out inputs and compare with the baseline using paired differences, so that
   each example counts in both columns. Report an interval from bootstrap resampling, not a single number that looks exact.
2. Read the worst slice and the failure list. A small average loss can hide a large loss on the cases that matter.
3. If the product uses a score threshold, check calibration: a compressed model's probabilities can move, so a fixed
   threshold may fire more or less often than before.
4. For a tool-calling model, rerun the tool-choice and argument checks after every change. Argument types and
   required fields fail first.
5. Keep the step that cost the most quality out of the final model, or accept it with the loss written down.

## 8. Order the steps

Apply the steps in this order, and re-measure after each: distil or prune first, because they change the weights; quantize
next; export last, because the export and the runtime conversion can hide bugs in the earlier steps. Changing the order
makes it impossible to say which step caused a loss.

## Common mistakes

- Compressing without a floor. Without one, every variant looks acceptable.
- Calibrating quantization on random text, so the scales fit the wrong inputs.
- Measuring speed on a development machine, then deploying to a device with different memory bandwidth.
- Reporting file size as memory. Runtimes keep buffers, caches and sometimes a second copy of the weights.
- Assuming sparsity makes the model faster. Without runtime support it may only make the file compress better.
- Testing only the average. Rare cases, long inputs and minority languages lose most, and they are often the reason
  the product exists.
- Forgetting to re-check after the runtime conversion. The source passing says little about the converted file. If the
  converted file fails on the device, read the logs with [[skill:troubleshoot-systems-and-logs]].

## Deliver

Report the table in section 7 for each variant tried, the target budget and floor, the device and runtime used, and the
method and settings of each step (calibration set size and source, bit widths, pruning ratio, export opset). State what
was checked (held-out score, latency on the device, export difference) and what was not (other devices, long-running
load, other languages). Link the official pages of the runtime and format you used, and the catalogue entries. Say
that the catalogue text is third-party data, and that the licence, the size and the supported hardware must be
confirmed on the official page before the compressed model ships. Lay out the table and the notes with
[[skill:present-findings-and-reports]], and work through [references/checklist.md](references/checklist.md) before reporting.
