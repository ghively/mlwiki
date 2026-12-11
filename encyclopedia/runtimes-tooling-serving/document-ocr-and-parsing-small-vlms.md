# Document OCR and parsing (small VLMs)

*Family: [Runtimes, tooling & serving](README.md) · 1 entries · maturity: ? · researched 2026-12-10*

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [TeleOCR](#teleocr) | neural-model | 3.4 GB | ≤16 GB | nvidia | Apache-2.0 | active |

## Entries

### TeleOCR

**neural-model** · by TeleAI (published on Hugging Face as ldov) · about 1B params · needs about 3.4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released unknown · active

- **What it does:** Document parsing model that turns page images into text and structure. The model card says it is built for both digital pages and photographs of pages taken with a camera.
- **Good at:** Designed for both born-digital and camera-captured document pages, according to the model card.
- **Weak at:** Loads with custom model code (trust_remote_code). The comparisons with other parsers on the model card are the authors' own and were not checked here. Very few downloads so far.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/ldov/TeleOCR) · [Paper](https://arxiv.org/abs/2608.12898)
