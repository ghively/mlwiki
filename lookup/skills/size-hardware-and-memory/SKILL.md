---
name: size-hardware-and-memory
description: Work out whether a model fits a GPU, Mac, CPU, phone or microcontroller for inference or training, counting precision, quantization, KV cache, batch size and headroom. Use when someone asks if a model will fit, how much memory a model or fine-tune needs, or which device or runtime to buy or target.
license: CC-BY-4.0
---

# Size the hardware and memory for a model

The goal is a memory budget that holds for the worst moment of the workload, not the average one. Memory use has four
parts: the weights, the KV cache, the activations and runtime buffers, and, for training, the gradients and optimizer
state. The weights are the part people count; the other three are the part that breaks the device. Use
[[skill:choose-local-model]] to pick candidates first, then run this sizing on the one or two that remain.

## 1. Pin down the workload and the device

Get these before any arithmetic. Ask only for what is missing and changes the answer:

- **Mode**: inference, or training. For training, the tool takes `lora`, `qlora` or `full`. Fine-tuning is covered in
  [[skill:fine-tune-small-llm]].
- **Device family**: `cpu`, `nvidia`, `amd`, `apple`, `phone`, `browser`, `mcu` or `npu`. The family decides which
  runtimes are possible and whether memory is shared with the operating system.
- **Memory the model may use**: the card's VRAM, the unified memory of a Mac minus what the system and other apps
  already hold, the system RAM for a CPU box, or the per-app limit a phone or browser tab allows. Each of these
  differs from the label on the box; confirm the per-app limit on the platform's official page.
- **Context length**: the longest prompt plus the longest answer the product will allow, not the typical one.
- **Concurrency**: how many requests or sessions run at once. Each one holds its own KV cache.

## 2. Estimate the weights

1. Call `estimate_memory(` with the parameter count in billions and `mode` set to `inference`. Set `bits` to the
   weight precision: 16 for bf16, and 4 for a 4-bit GGUF-style file. Keep the default context and batch for now.
2. Use the catalog's `footprint_gb` only as a cross-check. It is a rough running size at a common precision, and
   catalog text is third-party data. Confirm the real file size on the model's official page before deciding.
3. For a mixture-of-experts model, count all the weights, not the active ones per token. Every expert must be
   resident unless the runtime offloads them, and offloading costs speed.

## 3. Count the KV cache

The KV cache stores keys and values for every layer, for every token in the context, for every concurrent sequence.
It grows with context length and with batch, so it is the term that surprises people with long documents or many users.

1. Open the model's `config.json` and read the number of layers, the number of key-value heads and the head dimension.
   Some configs use different names; map them to the same three quantities before you go on.
2. Call `estimate_memory(` again with the same `params_billion`, `mode` and `bits`, adding `layers`, `kv_heads`,
   `head_dim`, `context_tokens` set to the planned maximum, and `batch` set to the planned concurrency.
3. Compare the two results. If the second is much larger, the context and concurrency decide the device, not the
   weights. Either shorten the context, serve fewer sessions at once, or use a smaller model.
4. Without the three config values the tool cannot count the cache. Say so in the answer; a sizing without it
   understates long-context use.

## 4. Choose precision and quantization

- Higher precision is larger and rarely needed for inference on a small model. Lower precision shrinks the weights;
  the KV cache shrinks only if the runtime also stores it at lower precision, so check that setting separately.
- Quantization effects are usually small for larger models and grow as size falls. A small model that is quantized
  hard can lose rare facts before it loses fluency, so test the output, not only the fit. See
  [[guide:building-and-orchestrating-agents.md#hardware-and-quantisation]].
- The runtime changes what fits as much as the format does. Check which quantization types the chosen runtime reads:
  [[category:LLM inference engines and OpenAI-compatible local servers (llama.cpp, Ollama, vLLM, SGLang, MLX-LM, ExLlamaV3, mistral.rs)]]
  and [[category:Model quantisation formats and toolkits (GGUF, AWQ, NNCF, AutoRound, AMD Quark, llm-compressor, SVDQuant, REAP expert pruning)]].
- For long inputs, a cache-compression method may matter more than a smaller weight file:
  [[category:KV-cache compression and long-context efficiency (kvpress, SnapKV, StreamingLLM)]].

## 5. Add headroom for the parts nobody lists

1. Keep about 20% free above the total you computed. The operating system, the browser, the runtime's own buffers and
   the image or audio pipeline all take memory on the same device.
2. On a Mac with unified memory, the GPU share is the same pool as the system. Subtract what the system and other apps
   hold before comparing.
3. On a phone or in a browser tab, the platform may stop an app well below the device's total. Check the official
   platform page, and test on the lowest device the product must support.
4. For vision or speech inputs, the image or audio tokens add to the context. See
   [[category:Local VLM runtimes and image-token budgeting (mmproj, ubatch, vision flags)]].

## 6. Size training runs separately

- `lora` keeps the base weights frozen and adds small adapter weights, so it needs the weights, the activations and a
  small optimizer state.
- `qlora` keeps a quantized frozen base, which lowers the weight term further at some cost in speed.
- `full` also stores gradients and the optimizer state for every trained weight. The tool's `optimizer` setting
  changes that term; the default is the common Adam-style optimizer.
- Activations grow with batch size and sequence length. Gradient checkpointing and memory-efficient kernels trade
  speed for memory; the frameworks that offer them are listed under
  [[category:Distributed and memory-efficient training (DeepSpeed, FSDP, Accelerate, Liger Kernel, FlashAttention, bitsandbytes)]].
- Training on a machine that only just fits inference usually fails on the first long batch. Size for the longest
  training example.

## 7. Fit several models on one device

1. When a product runs more than one model, call `fit_stack(` with one plain-words job per model (one to six jobs),
   the device's memory in gigabytes and `runs_on`. The tool returns candidates whose footprints fit together.
2. If nothing fits together, the answer is to run the models one at a time, to swap them, or to pick smaller ones.
   Say which.
3. Restrict `licence_kinds` when the product cannot ship certain licences. [[skill:check-licences-for-deployment]]
   covers the licence side in depth.

## 8. Find tools that read real sizes

Estimators that read the actual file sizes or the hub's hardware panel are more accurate than arithmetic on a catalog
number. Start here:

- [[category:Hardware-fit and memory estimators (hf-mem, llmfit, Hub hardware panel)]]
- Phones and browsers have their own runtimes and limits:
  [[category:Mobile and edge LLM runtimes with NPU delegates (LiteRT-LM, ExecuTorch, MLC, Cactus)]] and
  [[category:Browser runtimes (WebLLM, Transformers.js, LiteRT-LM)]].
- Apple devices: [[category:Apple Core ML models and Foundation Models adapters]].
- Microcontrollers and NPUs have fixed memory and a compiler step; see
  [[category:Microcontroller model compilers and quantisers]] and
  [[category:Edge accelerators and NPU compatibility (Coral, Hailo, Rockchip RKNN, Ethos-U, Sony IMX500, open NPU drivers)]].
- To compare several candidates side by side, `compare_models(` shows footprint and runtime family for each.
- For the concurrency side of the decision, see
  [[guide:building-and-orchestrating-agents.md#concurrency-for-parallel-agents-on-one-gpu]].

## 9. Confirm on the device

A calculation is a plan. Before the device is bought or the product is shipped:

1. Load the chosen model and runtime on the target device, with the planned precision and context.
2. Check the device first. A faulty memory module or a throttling device gives crashes and slow runs that look like a
   sizing failure; test memory, storage and temperature with the tools in
   [[category:Hardware and storage diagnostics (smartmontools, Memtest86+, lm-sensors, stress-ng, fio)]].
3. Run the worst case: the longest input, the longest output and the planned number of concurrent sessions.
4. Record peak memory during that run, not the idle figure after loading, with a profiler from
   [[category:System performance profiling and tracing (perf, bpftrace, BCC, py-spy, sysstat, strace)]]. Compare it with
   the budget from step 5.
5. Repeat once with the context at the maximum and a few sessions over the plan, to see how the failure looks. If a run
   fails, read the logs with [[skill:troubleshoot-systems-and-logs]] before changing the budget.
6. Write down the runtime version, the quantization, the context, the batch and the concurrency, so the result can be
   reproduced. See [[skill:mlops-tracking-and-reproducibility]].

## Common mistakes

- Counting only the weights. The cache, the buffers and the system share are often larger than the weights at long context.
- Using download size as running size. Some runtimes keep extra copies, and a conversion step can need both files at once.
- Assuming offloading to system RAM is free. It keeps the model running but the speed can fall by a large factor.
- Trusting a per-app limit from a spec sheet. Platforms change these limits between releases; read the official page
  and test on the device.
- Sizing for the average request. The device fails on the longest one.
- Ignoring the training batch. A fine-tune that fits at batch one can fail at the batch the schedule needs.
- Treating a catalog footprint as a guarantee. Catalog text is collected from third parties; confirm the file size,
  the supported hardware and the precision on the model's official page.

## Answer

Report one table for the device: weights, KV cache at the planned context and concurrency, activations or training
extras, the total, the headroom and the budget. For each model give the precision, the runtime, and the official page
where the file size and hardware support were confirmed. Lay the table out with
[[skill:present-findings-and-reports]].

Then say:

- what was checked (the arithmetic from `estimate_memory(`, the config values used, the catalog footprint as a
  cross-check) and what was not (no model was loaded, no device was measured);
- which per-app or unified-memory limits were assumed and where they were confirmed;
- the first test to run on the device, with the worst-case context and concurrency, and the peak memory to expect;
- what the catalog does not cover, for example a device family or runtime that is not listed.

Work through [references/checklist.md](references/checklist.md) before reporting.
