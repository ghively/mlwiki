# Geocoding and routing (non-ML infrastructure)

*Family: [Geospatial & earth observation](README.md) · 23 entries · maturity: mature · researched 2026-12-02*

Turns addresses and place names into coordinates (and back), plans routes over road, rail and path networks, and solves delivery and scheduling problems, almost entirely with indexes and graph algorithms rather than neural networks.

**Uses:** Address search and reverse geocoding for apps; Turn-by-turn and offline navigation; Isochrones and travel-time matrices; Multi-stop delivery and vehicle routing; Transit trip planning; Cleaning and parsing messy address strings

## State of play

Everything here runs on OpenStreetMap data and fits regional use on a small server; the planet-scale deployments are what need big hardware (Nominatim recommends 128 GB RAM and 1 TB of fast disk for a full planet import, Photon about 95 GB of disk and 64 GB RAM). For routing the default engines are OSRM (BSD-2, contraction hierarchies or multi-level Dijkstra), Valhalla (MIT, tiled, with isochrones and map matching) and GraphHopper (Apache-2.0, open core with commercial APIs), with OpenRouteService (GPL-3.0) and BRouter (MIT, offline bicycle routing) as alternatives; MOTIS and OpenTripPlanner cover public transit. For geocoding, Nominatim and Photon are the common self-hosted pair, Pelias is the modular Elasticsearch option, and Addok serves the French national address base. The only place statistics creep in is address parsing: libpostal is a CRF model of about 1.8 GB, and deepparse is a small neural alternative. For vehicle routing, OR-Tools and VROOM sit on top of a routing engine's matrix. Offline apps (CoMaps, Organic Maps, OsmAnd) package the same ideas for phones. Practitioners mostly complain about import time and disk, public demo servers going down or rate limiting, and build breakages tied to OSM data changes. Lighter address parsing options exist beside libpostal: usaddress (CRF, US only) is tiny, and Mordecai 3 handles free-text place recognition and resolution. Conveyal R5 covers accessibility analysis, which the turn-by-turn routers do not.

## What's still missing

Nothing missing in the open infrastructure itself. The only ML-shaped gap is a small, maintained neural address parser and geocoder that matches libpostal quality while running in a browser or phone; libpostal's 1.8 GB model and its Windows and Apple-silicon rough edges are the common complaints.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Addok](#addok) | classical-method | 4 GB | ≤16 GB | cpu | MIT | maintained |
| [BRouter](#brouter) | classical-method | 1 GB | ≤16 GB | cpu, phone | MIT | active |
| [CoMaps](#comaps) | tool-app | 1 GB | ≤16 GB | phone, cpu, apple | Apache-2.0 | active |
| [Conveyal R5](#conveyal-r5) | library | 4 GB | ≤16 GB | cpu | MIT | active |
| [deepparse](#deepparse) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [GraphHopper](#graphhopper) | classical-method | 4 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [libpostal](#libpostal) | classical-method | 2 GB | ≤16 GB | cpu | MIT (training data mostly ODbL or CC-BY) | maintained |
| [Mordecai 3](#mordecai-3) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [MOTIS](#motis) | classical-method | 4 GB | ≤16 GB | cpu | MIT | active |
| [Nominatim](#nominatim) | classical-method | 2 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [OpenRouteService](#openrouteservice) | classical-method | 4 GB | ≤16 GB | cpu | GPL-3.0 and LGPL-3.0 | active |
| [OpenTripPlanner](#opentripplanner) | classical-method | 8 GB | ≤16 GB | cpu | LGPL-3.0 | active |
| [OR-Tools](#or-tools) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Organic Maps](#organic-maps) | tool-app | 1 GB | ≤16 GB | phone | Apache-2.0 code; map data files under a separate data licence; derivatives must credit the project | maintained |
| [OsmAnd](#osmand) | tool-app | 1 GB | ≤16 GB | phone | open source (GitHub reports no standard licence tag); free app is limited to 16 map downloads, paid OsmAnd+ and Pro add features | active |
| [OSMnx](#osmnx) | library | 2 GB | ≤16 GB | cpu | MIT | active |
| [OSRM (Open Source Routing Machine)](#osrm-open-source-routing-machine) | classical-method | 4 GB | ≤16 GB | cpu | BSD-2-Clause | active |
| [Pelias](#pelias) | classical-method | 8 GB | ≤16 GB | cpu | MIT | active |
| [pgRouting](#pgrouting) | library | 2 GB | ≤16 GB | cpu | GPL-2.0-or-later (some parts Boost and MIT) | active |
| [Photon](#photon) | classical-method | 8 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [usaddress](#usaddress) | library | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [Valhalla](#valhalla) | classical-method | 4 GB | ≤16 GB | cpu, phone | MIT | active |
| [VROOM](#vroom) | classical-method | 1 GB | ≤16 GB | cpu | BSD-2-Clause | active |

## Entries

### Addok

**classical-method** · by Yohan Boniface and French open-data community · n/a (Redis-based address index) params · needs about 4 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · maintained

- **What it does:** Address search engine that powers France's national address database service: fuzzy matching, autocomplete, geographic bias, CSV batch geocoding; plugins for French language, trigrams and SQLite or PostgreSQL storage.
- **Good at:** Fast (claims about 2,000 searches a second); a full 26-million-address import in about 15 minutes.
- **Weak at:** Needs Redis 7.2 to 8.0; memory needs not stated; ranking method not documented in the README; last commit December 2025.
- **What people say:** Used to replace Google Maps address autocomplete, where exact matches were found accurately but the autocomplete ordering and results differed and needed tuning to favour cities.
- **Links:** [Repo](https://github.com/addok/addok)
- **Discussion:** [1](https://github.com/addok/addok/issues/492)
- **Popularity:** 388 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Addok is a powerful geocoding engine that indexes your address data and exposes it through a clean HTTP API.” [source](https://github.com/addok/addok)
- **Discussions that name it:** [1](https://github.com/addok/addok/issues/291) · [2](https://github.com/addok/addok/issues/381)

### BRouter

**classical-method** · by Arndt Brenschede and community · n/a (5x5 degree rd5 segment files) params · needs about 1 GB of memory (estimate) · runs on cpu, phone · licence: MIT · released unknown · active

- **What it does:** Configurable offline OSM router with elevation awareness, strong on bicycle and energy-based car profiles; runs on Java and Android and serves as the routing engine for Locus Map and OsmAnd.
- **Good at:** Excellent for cycling and hiking; tiny heap by default (128 MB in the Docker image); weekly prebuilt segments.
- **Weak at:** You must download or build segment files; Android build needs the SDK; one request at a time by default.
- **What people say:** Praised for its many tuning points, with custom weights and a minimum-elevation profile on brouter.de. One bikepacker says they prefer OsmAnd but can install BRouter as its routing engine.
- **Links:** [Repo](https://github.com/abrensch/brouter) · [Home](https://brouter.de/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49977305) · [2](https://news.ycombinator.com/item?id=49975961) · [3](https://news.ycombinator.com/item?id=49464321)
- **Popularity:** 760 GitHub stars · licence on record: MIT

### CoMaps

**tool-app** · by CoMaps community · n/a (offline map files) params · needs about 1 GB of memory (estimate) · runs on phone, cpu, apple · licence: Apache-2.0 · released unknown · active

- **What it does:** Free offline-first maps and navigation app on OpenStreetMap data, a community fork of Organic Maps with walking, cycling and driving guidance, offline Wikipedia and subway directions, on Android, iOS, macOS and Linux.
- **Good at:** Fully offline, no tracking; community governance; main repo on Codeberg with a GitHub mirror.
- **Weak at:** Funded by donations; less polished transit than commercial apps.
- **What people say:** Reported to work well on GrapheneOS, Android Auto and the Flatpak desktop app, and one user says it beats Google Maps in their area. Reported strengths include offline Wikipedia articles and finding remote walking paths, while complaints cover weaker POI data than Google or Apple, odd behaviour on GrapheneOS in one report, and the need for performance work on a Librem 5.
- **Links:** [Repo](https://github.com/comaps/comaps)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50512989) · [2](https://news.ycombinator.com/item?id=50427914) · [3](https://news.ycombinator.com/item?id=50426455) · [4](https://news.ycombinator.com/item?id=50386508) · [5](https://news.ycombinator.com/item?id=50623242)
- **Popularity:** 663 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A community-led free & open source maps app based on OpenStreetMap, built for transparency, privacy, and not-for-profit values.” [source](https://github.com/comaps/comaps)

### Conveyal R5

**library** · by Conveyal · needs about 4 GB of memory (estimate) · runs on cpu · licence: MIT · released 2015 · active

- **What it does:** Multimodal transit and walking/biking accessibility router (Java) that computes travel times from many origins at once.
- **Good at:** Fast isochrone and accessibility calculations over GTFS plus OSM, the engine behind Conveyal Analysis.
- **Weak at:** Memory grows with network size; not a turn-by-turn navigation server.
- **What people say:** Development threads describe its typical uses: a scenario editor with regional accessibility computation, bootstrap medians for regional analysis, and cost rasters with bike level-of-traffic-stress taken from shapefiles.
- **Links:** [Repo](https://github.com/conveyal/r5)
- **Discussion:** [1](https://github.com/conveyal/r5/pull/207) · [2](https://github.com/conveyal/r5/pull/202) · [3](https://github.com/conveyal/r5/pull/263) · [4](https://github.com/conveyal/r5/pull/782)
- **Popularity:** 410 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “R5 is the routing engine for Conveyal, a web-based system that allows users to create transportation scenarios and evaluate them in terms of cumulative opportunities accessibility indicators.” “R5 handles both scheduled public transit and headway-based lines, using novel methods to characterize variation and uncertainty in travel times.” [source](https://github.com/conveyal/r5)
- **Discussions that name it:** [1](https://github.com/conveyal/r5/pull/732)

### deepparse

**neural-model** · by GRAAL Research (Laval University) · FastText and BPEmb Seq2Seq models, plus Model2Vec variants of 8M and 32M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020-10 · active

- **What it does:** Neural address parser for many countries (trained on 20 countries, zero-shot on more) with a CLI, a FastAPI service and retraining tools; a lighter and retrainable alternative to libpostal.
- **Good at:** Retrainable on your own address data; small Model2Vec options; supports recent Python and PyTorch.
- **Weak at:** Zero-shot quality varies a lot by country; evaluation data from 2020 can no longer be downloaded; memory needs not stated.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/GRAAL-Research/deepparse)
- **Popularity:** 362 GitHub stars · licence on record: MIT

### GraphHopper

**classical-method** · by GraphHopper GmbH · n/a (Java engine: contraction hierarchies, flexible and hybrid modes) params · needs about 4 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** Java routing library and server with speed mode, flexible custom profiles and public transit (GTFS), plus map matching; the company sells hosted APIs and route optimisation built on the open parts.
- **Good at:** Embeddable in closed-source products; custom profiles per request; good docs.
- **Weak at:** Offline mobile routing is no longer officially supported; route optimisation (jsprit-based) is a commercial API; memory guidance not in the README.
- **What people say:** One bike-routing site ran two GraphHopper servers in production and found them fast even without contraction hierarchies, with odd routes no more frequent than with Google Maps. The core router is open source and based on OpenStreetMap, and custom YAML weighting profiles were an alpha feature in early versions before the format changed in version 3.0.
- **Links:** [Repo](https://github.com/graphhopper/graphhopper)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9062445) · [2](https://news.ycombinator.com/item?id=9604731) · [3](https://github.com/graphhopper/graphhopper/pull/1841)
- **Popularity:** 6,844 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Use isochrones to calculate and visualize the reachable area for a certain travel mode.” [source](https://github.com/graphhopper/graphhopper)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9672065)

### libpostal

**classical-method** · by openvenues (Al Barrentine) · CRF address parser and normaliser, about 1.8 GB of model data params · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT (training data mostly ODbL or CC-BY) · released unknown · maintained

- **What it does:** C library that parses street addresses into parts and normalises them across 60+ languages, trained on OpenStreetMap and other open data with a conditional random field; bindings for Python, Go, Java, Node, Ruby, PHP and R.
- **Good at:** Fast (tens of thousands of addresses per second per thread); worldwide languages; low-memory design target.
- **Weak at:** Does not geocode or validate; a few GB of data to download; Apple ARM builds need a slower flag; Windows is a low priority; some countries parse poorly.
- **What people say:** Open issues cover odd parses of Russian addresses, a request to split the data files by country and language for mobile use, and 'No such file or directory' failures finding the data directory.
- **Links:** [Repo](https://github.com/openvenues/libpostal)
- **Discussion:** [1](https://github.com/openvenues/libpostal/issues/138) · [2](https://github.com/openvenues/libpostal/issues/132) · [3](https://github.com/openvenues/libpostal/issues/352)
- **Popularity:** 4,932 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This library helps convert the free-form addresses that humans use into clean normalized forms suitable for machine comparison and full-text indexing.” [source](https://github.com/openvenues/libpostal)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44509591) · [2](https://news.ycombinator.com/item?id=44508483) · [3](https://news.ycombinator.com/item?id=44506770) · [4](https://news.ycombinator.com/item?id=44506687)

### Mordecai 3

**neural-model** · by Andrew Halterman · small spaCy plus transformer pipeline params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-03 · active

- **What it does:** Full-text geoparsing: finds place names in text and resolves them to GeoNames entries, with event geolocation.
- **Good at:** Free, local alternative to commercial geoparsers; handles ambiguous toponyms by context.
- **Weak at:** Tied to GeoNames coverage; setup needs a GeoNames index (Elasticsearch in older versions).
- **Research note (no link, unverified):** About 95 stars, pushed Oct 2026.
- **Links:** [Repo](https://github.com/ahalterman/mordecai3)
- **Popularity:** 95 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “It uses spaCy to identify place names in text, retrieves candidate geolocations from the Geonames gazetteer running in a local Elasticsearch index, and ranks the candidate results using a neural model trained on around 6,000 gold standard training examples.” [source](https://github.com/ahalterman/mordecai3)

### MOTIS

**classical-method** · by motis-project (TU Darmstadt and contributors) · needs about 4 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** Multimodal planner covering walking, cycling, shared mobility and public transit from one OSM file plus GTFS, NeTEx and realtime feeds, with geocoding and tiles built in; it powers the Transitous public instance.
- **Good at:** Low memory use by design (a year of timetables with little more RAM than a month); a single REST API; MIT.
- **Weak at:** Smaller community than OpenTripPlanner; Transitous has a usage policy for apps.
- **What people say:** KDE Itinerary is described as getting better and better, and it is built on MOTIS and Transitous. One report says walking routing data for MOTIS runs to hundreds of gigabytes, while another says geocoding alone is far smaller, and the maintainer plans NeTEx, SIRI and OJP support.
- **Links:** [Repo](https://github.com/motis-project/motis)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49455964) · [2](https://news.ycombinator.com/item?id=43966808) · [3](https://news.ycombinator.com/item?id=47442852) · [4](https://news.ycombinator.com/item?id=43772786)
- **Popularity:** 638 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45536999)

### Nominatim

**classical-method** · by OpenStreetMap Nominatim developers · n/a (PostgreSQL and PostGIS search index) params · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released unknown · active

- **What it does:** The reference OpenStreetMap geocoder: free-text and structured address search plus reverse geocoding backed by PostgreSQL.
- **Good at:** Authoritative OSM semantics; regional extracts are small; large community.
- **Weak at:** A planet import needs 128 GB or more RAM, 1 TB of disk and 2.5 to 4-5 days; minimum 2 GB or the install fails; relations and address units are long-standing feature gaps.
- **What people say:** Long-running issues include out-of-memory failures during node cache import, requests to search route relations, and addr:unit support for apartment blocks.
- **Links:** [Repo](https://github.com/osm-search/Nominatim) · [Home](https://nominatim.org/)
- **Discussion:** [1](https://github.com/osm-search/Nominatim/issues/306) · [2](https://github.com/osm-search/Nominatim/issues/413) · [3](https://github.com/osm-search/Nominatim/issues/587)
- **Popularity:** 4,586 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9295650) · [2](https://news.ycombinator.com/item?id=9281504) · [3](https://news.ycombinator.com/item?id=9281344) · [4](https://news.ycombinator.com/item?id=9281335)

### OpenRouteService

**classical-method** · by HeiGIT (Heidelberg University) · needs about 4 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 and LGPL-3.0 · released unknown · active

- **What it does:** Directions, isochrones, matrices, snapping and graph export for many profiles (including wheelchair and heavy goods), self-hostable with Docker; optimisation comes from VROOM.
- **Good at:** Rich accessibility and heavy-vehicle profiles; ready Docker compose with a Heidelberg test extract.
- **Weak at:** Copyleft licence; RAM guidance not in the README; nightly builds warned against.
- **What people say:** One user says it generates long routes in seconds and works well as an online routing engine for OsmAnd. Others note it can be self-hosted but relies on Pelias for geocoding, which is outside its repository, and someone comparing self-hosted isochrone tools found few experience reports on it next to Valhalla and OpenTripPlanner.
- **Links:** [Repo](https://github.com/GIScience/openrouteservice)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43963851) · [2](https://news.ycombinator.com/item?id=43775867) · [3](https://news.ycombinator.com/item?id=43092048) · [4](https://news.ycombinator.com/item?id=43772538)
- **Popularity:** 2,000 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Openrouteservice is a highly customizable, performant routing service written in Java.” [source](https://github.com/GIScience/openrouteservice)

### OpenTripPlanner

**classical-method** · by OpenTripPlanner community · n/a (Java server, GraphQL API) params · needs about 8 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released 2009 · active

- **What it does:** Multimodal trip planner focused on scheduled transit combined with walking, cycling, bike share and ride hailing, built from GTFS and OSM with real-time updates.
- **Good at:** The standard for agency trip planners; very active; performance tests on every merge.
- **Weak at:** Java heap sizing needed per region (not stated in the README); only version 2 is supported.
- **What people say:** Called the usual go-to open trip planner that provides the needed features, though its front end was seen as needing a revamp. One person found it slower on ARM hardware than on x86 servers, and another used it to translate GTFS data.
- **Links:** [Repo](https://github.com/opentripplanner/OpenTripPlanner)
- **Discussion:** [1](https://news.ycombinator.com/item?id=7715923) · [2](https://news.ycombinator.com/item?id=7216477) · [3](https://news.ycombinator.com/item?id=9339448) · [4](https://news.ycombinator.com/item?id=7677884)
- **Popularity:** 2,791 GitHub stars

### OR-Tools

**library** · by Google · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** Operations-research solver suite: CP-SAT constraint programming, vehicle routing and TSP, linear and mixed-integer programming, flows and assignment, with Python, C++, C# and Java bindings.
- **Good at:** Industrial-strength routing and scheduling solver; free; very active.
- **Weak at:** You must supply the travel-time matrix (for example from OSRM); steep modelling learning curve.
- **What people say:** Used for factory job-shop scheduling with the CP-SAT solver, where per-machine work shifts are modelled as allowed time periods for tasks.
- **Links:** [Repo](https://github.com/google/or-tools)
- **Discussion:** [1](https://github.com/google/or-tools/issues/1223)
- **Popularity:** 14,492 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google/or-tools/issues/1862) · [2](https://github.com/google/or-tools/issues/1421)

### Organic Maps

**tool-app** · by Organic Maps project · n/a (offline .mwm map files) params · needs about 1 GB of memory (estimate) · runs on phone · licence: Apache-2.0 code; map data files under a separate data licence; derivatives must credit the project · released unknown · maintained

- **What it does:** Privacy-first offline maps and GPS app for hiking, cycling and driving on Android and iOS with fast offline search and turn-by-turn voice guidance.
- **Good at:** Fast, small, offline; very widely installed.
- **Weak at:** The README says donations fall far short and feature development is limited by funding; the CoMaps fork exists as a community alternative.
- **What people say:** Some report it works flawlessly with no noticeable problems. One report says it behaved oddly on GrapheneOS, and another says CoMaps was forked from it after it added ads.
- **Links:** [Repo](https://github.com/organicmaps/organicmaps) · [Home](https://organicmaps.app/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49885657) · [2](https://news.ycombinator.com/item?id=49884543) · [3](https://news.ycombinator.com/item?id=49883707) · [4](https://news.ycombinator.com/item?id=49891980)
- **Popularity:** 16,235 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Organic Maps is a privacy-first offline maps & GPS app for hiking, cycling, biking, and driving.” [source](https://github.com/organicmaps/organicmaps)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50387828) · [2](https://news.ycombinator.com/item?id=49920544)

### OsmAnd

**tool-app** · by OsmAnd · n/a (offline map files) params · needs about 1 GB of memory (estimate) · runs on phone · licence: open source (GitHub reports no standard licence tag); free app is limited to 16 map downloads, paid OsmAnd+ and Pro add features · released unknown · active

- **What it does:** Offline OpenStreetMap navigation with car, bike and pedestrian routing, search by address, type or coordinates, and plugins for contour lines and more.
- **Good at:** Deep customisation and routing options; huge commit history.
- **Weak at:** Free version caps map downloads and omits Wikipedia POIs; paid features for contours.
- **What people say:** Praised as brilliant and free, with offline Wikipedia, topographic maps, speed camera warnings, and offline routing that suits rural trips. Complaints centre on a UI that some found hard to use and an open feature request for Android Auto support.
- **Links:** [Repo](https://github.com/osmandapp/OsmAnd) · [Home](https://osmand.net/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9994951) · [2](https://news.ycombinator.com/item?id=9994728) · [3](https://news.ycombinator.com/item?id=9994610) · [4](https://news.ycombinator.com/item?id=9994617) · [5](https://news.ycombinator.com/item?id=9995028) · [6](https://github.com/osmandapp/OsmAnd/issues/3391)
- **Popularity:** 6,173 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “OsmAnd (OSM Automated Navigation Directions) is a map and navigation application with access to the free, worldwide, and high-quality OpenStreetMap (OSM) database.” “Via your device's GPS, OsmAnd offers routing, with optical and voice guidance, for car, bike, and pedestrian usage.” [source](https://github.com/osmandapp/OsmAnd)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This project aims at providing comfortable map viewing and navigation (routing) application for mobile devices.” “Via your device's GPS, OsmAnd offers routing, with optical and voice guidance, for car, bike, and pedestrian usage.” [source](https://github.com/osmandapp/OsmAnd)

### OSMnx

**library** · by Geoff Boeing · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** Python library to download, model, analyse and visualise street networks and other OSM features, with shortest-path routing, speeds and travel times in one line of code.
- **Good at:** Fastest way to get a routable graph into Python for research or prototyping; actively maintained and cited.
- **Weak at:** In-memory NetworkX graphs do not scale to continents; OSM attribution required.
- **What people say:** Called one of the most academically complete packages for OSM work and a really useful Python tool for processing OSM data. People use it for street-network visualisations, and one suggests pairing it with a local Overpass server for native queries.
- **Links:** [Repo](https://github.com/gboeing/osmnx)
- **Discussion:** [1](https://news.ycombinator.com/item?id=28305868) · [2](https://news.ycombinator.com/item?id=40702762) · [3](https://news.ycombinator.com/item?id=41173127) · [4](https://news.ycombinator.com/item?id=34084321)
- **Popularity:** 5,915 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “OSMnx is a Python package to easily download, model, analyze, and visualize street networks and other geospatial features from OpenStreetMap.” [source](https://github.com/gboeing/osmnx)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41173299)

### OSRM (Open Source Routing Machine)

**classical-method** · by Project OSRM · n/a (contraction hierarchies or multi-level Dijkstra) params · needs about 4 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released unknown · active

- **What it does:** Very fast C++ routing for OpenStreetMap with Lua profiles for car, bike and foot, distance and duration tables, map matching and trip optimisation.
- **Good at:** Speed and huge distance matrices; simple Docker use; active development.
- **Weak at:** RAM for planet-scale not stated in the README; a Mexico-sized extract takes about 30 minutes to process; Node and Python bindings are read-only.
- **What people say:** The most-commented issues are historic: requests for a Google-style distance matrix (now supported), distances in table results, and relation support in Lua profiles.
- **Links:** [Repo](https://github.com/Project-OSRM/osrm-backend) · [Home](http://project-osrm.org/)
- **Discussion:** [1](https://github.com/Project-OSRM/osrm-backend/issues/544) · [2](https://github.com/Project-OSRM/osrm-backend/issues/1353)
- **Popularity:** 8,263 GitHub stars · licence on record: BSD-2-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “High performance routing engine written in C++ designed to run on OpenStreetMap data.” [source](https://github.com/Project-OSRM/osrm-backend)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9664513) · [2](https://news.ycombinator.com/item?id=9661800)

### Pelias

**classical-method** · by Geocode Earth and community · n/a (Elasticsearch plus importers, libpostal, PIP and placeholder services) params · needs about 8 GB of memory (estimate) · runs on cpu · licence: MIT · released 2013 · active

- **What it does:** Modular open geocoder combining OSM, OpenAddresses, Who's on First and GeoNames, with libpostal address parsing and address interpolation; no API keys needed when self-hosted.
- **Good at:** Best address coverage when you add OpenAddresses; Docker setup builds a Portland test instance in under 30 minutes.
- **Weak at:** Many moving services; hardware figures not given in the README (planet is large); project asks that AI-assisted contributions be disclosed.
- **What people say:** Praised as an open-source geocoder that was improving quickly, but self-hosting was hard, with the install relying on a Chef cookbook that one person had to read through to understand. One report says it does not return rural Czech addresses that have no street name, and another says serious self-hosted search needs several layers including Pelias with OpenAddresses, which is costly to run.
- **Links:** [Repo](https://github.com/pelias/pelias)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9281349) · [2](https://news.ycombinator.com/item?id=7733399) · [3](https://news.ycombinator.com/item?id=48810895) · [4](https://github.com/pelias/pelias/issues/642)
- **Popularity:** 3,609 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “It turns addresses and place names into geographic coordinates, and turns geographic coordinates into places and addresses.” [source](https://github.com/pelias/pelias)

### pgRouting

**library** · by pgRouting community · n/a (PostgreSQL extension) params · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-2.0-or-later (some parts Boost and MIT) · released unknown · active

- **What it does:** Adds routing and network analysis to PostGIS: Dijkstra variants, A-star, Yen's k-shortest paths, driving distance, travelling salesman and more, called from SQL.
- **Good at:** Routing next to your data in the database; good for custom networks (utilities, rail).
- **Weak at:** Not as fast as dedicated engines for continental road routing; requires PostGIS and a supported PostgreSQL.
- **What people say:** One builder reports routing across the whole OSM dataset with fast queries, but found the documentation poor and errors hard to chase. Opinion is split: one says serious users rarely adopt it, while another says pgRouting or OSRM is usually the choice for worldwide-scale routing.
- **Links:** [Repo](https://github.com/pgRouting/pgrouting)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9082934) · [2](https://news.ycombinator.com/item?id=9060173) · [3](https://news.ycombinator.com/item?id=9062659)
- **Popularity:** 1,448 GitHub stars · licence on record: GPL-2.0

### Photon

**classical-method** · by Komoot · n/a (OpenSearch index built from Nominatim data) params · needs about 8 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** Fast search-as-you-type geocoder over OpenStreetMap with typo tolerance, multilingual names, location bias and reverse geocoding; weekly prebuilt database dumps are published.
- **Good at:** Forgiving, fast, autocomplete-friendly; world or country dumps skip the import.
- **Weak at:** Planet database is about 95 GB growing about 10 percent a year; 64 GB RAM recommended for planet (less possible with a larger heap and enough free RAM to avoid swapping); the database dump must match the Photon version.
- **What people say:** The longest GitHub thread is a closed feature request asking for more OSM address fields, such as state, in query results.
- **Links:** [Repo](https://github.com/komoot/photon)
- **Discussion:** [1](https://github.com/komoot/photon/issues/102)
- **Popularity:** 3,231 GitHub stars · licence on record: Apache-2.0

### usaddress

**library** · by DataMade · n/a (CRF) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2014 · maintained

- **What it does:** Statistical parser that splits a US address string into labelled parts, using a conditional random field.
- **Good at:** Tiny, fast, pure Python and pip-installable; a far lighter alternative to libpostal for US-only data.
- **Weak at:** US addresses only; cannot normalise or geocode.
- **What people say:** Described as a principled CRF-based parser trained on tagged data that worked well enough for one user's projects, though it covers only US addresses. A reported bug is that commas inside a name plus address string produce wrong recipient and address tags.
- **Links:** [Repo](https://github.com/datamade/usaddress)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9282918) · [2](https://github.com/datamade/usaddress/issues/149)
- **Popularity:** 1,638 GitHub stars · licence on record: MIT
- **When not to use it, from the project's page** (picked by a model, not rewritten): “What this cannot do: It cannot identify address components with perfect accuracy, nor can it verify that a given address is correct/valid.” [source](https://github.com/datamade/usaddress)

### Valhalla

**classical-method** · by Valhalla community (originally Mapzen) · n/a (tiled hierarchical graph) params · needs about 4 GB of memory (estimate) · runs on cpu, phone · licence: MIT · released unknown · active

- **What it does:** Routing engine with time and distance matrices, isochrones, elevation sampling, map matching, tour optimisation and multimodal routes, built on tiles designed for a small memory footprint and regional extracts.
- **Good at:** Low-memory tile design; isochrones and map matching; dynamic costing; MIT licence.
- **Weak at:** Windows support is partial; tile builds have broken on new OSM data; large matrices have shown memory growth in the past.
- **What people say:** Heavily commented issues include a North America build failing at a specific OSM update sequence, the public FOSSGIS demo instance going down, and a memory leak when computing matrices over 250.
- **Links:** [Repo](https://github.com/valhalla/valhalla)
- **Discussion:** [1](https://github.com/valhalla/valhalla/issues/5521) · [2](https://github.com/valhalla/valhalla/issues/6067) · [3](https://github.com/valhalla/valhalla/issues/3556)
- **Popularity:** 6,511 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9880524) · [2](https://news.ycombinator.com/item?id=9672105)

### VROOM

**classical-method** · by Verso and VROOM project · n/a (C++20 heuristic solver) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released unknown · active

- **What it does:** Route optimisation engine for TSP, capacitated and time-window VRP and pickup-and-delivery problems with skills, breaks and multiple depots; works with OSRM, OpenRouteService and Valhalla.
- **Good at:** Fast good-enough solutions; simple JSON API; pairs with open routing engines.
- **Weak at:** Heuristic, not exact; latest cited release is v1.14 from 2024.
- **What people say:** Praised for excellent performance, with one user calling it an amazing project. An early request asked for time-window support for jobs.
- **Links:** [Repo](https://github.com/VROOM-Project/vroom)
- **Discussion:** [1](https://github.com/VROOM-Project/vroom/issues/113)
- **Popularity:** 1,932 GitHub stars · licence on record: BSD-2-Clause

## Where to watch

- osm-search/Nominatim and komoot/photon releases
- Project-OSRM/osrm-backend
- valhalla/valhalla
- motis-project and Transitous
- pelias/pelias and openvenues/libpostal
- OpenStreetMap community forum and r/openstreetmap, r/gis
