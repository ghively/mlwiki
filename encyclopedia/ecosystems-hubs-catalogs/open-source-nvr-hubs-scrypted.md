# Open-source NVR hubs (Scrypted)

*Family: [Ecosystems, hubs & catalogs](README.md) · 1 entries · maturity: mature · researched 2026-12-02*

Platforms that wrap cameras and local detectors into one self-hosted NVR/automation hub.

**Uses:** HomeKit camera bridging; local smart detections

## State of play

Scrypted is a very active home video integration platform and NVR with smart detections and HomeKit/Google/Alexa bridging (about 6k stars, thousands of commits). Its licence is linked from LICENSE.md in the repo and was not confirmed in this pass, so check before redistributing. It sits next to Frigate, Viseron and Double Take as a middle layer.

## What's still missing

Plugin-level detector models and licences not enumerated.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Scrypted](#scrypted) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, apple, npu | see LICENSE.md in repo (unverified) | active |

## Entries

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

## Where to watch

- github.com/koush/scrypted
