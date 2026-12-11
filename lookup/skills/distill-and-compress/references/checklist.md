# Done-when checklist: distill, quantize, prune or export

## Before any step

- [ ] The budget is written down: peak memory, file size, latency at the real context, and power if relevant.
- [ ] The quality floor is written down, with the worst slice and its own floor.
- [ ] The target device family and runtime are named.
- [ ] Candidate bit widths were checked with the memory estimate.

## Starting point

- [ ] The original was scored on the held-out set with the decoding settings that will be used later.
- [ ] Latency and peak memory were measured on the target device, not on a development machine.
- [ ] The starting outputs are saved, so every later comparison is paired.

## Distillation and quantization

- [ ] Teacher outputs were filtered by a check before training, and the teacher's terms were read.
- [ ] The distilled student beats a same-size baseline trained without the teacher.
- [ ] The calibration set is real input, profiled, and covers the rare cases.
- [ ] Sensitive layers were tested at higher precision where the mixed-precision choice was made.

## Pruning and export

- [ ] Pruning ran in small steps, and each step was measured against the floor.
- [ ] The runtime was checked for sparsity support before any pruning was counted as a speed-up.
- [ ] The export difference from the source is recorded, and the largest difference is explained.
- [ ] The converted runtime file was compared again after conversion.

## Measurement and report

- [ ] One table holds every variant, with the same columns in each row.
- [ ] Differences are reported with a bootstrap interval, and the worst slice is listed.
- [ ] Each step's effect on quality is known, so a loss can be traced to one step.
- [ ] The licence of each runtime and the teacher is confirmed on its official page.
