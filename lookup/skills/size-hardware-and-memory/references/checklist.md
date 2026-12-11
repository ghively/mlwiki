# Done-when checklist: size the hardware and memory

## Workload and device

- [ ] The mode is stated: inference, lora, qlora or full.
- [ ] The device family and the runtime it can run are named.
- [ ] The memory the model may use is stated, with the per-app or unified-memory limit confirmed on the platform's official page.
- [ ] The longest context and the planned number of concurrent sessions are written down.

## Arithmetic

- [ ] The weight term was estimated at the planned precision, with the file size confirmed on the model's official page.
- [ ] The KV cache was counted with layers, kv heads and head dimension from the model's config.
- [ ] The cache term was checked at the planned maximum context and concurrency.
- [ ] Roughly a fifth of the memory is kept free for the system and the runtime.
- [ ] Training runs were sized at the longest training example, with the optimizer and activations counted.

## Several models

- [ ] When more than one model runs, the combined footprint was checked, or the models are shown to run one at a time.
- [ ] Licence limits were applied before any candidate was picked.

## On the device

- [ ] Memory, storage and temperature were checked on the device before the run.
- [ ] The worst case was run: longest input, longest output and planned concurrency.
- [ ] Peak memory was read during that run with a profiler, not from the idle figure.
- [ ] The run was repeated above the plan, to see how the failure looks.
- [ ] The runtime version, quantization, context, batch and concurrency are recorded.

## Report

- [ ] One table gives weights, cache, extras, total, headroom and budget for the device.
- [ ] The report states what was not checked, and what the catalog does not cover.
