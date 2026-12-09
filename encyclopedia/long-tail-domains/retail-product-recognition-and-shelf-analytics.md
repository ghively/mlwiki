# Retail product recognition and shelf analytics

*Family: [Long-tail domains](README.md) · 7 entries · maturity: mature · researched 2026-12-02*

Finds and counts products on store shelves, spots empty gaps, and reads price tags or labels from photos.

**Uses:** Out-of-stock and planogram checks from shelf photos; Counting densely packed identical items; Reading price tags and nutrition labels for product databases

## State of play

Generic object detectors fine-tuned on shelf data are the working method. The SKU-110K dataset (densely packed products) is the common training set, and small detectors such as DETR, YOLO and RF-DETR fine-tunes exist on Hugging Face. Identifying the exact product usually needs a second step (embedding retrieval or a per-store classifier), and the research did not find a ready open model for that. Open Food Facts publishes models for price tags, logos and nutrition tables, though several carry AGPL or non-commercial licences. Dataset terms matter: SKU-110K is academic and non-commercial.

## What's still missing

No open, permissively licensed model identifies specific SKUs across a store catalogue; most shelf data is non-commercial or locked to platforms. The retail checkout (RPC) and grocery datasets were not checked.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [detr-resnet-50-sku110k](#detr-resnet-50-sku110k) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Open Food Facts product-photo models (price tags, logos, nutrition tables)](#open-food-facts-product-photo-models-price-tags-logos-nutrition-tables) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | mostly AGPL-3.0; nutrition-extractor is CC-BY-NC-SA-4.0 (non-commercial) | active |
| [Qwen3-VL-32B-Instruct (Q4_K_M)](#qwen3-vl-32b-instruct-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [RF-DETR](#rf-detr) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 for Nano to Large detection and all segmentation sizes; Roboflow Platform Model License for Atto, Femto, Pico, XL and 2XL | active |
| [Ultralytics YOLO (YOLO26, YOLO11, YOLOv8)](#ultralytics-yolo-yolo26-yolo11-yolov8) | library | 1 GB | ≤16 GB | cpu, nvidia, phone | AGPL-3.0, or a paid Ultralytics Enterprise licence | active |
| [product-detection-in-shelf-yolov8](#product-detection-in-shelf-yolov8) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | unknown (not stated on the card) | stale |
| [SKU-110K detector (Soft-IoU and EM-Merger)](#sku-110k-detector-soft-iou-and-em-merger) | neural-model | 4 GB | ≤16 GB | nvidia | dataset is academic and non-commercial; code licence not shown | stale |

## Entries

### detr-resnet-50-sku110k

**neural-model** · by community (is36e) · 41.7M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released unknown · maintained

- **What it does:** DETR with a ResNet-50 backbone and 400 queries, trained on SKU110K in two stages for dense product detection.
- **Good at:** A permissively licensed transformer baseline for dense shelves.
- **Weak at:** PyTorch only; author says training code is not finalised; outputs generic labels, not product names; sample code points at a different repo id.
- **Research note (no link, unverified):** Most-downloaded SKU-110K model on the Hub in a search.
- **Links:** [Hugging Face](https://huggingface.co/is36e/detr-resnet-50-sku110k)
- **Popularity:** 5 Hugging Face likes · 923 recent downloads · licence on record: apache-2.0

### Open Food Facts product-photo models (price tags, logos, nutrition tables)

**neural-model** · by Open Food Facts · mostly small YOLO-class detectors params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: mostly AGPL-3.0; nutrition-extractor is CC-BY-NC-SA-4.0 (non-commercial) · released 2023 · active

- **What it does:** A set of models published on Hugging Face for price-tag detection and extraction, universal logo detection, nutrition table and Nutri-Score detection, ingredient detection and category prediction.
- **Good at:** Label and price-tag reading for crowd-sourced product data.
- **Weak at:** Not a shelf-level recogniser; licences vary and are copyleft.
- **Research note (no link, unverified):** Project asks contributors to use AGPL or a compatible licence; models and datasets are tracked in a shared sheet and release pages.
- **Links:** [Hugging Face](https://huggingface.co/openfoodfacts/price-tag-detection) · [Repo](https://github.com/openfoodfacts/openfoodfacts-ai)
- **Popularity:** 278 GitHub stars · 7 Hugging Face likes · 211 recent downloads · licence on record: agpl-3.0

### Qwen3-VL-32B-Instruct (Q4_K_M)

**neural-model** · by Alibaba Qwen · 32B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Dense vision-language model; 19.8 GB Q4_K_M file (vision projector extra).
- **Good at:** Reading photos, labels, tables and documents; structured output.
- **Weak at:** Heavy for 32 GB once image tokens are added.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-VL-32B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-VL-32B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct)
- **Popularity:** 31 Hugging Face likes · 28,606 recent downloads · licence on record: apache-2.0

### RF-DETR

**neural-model** · by Roboflow · 30.5M to 126.9M (7.4M to 8.4M for the tiny PML sizes) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 for Nano to Large detection and all segmentation sizes; Roboflow Platform Model License for Atto, Femto, Pico, XL and 2XL · released 2025 · active

- **What it does:** Real-time transformer detector with instance segmentation and keypoints, on a DINOv2 backbone, designed to be fine-tuned on your own data (shelf products, empty gaps).
- **Good at:** Fine-tuning for custom shelf classes with a permissive licence on the common sizes.
- **Weak at:** Smallest and largest variants are under a platform licence; benchmarks on the page are on server GPUs.
- **What people say:** Contributors have added Albumentations augmentation wrappers, YOLO-to-COCO dataset conversion and WebDataset shard streaming. One contributor found shard streaming no faster than loose files on local NVMe, but faster on GCS when the worker budget is small. The latest release uses a hybrid licence: Apache 2.0, except the XL and XXL detection sizes, which fall under the Platform Model License.
- **Links:** [Repo](https://github.com/roboflow/rf-detr)
- **Discussion:** [1](https://github.com/roboflow/rf-detr/pull/263) · [2](https://github.com/roboflow/rf-detr/pull/74) · [3](https://github.com/roboflow/rf-detr/pull/1396) · [4](https://github.com/roboflow/rf-detr/pull/539)
- **Popularity:** 10,223 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “RF-DETR is a real-time transformer architecture for object detection, instance segmentation, and keypoint detection (preview) developed by Roboflow.” [source](https://github.com/roboflow/rf-detr)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48644088) · [2](https://news.ycombinator.com/item?id=48643402)

### Ultralytics YOLO (YOLO26, YOLO11, YOLOv8)

**library** · by Ultralytics · from nano to extra-large params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: AGPL-3.0, or a paid Ultralytics Enterprise licence · released 2023 · active

- **What it does:** The standard toolkit for training and running YOLO detectors, segmenters, pose and tracking models, widely used for shelf and retail fine-tunes.
- **Good at:** Easy training, export (ONNX, TensorRT) and tracking; many shelf and SKU fine-tunes use it.
- **Weak at:** AGPL means closed products need the enterprise licence; model cards built on it often inherit AGPL.
- **What people say:** Practitioners use it for real-time body and arm detection in interactive apps, such as form feedback for an exercise demo, and note the models are small enough to train from scratch on consumer hardware. Its AGPL license is a concern for some, who ask whether linking it into a networked service triggers copyleft.
- **Links:** [Repo](https://github.com/ultralytics/ultralytics)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44807329) · [2](https://news.ycombinator.com/item?id=44167253) · [3](https://news.ycombinator.com/item?id=44462022)
- **Popularity:** 63,976 GitHub stars · licence on record: AGPL-3.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “They excel at object detection, instance segmentation, semantic segmentation, depth estimation, image classification, pose estimation, and oriented object detection tasks, and can track detected objects across video frames.” [source](https://github.com/ultralytics/ultralytics)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49470500)

### product-detection-in-shelf-yolov8

**neural-model** · by community (foduucom) · unknown (YOLOv8) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: unknown (not stated on the card) · released unknown · stale

- **What it does:** YOLOv8 detector with two classes, empty shelves and products, aimed at inventory monitoring and restocking alerts.
- **Good at:** Tiny, simple empty-shelf detection starting point.
- **Weak at:** No dataset or licence documented; pinned to old ultralytics versions; the sample code loads a different repo id and uses an undefined camera object.
- **Research note (no link, unverified):** Moderate likes.
- **Links:** [Hugging Face](https://huggingface.co/foduucom/product-detection-in-shelf-yolov8)
- **Popularity:** 20 Hugging Face likes · 194 recent downloads

### SKU-110K detector (Soft-IoU and EM-Merger)

**neural-model** · by Goldman, Herzig, Eisenschtat, Goldberger, Hassner · ResNet-50 RetinaNet backbone params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: dataset is academic and non-commercial; code licence not shown · released 2019 · stale

- **What it does:** CVPR 2019 method for detecting densely packed, near-identical products on shelves, with a pretrained model and the SKU-110K dataset.
- **Good at:** Established benchmark and data for dense shelf detection.
- **Weak at:** Built on Keras 2.2 and Python 3.6; non-commercial dataset; the authors call the code still being tested.
- **Research note (no link, unverified):** Repo is well starred but old; most users now train YOLO or DETR on the same dataset.
- **Links:** [Repo](https://github.com/eg4000/SKU110K_CVPR19)
- **Popularity:** 856 GitHub stars
- **Discussions that name it:** [1](https://github.com/eg4000/SKU110K_CVPR19/issues/35) · [2](https://github.com/eg4000/SKU110K_CVPR19/issues/67) · [3](https://github.com/eg4000/SKU110K_CVPR19/issues/75) · [4](https://github.com/eg4000/SKU110K_CVPR19/issues/51) · [5](https://github.com/eg4000/SKU110K_CVPR19/issues/39)

## Where to watch

- roboflow/rf-detr and Roboflow Universe
- openfoodfacts on Hugging Face and GitHub
- SKU-110K, RPC and Grocery Store dataset pages
- r/computervision for shelf-monitoring threads
