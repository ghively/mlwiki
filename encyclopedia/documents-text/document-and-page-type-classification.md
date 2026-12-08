# Document and page-type classification

*Family: [Documents & text](README.md) · 8 entries · maturity: mature · researched 2026-12-02*

Labels a page or figure by type (invoice, letter, form, memo; or bar chart, logo, signature) from its image or text.

**Uses:** Routing scanned mail to the right extraction pipeline; Filtering figures before chart extraction; Splitting a mixed batch of PDFs; Choosing the right OCR or parser per page

## State of play

RVL-CDIP (16 document classes) remains the classic benchmark and DiT and Donut checkpoints fine-tuned on it are the usual downloads. For figures inside documents, Docling's EfficientNet-based DocumentFigureClassifier now has 26 classes including chart types, logos, signatures and barcodes. Practical pipelines often skip image classifiers and use OCR text with TF-IDF and a linear model, or a small VLM with a prompt. RVL-CDIP classes are old US tobacco-litigation documents, so real business documents usually need custom fine-tuning.

## What's still missing

No open model covers modern business document types (contracts, utility bills, bank statements, IDs) out of the box; people fine-tune on private data.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [adaptive-classifier document-type](#adaptive-classifier-document-type) | neural-model | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [chart-recognizer](#chart-recognizer) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [DiT-base fine-tuned on RVL-CDIP](#dit-base-fine-tuned-on-rvl-cdip) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [DiT-large fine-tuned on RVL-CDIP](#dit-large-fine-tuned-on-rvl-cdip) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [DocumentFigureClassifier-v2.5 (Docling)](#documentfigureclassifier-v25-docling) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [OCR text + TF-IDF + linear classifier](#ocr-text--tf-idf--linear-classifier) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, browser | BSD (scikit-learn) | maintained |
| [DocumentFigureClassifier (v2.0)](#documentfigureclassifier-v20) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple | MIT | superseded |
| [Donut fine-tuned on RVL-CDIP](#donut-fine-tuned-on-rvl-cdip) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### adaptive-classifier document-type

**neural-model** · by adaptive-classifier project · 0.9M params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** Tiny text-classification head that guesses a document type from its text and can keep learning from new examples.
- **Good at:** Runs anywhere and adapts online to new labels.
- **Weak at:** Text only; very small training set behind it.
- **Research note (no link, unverified):** Low usage so far.
- **Links:** [Hugging Face](https://huggingface.co/adaptive-classifier/document-type)
- **Popularity:** 2 Hugging Face likes · 405 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This model is an instance of an adaptive-classifier that allows for continuous learning and dynamic class addition.” [source](https://huggingface.co/adaptive-classifier/document-type)

### chart-recognizer

**neural-model** · by Stephan Akkerman · 4M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-04 · maintained

- **What it does:** Small image classifier that tells chart types apart from other images.
- **Good at:** Quick filter in front of chart-to-table extraction.
- **Weak at:** Limited classes; narrow training data.
- **Research note (no link, unverified):** Few downloads and no discussions; the Docling classifier covers similar ground.
- **Links:** [Hugging Face](https://huggingface.co/StephanAkkerman/chart-recognizer)
- **Family** (as declared on Hugging Face): fine-tuned from [timm/efficientnet_b0.ra_in1k](https://huggingface.co/timm/efficientnet_b0.ra_in1k)
- **Popularity:** 10 Hugging Face likes · 562 recent downloads · licence on record: mit

### DiT-base fine-tuned on RVL-CDIP

**neural-model** · by Microsoft · 86M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-03 · maintained

- **What it does:** Document Image Transformer, a BEiT-style self-supervised model pretrained on millions of document images, fine-tuned to classify the 16 RVL-CDIP page types.
- **Good at:** Image-only classification with no OCR; a standard starting point for fine-tuning to your own document types.
- **Weak at:** RVL-CDIP categories are dated and US-centred; large variant is heavier.
- **Research note (no link, unverified):** Its Hub page shows tens of thousands of monthly downloads and many community fine-tunes for custom classes.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/dit-base-finetuned-rvlcdip) · [Repo](https://github.com/microsoft/unilm)
- **Popularity:** 22,254 GitHub stars · 43 Hugging Face likes · 61,108 recent downloads · licence on record: mit

### DiT-large fine-tuned on RVL-CDIP

**neural-model** · by Microsoft · 304M params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-03 · maintained

- **What it does:** Large DiT variant fine-tuned on RVL-CDIP page types.
- **Good at:** Higher capacity than the base model for fine-grained page types.
- **Weak at:** Slower; fewer downloads suggests most people choose the base model.
- **Research note (no link, unverified):** Little separate discussion.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/dit-large-finetuned-rvlcdip) · [Repo](https://github.com/microsoft/unilm)
- **Popularity:** 22,254 GitHub stars · 10 Hugging Face likes · 775 recent downloads · licence on record: mit

### DocumentFigureClassifier-v2.5 (Docling)

**neural-model** · by Docling project (IBM Research) · 4M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2026-03 · active

- **What it does:** EfficientNet-B0 classifier for figures in documents with 26 classes including logo, photograph, icon, table, bar/pie/line chart, signature, QR code, bar code and chemistry structure.
- **Good at:** Tiny and fast; lets Docling decide which figures deserve chart extraction or captioning; ONNX available.
- **Weak at:** Macro F1 on the card shows rarer classes are still weak; trained on a subset of FinePDFs.
- **Research note (no link, unverified):** Downloaded about 100,000 times in a month because Docling fetches it automatically; the card shows clear gains over v2.0.
- **Links:** [Hugging Face](https://huggingface.co/docling-project/DocumentFigureClassifier-v2.5) · [Repo](https://github.com/docling-project/docling-ibm-models)
- **Family** (as declared on Hugging Face): quantized from [google/efficientnet-b0](https://huggingface.co/google/efficientnet-b0)
- **Popularity:** 223 GitHub stars · 5 Hugging Face likes · 99,242 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/docling-project/docling-ibm-models/issues/61)

### OCR text + TF-IDF + linear classifier

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: BSD (scikit-learn) · released classic · maintained

- **What it does:** OCR the page, turn the text into TF-IDF features and train logistic regression or a linear SVM; add simple layout features if needed.
- **Good at:** Strong, cheap baseline for text-heavy business documents; trains in seconds on a few hundred labelled pages.
- **Weak at:** Cannot distinguish pages that differ only in layout, or pages with poor OCR.
- **What people say:** One practitioner found TF-IDF with Naive Bayes fast to train but less accurate than word-vector CNN models on a large many-class text task. The comparison concerns text classification in general rather than OCR page classification specifically.
- **Links:** [Home](https://github.com/microsoft/unilm)
- **Discussion:** [1](https://news.ycombinator.com/item?id=16501760)
- **Popularity:** 22,254 GitHub stars · licence on record: MIT

### DocumentFigureClassifier (v2.0)

**neural-model** · by Docling project (IBM Research) · 4M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-01 · superseded

- **What it does:** Previous version of the Docling figure classifier.
- **Good at:** Same lightweight design.
- **Weak at:** Lower accuracy than v2.5 per the newer card.
- **Research note (no link, unverified):** Older Docling installs still pull this version.
- **Links:** [Hugging Face](https://huggingface.co/ds4sd/DocumentFigureClassifier)
- **Family** (as declared on Hugging Face): fine-tuned from [google/efficientnet-b0](https://huggingface.co/google/efficientnet-b0)
- **Popularity:** 21 Hugging Face likes · 7,273 recent downloads · licence on record: mit

### Donut fine-tuned on RVL-CDIP

**neural-model** · by NAVER CLOVA · about 0.2B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-07 · stale

- **What it does:** OCR-free encoder-decoder that reads the page image and generates the class name; also the base model for Donut document parsing.
- **Good at:** Single model that can be reused for classification and key-information extraction.
- **Weak at:** Slower than an image classifier; superseded by newer VLM-based approaches.
- **Research note (no link, unverified):** Common tutorial example for OCR-free document understanding.
- **Links:** [Hugging Face](https://huggingface.co/naver-clova-ix/donut-base-finetuned-rvlcdip)
- **Popularity:** 22 Hugging Face likes · 14,131 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Donut consists of a vision encoder (Swin Transformer) and a text decoder (BART).” [source](https://huggingface.co/naver-clova-ix/donut-base-finetuned-rvlcdip)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is fine-tuned on RVL-CDIP, a document image classification dataset.” [source](https://huggingface.co/naver-clova-ix/donut-base-finetuned-rvlcdip)

## Where to watch

- docling-project on the Hub
- microsoft/unilm (DiT, LayoutLM family)
- Hugging Face tag: document-image-classification
