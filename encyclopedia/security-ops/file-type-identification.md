# File type identification

*Family: [Security & ops](README.md) · 11 entries · maturity: mature · researched 2026-12-02*

Tells what a file really is from its bytes (not its name), and sometimes what programming language a text file is written in.

**Uses:** Routing uploads to the right scanner or parser; Sorting huge unlabelled file shares; Spotting renamed or disguised executables; Firmware and forensic triage

## State of play

Signature-based identification is a solved, boring problem: libmagic (file(1)) with roughly sixteen hundred types, TrID with a community-trained definition database of about 23,000 types, Apache Tika, Siegfried for archival formats and a family of small magic-number libraries in every language. Google's Magika, a few-MB deep-learning model, changed the conversation in 2024: it is better at telling apart text-like formats (CSV, Markdown, source code, JSON) where signatures give up and returns a confidence, but Hacker News readers found confident wrong answers on unfamiliar formats and a coverage gap against libmagic; the 2.0 release candidates move to a pure-Rust runtime, 400+ content types and YARA-rule support. The sensible pattern many commenters suggest is to run Magika as a fallback when file(1) says generic data. For executables, packers and compilers, Detect It Easy is the standard. Open problems are polyglot and adversarial files, rare formats, and models that guess instead of saying unknown.

## What's still missing

No model reliably says 'unknown' on formats it has not seen or resists adversarially crafted files; ML identification is best used behind a signature tool.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Apache Tika](#apache-tika) | tool-app | ? | ? | cpu | Apache-2.0 | active |
| [binwalk](#binwalk) | tool-app | ? | ? | cpu | MIT | maintained |
| [Detect It Easy (DiE)](#detect-it-easy-die) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [ExifTool](#exiftool) | tool-app | 50 MB | ≤16 GB | cpu | GPL-3.0 per GitHub | active |
| [GitHub Linguist and hyperpolyglot](#github-linguist-and-hyperpolyglot) | classical-method | 50 MB | ≤16 GB | cpu | MIT (Linguist); Apache-2.0 (hyperpolyglot) | active |
| [Guesslang and vscode-languagedetection](#guesslang-and-vscode-languagedetection) | neural-model | 0.1 GB | ≤16 GB | cpu, browser | MIT | maintained |
| [libmagic / file(1)](#libmagic--file1) | classical-method | 10 MB | ≤16 GB | cpu, apple, phone, mcu | BSD-style (Ian Darwin licence; GitHub reports NOASSERTION) | active |
| [Magic-number libraries (file-type, infer, mimetype, filetype.py, puremagic)](#magic-number-libraries-file-type-infer-mimetype-filetypepy-puremagic) | library | 10 MB | ≤16 GB | cpu, browser, phone | MIT | active |
| [Magika](#magika) | neural-model | 0.1 GB | ≤16 GB | cpu, apple, nvidia, browser | Apache-2.0 | active |
| [Siegfried](#siegfried) | tool-app | 50 MB | ≤16 GB | cpu | Apache-2.0 | active |
| [TrID](#trid) | tool-app | 50 MB | ≤16 GB | cpu | Freeware for personal, non-commercial use only; closed source | active |

## Entries

### Apache Tika

**tool-app** · by Apache Software Foundation · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2009-05 · active

- **What it does:** A Java toolkit that detects file types and extracts metadata and text from over a thousand formats; common behind document-search pipelines.
- **Good at:** Detection plus extraction in one step; server mode for pipelines.
- **Weak at:** Needs a JVM; heavier than a magic library.
- **What people say:** One commenter calls Apache Tika combined with OCR an excellent pairing.
- **Links:** [Repo](https://github.com/apache/tika)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9778312)
- **Popularity:** 4,174 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9768779) · [2](https://news.ycombinator.com/item?id=9339959)

### binwalk

**tool-app** · by ReFirmLabs · memory need unknown · runs on cpu · licence: MIT · released 2013-11 · maintained

- **What it does:** A firmware analysis tool that scans binary blobs for embedded files, filesystems and compressed data by signature and can extract them.
- **Good at:** Finding what is inside a firmware image.
- **Weak at:** Signature scans produce false positives on random data.
- **What people say:** Commenters praise it as a useful tool for files embedded inside other files, which works decently well on most such formats. One warns that extracting everything it finds from larger files can produce far more matches than expected, and another used it in a forensic analysis of a phone.
- **Links:** [Repo](https://github.com/ReFirmLabs/binwalk)
- **Discussion:** [1](https://news.ycombinator.com/item?id=28505610) · [2](https://news.ycombinator.com/item?id=22261463) · [3](https://news.ycombinator.com/item?id=22256389)
- **Popularity:** 14,761 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Binwalk can identify, and optionally extract, files and data that have been embedded inside of other files.” [source](https://github.com/ReFirmLabs/binwalk)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Binwalk can identify, and optionally extract, files and data that have been embedded inside of other files.” “While its primary focus is firmware analysis, it supports a wide variety of file and data types.” [source](https://github.com/ReFirmLabs/binwalk)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=7004527) · [2](https://github.com/ReFirmLabs/binwalk/issues/352) · [3](https://github.com/ReFirmLabs/binwalk/issues/26)

### Detect It Easy (DiE)

**tool-app** · by horsicq · n/a (signature scripts) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2014-06 · active

- **What it does:** Identifies file formats and detects compilers, linkers, packers and protectors using a signature database and DiE-JS scripts, with an optional PE heuristic engine; GUI (die), CLI (diec) and scanner-only (diel) on Windows, Linux and macOS.
- **Good at:** The standard for 'what packed or built this executable'; scriptable.
- **Weak at:** Signatures lag new protectors; static only.
- **Research note (no link, unverified):** The repository has about 12,000 stars and was updated this week.
- **Links:** [Repo](https://github.com/horsicq/Detect-It-Easy)
- **Popularity:** 12,059 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Detect It Easy (DiE) is a cross-platform tool for file identification and static inspection, used by malware analysts, cybersecurity experts, and reverse engineers.” “It combines native format parsers with an extensible DiE-JS analysis layer, supporting both compact signatures and multi-stage static analysis across Windows, Linux, and MacOS.” [source](https://github.com/horsicq/Detect-It-Easy)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Detect It Easy combines format-aware parsing, signature matching, and programmable analysis for malware analysis, reverse engineering, and digital forensics.” “DiE produces a practical evidence map for triage: what probably built the file, whether the image looks original, damaged, dumped, or reconstructed, which protection or DRM may explain its structure, and which artifacts deserve attention next.” [source](https://github.com/horsicq/Detect-It-Easy)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “DiE is not an antivirus, and the PE heuristic engine is not designed to declare a file safe.” [source](https://github.com/horsicq/Detect-It-Easy)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39467711) · [2](https://github.com/horsicq/Detect-It-Easy/issues/336) · [3](https://github.com/horsicq/Detect-It-Easy/issues/251)

### ExifTool

**tool-app** · by exiftool project · needs about 50 MB of memory (estimate) · runs on cpu · licence: GPL-3.0 per GitHub · released 2003-11 · active

- **What it does:** Reads and writes metadata and identifies the format of a very wide range of media and document files.
- **Good at:** The deepest metadata reader; identifies by content and extension.
- **Weak at:** Perl, not a security classifier.
- **What people say:** Commenters use it to strip metadata from photos with a single command, and one used it to pull data out of an iPhoto library. One found that a GPS-removal command also altered a protected thumbnail offset.
- **Links:** [Repo](https://github.com/exiftool/exiftool)
- **Discussion:** [1](https://news.ycombinator.com/item?id=8641575) · [2](https://news.ycombinator.com/item?id=9346195) · [3](https://news.ycombinator.com/item?id=8558687)
- **Popularity:** 5,347 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9649870) · [2](https://github.com/exiftool/exiftool/issues/104)

### GitHub Linguist and hyperpolyglot

**classical-method** · by GitHub; community · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT (Linguist); Apache-2.0 (hyperpolyglot) · released 2011 · active

- **What it does:** Rule and classifier based programming-language detection used by GitHub; hyperpolyglot is a fast Rust port.
- **Good at:** Handles ambiguous extensions with heuristics.
- **Weak at:** Hyperpolyglot last pushed in 2024.
- **What people say:** In the Magika thread commenters asked how Magika compares with rule-based tools like Linguist.
- **Links:** [Repo](https://github.com/github-linguist/linguist)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45840774)
- **Popularity:** 13,818 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/github-linguist/linguist/issues/1626)

### Guesslang and vscode-languagedetection

**neural-model** · by yoeo; Microsoft · small (a few MB TF.js model) params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2017 · maintained

- **What it does:** Detects the programming language of a source snippet with a small neural model; the npm port from Microsoft uses the Guesslang model and ranks language IDs by confidence.
- **Good at:** Language ID without file extensions, small enough for browsers and editors.
- **Weak at:** Ignores snippets under 20 characters by default and only uses the first 100,000; the top guess can be low-confidence.
- **What people say:** Users ask how to use the model in browser or Next.js apps, since the original build targeted Node and pulled in fs and path. Some hit a readFile TypeError, and one asked how it compares with Google's Magika.
- **Links:** [Repo](https://github.com/microsoft/vscode-languagedetection)
- **Discussion:** [1](https://github.com/microsoft/vscode-languagedetection/issues/1) · [2](https://github.com/microsoft/vscode-languagedetection/issues/21) · [3](https://github.com/microsoft/vscode-languagedetection/issues/20) · [4](https://github.com/microsoft/vscode-languagedetection/pull/19)
- **Popularity:** 173 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “An npm package that uses machine learning to detect source code languages.” [source](https://github.com/microsoft/vscode-languagedetection)
- **Discussions that name it:** [1](https://github.com/microsoft/vscode-languagedetection/issues/9)

### libmagic / file(1)

**classical-method** · by Christos Zoulas (maintainer), Ian Darwin (original) · n/a (signature database) params · needs about 10 MB of memory (estimate) · runs on cpu, apple, phone, mcu · licence: BSD-style (Ian Darwin licence; GitHub reports NOASSERTION) · released 1986 · active

- **What it does:** The Unix standard: matches byte patterns from a large magic database; python-magic and most language wrappers call it.
- **Good at:** Fast, predictable, around sixteen hundred types, and honest: it says plain data when it does not know.
- **Weak at:** Weak at plain-text formats and at ZIP-based containers; one-line CSV is just text.
- **What people say:** In the Magika thread commenters said for the file types most people see, traditional signature tools are good enough and that file(1) failing safely to 'data' is a feature.
- **Links:** [Repo](https://github.com/file/file)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39391688)
- **Popularity:** 1,706 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42230035) · [2](https://news.ycombinator.com/item?id=9440200)

### Magic-number libraries (file-type, infer, mimetype, filetype.py, puremagic)

**library** · by community · needs about 10 MB of memory (estimate) · runs on cpu, browser, phone · licence: MIT · released 2013 · active

- **What it does:** Small per-language libraries that check a file's leading bytes: sindresorhus/file-type (JavaScript), bojand/infer (Rust), gabriel-vasile/mimetype (Go), h2non/filetype.py and cdgriffith/puremagic (pure Python).
- **Good at:** Dependency-free, microseconds, ideal for upload checks.
- **Weak at:** Only formats with distinctive headers; no help for text or container formats.
- **Links:** [Repo](https://github.com/sindresorhus/file-type)
- **Popularity:** 4,348 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “Detect the file type of a file path.” [source](https://github.com/sindresorhus/file-type)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “This package is for detecting binary-based file formats, not text-based formats like .txt, .csv, .svg, etc.” [source](https://github.com/sindresorhus/file-type)
- **Discussions that name it:** [1](https://github.com/sindresorhus/file-type/issues/535) · [2](https://github.com/sindresorhus/file-type/pull/378) · [3](https://github.com/sindresorhus/file-type/pull/658)

### Magika

**neural-model** · by Google · a few MB (small ONNX model) params · needs about 0.1 GB of memory (estimate) · runs on cpu, apple, nvidia, browser · licence: Apache-2.0 · released 2024-02 · active

- **What it does:** A tiny deep-learning model that names a file's content type from a few kilobytes of bytes at its start and end; 200+ types in the standard model, 400+ in the 2.0 release candidates, which also add Metal and CUDA acceleration, a pure-Rust tract runtime and YARA rules; Rust CLI, Python API and an experimental JS package.
- **Good at:** Text-like formats that signatures cannot separate (code, CSV, JSON, Markdown, config), some zip-based formats such as JAR, and a confidence value with each answer; about 5 ms per file on one CPU after loading, per the project.
- **Weak at:** Returns confident wrong labels on unfamiliar formats instead of saying unknown (HTML as VBA or ASP, WOFF fonts as audio, SSH keys as JavaScript), coverage is much smaller than libmagic, and sending only a file header lowers accuracy because the model relies on the end of the file too.
- **What people say:** On Hacker News readers called misidentification the main flaw and suggested using it only as a fallback behind file(1); one wrote it could not be relied on for automation, another that its failure modes are not predictable. A later test against the downloads folder saw it do better on zip-wrapped formats but miss Zstandard, tracker music and DjVu and over-guess source code. A maintainer explained that files under four blocks should be sent whole and larger ones as first and last blocks.
- **Links:** [Repo](https://github.com/google/magika)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39391688) · [2](https://news.ycombinator.com/item?id=45840774) · [3](https://github.com/google/magika/issues/980)
- **Popularity:** 18,900 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Magika is a novel AI-powered file type detection tool that relies on the recent advance of deep learning to provide accurate detection.” “Under the hood, Magika employs a custom, highly optimized model that only weighs about a few MBs, and enables precise file identification within milliseconds, even when running on a single CPU.” [source](https://github.com/google/magika)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Magika is used at scale to help improve Google users' safety by routing Gmail, Drive, and Safe Browsing files to the proper security and content policy scanners, processing hundreds billions samples on a weekly basis.” [source](https://github.com/google/magika)

### Siegfried

**tool-app** · by Richard Lehane · n/a (signature files) params · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2014-02 · active

- **What it does:** Signature-based file format identification built for digital preservation, a fast single Go binary using the PRONOM registry signatures.
- **Good at:** Accurate, auditable identification of archival formats, updated this week.
- **Weak at:** Aimed at archives; weak on source code and text formats.
- **Links:** [Repo](https://github.com/richardlehane/siegfried)
- **Popularity:** 276 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/richardlehane/siegfried/issues/66) · [2](https://github.com/richardlehane/siegfried/issues/183) · [3](https://github.com/richardlehane/siegfried/issues/81)

### TrID

**tool-app** · by mark0.net · n/a (definitions database) params · needs about 50 MB of memory (estimate) · runs on cpu · licence: Freeware for personal, non-commercial use only; closed source · released 2003-06 · active

- **What it does:** Identifies files by matching against a database of user-trained binary definitions (22,881 types per its site in January 2026), with a Python 3 version and a Windows installer; definitions update separately.
- **Good at:** Very wide coverage of obscure formats, with a probability list rather than a single guess.
- **Weak at:** Not for commercial use; the definition pack is the value and it is separate from the tool.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://mark0.net/soft-trid-e.html)

## Where to watch

- google/magika releases (2.0)
- file/file and TrID definition updates
- horsicq/Detect-It-Easy signatures
- r/netsec and r/ReverseEngineering
- Hacker News threads on Magika
