# Open-source NVR hubs (Scrypted)

*Family: [Ecosystems, hubs & catalogs](README.md) · 7 entries · maturity: mature · researched 2026-12-02*

Network video recorder (NVR) hubs take camera streams, record them, and run detection or alerting on the video, all on a home or small-office machine instead of a vendor cloud.

**Uses:** HomeKit camera bridging; local smart detections; Record RTSP and ONVIF cameras to local disk with motion or object-triggered clips; Run person, vehicle and animal detection on a local GPU, Coral TPU or NPU; Bridge cameras from brands with closed cloud apps into a local dashboard; Send local push or chat alerts when a zone is entered, without a cloud account; Re-stream one camera to several viewers or to HomeKit and WebRTC clients through a relay; Keep a short local event timeline for review and export

## State of play

Most local setups use a small set of mature projects. Frigate and Scrypted are the two most common hubs with object detection, and Frigate is the usual choice for detection-first builds on a GPU or an edge TPU. Viseron and ZoneMinder cover the plugin-style and older-platform cases. Streaming relays such as go2rtc are often placed under a hub so that one camera connection feeds several consumers. Detection quality depends more on camera placement, resolution and the chosen detector than on the hub itself. Recent work has focused on local vision-language descriptions of events, which add a heavier model on top of the detector, and on easier camera discovery and firmware bridging. Several projects in this group are GPL-licensed, so embedding one in a product has different obligations from running it at home.

## What's still missing

Camera firmware changes and brand-specific bridges break often, and most hubs depend on volunteers to fix them. Plugins that add facial recognition or language-model descriptions are heavier than the core detector and are not always documented for small machines. Licence traps: Scrypted's core is open but several add-ons and its cloud features are not, Frigate's name and logo are trademarks even though its code is MIT, and Shinobi's Pro edition is a paid, differently licensed product. Agent DVR is freeware but closed source, so it does not qualify as open source.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Frigate (NVR, open source core)](#frigate-nvr-open-source-core) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, amd, npu | MIT (code); Frigate name and logo are trademarks | active |
| [go2rtc](#go2rtc) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [Kerberos Agent (kerberos.io)](#kerberos-agent-kerberosio) | tool-app | 0.2 GB | ≤16 GB | cpu, phone | MIT | active |
| [Scrypted](#scrypted) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, apple, npu | see LICENSE.md in repo (unverified) | active |
| [Shinobi CE (Community Edition)](#shinobi-ce-community-edition) | tool-app | 1 GB | ≤16 GB | cpu | GPL-3.0 (Community Edition); Pro edition is separately licensed | maintained |
| [Viseron](#viseron) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, npu | MIT | active |
| [ZoneMinder](#zoneminder) | tool-app | 2 GB | ≤16 GB | cpu | GPL-2.0 | active |

## Entries

### Frigate (NVR, open source core)

**tool-app** · by Frigate / Blake Blackshear · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, npu · licence: MIT (code); Frigate name and logo are trademarks · released 2019 · active

- **What it does:** A camera NVR built around object detection, which records only the frames and clips where objects are found.
- **Good at:** Detection-first recording with clear event review and a wide range of detector back ends.
- **Weak at:** Needs a detector accelerator for good frame rates; configuration is file based and takes time to learn.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/blakeblackshear/frigate) · [Home](https://frigate.video)
- **Popularity:** 38,170 GitHub stars · licence on record: MIT

### go2rtc

**tool-app** · by AlexxIT (community) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** A camera stream relay that connects to RTSP and other camera sources once and re-serves them as WebRTC, HLS, MJPEG or HomeKit streams.
- **Good at:** Reduces the load on cameras by keeping one connection and fanning it out to several viewers and hubs.
- **Weak at:** A relay only: it does not record or detect objects, so it must sit under a hub or a viewer.
- **What people say:** Commenters use go2rtc to ingest a single RTSP camera stream and share it with several applications, often alongside Frigate. Another suggests it as a proxy for cameras.
- **Links:** [Repo](https://github.com/AlexxIT/go2rtc) · [Home](https://go2rtc.org)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49519037) · [2](https://news.ycombinator.com/item?id=49528067)

### Kerberos Agent (kerberos.io)

**tool-app** · by Kerberos.io · needs about 0.2 GB of memory (estimate) · runs on cpu, phone · licence: MIT · released 2020 · active

- **What it does:** A lightweight agent that turns an IP camera or device into a recorder that can stream and upload clips to a hub.
- **Good at:** Very low footprint and easy to run on a small board next to a camera.
- **Weak at:** Detection features and integrations are narrower than full NVR hubs.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/kerberos-io/agent) · [Home](https://doc.kerberos.io)
- **Popularity:** 1,135 GitHub stars · licence on record: MIT

### Scrypted

**tool-app** · by koush · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple, npu · licence: see LICENSE.md in repo (unverified) · released 2021 · active

- **What it does:** Home video integration platform and NVR with smart detections and bridging to HomeKit, Google Home and Alexa.
- **Good at:** Getting cheap cameras into HomeKit Secure Video style workflows.
- **Weak at:** Detection plugins and their licences vary and were not verified here.
- **What people say:** Users run Scrypted to bridge cameras into HomeKit and proxy their streams, often with cheap ONVIF cameras and an Apple TV as the HomeKit hub. One user found a Hikvision doorbell's button and call state never reached HomeKit and had to poll it with a script.
- **Links:** [Repo](https://github.com/koush/scrypted)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49982554) · [2](https://news.ycombinator.com/item?id=49053289) · [3](https://github.com/koush/scrypted/issues/533)
- **Popularity:** 6,069 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Scrypted is a high performance home video integration platform and NVR with smart detections.” [source](https://github.com/koush/scrypted)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49714425) · [2](https://news.ycombinator.com/item?id=49528067) · [3](https://github.com/koush/scrypted/issues/878)

### Shinobi CE (Community Edition)

**tool-app** · by Shinobi Systems · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 (Community Edition); Pro edition is separately licensed · released unknown · maintained

- **What it does:** A Node.js video surveillance server with recording, streaming and a plugin system for detection.
- **Good at:** Runs on modest hardware and supports many camera types through its web interface.
- **Weak at:** Community edition receives slower updates than the Pro edition, and community pull requests are not always merged.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ShinobiCCTV/Shinobi) · [Home](https://shinobi.video)

### Viseron

**tool-app** · by Viseron contributors (roflcoopter) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: MIT · released 2020-08 · active

- **What it does:** A self-hosted NVR that adds object detection and a component system so users can switch detectors and notifiers.
- **Good at:** Modular design with a web interface and per-camera detection settings.
- **Weak at:** Smaller community than Frigate, so fewer ready-made integrations.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/roflcoopter/viseron) · [Home](https://viseron.netlify.app)
- **Popularity:** 3,749 GitHub stars · licence on record: MIT

### ZoneMinder

**tool-app** · by ZoneMinder community · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 2013 · active

- **What it does:** A long-running Linux NVR for capturing, recording and motion-analysing many cameras, with a plugin ecosystem for extra analysis.
- **Good at:** Mature recording and zone-based motion detection that has run for many years on modest hardware.
- **Weak at:** Machine-learning analysis depends on separate add-ons (for example community event-notification bridges), which add setup work; the interface is dated.
- **What people say:** Older commenters (2009 to 2015) describe ZoneMinder as free and fairly good: not pretty, but functional and hackable. One used it with old phone cameras through an IP Webcam app.
- **Links:** [Repo](https://github.com/ZoneMinder/zoneminder) · [Home](https://zoneminder.readthedocs.io)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9443711) · [2](https://news.ycombinator.com/item?id=8649067)
- **Popularity:** 6,007 GitHub stars · licence on record: GPL-2.0

## Where to watch

- github.com/koush/scrypted
- <https://docs.frigate.video>
- <https://github.com/blakeblackshear/frigate/discussions>
- <https://github.com/koush/scrypted/discussions>
- <https://github.com/roflcoopter/viseron/discussions>
