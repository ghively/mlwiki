# Shelf price-tag and nutrition-label extraction

*Family: [Long-tail domains](README.md) · 16 entries · maturity: moving-fast · researched 2026-12-02*

Finds price tags and nutrition panels in photos and reads out prices, barcodes, product names and nutrient values as structured data.

**Uses:** Crowd-sourced price tracking for Open Prices; Pull nutrient values from a nutrition table photo; Self-hosted price comparison from shelf photos

## State of play

Open Food Facts is the center of gravity: its Open Prices project runs a YOLO11x price-tag detector, a YOLOv8n price-tag classifier and, since early 2026, a LoRA of Qwen3-VL-8B that reads price, currency, barcode and product name from a cropped tag. For nutrition tables, OFF's older recipe is a YOLOv8n table detector plus a LayoutLMv3-large token classifier that needs an OCR pass, and the weights are non-commercial. People also experiment with fine-tuning Qwen2-VL on nutrition tables, and with PaddleOCR-based offline scanners. Barcodes are decoded by classic libraries (ZXing, ZBar) that remain more reliable than any detector. Small VLMs can read labels directly but have no shared tests, and the OFF team notes category prediction on tags is still the weakest field.

## What's still missing

Nutrition extraction still leans on OCR plus a non-commercial LayoutLM model; no open small VLM is validated end to end on nutrition panels; shelf-edge labels outside Europe are underrepresented in the data.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Barcode decoders (ZXing, ZBar) and YOLOv8 barcode detectors](#barcode-decoders-zxing-zbar-and-yolov8-barcode-detectors) | library | 0.1 GB | ≤16 GB | cpu, phone, browser, mcu | Apache-2.0 (ZXing), LGPL-2.1 (ZBar), AGPL-3.0 (YOLO detector) | active |
| [docTR and EasyOCR](#doctr-and-easyocr) | library | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [OFF ingredient-detection](#off-ingredient-detection) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | AGPL-3.0 | maintained |
| [OFF nutrition-extractor](#off-nutrition-extractor) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-SA-4.0 (non-commercial) | maintained |
| [OFF nutrition-table-yolo](#off-nutrition-table-yolo) | neural-model | 0.1 GB | ≤16 GB | cpu, phone | AGPL-3.0 | maintained |
| [OFF price-tag-classification](#off-price-tag-classification) | neural-model | 0.1 GB | ≤16 GB | cpu, phone | AGPL-3.0 | active |
| [OFF price-tag-detection](#off-price-tag-detection) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | AGPL-3.0 | active |
| [OFF price-tag-extractor](#off-price-tag-extractor) | neural-model | 6.5 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [PaddleOCR (PP-OCR) and PaddleOCR-VL](#paddleocr-pp-ocr-and-paddleocr-vl) | library | 0.5 GB | ≤16 GB | cpu, nvidia, npu | Apache-2.0 | active |
| [Qwen2-VL nutrition-table detectors](#qwen2-vl-nutrition-table-detectors) | neural-model | 6 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Qwen3-VL-2B / 4B and similar small VLMs for labels](#qwen3-vl-2b--4b-and-similar-small-vlms-for-labels) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (Qwen3-VL, SmolVLM2); LFM2-VL uses a custom licence | active |
| [Qwen3-VL-30B-A3B-Instruct (Q4_K_M)](#qwen3-vl-30b-a3b-instruct-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3-VL-32B-Instruct (Q4_K_M)](#qwen3-vl-32b-instruct-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Robotoff and Open Prices](#robotoff-and-open-prices) | tool-app | ? | ? | cpu, nvidia | AGPL-3.0 | active |
| [Tesseract](#tesseract) | library | 0.2 GB | ≤16 GB | cpu, mcu | Apache-2.0 | active |
| [Shelf product detectors (YOLOv8 retail)](#shelf-product-detectors-yolov8-retail) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | see card (Ultralytics AGPL-3.0 applies to the code) | stale |

## Entries

### Barcode decoders (ZXing, ZBar) and YOLOv8 barcode detectors

**library** · by zxing, mchehab, Piero2411 and others · classic decoders; YOLOv8s ~11M params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: Apache-2.0 (ZXing), LGPL-2.1 (ZBar), AGPL-3.0 (YOLO detector) · released 2011 · active

- **What it does:** Decode EAN/UPC and QR from images; a YOLOv8s model on the Hub (over 11k downloads) first locates barcodes in busy shelf photos.
- **Good at:** Reliable barcode reading without neural nets; detector helps on cluttered photos
- **Weak at:** Decoders need a reasonably sharp, upright code; detector licence is AGPL
- **What people say:** Users report ZXing failed to scan inverted codes (white on black) in an Android scanner, and a 3.3.1 release broke a Gradle build. Recent work adds experimental QR and Data Matrix compaction.
- **Links:** [Hugging Face](https://huggingface.co/Piero2411/YOLOV8s-Barcode-Detection) · [Repo](https://github.com/zxing/zxing) · [Home](https://github.com/mchehab/zbar)
- **Family** (as declared on Hugging Face): fine-tuned from [Ultralytics YOLO11 / YOLOv8 nano](../tiny-tinyml-on-device/tiny-object-detection-cpu-npu.md#ultralytics-yolo11--yolov8-nano)
- **Discussion:** [1](https://github.com/zxing/zxing/issues/194) · [2](https://github.com/zxing/zxing/issues/904) · [3](https://github.com/zxing/zxing/pull/1445)
- **Popularity:** 34,374 GitHub stars · 10 Hugging Face likes · 11,942 recent downloads · licence on record: agpl-3.0

### docTR and EasyOCR

**library** · by Mindee / JaidedAI · small detection plus recognition nets params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020 · active

- **What it does:** Python OCR libraries returning word boxes and text, usable as the OCR stage before LayoutLM-style models.
- **Good at:** Easy install; boxes in the format LayoutLM expects
- **Weak at:** Slower than PaddleOCR on CPU
- **What people say:** EasyOCR is described as a popular choice where Python and PyTorch are available, with docTR as the other common open option. One user who OCRed 1960s typed documents tried several engines including EasyOCR and PaddleOCR. A docTR contributor added whole-page rotation.
- **Links:** [Repo](https://github.com/mindee/doctr) · [Home](https://github.com/JaidedAI/EasyOCR)
- **Discussion:** [1](https://news.ycombinator.com/item?id=36572654) · [2](https://news.ycombinator.com/item?id=36575222) · [3](https://github.com/mindee/doctr/pull/488)
- **Popularity:** 6,447 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “End-to-End OCR is achieved in docTR using a two-stage approach: text detection (localizing words), then text recognition (identify all characters in the word).” [source](https://github.com/mindee/doctr)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38850040)

### OFF ingredient-detection

**neural-model** · by Open Food Facts · NER transformer params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: AGPL-3.0 · released 2024-09 · maintained

- **What it does:** Finds the ingredient list span in OCR text from a product photo; v1.1 treats 'organic' suffixes as part of the list.
- **Good at:** Handles multilingual packaging text
- **Weak at:** Needs OCR first
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/openfoodfacts/ingredient-detection)
- **Popularity:** 1 Hugging Face likes · 16 recent downloads · licence on record: agpl-3.0

### OFF nutrition-extractor

**neural-model** · by Open Food Facts (Nutrisight) · LayoutLMv3-large (~0.37B) params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2024-09 · maintained

- **What it does:** Token classifier that assigns nutrient values to OCR tokens from nutrition-table photos; needs image, tokens and 2D boxes from an OCR step (trained on Google Cloud Vision output). ONNX export included.
- **Good at:** Tabular nutrition panels
- **Weak at:** Needs a separate OCR stage; non-commercial; only for images where a table exists
- **What people say:** A newcomer asked how the model, the Robotoff API and OCR tie together, showing that the pipeline is not obvious to outsiders.
- **Links:** [Hugging Face](https://huggingface.co/openfoodfacts/nutrition-extractor)
- **Family** (as declared on Hugging Face): quantized from [microsoft/layoutlmv3-large](https://huggingface.co/microsoft/layoutlmv3-large)
- **Discussion:** [1](https://github.com/openfoodfacts/robotoff/issues/1517)
- **Popularity:** 26 Hugging Face likes · 210 recent downloads · licence on record: cc-by-nc-sa-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It allows to automatically extract nutrition values from images of nutrition tables.” “This model can extract nutrient values from photos of food packaging containing nutrition information.” [source](https://huggingface.co/openfoodfacts/nutrition-extractor)

### OFF nutrition-table-yolo

**neural-model** · by Open Food Facts · YOLOv8n params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: AGPL-3.0 · released 2024-07 · maintained

- **What it does:** Detects the nutrition table region on packaging at 640 px so it can be cropped for OCR.
- **Good at:** Small and fast
- **Weak at:** Only finds the box
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/openfoodfacts/nutrition-table-yolo)
- **Popularity:** 3 Hugging Face likes · licence on record: agpl-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This object detection model was trained on images from the Open Food Facts database to detect Nutri-score labels on food packaging.” [source](https://huggingface.co/openfoodfacts/nutrition-table-yolo)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This object detection model was trained on images from the Open Food Facts database to detect Nutri-score labels on food packaging.” [source](https://huggingface.co/openfoodfacts/nutrition-table-yolo)

### OFF price-tag-classification

**neural-model** · by Open Food Facts · YOLOv8n-cls params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: AGPL-3.0 · released 2026-03 · active

- **What it does:** Tiny image classifier that decides whether a crop is a usable price tag.
- **Good at:** Filters junk crops before extraction
- **Weak at:** Only a gate, not an extractor
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/openfoodfacts/price-tag-classification)
- **Popularity:** 8 recent downloads · licence on record: agpl-3.0

### OFF price-tag-detection

**neural-model** · by Open Food Facts · YOLO11x params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: AGPL-3.0 · released 2024-12 · active

- **What it does:** Detects individual price tags on shelf photos at 960 px; ONNX and TensorRT exports are provided.
- **Good at:** Crops tags so the extractor or volunteers can read them
- **Weak at:** Large YOLO model; AGPL; v2 (Feb 2026) retrained on more data
- **What people say:** The task began as an OFF issue asking the community to annotate shelf images in Label Studio so a detector could be trained.
- **Links:** [Hugging Face](https://huggingface.co/openfoodfacts/price-tag-detection)
- **Discussion:** [1](https://github.com/openfoodfacts/openfoodfacts-ai/issues/352)
- **Popularity:** 7 Hugging Face likes · 211 recent downloads · licence on record: agpl-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This object detection model was trained on images from the Open Prices database to detect price tags of products in shops.” [source](https://huggingface.co/openfoodfacts/price-tag-detection)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This object detection model was trained on images from the Open Prices database to detect price tags of products in shops.” [source](https://huggingface.co/openfoodfacts/price-tag-detection)

### OFF price-tag-extractor

**neural-model** · by Open Food Facts · LoRA on Qwen3-VL-8B (4-bit) params · needs about 6.5 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Vision-language LoRA that reads a price tag crop and returns tag type (product or category), product name, prices, currency, barcode and category. Training used the price-tag-extraction dataset from Open Prices.
- **Good at:** Strong on price and barcode reading in the team's benchmark; trained across many countries
- **Weak at:** Category field is the weakest; needs the base Qwen3-VL-8B loaded (about 6 GB at 4-bit); trained in about a day on one 4090 so retraining is accessible
- **What people say:** The team says it moved to a self-trained VLM after benchmarking a cloud model for reference; the Open Prices roadmap lists building its own receipt and price-tag models.
- **Links:** [Hugging Face](https://huggingface.co/openfoodfacts/price-tag-extractor) · [Home](https://github.com/openfoodfacts/openfoodfacts-ai/blob/develop/docs/reports/2025-12-price-tag-extraction.md)
- **Family** (as declared on Hugging Face): fine-tuned from [unsloth/Qwen3-VL-8B-Instruct-unsloth-bnb-4bit](https://huggingface.co/unsloth/Qwen3-VL-8B-Instruct-unsloth-bnb-4bit)
- **Discussion:** [1](https://github.com/openfoodfacts/open-prices/issues/541)
- **Popularity:** 278 GitHub stars · 1 Hugging Face likes · licence on record: apache-2.0

### PaddleOCR (PP-OCR) and PaddleOCR-VL

**library** · by PaddlePaddle · PP-OCR a few MB; PaddleOCR-VL 0.96B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: Apache-2.0 · released 2020-05 · active

- **What it does:** The most-used open OCR toolkit for packaging text; the PP-OCR line runs on CPU and PaddleOCR-VL is a 0.96B vision-language document model. Used in offline food-label scanner projects.
- **Good at:** Fast multilingual scene-text reading on CPU
- **Weak at:** Needs layout logic or a model on top to map text to nutrient fields
- **What people say:** Deployment users report that the prediction library is large and that CPU use rose without a speedup when served through PaddleHub. Community developers have built Claude Code skills on top of it for document parsing and text recognition.
- **Links:** [Hugging Face](https://huggingface.co/PaddlePaddle/PaddleOCR-VL) · [Repo](https://github.com/PaddlePaddle/PaddleOCR)
- **Family** (as declared on Hugging Face): fine-tuned from [baidu/ERNIE-4.5-0.3B-Paddle](https://huggingface.co/baidu/ERNIE-4.5-0.3B-Paddle); superseded by [PaddleOCR-VL-1.6](../documents-text/document-ocr-and-parsing-small-vlms.md#paddleocr-vl-16)
- **Discussion:** [1](https://github.com/PaddlePaddle/PaddleOCR/issues/2123) · [2](https://github.com/PaddlePaddle/PaddleOCR/pull/17690)
- **Popularity:** 93,646 GitHub stars · 1,575 Hugging Face likes · 41,190 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45607614)

### Qwen2-VL nutrition-table detectors

**neural-model** · by DanJZY and others · 7B (GPTQ-INT4 build available) params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-01 · maintained

- **What it does:** LoRA fine-tunes of Qwen2-VL-7B that output bounding boxes of nutrition tables, trained on the OFF nutrition-table-detection dataset; the author compared four fine-tune recipes.
- **Good at:** Shows VLMs can be taught box detection on this task
- **Weak at:** Full bf16 model is 15.5 GB; a YOLOv8n does the same job in 100 MB
- **Research note (no link, unverified):** Hobby-scale (single-digit downloads).
- **Links:** [Hugging Face](https://huggingface.co/DanJZY/qwen2vl-nutrition-table-detector)
- **Family** (as declared on Hugging Face): adapter on [Qwen/Qwen2-VL-7B-Instruct](https://huggingface.co/Qwen/Qwen2-VL-7B-Instruct)
- **Popularity:** 9 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “A fine-tuned Qwen2-VL-7B-Instruct model for detecting nutrition table bounding boxes in food packaging images.” [source](https://huggingface.co/DanJZY/qwen2vl-nutrition-table-detector)

### Qwen3-VL-2B / 4B and similar small VLMs for labels

**neural-model** · by Qwen, HuggingFace, Liquid · 2B to 4B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (Qwen3-VL, SmolVLM2); LFM2-VL uses a custom licence · released 2025-10 · active

- **What it does:** General small vision-language models that can read price tags and nutrition panels from a prompt; the OFF extractor shows a fine-tuned 8B VLM beats the base model on this task.
- **Good at:** No OCR plus parser stack; handles odd layouts
- **Weak at:** Hallucinated digits without fine-tuning; no shared test set
- **Research note (no link, unverified):** OFF's own work suggests fine-tuning is needed for reliable barcode and price reading.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct) · [Home](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct)
- **Family** (as declared on Hugging Face): others here built on it: [Zero-To-CAD-Qwen3-VL-2B](../long-tail-domains/text-to-cad.md#zero-to-cad-qwen3-vl-2b), [FireRed-OCR](../documents-text/document-ocr-and-parsing-small-vlms.md#firered-ocr), [InternVLA-A1-3B](../robotics-games-simulation/robot-vision-language-action-policies.md#internvla-a1-3b), [Qwen3-VL-Embedding (2B / 8B)](../retrieval-embeddings/multimodal-embeddings-text-image-audio.md#qwen3-vl-embedding-2b--8b), [Qwen3-VL-Reranker-2B](../retrieval-embeddings/rerankers.md#qwen3-vl-reranker-2b), [Qwen3-VL-2B NABirds LoRA (vision-language fine-tune)](../science-bio-medical/bird-photo-classification.md#qwen3-vl-2b-nabirds-lora-vision-language-fine-tune) and 2 more
- **Popularity:** 508 Hugging Face likes · 1,054,943 recent downloads · licence on record: apache-2.0

### Qwen3-VL-30B-A3B-Instruct (Q4_K_M)

**neural-model** · by Alibaba Qwen · 30B (3B active) params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** MoE vision-language model; 18.6 GB Q4_K_M file.
- **Good at:** Faster image understanding than the dense 32B.
- **Weak at:** Less accurate than the dense 32B on fine detail.
- **What people say:** One commenter reports very accurate bounding-box grounding from this model, noting that its coordinates come back normalised to a 0 to 1000 range rather than pixels. Another says that under llama.cpp, on their machine, it runs about 1.5 times faster than a comparable setup.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-VL-30B-A3B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-VL-30B-A3B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46130801) · [2](https://news.ycombinator.com/item?id=46008969)
- **Popularity:** 123 Hugging Face likes · 37,886 recent downloads · licence on record: apache-2.0

### Qwen3-VL-32B-Instruct (Q4_K_M)

**neural-model** · by Alibaba Qwen · 32B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Dense vision-language model; 19.8 GB Q4_K_M file (vision projector extra).
- **Good at:** Reading photos, labels, tables and documents; structured output.
- **Weak at:** Heavy for 32 GB once image tokens are added.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-VL-32B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-VL-32B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct)
- **Popularity:** 31 Hugging Face likes · 28,606 recent downloads · licence on record: apache-2.0

### Robotoff and Open Prices

**tool-app** · by Open Food Facts · memory need unknown · runs on cpu, nvidia · licence: AGPL-3.0 · released 2018-12 · active

- **What it does:** Robotoff is the prediction service that runs OFF's models; Open Prices is the open price database and web app that collects tag proofs and uses the detectors and extractor.
- **Good at:** Full open pipeline with public data dumps and annotation tools
- **Weak at:** Heavy stack; designed for OFF's own servers
- **What people say:** Active weekly issue traffic; recent work moved extraction to one price tag at a time and dropped batch extraction.
- **Links:** [Repo](https://github.com/openfoodfacts/open-prices) · [Home](https://github.com/openfoodfacts/robotoff)
- **Discussion:** [1](https://github.com/openfoodfacts/open-prices/issues/541)
- **Popularity:** 115 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/openfoodfacts/open-prices/pull/867) · [2](https://github.com/openfoodfacts/open-prices/issues/302)

### Tesseract

**library** · by tesseract-ocr · needs about 0.2 GB of memory (estimate) · runs on cpu, mcu · licence: Apache-2.0 · released 2014 · active

- **What it does:** Classic OCR engine still used in many price-tag and label hobby pipelines (often with OpenCV and PyZbar).
- **Good at:** Light, everywhere, easy to script
- **Weak at:** Poor on curved, shiny or low-resolution labels
- **What people say:** Practitioners call Tesseract solid for general OCR. Others find it hard to get started with and say it is weaker than commercial engines like ABBYY for mass use. Hobby projects pair it with OpenCV to read letters from detected regions.
- **Links:** [Repo](https://github.com/tesseract-ocr/tesseract)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9828789) · [2](https://news.ycombinator.com/item?id=9782832) · [3](https://news.ycombinator.com/item?id=9779753) · [4](https://news.ycombinator.com/item?id=9779194)
- **Popularity:** 77,771 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Tesseract 4 adds a new neural net (LSTM) based OCR engine which is focused on line recognition, but also still supports the legacy Tesseract OCR engine of Tesseract 3 which works by recognizing character patterns.” [source](https://github.com/tesseract-ocr/tesseract)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9813402)

### Shelf product detectors (YOLOv8 retail)

**neural-model** · by foduucom and others · YOLOv8 small params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: see card (Ultralytics AGPL-3.0 applies to the code) · released 2023-08 · stale

- **What it does:** Find products and empty slots on retail shelf photos; a base for share-of-shelf and stock checks.
- **Good at:** Quick detection of empty shelves
- **Weak at:** Two generic classes; does not read prices or products
- **Research note (no link, unverified):** The model card is promotional.
- **Links:** [Hugging Face](https://huggingface.co/foduucom/product-detection-in-shelf-yolov8)
- **Popularity:** 20 Hugging Face likes · 194 recent downloads

## Where to watch

- huggingface.co/openfoodfacts
- github.com/openfoodfacts/open-prices
- github.com/openfoodfacts/openfoodfacts-ai reports folder
- r/selfhosted and r/mealie (not searched)
