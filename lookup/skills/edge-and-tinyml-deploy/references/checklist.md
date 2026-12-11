# Done-when checklist: deploy a small model on a device

## Device and budget

- [ ] The device class, the lowest supported device and the memory left for the app are written down.
- [ ] The latency per call, the call frequency, the download limit and the offline and privacy needs are recorded.
- [ ] The model's own page and the weights' licence are confirmed, and both are checked against the product's use.

## Runtime and operators

- [ ] The runtime is chosen from the target device first, then the model format.
- [ ] Every operator in the model appears in the runtime's supported list before training starts.
- [ ] The converter's report of unsupported operators is read, and each gap is resolved or accepted.

## Quantization and conversion

- [ ] The float model is measured on a held-out test set first, as the reference.
- [ ] Calibration inputs are drawn from training data and kept apart from the test set.
- [ ] The lowest precision the target kernels accept is used, and each step is re-measured on the test set.
- [ ] The converter version and options are saved in a manifest next to the artifact.
- [ ] Converted outputs match the float model on the same held-out inputs, with the largest difference and the label agreement reported.
- [ ] Input preprocessing matches the training pipeline, and the shortest, longest and empty inputs are tested.

## Measurement on the device

- [ ] Latency is measured on the lowest supported device and on one current device, with the app build.
- [ ] Cold start and steady-state latency are reported separately, as medians and 95th percentiles.
- [ ] Peak memory is measured for the whole app during inference.
- [ ] A sustained run of several minutes shows whether latency climbs with heat.
- [ ] The operator split between accelerator and CPU is logged.
- [ ] Device model, OS version, power state and app build are recorded with every number.

## Shipping

- [ ] The CPU fallback runs, and the user is told when it is in use.
- [ ] The model file's hash is stored, and the app checks it before loading.
- [ ] The previous model is kept for rollback during the first release window.
- [ ] Any privacy claim is verified by checking network logs during inference.
