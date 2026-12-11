# Done-when checklist: generate or edit media locally

## Before downloading

- [ ] The task, output size, length and layer needs are written down.
- [ ] The control inputs are named: mask, pose, depth, reference image, palette or exact text.
- [ ] The machine's GPU or unified memory, disk and waiting limit are recorded.
- [ ] The memory of the chosen model is checked at the real resolution, frame count and batch size.
- [ ] The weights licence, the adapter licence and the output terms are read on each official page.

## Running it

- [ ] The shortest clip and the lowest resolution are tested first for video.
- [ ] Offloading is chosen only when the model does not fit without it, and its time cost is noted.
- [ ] A multi-model stack is fitted as a peak, not as a sum.
- [ ] Seeds, steps, guidance, the model file hash and the runtime version are saved with each output.

## Control and selection

- [ ] Masks exclude faces and text the user did not ask to change, and their edges are feathered.
- [ ] Pose and depth outputs are checked for hands, limbs and proportions at full resolution.
- [ ] Each reference image has its licence and consent recorded.
- [ ] Several candidates are generated and selected against a written rubric by more than one reviewer.

## Safety and provenance

- [ ] Likeness of a real person has consent on record, and face-swap or lip-sync output gets the strictest review.
- [ ] A safety classifier runs before output, and a human reviews high-stakes output.
- [ ] Content credentials are attached to published outputs, and each conversion step keeps them.
- [ ] Watermark coverage is confirmed for each kind of media, including video.
- [ ] Voices and songs have the same consent record as images.
