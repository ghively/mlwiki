# Address parsing and toponym normalisation

*Family: [Documents & text](README.md) · 15 entries · maturity: mature · researched 2026-12-02*

Splits a free-form address into labelled parts (street, city, postcode) and finds and resolves place names in text to standard entries.

**Uses:** Cleaning customer address data; Deduplicating addresses with normalisation; Geocoding preparation; Finding place names in historical text or news

## State of play

libpostal is the long-standing global parser and normaliser, trained on OpenStreetMap and OpenAddresses, with a roughly 1.8 GB model and bindings for many languages. Deepparse (Montreal's GRAAL lab) offers neural seq2seq parsers with small Model2Vec options. usaddress is a US-only CRF; country-specific NER models exist for India, Russia, Japan, China and Vietnam. For place names in running text, Mordecai 3 resolves them to GeoNames, and domain-specific models handle historical newspapers. Geocoders (Nominatim, Photon, Pelias) sit next to these tools for turning addresses into coordinates. Parsing errors still cluster in languages with different address conventions.

## What's still missing

No small open model parses addresses well across all scripts and countries; libpostal is the only global option and it is big, while per-country transformer taggers are scattered with little evaluation.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [address-ner-ru](#address-ner-ru) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Deepparse](#deepparse) | neural-model | ? | ? | cpu, nvidia | MIT | active |
| [GeoLM base toponym recognition](#geolm-base-toponym-recognition) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-2.0 (non-commercial) | maintained |
| [ja-address-ner-v1 and chinese-address-ner](#ja-address-ner-v1-and-chinese-address-ner) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [libpostal](#libpostal) | library | 2 GB | ≤16 GB | cpu | MIT (training data under ODbL and CC-BY) | maintained |
| [Mordecai 3](#mordecai-3) | library | 6 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [Nominatim](#nominatim) | tool-app | 8 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [open-tinybert-indian-address-ner](#open-tinybert-indian-address-ner) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Pelias](#pelias) | tool-app | 16 GB | ≤16 GB | cpu | MIT | maintained |
| [Pelias parser and libpostal-service](#pelias-parser-and-libpostal-service) | library | 2 GB | ≤16 GB | cpu | MIT | active |
| [Photon](#photon) | tool-app | 8 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [pypostal](#pypostal) | library | 2 GB | ≤16 GB | cpu | MIT | active |
| [toponym-19thC-en](#toponym-19thc-en) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | CC-BY-4.0 | maintained |
| [usaddress](#usaddress) | library | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [reddit-ner-place_names](#reddit-ner-place_names) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### address-ner-ru

**neural-model** · by community (aidarmusin) · 0.43B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-05 · maintained

- **What it does:** Token-classification model for Russian addresses.
- **Good at:** Covers Cyrillic addresses where libpostal has had problems.
- **Weak at:** Large for the task; Russian only.
- **Research note (no link, unverified):** Moderate downloads; no discussion found.
- **Links:** [Hugging Face](https://huggingface.co/aidarmusin/address-ner-ru)
- **Popularity:** 13 Hugging Face likes · 506 recent downloads · licence on record: apache-2.0

### Deepparse

**neural-model** · by GRAAL Research (Laval / Polytechnique Montreal) · seq2seq; FastText model 9.6M parameters on the Hub, Model2Vec 8M tiny params · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2020 · active

- **What it does:** Library that tags address components with a Seq2Seq neural network using FastText, BPEmb or Model2Vec subword embeddings; models were trained on 20 countries, tested zero-shot on 41 others, and can be retrained with new tags.
- **Good at:** Handles previously unseen address formats; retrainable; MIT; small Model2Vec options.
- **Weak at:** Embedding downloads for FastText can be large; the page does not state memory requirements; fewer countries than libpostal.
- **Research note (no link, unverified):** The README claims 98.9% to 99.97% accuracy on clean data for trained countries; independent community comparisons were not found in this sweep.
- **Links:** [Hugging Face](https://huggingface.co/deepparse/fasttext-base) · [Repo](https://github.com/GRAAL-Research/deepparse)
- **Popularity:** 362 GitHub stars · 540 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “A deepparse address parser (Seq2Seq, without attention mechanism) using the French fastText Common Crawl word embeddings (cc.fr.300.bin, with character n-grams).” [source](https://huggingface.co/deepparse/fasttext-base)
- **Discussions that name it:** [1](https://github.com/GRAAL-Research/deepparse/pull/60) · [2](https://github.com/GRAAL-Research/deepparse/pull/213)

### GeoLM base toponym recognition

**neural-model** · by Knowledge Computing Lab (USC) · 0.11B params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-2.0 (non-commercial) · released 2023-07 · maintained

- **What it does:** Language model pretrained with geographic coordinates for toponym recognition.
- **Good at:** Geospatial context from map and text pretraining.
- **Weak at:** Non-commercial licence.
- **Research note (no link, unverified):** Research-oriented with few downloads.
- **Links:** [Hugging Face](https://huggingface.co/knowledge-computing/geolm-base-toponym-recognition)
- **Popularity:** 8 Hugging Face likes · 46 recent downloads · licence on record: cc-by-nc-2.0

### ja-address-ner-v1 and chinese-address-ner

**neural-model** · by community (japan-opendata, jiaqianjing) · 0.11B (ja) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** BERT-style NER taggers for Japanese and Chinese address strings.
- **Good at:** Handles scripts and address orders libpostal struggles with.
- **Weak at:** Each covers one country; little documentation of accuracy.
- **Research note (no link, unverified):** Small downloads; mostly hobby or open-data projects.
- **Links:** [Hugging Face](https://huggingface.co/japan-opendata/ja-address-ner-v1)
- **Family** (as declared on Hugging Face): quantized from [tohoku-nlp/bert-base-japanese-v3](https://huggingface.co/tohoku-nlp/bert-base-japanese-v3)
- **Popularity:** 56 recent downloads · licence on record: apache-2.0

### libpostal

**library** · by OpenVenues community · CRF parser; 1.8 GB model on disk params · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT (training data under ODbL and CC-BY) · released 2015 · maintained

- **What it does:** C library that parses international street addresses into components and normalises them (abbreviation expansion) for deduplication and search. Trained on over a billion addresses from OpenStreetMap and OpenAddresses; bindings for Python, Ruby, Go, Java, PHP, NodeJS and R.
- **Good at:** Handles addresses worldwide on CPU; fast; large language coverage.
- **Weak at:** Large model download; not a geocoder and does not validate addresses; Apple Silicon builds need SSE2 disabled; Windows is hard; failing countries need training-data fixes; many open issues.
- **What people say:** An old thread shows strange results on Russian addresses with maintainers pointing to an unmerged parser-data branch; long-running threads concern Windows support and file installation errors.
- **Links:** [Repo](https://github.com/openvenues/libpostal)
- **Discussion:** [1](https://github.com/openvenues/libpostal/issues/138) · [2](https://github.com/openvenues/libpostal/issues/219)
- **Popularity:** 4,932 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This library helps convert the free-form addresses that humans use into clean normalized forms suitable for machine comparison and full-text indexing.” [source](https://github.com/openvenues/libpostal)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44506687) · [2](https://news.ycombinator.com/item?id=44509591) · [3](https://news.ycombinator.com/item?id=44508483) · [4](https://news.ycombinator.com/item?id=44506770)

### Mordecai 3

**library** · by Andrew Halterman · spaCy transformer + neural ranker params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023 · active

- **What it does:** Geoparser that finds place names in text with spaCy and resolves each to a GeoNames entry with coordinates using a local Elasticsearch index and a neural ranker.
- **Good at:** Full-text toponym resolution; throughput of tens to over a hundred documents per second on one RTX 4090 according to the README.
- **Weak at:** Needs a 1.5 GB prebuilt GeoNames index plus Elasticsearch; errors in spaCy's place detection carry through; dependency version errors are common in the issues.
- **What people say:** Issues show repeated installation errors with the transformer output object after spaCy updates; the README says about 1% of mentions return no match.
- **Links:** [Repo](https://github.com/ahalterman/mordecai3)
- **Discussion:** [1](https://github.com/ahalterman/mordecai3/issues/21) · [2](https://github.com/ahalterman/mordecai3/issues/25)
- **Popularity:** 95 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “It uses spaCy to identify place names in text, retrieves candidate geolocations from the Geonames gazetteer running in a local Elasticsearch index, and ranks the candidate results using a neural model trained on around 6,000 gold standard training examples.” [source](https://github.com/ahalterman/mordecai3)
- **Discussions that name it:** [1](https://github.com/ahalterman/mordecai3/issues/10) · [2](https://github.com/ahalterman/mordecai3/pull/34)

### Nominatim

**tool-app** · by OpenStreetMap community · n/a (database search) params · needs about 8 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2012-03 · active

- **What it does:** Self-hostable geocoder built on OpenStreetMap data that turns names and addresses into coordinates and back.
- **Good at:** Free, local, global; city or country extracts keep disk and RAM small.
- **Weak at:** Full planet imports need hundreds of GB of disk; coverage depends on OSM data quality.
- **What people say:** Users find Nominatim works for many addresses but poorly for much of Asia. One self-hosts it with OSM data and PostGIS, while another found bulk lookups of millions of coordinates too slow.
- **Links:** [Repo](https://github.com/osm-search/Nominatim)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9295650) · [2](https://news.ycombinator.com/item?id=9281504) · [3](https://news.ycombinator.com/item?id=9281335) · [4](https://news.ycombinator.com/item?id=9281344)
- **Popularity:** 4,586 GitHub stars · licence on record: GPL-3.0

### open-tinybert-indian-address-ner

**neural-model** · by Shiprocket · 66M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** TinyBERT NER model for Indian address components, aimed at logistics address clean-up.
- **Good at:** Small and tuned for Indian formats where libpostal is weak.
- **Weak at:** India only; limited public evaluation.
- **Research note (no link, unverified):** Over 1,500 downloads in a month, suggesting actual logistics use.
- **Links:** [Hugging Face](https://huggingface.co/shiprocket-ai/open-tinybert-indian-address-ner)
- **Family** (as declared on Hugging Face): fine-tuned from [huawei-noah/TinyBERT_General_6L_768D](https://huggingface.co/huawei-noah/TinyBERT_General_6L_768D)
- **Popularity:** 4 Hugging Face likes · 1,579 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It can extract and classify various address components from Indian address text with high accuracy, leveraging TinyBERT's efficient and lightweight architecture.” [source](https://huggingface.co/shiprocket-ai/open-tinybert-indian-address-ner)

### Pelias

**tool-app** · by Pelias community · needs about 16 GB of memory (estimate) · runs on cpu · licence: MIT · released 2013-11 · maintained

- **What it does:** Modular open-source geocoder on Elasticsearch that combines OSM, OpenAddresses and other sources with libpostal parsing.
- **Good at:** Rich address search with libpostal and Who's on First integration.
- **Weak at:** Heavy to deploy; full planet builds are large.
- **What people say:** An early user said Pelias was hard to install without Vagrant, so they had to read its Chef cookbook to set it up. Recent discussion says good self-hosted search needs layers such as Photon and Pelias with OpenAddresses, and a GitHub issue reports rural Czech house numbers without street names not returning results.
- **Links:** [Repo](https://github.com/pelias/pelias)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9281349) · [2](https://news.ycombinator.com/item?id=48810895) · [3](https://github.com/pelias/pelias/issues/642)
- **Popularity:** 3,609 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “It turns addresses and place names into geographic coordinates, and turns geographic coordinates into places and addresses.” [source](https://github.com/pelias/pelias)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=7733399) · [2](https://github.com/pelias/pelias/issues/61)

### Pelias parser and libpostal-service

**library** · by Pelias community · rule and classifier based params · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019 · active

- **What it does:** Pelias's natural-language classification engine for geocoding queries and a Docker libpostal REST service used by Pelias.
- **Good at:** Designed to sit in front of an Elasticsearch geocoder.
- **Weak at:** Tied to the Pelias stack.
- **What people say:** A user reported that parser.solve took very long on queries over 2,000 characters, enough to block the API that called it. Contributions add handling for Dutch address examples, unit numbers, Romanian street prefixes and suffix-less street names such as Broadway.
- **Links:** [Repo](https://github.com/pelias/parser) · [Home](https://github.com/pelias/libpostal-service)
- **Discussion:** [1](https://github.com/pelias/parser/issues/57) · [2](https://github.com/pelias/parser/pull/126) · [3](https://github.com/pelias/parser/pull/87) · [4](https://github.com/pelias/parser/pull/114) · [5](https://github.com/pelias/parser/pull/141)
- **Popularity:** 64 GitHub stars · licence on record: MIT

### Photon

**tool-app** · by Komoot · n/a (search index) params · needs about 8 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2013-08 · active

- **What it does:** Open-source geocoder for OpenStreetMap with search-as-you-type, based on OpenSearch/Elasticsearch.
- **Good at:** Fast autocomplete and typo tolerance.
- **Weak at:** Needs a large index for planet-wide data.
- **What people say:** Photon runs on Elasticsearch, and a pull request migrated its backend to Elasticsearch 5.
- **Links:** [Repo](https://github.com/komoot/photon)
- **Discussion:** [1](https://github.com/komoot/photon/pull/254)
- **Popularity:** 3,231 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/komoot/photon/issues/102)

### pypostal

**library** · by OpenVenues community · n/a (bindings) params · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2016-01 · active

- **What it does:** Python bindings for libpostal's parser and normaliser.
- **Good at:** Easy Python access to libpostal.
- **Weak at:** Requires the compiled libpostal and its data first.
- **Research note (no link, unverified):** The standard way libpostal is used from Python.
- **Links:** [Repo](https://github.com/openvenues/pypostal)
- **Popularity:** 881 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/openvenues/pypostal/issues/23) · [2](https://github.com/openvenues/pypostal/issues/8) · [3](https://github.com/openvenues/pypostal/issues/53) · [4](https://github.com/openvenues/pypostal/issues/13) · [5](https://github.com/openvenues/pypostal/issues/2)

### toponym-19thC-en

**neural-model** · by Living with Machines (Alan Turing Institute) · BERT-base size (about 0.11B) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-4.0 · released 2023-07 · maintained

- **What it does:** BERT token classifier that tags locations, buildings and streets in 19th-century English newspaper text.
- **Good at:** Historical newspaper place names including street and building types.
- **Weak at:** Trained on a few thousand annotated examples; hyphenated names get wrong tags per the card; performance on noisy OCR untested.
- **Research note (no link, unverified):** The card itself spells out the training-data bias toward four English locations.
- **Links:** [Hugging Face](https://huggingface.co/Livingwithmachines/toponym-19thC-en)
- **Popularity:** 2 Hugging Face likes · 216 recent downloads · licence on record: cc-by-4.0

### usaddress

**library** · by DataMade · CRF params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2014-07 · maintained

- **What it does:** Python library that tags US address strings into components with a conditional random field trained with the companion parserator tool.
- **Good at:** Light, fast and retrainable for US addresses.
- **Weak at:** US only; does not validate or normalise; can misparse addresses with person names and extra commas.
- **What people say:** A long thread covers wrong tags when a name and address share commas, and a feature request for normalisation that was pointed to a downstream library.
- **Links:** [Repo](https://github.com/datamade/usaddress)
- **Discussion:** [1](https://github.com/datamade/usaddress/issues/149) · [2](https://github.com/datamade/usaddress/issues/83)
- **Popularity:** 1,638 GitHub stars · licence on record: MIT
- **When not to use it, from the project's page** (picked by a model, not rewritten): “What this cannot do: It cannot identify address components with perfect accuracy, nor can it verify that a given address is correct/valid.” [source](https://github.com/datamade/usaddress)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9282918)

### reddit-ner-place_names

**neural-model** · by community (cjber) · 0.11B params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-09 · stale

- **What it does:** BERT place-name tagger trained on Reddit posts about places.
- **Good at:** Informal text and abbreviated place names.
- **Weak at:** Trained on social media; old.
- **Research note (no link, unverified):** Moderate downloads; no threads found.
- **Links:** [Hugging Face](https://huggingface.co/cjber/reddit-ner-place_names)
- **Popularity:** 8 Hugging Face likes · 1,773 recent downloads · licence on record: mit

## Where to watch

- openvenues/libpostal
- GRAAL-Research on GitHub and the Hub
- OpenStreetMap and OpenAddresses communities
- Living with Machines (Turing Institute)
- r/gis and r/selfhosted geocoder threads
