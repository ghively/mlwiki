---
name: generate-images-and-media
description: Generate or edit images, audio or video on the asker's own hardware, covering the choice of model family, memory needs and offloading, control through masks, poses, depth and reference images, the licence of the weights and of the outputs, and the safety and provenance steps that belong in the pipeline. Use when someone asks which image, video or music model to run locally, whether a generator fits their GPU, how to control or edit a picture, or what to check before publishing generated media.
license: CC-BY-4.0
---

# Generate or edit images, audio and video locally

The goal is to pick a model family that fits the job, the memory and the licence, to control it with inputs the
asker can inspect and repeat, and to put the checks around it that decide whether the output may be used: the
licence of the weights, the terms on the output, the likeness and consent rules, and the provenance record. Image,
audio and video models differ mainly in how much memory a single output needs and in how much control the
asker needs over it. For a text model, use [[skill:choose-local-model]]; for a multi-step pipeline that mixes
generation with other stages, use [[skill:design-ml-pipeline]].

## 1. Pin down the media and the control needed

Get these answers before searching:

- **Task.** Create from text, edit an existing picture, extend or inpaint a region, animate a still, generate video
  from a prompt, make a song or a sound effect, or replace a subject while keeping the rest.
- **Output.** Resolution, length for video and audio, number of outputs per request, and whether a transparent
  layer or a layered file is needed for later editing.
- **Control.** Which inputs must hold: a mask for the region to change, a pose for a figure, a depth or edge map for
  layout, a reference image for a person or a product, a fixed colour palette, or exact text inside the image.
- **Machine.** GPU memory (or unified memory), disk, and whether the asker is willing to wait longer for a run with
  offloading.
- **Use.** Personal, research, or a commercial product, and who will see the output.

Control needs decide the family more than quality does. A prompt-only generator is not enough when the layout is
fixed, and a pose-controlled model is wasted on a task that needs only a new background.

## 2. Map the job to categories

Call `category_map()` once and read the image, video, music and speech headings. Then take the categories that fit
the task:

- Images from text: [[category:Text-to-image (general)]], with [[category:Tiny / trainable text-to-image]] for small
  machines and [[category:Step-distillation LoRAs and few-step samplers (Lightning, Hyper-SD, DMD2, turbo LoRAs)]]
  for fewer steps.
- Editing and inpainting: [[category:Image editing and inpainting]].
- Structure control: [[category:Conditioning adapters (ControlNet, IP-Adapter, T2I-Adapter, pose and depth control)]],
  [[category:Subject-driven and multi-reference image generation (UNO, USO, DreamO)]] for references, and
  [[category:Layout-controlled and structured-prompt image generation (JSON captions, boxes, palettes: Bria FIBO, MOSS-Image)]]
  for boxes and palettes.
- Transparent or layered output: [[category:Layer decomposition and transparent RGBA generation (LayerDiffuse, Qwen-Image RGBA, See-through image-to-PSD)]].
- Video: [[category:Text-to-video]], [[category:Image-to-video]], and
  [[category:Video editing, inpainting and camera re-direction]].
- Audio and music: [[category:Sound effects generation]], [[category:Instrumental music generation]],
  [[category:Song generation (with vocals)]].
- Running it locally: [[category:Local diffusion and video-generation runtimes and offload (stable-diffusion.cpp, mflux, Nunchaku, Wan2GP, ComfyUI offload)]]
  and [[category:Local image-generation front ends and node editors (ComfyUI, Forge, InvokeAI, SwarmUI, SD.Next, Krita AI Diffusion)]].

Run `find_models(` with the job in plain words, then `category_entries(` for two or three categories. Use
`related_models(` for a candidate's distilled or edit-specific variant, which often matters more than the base.

## 3. Check memory and licence before downloading

Diffusion and video models do not behave like a chat model. The same weights need different memory depending on the
resolution, the number of frames, the batch size and the offloading method:

1. Read the catalog's `footprint_gb` as a rough running size at a common precision. Examples in the catalog range
   from a few gigabytes for a small image model to more than twenty for the largest entries in the text-to-image
   category; the footprint of the text encoder and the decoder may be separate from the denoiser.
2. Expect video to need far more than images at the same resolution, because frames multiply the work and the
   memory for intermediate states. Test the shortest clip and the lowest resolution first.
3. Look for quantised builds and step-distilled variants. Their names and file sizes show what they trade. Read the
   official page for the precision actually provided.
4. Offloading moves parts of the model between GPU and system memory. It lets a model run that otherwise would not,
   at the cost of time. The runtimes category above lists the methods.
5. Leave headroom for the operating system, the front end and the decoder. Use `fit_stack(` when one job runs
   several models in sequence, such as a generator, an upscaler and a face restorer, so the peak is checked rather
   than the sum.

Before any download, read the weights licence of each candidate, as set out in section 5. For sizing
beyond diffusion and video models, see [[skill:size-hardware-and-memory]].

## 4. Control the output, and keep it repeatable

- **Masks** define the area an inpainting or editing model may change. Feather the edge so the seam is not visible,
  and check that the mask excludes faces and text the user did not ask to change.
- **Poses and depth maps** fix the layout of a figure or a scene. A pose map from one photo applied to another
  subject can distort proportions; check hands and limbs on each output.
- **Reference images** give identity or style. Use one reference per concept, and keep the reference's licence and
  consent with the input record.
- **Prompts** describe what to keep as well as what to change. Structured captions with boxes help when the layout
  matters more than the wording.
- **Seeds, steps, guidance, model file hash and runtime version** go into the output record. A result that cannot be
  regenerated cannot be defended if someone asks where it came from.
- **Batch and select.** Generate several candidates and select against a written rubric: subject fidelity, control
  match, artefacts, text legibility. Judging one image at a time drifts with mood.

For measured comparisons, use a fixed prompt set and a fixed seed set, score with a small rubric that more than one
person fills in, and keep the scores per family. Automatic preference scorers are listed in
[[category:Generated-image preference and reward scorers (PickScore, ImageReward, HPS)]], but a scorer tuned to one family can rank another family unfairly, so use them as a filter, not as the
verdict.

## 5. Check the licence of each part and of the output

Read the licence for each file that goes into the pipeline, separately:

- The **code** licence of the runtime or front end.
- The **weights** licence of the base model, which often has use restrictions and sometimes a commercial threshold.
- The licence of any **adapter, LoRA, ControlNet or face model**, which can be stricter than the base.
- The **terms on outputs**, which some licences restrict even where the code is permissive.

Examples from the catalog, to be read on the official page before any use:

- [[entry:FLUX.2 klein 4B]] is listed under Apache-2.0, while the 9B edit variant in the same family is listed as
  non-commercial, so the family name does not settle the licence.
- [[entry:Qwen-Image-Edit-2511]] is listed under Apache-2.0; a related entry, Qwen-Image 2.1 in edit modes, is listed
  under a non-commercial research licence.
- [[entry:Wan2.2 TI2V-5B]] is listed under Apache-2.0, and the video entries in the catalog carry several different
  community licences with conditions on scale.
- Face-swap tools carry restrictive or copyleft licences, and some of their weights are non-commercial; see
  [[category:Face swap and live face replacement (Deep-Live-Cam, FaceFusion, ReActor; consent and licence notes)]].

Use `check_licences(` on the shortlist, then confirm each on the official page. Keep the licence file of every part
with the project, and record the date the licence was read.

## 6. Safety, likeness and provenance

- **Real people.** Generating or editing the likeness of a real person needs their consent, and face-swap or
  lip-sync output is the sharpest case. Refuse requests that sexualise a real person or depict a minor; add a
  classifier before output, see [[category:Safety and content-moderation guards]], and do not rely on the model's own
  refusals.
- **Filters are not a guarantee.** A safety classifier reduces risk; it does not replace a human check for
  high-stakes output, and it can miss content a reviewer would catch.
- **Provenance.** Attach content credentials to outputs you publish, see
  [[category:Content provenance and C2PA credentials for audio, image and video (c2patool, c2pa-rs)]]. [[entry:c2patool]]
  is listed under MIT or Apache-2.0.
- **Watermarks.** Invisible watermarks help trace an output later. Check the entries in
  [[category:Invisible image and video watermark detection (TrustMark, Video Seal, Stable Signature)]] for licence and
  whether each covers video. [[entry:Video Seal (with PixelSeal and ChunkySeal)]] is listed under MIT.
- **Detection of your own output.** A detector for synthetic media helps a platform check uploads, but it is
  unreliable across generators; see [[category:Image and video deepfake detection]].
- **Audio.** Generated voices and songs raise consent and imitation questions of their own. Keep the same record
  for audio as for images.

## Common mistakes

- A model that fits in memory for one image may fail on a longer video, or on a batch of four. Test the real
  settings.
- A licence in the model name is not the licence of the output, and a community fine-tune inherits the base licence
  only if its card says so.
- Pose and depth control can fix layout while hands, text and small objects fail. Check details at full resolution.
- Inpainting leaves a visible seam when the mask is too tight or too hard-edged.
- Several reference images of one person can produce a likeness the person never agreed to; record consent per
  reference.
- Step-distilled models are tuned for a few sampling steps, so comparing one with a base model at a different step
  count is not a like-for-like test.
- A pipeline that changes the file format or strips metadata may also remove the provenance record. Check the
  output after every conversion.
- Preference scores and aesthetic filters reward the style they were trained on, and penalise the style the asker
  wants.

## Deliver

Report in the layout of [[skill:present-findings-and-reports]], giving the asker:

- the model family chosen for the task, one alternative, the memory the chosen model needs on their machine, the
  control method, and the official link for each part named (the catalog text is third-party, so the licence, the
  size and the supported hardware must be confirmed on the official page);
- the licence kind for the weights, the adapters and the outputs, and what each means for the use;
- the safety and provenance steps that go into the pipeline, and who reviews outputs before release;
- what was checked (catalog fields, the memory estimates, the licence fields) and what was not (no model was run,
  no output was produced, no licence was read on an official page unless the answer says so);
- what the library does not cover, such as hosted generation services, legal advice on likeness rights, or
  per-jurisdiction rules for synthetic media.

Work through [references/checklist.md](references/checklist.md) before reporting.
