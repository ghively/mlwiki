# Marks, signatures, stamps and checkbox detection

*Family: [Documents & text](README.md) · 9 entries · maturity: early · researched 2026-12-02*

Finds and classifies non-text marks on documents: handwritten signatures, stamps and seals, and ticked checkboxes or form fields.

**Uses:** Verifying a contract page is signed; Reading ticked boxes on paper forms; Auto-creating fillable PDF fields; Flagging stamped or sealed pages

## State of play

This is a thin area with mostly small community fine-tunes of general detectors (YOLOS, YOLOv8, RT-DETR) rather than curated models. The notable dataset-backed effort is CommonForms, which released FFDNet models that detect text boxes, checkboxes and signature fields on PDF pages. Licensing is often entangled with Ultralytics' AGPL. Checkbox state (ticked or empty) is usually handled with classical OpenCV contour analysis or a small crop classifier. Stamp and seal detection is mostly regional (Vietnamese and Chinese seals) and unmaintained.

## What's still missing

No maintained open model with a clean permissive licence that detects signatures, stamps and checkbox states together on real scanned forms; most weights are AGPL YOLO descendants or hobby fine-tunes.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [checkbox-classifier](#checkbox-classifier) | neural-model | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Classical checkbox and mark detection with OpenCV](#classical-checkbox-and-mark-detection-with-opencv) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, browser | Apache-2.0 (OpenCV) | maintained |
| [DocumentFigureClassifier signature and barcode classes](#documentfigureclassifier-signature-and-barcode-classes) | neural-model | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [FFDNet-L and FFDNet-S (CommonForms)](#ffdnet-l-and-ffdnet-s-commonforms) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | not stated on model cards (weights licence unresolved in GitHub issue; code Apache) | active |
| [ooredoo-stamp-detection](#ooredoo-stamp-detection) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [yolos-base-signature-detection](#yolos-base-signature-detection) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [yolos-tiny-signature-detection](#yolos-tiny-signature-detection) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | maintained |
| [yolov8s-signature-detector](#yolov8s-signature-detector) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | weights AGPL-3.0 (gated download); code Apache-2.0 | maintained |
| [signature_extractor](#signature_extractor) | classical-method | 0.1 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### checkbox-classifier

**neural-model** · by community (wendys-llc) · 4M params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2025-09 · maintained

- **What it does:** Tiny image classifier that decides whether a cropped checkbox is ticked.
- **Good at:** Cheap second stage after any checkbox localiser.
- **Weak at:** Single-purpose, small dataset, few downloads.
- **Research note (no link, unverified):** No discussion found.
- **Links:** [Hugging Face](https://huggingface.co/wendys-llc/checkbox-classifier)
- **Family** (as declared on Hugging Face): fine-tuned from [google/efficientnet-b0](https://huggingface.co/google/efficientnet-b0)
- **Popularity:** 1 Hugging Face likes · 41 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A fine-tuned EfficientNet-B0 model for binary classification of checkbox states (checked/unchecked).” “It's designed to classify UI checkboxes in screenshots and interface images.” [source](https://huggingface.co/wendys-llc/checkbox-classifier)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It's designed to classify UI checkboxes in screenshots and interface images.” [source](https://huggingface.co/wendys-llc/checkbox-classifier)

### Classical checkbox and mark detection with OpenCV

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 (OpenCV) · released classic · maintained

- **What it does:** Find square contours, then measure ink coverage inside to decide ticked or empty; small GitHub projects (for example medical-form checkbox detectors) implement this.
- **Good at:** No training data; very fast; transparent thresholds.
- **Weak at:** Breaks on scribbles, crossed-out boxes and low-resolution scans.
- **Research note (no link, unverified):** Small GitHub demos exist but no standard library; teams reimplement it per form.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### DocumentFigureClassifier signature and barcode classes

**neural-model** · by Docling project · 4M params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-03 · active

- **What it does:** The Docling figure classifier includes signature, QR code and bar code among its 26 classes, so it can flag signature crops after figure detection.
- **Good at:** Free if you already use Docling.
- **Weak at:** Classifies crops rather than locating marks on full pages.
- **Research note (no link, unverified):** No dedicated discussion of the signature class found.
- **Links:** [Hugging Face](https://huggingface.co/docling-project/DocumentFigureClassifier-v2.5)
- **Family** (as declared on Hugging Face): quantized from [google/efficientnet-b0](https://huggingface.co/google/efficientnet-b0)
- **Popularity:** 5 Hugging Face likes · 99,242 recent downloads · licence on record: mit

### FFDNet-L and FFDNet-S (CommonForms)

**neural-model** · by Joe Barrow (jbarrow) · 25M (L) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: not stated on model cards (weights licence unresolved in GitHub issue; code Apache) · released 2025-09 · active

- **What it does:** Object detectors trained on the CommonForms dataset to find text fields, choice buttons (checkboxes) and signature fields on page images, packaged as a CLI that turns a flat PDF into a fillable PDF.
- **Good at:** Form-field detection on CPU with a pip-installable CLI; the card reports signature fields as the best class.
- **Weak at:** Dependency footprint is large; a GitHub issue shows signature fields sometimes returned as text boxes; the weights licence was still being sorted out, with the author planning Apache-licensed DETR models.
- **What people say:** An issue thread asks about licensing because the models derive from YOLO, and another reports signature detection failing on the repo's own test PDF until a community fallback patch was merged.
- **Links:** [Hugging Face](https://huggingface.co/jbarrow/FFDNet-L) · [Repo](https://github.com/jbarrow/commonforms) · [Paper](https://arxiv.org/abs/2509.16506)
- **Discussion:** [1](https://github.com/jbarrow/commonforms/issues/9) · [2](https://github.com/jbarrow/commonforms/issues/33)
- **Popularity:** 1,308 GitHub stars · 16 Hugging Face likes
- **Discussions that name it:** [1](https://github.com/jbarrow/commonforms/issues/34)

### ooredoo-stamp-detection

**neural-model** · by Ooredoo Group · 31M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** Object detector for stamps on documents published by a telecoms company.
- **Good at:** Open weights for a stamp class, which is rare.
- **Weak at:** Very low usage; training data not described in detail.
- **Research note (no link, unverified):** No community feedback found.
- **Links:** [Hugging Face](https://huggingface.co/Ooredoo-Group/ooredoo-stamp-detection)
- **Popularity:** 4 Hugging Face likes · 138 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A fine-tuned YOLOS model for detecting stamps in documents.” “This model is based on hustvl/yolos-small and fine-tuned for single-class stamp detection in documents.” [source](https://huggingface.co/Ooredoo-Group/ooredoo-stamp-detection)

### yolos-base-signature-detection

**neural-model** · by community (mdefrance) · 128M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** Larger YOLOS signature detector in the same family.
- **Good at:** More capacity than the tiny version; ONNX community conversion available.
- **Weak at:** Slower; same limited training data.
- **Research note (no link, unverified):** Less used than the tiny variant.
- **Links:** [Hugging Face](https://huggingface.co/mdefrance/yolos-base-signature-detection)
- **Family** (as declared on Hugging Face): fine-tuned from [hustvl/yolos-base](https://huggingface.co/hustvl/yolos-base)
- **Popularity:** 1 Hugging Face likes · 1,147 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “YOLOS is a Vision Transformer (ViT) trained using the DETR loss.” [source](https://huggingface.co/mdefrance/yolos-base-signature-detection)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is designed for detecting handwritten signatures in scanned documents, contracts, or forms.” “It’s meant for legitimate signature detection in documents.” [source](https://huggingface.co/mdefrance/yolos-base-signature-detection)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Critical Decisions: Should not be solely relied on for high-stakes decisions (e.g., legal or financial) without human validation.” [source](https://huggingface.co/mdefrance/yolos-base-signature-detection)

### yolos-tiny-signature-detection

**neural-model** · by community (mdefrance) · 6.5M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** Tiny YOLOS object detector for handwritten signatures on document images; small and base versions and an ONNX conversion exist.
- **Good at:** Permissive licence, very small, browser-capable through ONNX.
- **Weak at:** Trained on public signature datasets only; accuracy on messy scans unknown.
- **Research note (no link, unverified):** Most downloaded signature detector on the Hub, which suggests it is a common starting point.
- **Links:** [Hugging Face](https://huggingface.co/mdefrance/yolos-tiny-signature-detection)
- **Family** (as declared on Hugging Face): fine-tuned from [hustvl/yolos-tiny](https://huggingface.co/hustvl/yolos-tiny)
- **Popularity:** 2 Hugging Face likes · 5,384 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “YOLOS is a Vision Transformer (ViT) trained using the DETR loss.” [source](https://huggingface.co/mdefrance/yolos-tiny-signature-detection)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is designed for detecting handwritten signatures in scanned documents, contracts, or forms.” “It’s meant for legitimate signature detection in documents.” [source](https://huggingface.co/mdefrance/yolos-tiny-signature-detection)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Other Objects: Not suitable for detecting non-signature elements in documents.” “Critical Decisions: Should not be solely relied on for high-stakes decisions (e.g., legal or financial) without human validation.” [source](https://huggingface.co/mdefrance/yolos-tiny-signature-detection)

### yolov8s-signature-detector

**neural-model** · by Tech4Humans · about 11M (YOLOv8s) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: weights AGPL-3.0 (gated download); code Apache-2.0 · released 2025-01 · maintained

- **What it does:** YOLOv8-small fine-tuned on a merge of Tobacco800 and another public set to detect handwritten signatures, with PyTorch, ONNX and TensorRT exports.
- **Good at:** Fast on CPU (the card reports about 170 ms per image on ONNX CPU) and documented training pipeline.
- **Weak at:** Trained on only about 2,800 images from two sources; AGPL weights; access is gated.
- **Research note (no link, unverified):** The card's honest note on the AGPL terms makes it a reference for how to publish such a model.
- **Links:** [Hugging Face](https://huggingface.co/tech4humans/yolov8s-signature-detector)
- **Family** (as declared on Hugging Face): quantized from [Ultralytics YOLO11 / YOLOv8 nano](../tiny-tinyml-on-device/tiny-object-detection-cpu-npu.md#ultralytics-yolo11--yolov8-nano)
- **Popularity:** 86 Hugging Face likes · 2,816 recent downloads · licence on record: agpl-3.0

### signature_extractor

**classical-method** · by Ahmet Ozlu · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019 · stale

- **What it does:** Lightweight image-processing algorithm that finds and extracts overlapping signatures from scanned documents using connected components.
- **Good at:** No training and simple code.
- **Weak at:** Not updated since 2023; works only on clean scans.
- **Research note (no link, unverified):** A well-starred baseline for signature extraction.
- **Links:** [Repo](https://github.com/ahmetozlu/signature_extractor)
- **Popularity:** 526 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ahmetozlu/signature_extractor/issues/8) · [2](https://github.com/ahmetozlu/signature_extractor/issues/5)

## Where to watch

- jbarrow/commonforms
- Roboflow Universe open datasets (signature, stamp)
- Hugging Face tag: object-detection signature
- Docling issues for figure classes
