#!/usr/bin/env python3
"""Family links between models, from the metadata their authors declare on Hugging Face. Free: no language model.

Usage: python3 tools/links.py [--cache meta.json] [--refresh]
Writes research/family.json ({repo: [[relation, other repo], ...]}). Then run tools/build_pages.py.
"""
import argparse
import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "research" / "family.json"
RELATIONS = ("finetune", "quantized", "adapter", "merge")
REPO = re.compile(r"[A-Za-z0-9][\w.-]{0,95}/[A-Za-z0-9][\w.-]{0,95}")


def repo(entry):
    url = (entry.get("links") or {}).get("hf") or ""
    m = re.match(r"https?://(?:huggingface\.co|hf\.co)/(?!datasets/|spaces/|collections/)([^/?#]+/[^/?#]+)", url)
    return m.group(1) if m and REPO.fullmatch(m.group(1)) else None


def relations(meta):
    """Keep only well-formed repo names and the relations the hub itself defines: this is text authors typed."""
    out = {}
    for name, d in meta.items():
        typed, bare = [], []
        for tag in d.get("tags") or []:
            parts = tag.split(":")
            if parts[0] != "base_model" or not REPO.fullmatch(parts[-1]):
                continue
            if len(parts) == 3 and parts[1] in RELATIONS:
                typed.append([parts[1], parts[2]])
            elif len(parts) == 2:
                bare.append(["built_on", parts[1]])
        known = {other for _, other in typed}
        found = typed + [b for b in bare if b[1] not in known and not any(len(t.split(":")) == 3 for t in d.get("tags") or [])]
        newer = d.get("new_version")
        if isinstance(newer, str) and REPO.fullmatch(newer):
            found.append(["superseded_by", newer])
        found = [f for i, f in enumerate(found) if f[1] != name and f not in found[:i]]
        if found:
            out[name] = found[:8]
    return out


def fetch(name, waits=(30, 120, 300)):
    req = urllib.request.Request("https://huggingface.co/api/models/" + name, headers={"User-Agent": "mlwiki-research-agent"})
    for wait in (*waits, None):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                d = json.load(r)
            card = d.get("cardData") or {}
            return {"tags": [t for t in d.get("tags", []) if t.split(":")[0] in ("base_model", "license")], "new_version": card.get("new_version")}
        except urllib.error.HTTPError as e:
            if e.code != 429 or wait is None:
                return {"err": e.code}
            time.sleep(wait)
        except (OSError, ValueError) as e:
            return {"err": type(e).__name__}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--cache", default=str(ROOT / "agent" / ".cache" / "hub-meta.json"))
    ap.add_argument("--refresh", action="store_true", help="ask the hub again about every repository")
    args = ap.parse_args()
    catalog = json.loads((ROOT / "data" / "catalog.json").read_text())
    names = sorted({repo(e) for f in catalog.values() for c in f.values() for e in c["entries"]} - {None})
    cache = Path(args.cache)
    meta = json.loads(cache.read_text()) if cache.exists() and not args.refresh else {}
    todo = [n for n in names if n not in meta or meta[n].get("err") == 429]
    cache.parent.mkdir(parents=True, exist_ok=True)
    for i, name in enumerate(todo):
        meta[name] = fetch(name)
        if i % 100 == 99 or i == len(todo) - 1:
            cache.write_text(json.dumps(meta))
            print(f"{i + 1}/{len(todo)}", flush=True)
        time.sleep(0.65)  # under the hub's anonymous rate limit
    found = relations({n: meta[n] for n in names if n in meta})
    OUT.write_text(json.dumps(found, indent=0, sort_keys=True) + "\n")
    print(f"{len(names)} repositories, {len(todo)} fetched now, {len(found)} with family links, "
          f"{sum(map(len, found.values()))} links")


if __name__ == "__main__":
    main()
