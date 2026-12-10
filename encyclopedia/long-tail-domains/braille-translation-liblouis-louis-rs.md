# Braille translation (liblouis, louis-rs)

*Family: [Long-tail domains](README.md) · 6 entries · maturity: mature · researched 2026-12-02*

Converts print text to braille (and back) using language-specific rule tables, including contracted grades, math and computer braille; a few newer models also decode braille from text or photos.

**Uses:** Screen readers and braille displays (liblouis is used by NVDA and Orca); Embossing documents for blind and low-vision readers; Back-translating braille to print for proofreading

## State of play

Rule tables are the standard method, and liblouis is the one engine nearly everyone uses. Its latest release (3.40.0, December) adds tables for Kyrgyz, Ukrainian, Spanish chess and math, Galician and Basque, and the release notes say liblouis is entering maintenance mode with a last regular release planned for November 2027; after that the Swiss Library for the Blind's Rust reimplementation louis-rs is meant to carry the same tables. louis-rs is in beta and passes nearly all the shared test assertions. A handful of small neural models exist on Hugging Face (ByT5 and Qwen fine-tunes), all trained on text translated by liblouis and still research prototypes. Optical braille recognition from photos (AngelinaReader) is a separate, older line of work.

## What's still missing

No learned model beats the rule tables for forward translation, and the learned back-translators are synthetic-data prototypes. The research did not open a source for BrailleBlaster or Duxbury, so their status is unchecked. Nemeth and other math codes have no neural option.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AngelinaReader](#angelinareader) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, phone | unknown (not stated on the repo page) | maintained |
| [braille-byt5-v3](#braille-byt5-v3) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [BrailleQwen-2B](#brailleqwen-2b) | neural-model | 6 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [liblouis](#liblouis) | library | 0.1 GB | ≤16 GB | cpu, phone, browser | LGPL-2.1 for the library, GPLv3+ for the command-line tools | maintained |
| [louis-rs](#louis-rs) | library | 0.1 GB | ≤16 GB | cpu | LGPL-2.1-or-later | active |
| [Vision-Braille-Qwen3-8B](#vision-braille-qwen3-8b) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | CC-BY-NC-SA-4.0 (non-commercial) | active |

## Entries

### AngelinaReader

**neural-model** · by community (Ilya Ovodov) · unknown params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, phone · licence: unknown (not stated on the repo page) · released unknown · maintained

- **What it does:** Optical braille recognition: a RetinaNet-style detector finds braille cells in photos or scans (including two-sided pages) and decodes them to text for Russian, English, German, Greek, Latvian, Uzbek and Polish. Has a web service and Android app.
- **Good at:** Reading braille from phone photos of pages, in several languages.
- **Weak at:** Needs photos taken roughly from above with light from the top; symbols that cannot be interpreted appear as a placeholder; the standalone model may lag the hosted one.
- **What people say:** Contributors have added Latvian and Greek letter sets, though Greek capitals (dot 456) are not recognised yet. Known problems include a math-style '=' being read as '(', and there is a request to move off GPU-only servers to a lighter detector.
- **Links:** [Repo](https://github.com/IlyaOvodov/AngelinaReader)
- **Discussion:** [1](https://github.com/IlyaOvodov/AngelinaReader/issues/45) · [2](https://github.com/IlyaOvodov/AngelinaReader/pull/44) · [3](https://github.com/IlyaOvodov/AngelinaReader/issues/26) · [4](https://github.com/IlyaOvodov/AngelinaReader/issues/31) · [5](https://github.com/IlyaOvodov/AngelinaReader/pull/43)
- **Popularity:** 94 GitHub stars
- **Discussions that name it:** [1](https://github.com/IlyaOvodov/AngelinaReader/issues/37)

### braille-byt5-v3

**neural-model** · by community (prasanthmj) · 0.3B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2026 · maintained

- **What it does:** ByT5-small fine-tune that translates Grade 2 (contracted) English Unicode braille into English text. Trained on a small set of synthetic sentences made with liblouis from public-domain books.
- **Good at:** A tiny learned back-translator that handles contractions in context.
- **Weak at:** English UEB Grade 2 only, no Nemeth math; long inputs truncate; number indicators sometimes decode to wrong digits; needs bf16 or fp32 because fp16 overflows.
- **Research note (no link, unverified):** The model card lists its own limitations frankly.
- **Links:** [Hugging Face](https://huggingface.co/prasanthmj/braille-byt5-v3)
- **Family** (as declared on Hugging Face): fine-tuned from [google/byt5-small](https://huggingface.co/google/byt5-small)
- **Popularity:** 24 recent downloads · licence on record: mit
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Important: ByT5 requires bf16 or fp32 precision. fp16 causes numerical overflow in attention softmax on long byte sequences.” [source](https://huggingface.co/prasanthmj/braille-byt5-v3)

### BrailleQwen-2B

**neural-model** · by AI4Bharat · 3B (listed; name says 2B) params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026 · active

- **What it does:** Fine-tune of Qwen3.5-2B that reads a photo of English braille (UEB Grade 1 and 2) and outputs the decoded text. Trained only on synthetic images rendered from liblouis translations.
- **Good at:** Photo to text in one model instead of dot detection plus a table lookup.
- **Weak at:** Never saw real photos; struggles with close-ups, dense multi-line pages, rotation or mirroring; may guess a plausible word instead of flagging an unreadable cell; no confidence score.
- **Research note (no link, unverified):** The card warns its own benchmark numbers are probably optimistic and says not to use it for safety-critical work without a human check.
- **Links:** [Hugging Face](https://huggingface.co/ai4bharat/BrailleQwen-2B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.5-2B (general VLM for document QA)](../documents-text/document-question-answering-legacy.md#qwen35-2b-general-vlm-for-document-qa)
- **Popularity:** 2 Hugging Face likes · 213 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “BrailleQwen-2B reads a photograph of embossed or printed Braille and writes out the English text it encodes.” [source](https://huggingface.co/ai4bharat/BrailleQwen-2B)

### liblouis

**library** · by community (liblouis project) · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: LGPL-2.1 for the library, GPLv3+ for the command-line tools · released 2012 · maintained

- **What it does:** C braille translator and back-translator driven by table files: contracted and uncontracted braille, computer braille, hyphenation, and Nemeth and Marburg math. Python bindings are in the repo; builds also exist for Emscripten.
- **Good at:** Covering a very large number of languages and codes; the engine behind NVDA, Orca and many embossing workflows.
- **Weak at:** Back-translation is the weak side: open issues include wrong back-translation of number signs, German contracted tables, and symbols turning into control characters. Several memory-safety reports are open. The project is entering maintenance mode.
- **What people say:** The issue tracker shows table authors reporting UEB gaps, back-translation bugs and heap-overflow findings, and a maintainer survey about removing deprecated features.
- **Links:** [Repo](https://github.com/liblouis/liblouis)
- **Discussion:** [1](https://github.com/liblouis/liblouis/issues) · [2](https://github.com/liblouis/liblouis/releases)
- **Popularity:** 359 GitHub stars · licence on record: LGPL-2.1
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=20057567) · [2](https://github.com/liblouis/liblouis/pull/1658)

### louis-rs

**library** · by Swiss Library for the Blind, Visually Impaired and Print Disabled · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: LGPL-2.1-or-later · released 2021 · active

- **What it does:** Clean-room Rust reimplementation of liblouis that reads the same tables and runs the same test suite, with a command-line tool that can trace which rule produced each braille cell. Python and C bindings exist.
- **Good at:** Memory-safe replacement path; rule tracing; table metadata queries.
- **Weak at:** Beta: about 0.1 percent of liblouis's passing assertions still fail, some behaviour deliberately differs, and it needs a Rust toolchain and liblouis table files.
- **What people say:** Users who want to embed louis-rs in MIT-licensed Rust projects say its GPLv3 license is a barrier, because static linking would pull the whole binary under GPLv3. Work has also gone into midnum and begnum/endnum handling, and table placement in the liblouis repo has been raised as a question.
- **Links:** [Repo](https://github.com/liblouis/louis-rs)
- **Discussion:** [1](https://github.com/liblouis/louis-rs/issues/14) · [2](https://github.com/liblouis/louis-rs/pull/9) · [3](https://github.com/liblouis/louis-rs/issues/61) · [4](https://github.com/liblouis/louis-rs/issues/4)
- **Popularity:** 10 GitHub stars · licence on record: LGPL-2.1

### Vision-Braille-Qwen3-8B

**neural-model** · by community (Violet-yo / VisionBraille project) · 8B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2026 · active

- **What it does:** Full fine-tune of Qwen3-8B that translates Chinese braille into written Chinese. Community GGUF quantisations exist, which is what makes it fit in about 6 GB.
- **Good at:** Chinese braille to text, a case rule tables handle poorly.
- **Weak at:** The card calls it a research prototype, not a deployable assistive tool: trained on synthetic braille, it drops quality on human-written or OCR-recovered braille and can fall into repetition loops.
- **Research note (no link, unverified):** Quantised GGUF builds have the most downloads among braille models on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/Violet-yo/Vision-Braille-Qwen3-8B) · [Repo](https://github.com/AlanYWu/VisionBraille)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-8B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#qwen3-8b)
- **Popularity:** 24 recent downloads · licence on record: cc-by-nc-sa-4.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “This is a research prototype, not a deployable assistive tool.” [source](https://huggingface.co/Violet-yo/Vision-Braille-Qwen3-8B)

## Where to watch

- liblouis and liblouis/louis-rs on GitHub
- NVDA and Orca release notes (table updates)
- Swiss Library for the Blind (SBS) engineering posts
- ByT5 and Qwen braille fine-tunes appearing on Hugging Face
