# AI-text ("slop") detection

*Family: [Documents & text](README.md) · 21 entries · maturity: unsolved · researched 2026-12-02*

Estimates whether text was written or heavily edited by an LLM, or flags phrases and patterns typical of LLM prose (slop).

**Uses:** checking essays, reviews and submissions; filtering feeds and scraped training data; linting your own LLM output for stock phrases; choosing and tuning sampling to avoid slop; research on how model writing differs from human writing

## State of play

Open detectors now come in three flavours: fine-tuned encoder classifiers (Desklib DeBERTa, RoBERTa and ModernBERT ones), zero-shot statistics from model likelihoods (Binoculars, Fast-DetectGPT, GLTR) and, new in 2026, models that score how much of a text was LLM-edited (Pangram EditLens, voi-slop-detect) or underline stock phrases word by word (Redpen). Pangram's research weights are open but non-commercial, and several detectors from the community are also non-commercial. Practitioners are split: some call detectors useful as a first pass, others report false positives, and a 2024 HN comment argues OpenAI abandoned its own detector because the problem looks unsolvable. Slop tooling for writers and model builders (slop-forensics, the antislop sampler, rule lists) takes the opposite view and treats slop as repeatable lexical patterns. Paraphrasing, human editing and non-native writing remain the standard ways detectors fail.

## What's still missing

No open, permissively licensed detector that holds up against paraphrasing and light human editing; the strongest open weights (EditLens, mesmer) are non-commercial. False positives on non-native English writers remain the key unsolved risk. Reddit threads could not be read in this run.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Desklib ai-text-detector-v1.01](#desklib-ai-text-detector-v101) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [DetectorScope](#detectorscope) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | Gemma terms for the model; Apache-2.0 for the code | active |
| [distil-ai-slop-detector (Gemma 3 270M)](#distil-ai-slop-detector-gemma-3-270m) | neural-model | 0.3 GB | ≤16 GB | browser, cpu, phone | Gemma terms (model); Apache-2.0 (extension repo) | maintained |
| [Fast-DetectGPT](#fast-detectgpt) | classical-method | 6 GB | ≤16 GB | nvidia, apple, cpu | MIT | maintained |
| [followsci bert-ai-text-detector](#followsci-bert-ai-text-detector) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [mesmer-ai-detector (4B and 9B)](#mesmer-ai-detector-4b-and-9b) | neural-model | 5 GB | ≤16 GB | nvidia, apple | CC-BY-NC-SA-4.0 (non-commercial) | active |
| [ModernBERT and tropa-mini community detectors](#modernbert-and-tropa-mini-community-detectors) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Pangram EditLens (roberta-large and Llama-3.2-3B)](#pangram-editlens-roberta-large-and-llama-32-3b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-SA-4.0 (non-commercial) and gated (auto-approval) | active |
| [Pattern and dictionary slop linters (FeedHive, SLOP_Detector)](#pattern-and-dictionary-slop-linters-feedhive-slop_detector) | classical-method | 10 MB | ≤16 GB | cpu, browser | MIT and Apache-2.0 | active |
| [RADAR-Vicuna-7B](#radar-vicuna-7b) | neural-model | 8 GB | ≤16 GB | nvidia, apple | not declared on the Hub; code Apache-2.0 | maintained |
| [Redpen Slop 11M](#redpen-slop-11m) | neural-model | 50 MB | ≤16 GB | cpu, browser, phone | CC-BY-NC-4.0 (non-commercial) | active |
| [slop-forensics and antislop-sampler](#slop-forensics-and-antislop-sampler) | tool-app | 0.1 GB | ≤16 GB | cpu, nvidia, apple | MIT (slop-forensics); Apache-2.0 (antislop-sampler) | maintained |
| [SlopTotal](#sloptotal) | tool-app | 9 GB | ≤16 GB | cpu, apple | MIT | active |
| [SuperAnnotate ai-detector](#superannotate-ai-detector) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | custom (listed as other on the Hub) | maintained |
| [TMR (Target Mining RoBERTa) detector](#tmr-target-mining-roberta-detector) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | active |
| [voi-slop-detect-380M (and 4B sibling)](#voi-slop-detect-380m-and-4b-sibling) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Binoculars](#binoculars) | classical-method | 9 GB | ≤16 GB | nvidia, apple | BSD-3-Clause | stale |
| [DetectGPT](#detectgpt) | classical-method | 6 GB | ≤16 GB | nvidia, cpu | MIT | superseded |
| [GLTR (Giant Language Model Test Room)](#gltr-giant-language-model-test-room) | classical-method | 0.6 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [Hello-SimpleAI chatgpt-detector-roberta (English and Chinese)](#hello-simpleai-chatgpt-detector-roberta-english-and-chinese) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | not declared on the Hub | superseded |
| [roberta-base-openai-detector (and large)](#roberta-base-openai-detector-and-large) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | superseded |

## Entries

### Desklib ai-text-detector-v1.01

**neural-model** · by Desklib · 0.43B (DeBERTa-v3-large) params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-02 · maintained

- **What it does:** DeBERTa-v3-large classifier giving a probability that a passage is AI-generated; an academic-text variant and community ONNX ports exist.
- **Good at:** One of the most downloaded permissively licensed detectors; easy to run locally.
- **Weak at:** Fixed to the generators and styles in its training data; can flag formal human writing.
- **What people say:** Over a hundred thousand downloads, so widely used as a stock local detector; detector skepticism threads on HN apply to it as much as to any classifier.
- **Links:** [Hugging Face](https://huggingface.co/desklib/ai-text-detector-v1.01) · [Repo](https://github.com/desklib/ai-text-detector)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/deberta-v3-large](https://huggingface.co/microsoft/deberta-v3-large)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48308457)
- **Popularity:** 53 GitHub stars · 51 Hugging Face likes · 110,141 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “This model is a fine-tuned version of microsoft/deberta-v3-large, leveraging a transformer-based architecture to achieve high accuracy.” “The model is built upon a fine-tuned microsoft/deberta-v3-large transformer architecture.” [source](https://huggingface.co/desklib/ai-text-detector-v1.01)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This AI-generated text detection model, developed by Desklib, is designed to classify English text as either human-written or AI-generated.” [source](https://huggingface.co/desklib/ai-text-detector-v1.01)

### DetectorScope

**neural-model** · by Google DeepMind and collaborators (Liam Dugan) · 0.3B head over Gemma-2-2B features params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Gemma terms for the model; Apache-2.0 for the code · released 2026-10 · active

- **What it does:** Detector whose every decision is a sum of named features from sparse autoencoders on Gemma-2-2B, so it can show which properties and which text spans drove an AI verdict.
- **Good at:** Explainability: hover to see the AI-sounding phrases.
- **Weak at:** Needs Gemma-2-2B features at inference; trained on a COLING shared-task dataset.
- **Research note (no link, unverified):** Has a public demo Space; very new.
- **Links:** [Hugging Face](https://huggingface.co/liamdugan/detector-scope) · [Repo](https://github.com/google-deepmind/detectorscope)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-2-2b](https://huggingface.co/google/gemma-2-2b)
- **Popularity:** 505 GitHub stars · 5 Hugging Face likes · 2,930 recent downloads · licence on record: gemma

### distil-ai-slop-detector (Gemma 3 270M)

**neural-model** · by Distil Labs · 270M params · needs about 0.3 GB of memory (estimate) · runs on browser, cpu, phone · licence: Gemma terms (model); Apache-2.0 (extension repo) · released 2026-02 · maintained

- **What it does:** Gemma 3 270M fine-tuned from a large teacher's labels to say whether text is AI-generated, shipped as a Chrome extension running the quantised model in the browser through Wllama.
- **Good at:** Zero-install, private, in-browser check of pasted text.
- **Weak at:** Quantised build loses accuracy per the authors; trained on teacher-labelled synthetic data so it mirrors the teacher's biases.
- **Research note (no link, unverified):** Presented as a demo of distilling large-model labels into a tiny local model; no independent test read.
- **Links:** [Hugging Face](https://huggingface.co/distil-labs/distil-ai-slop-detector-gemma) · [Repo](https://github.com/distil-labs/distil-ai-slop-detector)
- **Family** (as declared on Hugging Face): fine-tuned from [Gemma 3 1B (instruction-tuned)](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#gemma-3-1b-instruction-tuned)
- **Popularity:** 97 GitHub stars · 12 Hugging Face likes · 157 recent downloads · licence on record: gemma

### Fast-DetectGPT

**classical-method** · by Guangsheng Bao et al. · scoring LM of your choice (GPT-Neo 2.7B class and up) params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2023-07 · maintained

- **What it does:** Zero-shot detector based on conditional probability curvature that replaces DetectGPT's slow perturbations with a single sampling step; sister project Glimpse adapts it to proprietary model outputs.
- **Good at:** Training-free and much faster than DetectGPT; works with any open scoring model.
- **Weak at:** Quality depends on the scoring model and the text length; poor on short or paraphrased text.
- **What people say:** Users report weak results on Chinese text, with AUC near 0.5 in one run using gpt-neo-2.7B and poor detection with gpt2. Others ask how to score a single text instead of a JSON file, what GPU is needed, and hit CUDA device-side assert errors on RunPod.
- **Links:** [Repo](https://github.com/baoguangsheng/fast-detect-gpt)
- **Discussion:** [1](https://github.com/baoguangsheng/fast-detect-gpt/issues/24) · [2](https://github.com/baoguangsheng/fast-detect-gpt/issues/23) · [3](https://github.com/baoguangsheng/fast-detect-gpt/issues/8) · [4](https://github.com/baoguangsheng/fast-detect-gpt/issues/13) · [5](https://github.com/baoguangsheng/fast-detect-gpt/issues/15)
- **Popularity:** 445 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/baoguangsheng/fast-detect-gpt/issues/30)

### followsci bert-ai-text-detector

**neural-model** · by followsci (community) · 109M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-11 · maintained

- **What it does:** BERT-base fine-tune for AI-text detection.
- **Good at:** Small and MIT-licensed.
- **Weak at:** No stated coverage of recent models.
- **Research note (no link, unverified):** Low usage; one of many community detectors.
- **Links:** [Hugging Face](https://huggingface.co/followsci/bert-ai-text-detector)
- **Family** (as declared on Hugging Face): fine-tuned from [BERT (base uncased/cased, large, multilingual)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#bert-base-uncasedcased-large-multilingual)
- **Popularity:** 7 Hugging Face likes · 1,035 recent downloads · licence on record: mit
- **When not to use it, from the project's page** (picked by a model, not rewritten): “False Positives: Approximately 0.82% false positive rate means some human-written text may be flagged as AI-generated.” [source](https://huggingface.co/followsci/bert-ai-text-detector)

### mesmer-ai-detector (4B and 9B)

**neural-model** · by mesmertech · 4.2B and 9B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2026-11 · active

- **What it does:** LLM-based AI-text classifiers released with an MLX 8-bit build; the author describes them as Pangram-like and trained cheaply with Claude hill-climbing the training.
- **Good at:** Larger decoder backbones may generalise better than small encoders.
- **Weak at:** Non-commercial; author says it was published partly to check it had not trained on the benchmark, so independent validation is missing.
- **What people say:** Introduced on Hacker News in 2026-11 as a cheap Pangram-like detector; no independent review read.
- **Links:** [Hugging Face](https://huggingface.co/mesmertech/mesmer-ai-detector-4b)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-4B-Base](https://huggingface.co/Qwen/Qwen3.5-4B-Base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50708142)
- **Popularity:** 4 Hugging Face likes · 253 recent downloads · licence on record: cc-by-nc-sa-4.0

### ModernBERT and tropa-mini community detectors

**neural-model** · by rasbt, wasitaigeneratedcom and others · 0.15B (ModernBERT-base) to 0.43B params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** Recent fine-tuned detectors: Sebastian Raschka's ModernBERT classifier trained on a 50k human-versus-AI set with 8,192-token context, and tropa-mini (DeBERTa-large class).
- **Good at:** Long-context permissive options with example code; tropa-mini sees tens of thousands of downloads.
- **Weak at:** Public training sets, so they inherit dataset artefacts; no robustness testing.
- **Research note (no link, unverified):** No practitioner thread read.
- **Links:** [Hugging Face](https://huggingface.co/rasbt/ai-text-detector-modernbert)
- **Family** (as declared on Hugging Face): fine-tuned from [ModernBERT (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#modernbert-base-large)
- **Popularity:** 1,742 recent downloads · licence on record: apache-2.0

### Pangram EditLens (roberta-large and Llama-3.2-3B)

**neural-model** · by Pangram Labs · 0.36B and 3B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-SA-4.0 (non-commercial) and gated (auto-approval) · released 2026-03 · active

- **What it does:** Open research checkpoints that rate how much of a text was written by a person versus edited or generated by an LLM, from the company behind the hosted Pangram detector.
- **Good at:** Distinguishes mixed human and AI-edited text rather than a yes or no; closest open weights to a commercial detector.
- **Weak at:** Non-commercial licence and gated access; research release rather than the production model.
- **What people say:** HN commenters rate Pangram's hosted detector as very good though not perfect, while another reported it labelling a text '100 percent human' that others disputed. A hobbyist built a self-hosted LinkedIn feed flagger on Pangram's open RoBERTa and called the false positives acceptable at zero cost.
- **Links:** [Hugging Face](https://huggingface.co/pangram/editlens_roberta-large)
- **Family** (as declared on Hugging Face): adapter on [FacebookAI/roberta-large](https://huggingface.co/FacebookAI/roberta-large)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50384922) · [2](https://news.ycombinator.com/item?id=49858679) · [3](https://news.ycombinator.com/item?id=50722096)
- **Popularity:** 44 Hugging Face likes · licence on record: cc-by-nc-sa-4.0

### Pattern and dictionary slop linters (FeedHive, SLOP_Detector)

**classical-method** · by community · needs about 10 MB of memory (estimate) · runs on cpu, browser · licence: MIT and Apache-2.0 · released 2026-04 · active

- **What it does:** Rule lists of stock phrases (for example 120 patterns for AI prose) with agent-skill wrappers, plus dictionary-based analysers for ShareGPT-style datasets.
- **Good at:** Instant, transparent checks; good for cleaning datasets or editing drafts.
- **Weak at:** Easy to evade and prone to false flags on human writing that shares the phrases.
- **What people say:** Posted on HN as a Show HN with 120 patterns; no deeper discussion read.
- **Links:** [Repo](https://github.com/FeedHive/ai-slop-detector) · [Home](https://github.com/SicariusSicariiStuff/SLOP_Detector)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50058453)
- **Popularity:** 115 GitHub stars · licence on record: MIT

### RADAR-Vicuna-7B

**neural-model** · by IBM and TrustSafeAI · 7B params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: not declared on the Hub; code Apache-2.0 · released 2023-06 · maintained

- **What it does:** Detector trained adversarially against a paraphraser so it keeps working on paraphrased AI text.
- **Good at:** Designed around paraphrase attacks.
- **Weak at:** Large for a classifier; 2023 generators.
- **What people say:** One GitHub user asking about practical use reports that short texts tend to get flagged as AI-written, and wants to know the minimum length needed for a credible probability, as commercial tools like GPTZero set a word minimum. They also ask how emoticons or other symbols affect the results.
- **Links:** [Hugging Face](https://huggingface.co/TrustSafeAI/RADAR-Vicuna-7B) · [Repo](https://github.com/IBM/RADAR)
- **Discussion:** [1](https://github.com/IBM/RADAR/issues/3)
- **Popularity:** 78 GitHub stars · 13 Hugging Face likes · 22,197 recent downloads · licence on record: Apache-2.0

### Redpen Slop 11M

**neural-model** · by dempfi · 11M params · needs about 50 MB of memory (estimate) · runs on cpu, browser, phone · licence: CC-BY-NC-4.0 (non-commercial) · released 2026-11 · active

- **What it does:** Token classifier that underlines LLM fiction clichés (stock reaction beats, voice beats, stock faces) word by word, intended to sit behind a generator and trigger a regenerate.
- **Good at:** Tiny and very fast at roughly thousands of sentences per second on a laptop CPU; catches patterns that word ban-lists miss.
- **Weak at:** Roleplay and fiction style only, 128-token sentences, non-commercial licence.
- **Research note (no link, unverified):** Author notes banning words does not work because models swap in synonyms, which is why a learned pattern detector was trained; very new.
- **Links:** [Hugging Face](https://huggingface.co/dempfi/redpen-slop-11m)
- **Family** (as declared on Hugging Face): quantized from [google/bert_uncased_L-4_H-256_A-4](https://huggingface.co/google/bert_uncased_L-4_H-256_A-4)
- **Popularity:** 13 Hugging Face likes · 736 recent downloads · licence on record: cc-by-nc-4.0

### slop-forensics and antislop-sampler

**tool-app** · by Sam Paech · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (slop-forensics); Apache-2.0 (antislop-sampler) · released 2024-09 · maintained

- **What it does:** Toolkit that profiles over-represented words and phrases in LLM outputs, builds slop lists and clusters models by slop profile; the sampler backtracks to avoid banned phrases while generating.
- **Good at:** Treats slop as lexical patterns you can measure and suppress at decode time.
- **Weak at:** Lists go stale as models change; phrase-level only.
- **What people say:** The author promotes the sampler across HN AI-writing threads and cites a 2025 paper on deslopping outputs; users of the idea include model fine-tuners.
- **Links:** [Repo](https://github.com/sam-paech/slop-forensics) · [Home](https://github.com/sam-paech/antislop-sampler)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46403634) · [2](https://news.ycombinator.com/item?id=42891476)
- **Popularity:** 373 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/sam-paech/slop-forensics/issues/3) · [2](https://github.com/sam-paech/slop-forensics/issues/1)

### SlopTotal

**tool-app** · by pablocaeg · 23 detectors (neural, statistical and heuristic), about 9 GB of models params · needs about 9 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2026-10 · active

- **What it does:** Self-hosted Docker app that runs many open detectors in parallel and combines their votes into one calibrated verdict with per-engine breakdown; accepts text, PDF, Word and URLs.
- **Good at:** Shows disagreement between detectors instead of one opaque score; fully local.
- **Weak at:** Large first download; ensemble quality is only as good as its parts.
- **What people say:** A GitHub issue proposes swapping in a smaller, faster detector for the Chrome extension's short-snippet scans. An HN commenter points to an open-source browser extension version of the project.
- **Links:** [Repo](https://github.com/pablocaeg/sloptotal)
- **Discussion:** [1](https://github.com/pablocaeg/sloptotal/issues/9) · [2](https://news.ycombinator.com/item?id=49876867)
- **Popularity:** 170 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/pablocaeg/sloptotal/issues/8) · [2](https://github.com/pablocaeg/sloptotal/pull/42)

### SuperAnnotate ai-detector

**neural-model** · by SuperAnnotate · 0.35B (RoBERTa-large) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: custom (listed as other on the Hub) · released 2024-09 · maintained

- **What it does:** RoBERTa-large detector with a low-false-positive variant and an HTTP service wrapper.
- **Good at:** Offers a model tuned for few false accusations.
- **Weak at:** Custom licence terms need reading before commercial use.
- **What people say:** The only feedback provided is a GitHub issue where a user reports that installing the detector with pip straight from the GitHub repo fails with a build error ('Getting requirements to build wheel did not run successfully') on Python 3.12. The comment says nothing about detection quality or typical uses.
- **Links:** [Hugging Face](https://huggingface.co/SuperAnnotate/ai-detector) · [Repo](https://github.com/superannotateai/generated_text_detector)
- **Family** (as declared on Hugging Face): fine-tuned from [FacebookAI/roberta-large](https://huggingface.co/FacebookAI/roberta-large)
- **Discussion:** [1](https://github.com/superannotateai/generated_text_detector/issues/2)
- **Popularity:** 21 GitHub stars · 23 Hugging Face likes · 1,668 recent downloads · licence on record: other

### TMR (Target Mining RoBERTa) detector

**neural-model** · by Oxidane · 125M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2026-01 · active

- **What it does:** RoBERTa-base trained on RAID data with focal loss and self hard-negative mining to keep false positives low; ONNX build available.
- **Good at:** Small permissive detector designed against adversarial text.
- **Weak at:** Single-author project; English.
- **Links:** [Hugging Face](https://huggingface.co/Oxidane/tmr-ai-text-detector)
- **Family** (as declared on Hugging Face): fine-tuned from [RoBERTa (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#roberta-base-large)
- **Popularity:** 11 Hugging Face likes · 4,374 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “A robust AI-generated text detector based on RoBERTa-base, trained with Focal Loss and Self-Hard-Negative iterative mining on the RAID dataset.” “TMR (Target Mining RoBERTa) is designed to detect AI-generated text with high accuracy while maintaining low false positive rates.” [source](https://huggingface.co/Oxidane/tmr-ai-text-detector)

### voi-slop-detect-380M (and 4B sibling)

**neural-model** · by Voight-Kampff Labs · 0.38B (4B larger sibling) params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Outputs one 0 to 1 number trained to match the fraction of words an LLM changed: near 0 for untouched human text, around 0.3 for a human draft polished by a chatbot, 1 for text generated from scratch. ONNX graphs for CPU are included.
- **Good at:** Graded rather than binary scoring, CPU-friendly small encoder, permissive licence.
- **Weak at:** English only; very new; thresholds ship fixed; the card compares itself against commercial detectors using its own benchmark runs.
- **Research note (no link, unverified):** Too new for practitioner threads; the card claims low false-positive rates on learner-English essays but those are the authors' numbers.
- **Links:** [Hugging Face](https://huggingface.co/VoightKampffLabs/voi-slop-detect-380M)
- **Family** (as declared on Hugging Face): fine-tuned from [dmis-lab/UltraBERT-380M](https://huggingface.co/dmis-lab/UltraBERT-380M)
- **Popularity:** 22 Hugging Face likes · 504 recent downloads · licence on record: apache-2.0

### Binoculars

**classical-method** · by Hans et al. (University of Maryland and others) · two 7B language models (Falcon-7B pair in the reference code) params · needs about 9 GB of memory (estimate) · runs on nvidia, apple · licence: BSD-3-Clause · released 2023-12 · stale

- **What it does:** Zero-shot detector that compares perplexity and cross-perplexity of two related models; no training on detection data.
- **Good at:** No training set, adapts to new generators, strong in research comparisons.
- **Weak at:** Needs two 7B models loaded (around 9 GB only when 4-bit quantised; the reference setup is far heavier); repo last pushed 2024-05.
- **What people say:** HN thread had a long discussion, including a complaint that 'zero-shot' is used loosely when the data is not truly out of domain.
- **Links:** [Repo](https://github.com/ahans30/Binoculars) · [Paper](https://arxiv.org/abs/2401.12070)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39109304) · [2](https://news.ycombinator.com/item?id=39113442)
- **Popularity:** 440 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/ahans30/Binoculars/issues/22) · [2](https://github.com/ahans30/Binoculars/issues/8) · [3](https://github.com/ahans30/Binoculars/issues/7)

### DetectGPT

**classical-method** · by Eric Mitchell et al. · scoring LM plus T5 perturber params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-02 · superseded

- **What it does:** Original zero-shot probability-curvature detector that perturbs a passage many times and compares log-probabilities.
- **Good at:** Historical baseline.
- **Weak at:** Slow because of the many perturbations; superseded by Fast-DetectGPT.
- **Research note (no link, unverified):** Not updated since 2023-03.
- **Links:** [Repo](https://github.com/eric-mitchell/detect-gpt)
- **Popularity:** 483 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/eric-mitchell/detect-gpt/issues/13) · [2](https://github.com/eric-mitchell/detect-gpt/issues/17) · [3](https://github.com/eric-mitchell/detect-gpt/issues/5) · [4](https://github.com/eric-mitchell/detect-gpt/issues/3) · [5](https://github.com/eric-mitchell/detect-gpt/issues/1)

### GLTR (Giant Language Model Test Room)

**classical-method** · by MIT-IBM Watson AI Lab and Harvard NLP · GPT-2 small (124M) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2019-04 · stale

- **What it does:** Colours each token by its rank under GPT-2 to show where text looks too predictable, giving humans a visual cue instead of a verdict.
- **Good at:** Explainable visual aid on a tiny model.
- **Weak at:** Tuned to GPT-2-era text; modern LLM output is less obviously low-rank.
- **Research note (no link, unverified):** Referenced as the ancestor of statistical detection approaches; repo last pushed 2024-01.
- **Links:** [Repo](https://github.com/HendrikStrobelt/detecting-fake-text)
- **Popularity:** 504 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/HendrikStrobelt/detecting-fake-text/issues/21) · [2](https://github.com/HendrikStrobelt/detecting-fake-text/issues/2)

### Hello-SimpleAI chatgpt-detector-roberta (English and Chinese)

**neural-model** · by Hello-SimpleAI · ~125M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: not declared on the Hub · released 2023-01 · superseded

- **What it does:** RoBERTa classifiers trained on the HC3 human-vs-ChatGPT corpus, with a Chinese variant and a QA variant.
- **Good at:** Early, widely mirrored; ONNX builds run in the browser.
- **Weak at:** Trained on 2022-era ChatGPT output, so modern models slip through.
- **Research note (no link, unverified):** Still downloaded tens of thousands of times a month, mostly as a baseline.
- **Links:** [Hugging Face](https://huggingface.co/Hello-SimpleAI/chatgpt-detector-roberta)
- **Popularity:** 65 Hugging Face likes · 28,599 recent downloads

### roberta-base-openai-detector (and large)

**neural-model** · by OpenAI (hosted by openai-community) · 125M and 355M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2022-03 · superseded

- **What it does:** RoBERTa classifier OpenAI released to detect GPT-2 output; still the most downloaded AI-text detector on the Hub.
- **Good at:** Fast tiny baseline with ONNX and browser builds.
- **Weak at:** Built for GPT-2 text, so it misses modern LLM prose.
- **What people say:** A 2024 HN commenter noted OpenAI later announced and then dropped a general AI text detector for low reliability; this older model remains in use mostly out of inertia.
- **Links:** [Hugging Face](https://huggingface.co/openai-community/roberta-base-openai-detector)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40657728)
- **Popularity:** 138 Hugging Face likes · 174,920 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model can be used to predict if text was generated by a GPT-2 model.” “The model is a classifier that can be used to detect text generated by GPT-2 models.” [source](https://huggingface.co/openai-community/roberta-base-openai-detector)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “However, it is strongly suggested not to use it as a ChatGPT detector for the purposes of making grave allegations of academic misconduct against undergraduates and others, as this model might give inaccurate results in the case of ChatGPT-generated input.” [source](https://huggingface.co/openai-community/roberta-base-openai-detector)

## Where to watch

- huggingface.co/pangram and desklib
- RAID benchmark and GenAI detection shared tasks (for new entries, not scores)
- github.com/sam-paech
- Hacker News threads on detector false positives
- r/LocalLLaMA slop discussions (not directly readable by this run)
