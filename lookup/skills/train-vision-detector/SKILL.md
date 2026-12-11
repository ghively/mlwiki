---
name: train-vision-detector
description: Train or fine-tune an object detector, segmenter or image classifier on custom images, covering labelling, splits, augmentation, transfer learning, per-class evaluation and export for an edge device. Use when someone has their own photos or video frames, wants a model that finds or labels specific things, or needs a small vision model that runs on a camera, phone or microcontroller.
license: CC-BY-4.0
---

# Train or fine-tune a vision detector, segmenter or classifier

The goal is a model that answers the asker's question on their own images, with each class measured separately and
a clear record of how the data was labelled, split and exported. Most failures come from the data, not the network:
label noise, frames from one video in both training and test, and a single average score that hides a class that
never works. Work through the steps in order and do not tune the network until the data and the baseline are fixed.
For a single known job with no custom data, use [[skill:choose-local-model]] instead.

## 1. Define the task and the decision

- Pick the least demanding task that answers the question:
  - **Classification** (one label per image): [[category:Image classification]].
  - **Multi-label tagging** (several labels per image): [[category:Image tagging (multi-label)]].
  - **Object detection** (boxes): [[category:Object detection]], with
    [[category:Small-object, tiled and oriented-box detection (aerial, drone, SAHI tiling, rotated DETRs)]] when objects are tiny.
  - **Segmentation** (pixels): [[category:Semantic and panoptic segmentation]] or
    [[category:Instance segmentation (closed-set, real-time: YOLO-seg, RTMDet-Ins, Mask R-CNN class)]].
  - **Keypoints or pose**: [[category:Keypoint and pose estimation]].
- For a fixed camera watching one scene, a classifier on a cropped region often needs less data and runs faster
  than a full detector. Say so if that fits.
- Write the class list with one sentence of definition per class, and a policy for "other" or background. Ask which
  error costs more: missing an object or raising a false alarm. That sets the threshold later.
- Fix the input size and frame rate the device must sustain. Train and export at the same resolution.

## 2. Shortlist the starting model

1. `find_models(` with the task in plain words and the memory of the target device. Then `category_entries(` for the
   one or two categories that match the task.
2. Check the deployment path before training: if the target is a microcontroller, an NPU or a browser, the export
   format decides the family. Look at
   [[category:General neural-network inference runtimes and compilers (ONNX Runtime, OpenVINO, TensorRT, TVM, IREE, ncnn, MNN)]],
   [[category:Edge accelerators and NPU compatibility (Coral, Hailo, Rockchip RKNN, Ethos-U, Sony IMX500, open NPU drivers)]]
   and [[category:Microcontroller model compilers and quantisers]].
3. Use `compare_models(` on the finalists and `check_licences(` on both code and weights. Detector families often ship
   code and pretrained weights under different terms, and some are limited to non-commercial or paid use. Confirm the
   licence on the official model page before choosing.
4. Prefer a backbone that can be frozen as a feature extractor, such as those in
   [[category:Image feature backbones]], when the labelled set is small.

## 3. Write the labelling guide, then label

- Write a short guide before labelling: a visual example of each class, what counts as a box or mask edge, how to
  handle occluded, truncated and blurred objects, the smallest object worth labelling, and how to label crowds.
- Label with a tool that records who labelled what and when. See
  [[category:Data labelling, annotation and active-learning tools (Label Studio, CVAT, Whombat, Audino)]]. Tool licences
  differ, and some have paid editions, so confirm them on the official page.
- Double-label a random sample (a tenth is a common start) and measure agreement: intersection over union for boxes and
  masks, plain agreement or a chance-corrected statistic for classes. Where agreement is low, fix the guide first,
  then relabel. Otherwise the model learns the disagreement.
- Teacher models can propose labels: [[category:Auto-labelling and teacher-student distillation pipelines (SAM 3, Grounding DINO, autodistill to a tiny closed-set model)]].
  Keep a field that records the source of each label. Review a sample of machine labels by hand, and never let
  machine labels reach the test set unreviewed.

## 4. Split before anything else

- Split by scene, camera, session or location, not by random frame or image. Consecutive video frames are nearly
  identical, so a random split leaks the answer into the test set.
- Remove near-duplicates before splitting with
  [[category:Near-duplicate image detection and perceptual hashing]]. Check that no image appears in two splits.
- Stratify by class so that every rare class has examples in validation and test, and write the counts per class per
  split into the report. Count the labels per split with [[skill:explore-and-profile-data]] before training starts.
- Keep one held-out set captured under deployment conditions (the real camera, the real lighting, the real hours).
  It is the most informative set and the one most often missing.
- Lock the test set. Look at it only once, for the final report.

## 5. Build baselines before training

1. Zero-shot baseline: run a model that matches text to images on the validation set, using
   [[category:Zero-shot image classification and image search (CLIP)]] or
   [[category:Open-vocabulary detection]]. If words alone reach the goal, a small trained model may be enough.
2. Frozen-feature baseline: extract features from a pretrained backbone and fit a linear head on them
   ([[entry:Linear or logistic head on frozen embeddings (scikit-learn)]] is the same idea without a GPU).
   If this is already good, fine-tuning must beat it by a margin larger than the spread across seeds.
3. Classical baseline for fixed scenes: [[category:Classic feature detection and image processing (OpenCV)]] and
   [[category:Motion and background-subtraction detection]] can win when the camera and background never change.
   Keep the result, even if the learned model is chosen.

## 6. Transfer learning

- Start from weights pretrained on a large image set, from a model in the chosen family. Replace the output head to
  match the class count.
- Freeze the backbone for a few epochs so the new head settles, then unfreeze the whole network with a lower learning
  rate. Stop when the validation measure stops improving.
- Use the same input size, normalisation and class order at training, validation and export. A mismatch here is a
  silent error that no metric reveals.
- For a domain far from common photographs (medical, remote sensing, microscopy, thermal), check the domain-specific
  options first, such as [[category:Domain-specific CLIP encoders (species, fashion, medical, remote sensing, pathology)]],
  [[category:Medical image segmentation]] and [[category:Microscopy cell segmentation and restoration]].
- Record the seed, the pretrained checkpoint, the exact class list and a hash of the dataset snapshot for every run.
  See [[skill:mlops-tracking-and-reproducibility]]. Experiment trackers such as those in
  [[category:Experiment tracking, model registries and ML pipelines (MLflow, Aim, ClearML, ZenML, Metaflow, Kedro)]] keep
  these settings for each run.

## 7. Augment to match the camera, not the imagination

- Choose augmentations for the variation the deployed camera will produce: brightness and contrast, blur, noise,
  compression artefacts, modest rotation, crops and scale changes.
- Do not flip or rotate when orientation carries the label (left or right parts, text, arrows, vehicles on one side
  of a road). Transform boxes and masks with the image, and check a sample visually after augmentation.
- Mosaic-style and copy-paste augmentation can help detectors with few examples. Measure the effect per class, since
  it often helps common classes and hurts rare ones.
- Never augment the validation or test sets. Generated or synthetic images are a supplement only, and must be judged
  on real held-out images.

## 8. Train and tune without touching the test set

- Log the training loss and the validation measure every epoch, and keep the best checkpoint by validation.
- Tune a small number of settings: learning rate, input size, augmentation strength, and the loss. Use a
  hyperparameter search tool such as [[entry:Optuna]] with a fixed budget and report how many trials were run.
- Handle class imbalance with class-weighted loss, oversampling of rare classes inside the training set only, or
  focal-style losses. Compare them on per-class results, not on the overall figure.
- Keep at least two seeds for the final configuration so that the spread between runs is known.

## 9. Evaluate by class and by condition

- **Detection**: report precision, recall and average precision per class, with the intersection-over-union threshold
  stated. The conventions are described in the official evaluation notes of the COCO project:
  https://cocodataset.org/#detection-eval
- **Classification**: a confusion matrix, per-class precision and recall, and the calibration of the probabilities.
  Draw the matrix and the curves with a library from
  [[category:Data visualisation and plotting libraries (Matplotlib, seaborn, Plotly, Vega-Altair, Bokeh, Apache ECharts)]].
- **Segmentation**: intersection over union per class, and a boundary-quality measure where edges matter.
- Slice the results by condition: lighting, distance or object size, camera, scene, time of day. A model that is
  good on average and blind at night is not good.
- Choose the confidence threshold on validation to meet the precision or recall target from step 1. Report the
  threshold next to the numbers, because it changes every per-class result.
- Run error analysis on at least 50 false positives and 50 false negatives. Tag each with a cause: label error,
  blur, occlusion, small size, unseen condition, or a class that looks like another. Fix label errors first.
- Score the held-out deployment set once, then report it as the final result.

## 10. Export for the edge device

1. Export to the interchange format the target runtime reads, and check that every operator is supported. Runtimes
   differ on this, so test the export on the target runtime, not only on the workstation.
2. For quantisation to lower precision, use a calibration set drawn from the training distribution, not from the
   test set. Re-score the quantised model on the held-out set and report the drop per class.
3. Measure latency, memory and power on the real device at the real input size and batch of one. A workstation
   number says little about a phone or a camera board.
4. Vendor model zoos and edge kits can shorten this step: see
   [[category:Luxonis OAK and Coral Edge TPU model zoos]] and [[category:Edge Impulse]]. Check the terms of each before
   shipping a product.
5. Plan the deployment with [[skill:edge-and-tinyml-deploy]] and [[skill:size-hardware-and-memory]].

## 11. Monitor and retrain

- Log a sample of inputs with the predictions and confidences. Watch the rate of each class and the confidence
  distribution over time; a shift in either is an early sign of drift. A dashboard from
  [[category:Self-hosted dashboards and business intelligence (Grafana, Apache Superset, Evidence, Lightdash, Dash)]] makes
  the trend easy to see. See
  [[category:Data and model drift monitoring (Evidently, NannyML, alibi-detect, frouros)]].
- Send uncertain and missed cases to the labelling queue, and retrain on a schedule with a new dataset version.
- Faces, plates and people in frames are personal data. Check the privacy and licence terms with
  [[skill:check-licences-for-deployment]] and [[category:Visual anonymisation and redaction]] before storing images.

## Common mistakes

- A random frame split puts near-identical images in both training and test, and the score looks far better than the
  model is.
- Label noise sets a ceiling. Measure agreement before comparing architectures.
- An average metric hides a class that never works. Always report per class, with the count beside each number.
- Training at one resolution and exporting at another, or changing the class order between runs.
- Calibrating a quantised model on test images, which makes the reported drop meaningless.
- Pretrained weights may carry a non-commercial licence even when the code is permissive.
- Small objects can vanish after downscaling. Check the smallest class at the deployment size.
- Tuning thresholds on the test set. Choose them on validation and report them as chosen.

## Deliver

Report the following, and say which items were not done:

- the task type, the class list and the decision the model supports;
- the starting model, its licence kind for code and weights, and the reason it was chosen over the alternatives;
- the labelling guide, the agreement measure on the double-labelled sample and the number of machine-proposed labels;
- the split method, with the counts per class per split and the deployment-condition set;
- the baselines (zero-shot, frozen features, classical where relevant) next to the trained model, with the spread across seeds;
- per-class results, the slices by condition and the chosen threshold, with the error-analysis causes;
- the export format, the quantisation calibration source, and the latency and memory measured on the target device, or a clear
  statement that they were not measured;
- what was not checked, such as the deployment set being small, unseen cameras or lighting, and the licence review.

The report layout is in [[skill:present-findings-and-reports]]. The checks to run before sign-off are in
[references/checklist.md](references/checklist.md).
