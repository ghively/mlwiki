# Model provenance, licence and supply-chain checks

*Family: [Security & ops](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-02*

Checks that a downloaded model file is what it claims to be and is safe and legal to use: scanning for code execution in pickles, signing and verifying files, listing a bill of materials, and tracing licence lineage through fine-tunes.

**Uses:** Scan a downloaded checkpoint for pickle code execution; Sign and verify model files in a pipeline; Generate an AI bill of materials with licences; Catch licence mismatches in fine-tunes and merges

## State of play

The core defence is simple and old: prefer safetensors over pickle, pin the exact repository revision and check hashes. On top of that sit scanners (picklescan, ModelScan, ModelAudit, fickling) that read pickle opcodes without loading them. Hugging Face runs ClamAV and a pickle-import scan on every upload but states it is not foolproof. Real attacks keep slipping past denylist scanners, for example a trick that corrupts the stream after the payload (nullifAI) and repeated advisories on picklescan bypasses. Signing (Sigstore model-transparency) and AI bills of materials (CycloneDX ML-BOM, OWASP AIBOM generator, AIsbom) are newer. Licence lineage is the quiet risk: many cyber and general fine-tunes of Llama-3.1 are tagged MIT or Apache-2.0, and some were trained on outputs of closed models. Backdoor detection in weights is still research-only.

## What's still missing

No tool detects backdoors in LLM weights reliably, no scanner understands custom licences, and mirrors of Hub repositories (community mirrors, ModelScope copies) have no signed provenance by default.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Adversarial Robustness Toolbox (backdoor and poisoning detection)](#adversarial-robustness-toolbox-backdoor-and-poisoning-detection) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [AIsbom](#aisbom) | tool-app | 0.3 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [CycloneDX specification (ML-BOM)](#cyclonedx-specification-ml-bom) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [fickling](#fickling) | library | 0.1 GB | ≤16 GB | cpu | LGPL-3.0 | active |
| [huggingface_hub (revision pinning and cache checks)](#huggingface_hub-revision-pinning-and-cache-checks) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Licence lineage check by hand (base_model chain and NOTICE files)](#licence-lineage-check-by-hand-base_model-chain-and-notice-files) | classical-method | <1 MB | ≤16 GB | cpu | n/a | active |
| [ModelAudit](#modelaudit) | tool-app | 0.3 GB | ≤16 GB | cpu | MIT | active |
| [ModelScan](#modelscan) | tool-app | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [OWASP AIBOM Generator](#owasp-aibom-generator) | tool-app | 0.3 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [picklescan](#picklescan) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [safetensors](#safetensors) | library | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple, browser | Apache-2.0 | active |
| [ScanCode Toolkit](#scancode-toolkit) | tool-app | 1 GB | ≤16 GB | cpu | Apache-2.0 (reference datasets CC-BY-4.0) | active |
| [Sigstore model-transparency (model signing)](#sigstore-model-transparency-model-signing) | library | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | active |

## Entries

### Adversarial Robustness Toolbox (backdoor and poisoning detection)

**library** · by Linux Foundation AI (Trusted-AI) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2018-03 · active

- **What it does:** Python library of attacks and defences, including detectors for poisoned training data and backdoored models.
- **Good at:** Reference implementations of several detection methods for classifiers.
- **Weak at:** Mostly for image and tabular classifiers; backdoor detection for LLM fine-tunes is still a research topic.
- **What people say:** Users ask why DeepFool and Elastic Net attacks in ART with TensorFlow emit a GradientTape efficiency warning, and why KerasClassifier fails with a missing backend placeholder attribute on TensorFlow 2. Another reports failing to generate PGD adversarial examples for PyTorch models, with both ART and torchattacks raising the same error.
- **Links:** [Repo](https://github.com/Trusted-AI/adversarial-robustness-toolbox)
- **Discussion:** [1](https://stackoverflow.com/questions/63223579) · [2](https://stackoverflow.com/questions/79463660) · [3](https://stackoverflow.com/questions/79328497) · [4](https://stackoverflow.com/questions/72167912)
- **Popularity:** 6,336 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=31089321) · [2](https://news.ycombinator.com/item?id=28388870)

### AIsbom

**tool-app** · by Lab700xOrg · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** Static scanner that disassembles pickle bytecode, inspects Keras Lambda layers, reads GGUF chat templates for template-injection escapes and walks ONNX graphs, while generating CycloneDX or SPDX AI-BOMs with licence risks.
- **Good at:** Covers GGUF chat-template and ONNX custom-operator risks that pickle-only tools miss, and flags restrictive licences.
- **Weak at:** New and small community.
- **What people say:** Discussion of this scanner is mixed. One commenter finds its 'Why AIsbom?' section clear and informative, while another says the bullet points read as if generated by a chatbot. The maintainer describes it as a fast CI/CD hygiene check rather than a deep analyser, and points to fickling as the stronger tool for deep pickle analysis.
- **Links:** [Repo](https://github.com/Lab700xOrg/aisbom)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46293671) · [2](https://news.ycombinator.com/item?id=46292789) · [3](https://news.ycombinator.com/item?id=46308608) · [4](https://news.ycombinator.com/item?id=46291638)
- **Popularity:** 84 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46292972)

### CycloneDX specification (ML-BOM)

**library** · by OWASP CycloneDX · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2017-05 · active

- **What it does:** Bill-of-materials standard that includes machine-learning components so datasets, models and licences can be listed like software dependencies.
- **Good at:** The common format most AI-BOM tools output.
- **Weak at:** A format, not a checker; content quality is up to the author.
- **Links:** [Repo](https://github.com/CycloneDX/specification)
- **Popularity:** 588 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=29527569)

### fickling

**library** · by Trail of Bits · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released 2021-01 · active

- **What it does:** Pickle decompiler and static analyzer that can also build test payloads.
- **Good at:** Readable view of what a pickle does; used by Hugging Face in its own documentation.
- **Weak at:** Pickle only; evasion tricks required fixes, for example a corrupted stream after the payload that crashed analysis.
- **What people say:** A user reported the nullifAI technique broke analysis; maintainers merged a fix so invalid opcodes no longer block analysis of earlier content.
- **Links:** [Repo](https://github.com/trailofbits/fickling)
- **Discussion:** [1](https://github.com/trailofbits/fickling/issues/138)
- **Popularity:** 680 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46291638) · [2](https://news.ycombinator.com/item?id=46290796) · [3](https://news.ycombinator.com/item?id=46298410)

### huggingface_hub (revision pinning and cache checks)

**library** · by Hugging Face · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-12 · active

- **What it does:** Official client that lets you download a model at an exact commit hash instead of a moving branch, which is the basic defence against a repository being changed later.
- **Good at:** Free and already installed in most pipelines; pairing a pinned commit with a local hash record catches silent replacement.
- **Weak at:** Pinning protects against change, not against a malicious first upload; mirrors need their own verification.
- **Research note (no link, unverified):** Hub docs advise loading from trusted publishers and using signed commits.
- **Links:** [Repo](https://github.com/huggingface/huggingface_hub)
- **Popularity:** 4,101 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/huggingface/huggingface_hub/pull/678) · [2](https://github.com/huggingface/huggingface_hub/pull/888) · [3](https://github.com/huggingface/huggingface_hub/pull/940) · [4](https://github.com/huggingface/huggingface_hub/pull/4350)

### Licence lineage check by hand (base_model chain and NOTICE files)

**classical-method** · by community practice · needs about <1 MB of memory (estimate) · runs on cpu · licence: n/a · released 2026 · active

- **What it does:** Follow the base_model chain on the model card and read NOTICE and licence files rather than the Hub licence badge; check dataset terms for distilled training data.
- **Good at:** Catches real traps found in this catalogue: Foundation-Sec-Instruct shows only other on the Hub but its NOTICE applies the Llama 3.1 licence; BaronLLM and Llama-Primus are tagged MIT while built on Llama-3.1-8B-Instruct; WhiteRabbitNeo and DeepHat add usage restrictions to Apache-2.0; SecureBERT+ is non-commercial; Qwensploit lists distilled-from-other-model datasets.
- **Weak at:** Manual and easy to skip; no tool reads custom licence text for you.
- **Research note (no link, unverified):** The AIsbom and AIBOM generators exist because model-card licence fields are unreliable for fine-tunes and merges.
- **Links:** [Hugging Face](https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Instruct/raw/main/NOTICE.md)
- **Family** (as declared on Hugging Face): fine-tuned from [Foundation-Sec-8B (base)](../security-ops/security-domain-and-offensive-security-llms.md#foundation-sec-8b-base)
- **Popularity:** 80 Hugging Face likes · 32,846 recent downloads · licence on record: other

### ModelAudit

**tool-app** · by Promptfoo · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2025-03 · active

- **What it does:** Static scanner with more than forty format scanners (pickle, PyTorch, SafeTensors, ONNX, TensorFlow, Keras, GGUF, archives) that also reports coverage gaps and ships a Rust pickle engine.
- **Good at:** Widest format coverage; SARIF and JSON output for CI; flags truncated or skipped analysis instead of reporting a clean result.
- **Weak at:** Young project; some scanner claims are the vendor's own comparisons.
- **Research note (no link, unverified):** Its README compares itself with picklescan, fickling and modelscan and claims broader coverage.
- **Links:** [Repo](https://github.com/promptfoo/modelaudit)
- **Popularity:** 131 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47266287)

### ModelScan

**tool-app** · by Protect AI · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2023-07 · maintained

- **What it does:** Scanner for serialization attacks across pickle, PyTorch, TensorFlow, Keras and similar formats.
- **Good at:** Broader format coverage than picklescan; CLI and CI friendly.
- **Weak at:** Researchers have listed many false-negative evasion techniques, including a malicious pickle behind a .bin or .pt extension that scanned clean.
- **What people say:** A detailed issue lists multiple false negatives with real malicious files on the Hub and contributors began fixing the fail-open cases.
- **Links:** [Repo](https://github.com/protectai/modelscan)
- **Discussion:** [1](https://github.com/protectai/modelscan/issues/338)
- **Popularity:** 806 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Scan all models before deploying to an endpoint to ensure that the model has not been compromised after storage.” [source](https://github.com/protectai/modelscan)
- **Discussions that name it:** [1](https://github.com/protectai/modelscan/pull/14)

### OWASP AIBOM Generator

**tool-app** · by OWASP GenAI Security Project · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** Builds a CycloneDX 1.6 AI bill of materials from Hugging Face model metadata and scores how complete it is.
- **Good at:** Quick provenance and licence summary for open Hub models; standards aligned.
- **Weak at:** Only as accurate as the model card metadata, which is often wrong for fine-tunes.
- **Links:** [Repo](https://github.com/GenAI-Security-Project/aibom-generator)
- **Popularity:** 114 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “This is the official GitHub repository for the OWASP AIBOM Generator — an open-source tool for generating AI Bills of Materials (AIBOMs) in CycloneDX format.” “The OWASP AIBOM Generator, running under the OWASP GenAI Security Project, is focused on helping organizations understand what’s actually inside AI models and systems, starting with open models on Hugging Face.” [source](https://github.com/GenAI-Security-Project/aibom-generator)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The OWASP AIBOM Generator, running under the OWASP GenAI Security Project, is focused on helping organizations understand what’s actually inside AI models and systems, starting with open models on Hugging Face.” [source](https://github.com/GenAI-Security-Project/aibom-generator)
- **Discussions that name it:** [1](https://github.com/GenAI-Security-Project/aibom-generator/pull/20) · [2](https://github.com/GenAI-Security-Project/aibom-generator/pull/19) · [3](https://github.com/GenAI-Security-Project/aibom-generator/pull/21) · [4](https://github.com/GenAI-Security-Project/aibom-generator/pull/22)

### picklescan

**tool-app** · by community (mmaitre314) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2022-09 · active

- **What it does:** Scans Python pickle files for dangerous globals using an unsafe-imports denylist without executing them; a similar scan underlies the Hub's import list.
- **Good at:** Fast, small, easy to add to CI.
- **Weak at:** Denylist design is structurally bypassable; several critical advisories were fixed by adding the reported vectors to the list.
- **What people say:** Users argue the blocklist approach cannot be exhaustive and ask for an allowlist; another reported a marshal-based chain with no detection on the latest version; the maintainer view is to inspect suspicious files manually.
- **Links:** [Repo](https://github.com/mmaitre314/picklescan)
- **Discussion:** [1](https://github.com/mmaitre314/picklescan/issues/66)
- **Popularity:** 436 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37751890) · [2](https://news.ycombinator.com/item?id=35008631) · [3](https://news.ycombinator.com/item?id=34949178) · [4](https://github.com/mmaitre314/picklescan/issues/57)

### safetensors

**library** · by Hugging Face · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser · licence: Apache-2.0 · released 2022-09 · active

- **What it does:** Tensor file format that stores only data, so loading cannot run code.
- **Good at:** Removes the pickle code-execution risk by design; memory-mappable and fast.
- **Weak at:** Only covers the weights file; custom modelling code and chat templates can still be risky. Does not prove who made the file.
- **Research note (no link, unverified):** The Hub's own pickle docs steer users toward it.
- **Links:** [Repo](https://github.com/safetensors/safetensors)
- **Popularity:** 4,066 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50678967) · [2](https://news.ycombinator.com/item?id=50677893) · [3](https://github.com/safetensors/safetensors/issues/314)

### ScanCode Toolkit

**tool-app** · by AboutCode · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (reference datasets CC-BY-4.0) · released 2015-07 · active

- **What it does:** Detects licences, copyrights and dependencies in code and files; useful for scanning the code that ships next to weights.
- **Good at:** Accurate licence detection across a repo, including bundled third-party code.
- **Weak at:** Does not read model-card licence terms or custom licences like OpenRAIL conditions.
- **What people say:** Commenters describe ScanCode as a go-to open-source choice for generating SBOMs and searching repositories for licence information, and one commenter calls it the most accurate licence detector. Another describes running it in a script that produces a manifest of included libraries with licence and copyright details.
- **Links:** [Repo](https://github.com/aboutcode-org/scancode-toolkit)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43084235) · [2](https://news.ycombinator.com/item?id=30953959) · [3](https://news.ycombinator.com/item?id=37090757)
- **Popularity:** 2,686 GitHub stars

### Sigstore model-transparency (model signing)

**library** · by Sigstore and OpenSSF community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2023-08 · active

- **What it does:** Signs and verifies ML model directories using Sigstore, giving a way to prove a model came from a given identity and was not altered.
- **Good at:** Supply-chain proof for large multi-file models; designed for CI.
- **Weak at:** Few publishers sign models, so there is little to verify; the format was still stabilising toward v1.
- **What people say:** Users asked whether it was suitable for signing today; maintainers said a stable v1 was coming.
- **Links:** [Repo](https://github.com/sigstore/model-transparency)
- **Discussion:** [1](https://github.com/sigstore/model-transparency/issues/359)
- **Popularity:** 252 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45629914)

## Where to watch

- mmaitre314/picklescan advisories
- protectai and promptfoo security research posts
- Trail of Bits blog
- OWASP GenAI Security Project
- Sigstore and OpenSSF model-signing working group
- r/LocalLLaMA and r/netsec
