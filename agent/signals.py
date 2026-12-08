"""Free popularity signals (Hugging Face likes and downloads, GitHub stars) and the ranking built on them.

Usage: python3 agent/signals.py   (reads data/catalog.json, writes research/signals.json; resumable)
Tokens are optional: GITHUB_TOKEN and HF_TOKEN raise the rate limits.
"""
import json
import math
import os
import re
import sys
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "data" / "catalog.json"
OUT = ROOT / "research" / "signals.json"


def hf_id(url):
    m = re.match(r"https?://huggingface\.co/([\w.-]+)/([\w.-]+)", url or "")
    return f"{m[1]}/{m[2]}" if m and m[1] not in ("collections", "spaces", "datasets", "papers", "blog", "docs") else None


def gh_id(url):
    m = re.match(r"https?://github\.com/([\w.-]+)/([\w.-]+)", url or "")
    return f"{m[1]}/{m[2].removesuffix('.git')}" if m else None


def keys(entry):
    links = entry.get("links") or {}
    found = []
    for url in (links.get("hf"), links.get("repo"), links.get("home")):
        if hf_id(url):
            found.append(f"hf:{hf_id(url)}")
        if gh_id(url):
            found.append(f"gh:{gh_id(url)}")
    return list(dict.fromkeys(found))


def popularity(entry, signals):
    total = 0
    for k in keys(entry):
        s = signals.get(k) or {}
        total += s.get("stars", 0) + 10 * s.get("likes", 0) + s.get("downloads", 0) / 100
    return math.log10(1 + total)


def top(entries, signals, n):
    """Maintained entries first, then by popularity, then by whether anyone is talking about them."""
    return sorted(entries, key=lambda e: (e.get("status") in ("stale", "superseded"), -popularity(e, signals),
                                          not e.get("community_links"), str(e.get("name")).lower()))[:n]


# The GitHub limit is per account and shared with everything else using the token: leave this much unused.
GITHUB_RESERVE = 1500
_github_low = threading.Event()


def low(headers):
    left = headers.get("X-RateLimit-Remaining")
    return left is not None and int(left) < GITHUB_RESERVE


HF_WAITS = (60, 180, 300)   # seconds; a longer Retry-After from the server wins


def open_patiently(request, kind):
    """The Hub limits by time window, so a refusal there is worth waiting out."""
    for wait in (*(HF_WAITS if kind == "hf" else ()), None):
        try:
            return urllib.request.urlopen(request, timeout=30)
        except urllib.error.HTTPError as ex:
            if ex.code != 429 or wait is None:
                raise
            asked = str((ex.headers or {}).get("Retry-After") or "")
            time.sleep(min(600, int(asked)) if asked.isdigit() else wait)


def fetch(key):
    kind, rid = key.split(":", 1)
    if kind == "gh" and _github_low.is_set():
        return None
    if kind == "hf":
        url, tok = f"https://huggingface.co/api/models/{rid}", os.environ.get("HF_TOKEN")
    else:
        url, tok = f"https://api.github.com/repos/{rid}", os.environ.get("GITHUB_TOKEN")
    headers = {"User-Agent": "mlwiki-research-agent", **({"Authorization": f"Bearer {tok}"} if tok else {})}
    try:
        with open_patiently(urllib.request.Request(url, headers=headers), kind) as r:
            d = json.loads(r.read())
            if kind == "gh" and low(r.headers):
                _github_low.set()
    except urllib.error.HTTPError as ex:
        if kind == "gh" and ex.code in (403, 429):
            _github_low.set()
        return {"missing": True} if ex.code in (401, 404) else None   # None: try again next run
    except Exception:
        return None
    if kind == "hf":
        lic = next((t.split(":", 1)[1] for t in d.get("tags", []) if t.startswith("license:")), None)
        return {"likes": d.get("likes", 0), "downloads": d.get("downloads", 0), "updated": (d.get("lastModified") or "")[:10], "licence": lic}
    lic = (d.get("license") or {}).get("spdx_id")
    return {"stars": d.get("stargazers_count", 0), "updated": (d.get("pushed_at") or "")[:10], "licence": None if lic == "NOASSERTION" else lic}


def main():
    have = json.loads(OUT.read_text()) if OUT.exists() else {}
    cat = json.loads(CATALOG.read_text())
    want = sorted({k for f in cat.values() for c in f.values() for e in c["entries"] for k in keys(e)} - set(have))
    print(f"{len(have)} known, {len(want)} to fetch", flush=True)
    failed = 0
    with ThreadPoolExecutor(int(os.environ.get("SIGNALS_THREADS", "2"))) as pool:
        for i, (k, v) in enumerate(zip(want, pool.map(fetch, want)), 1):
            if v is None:
                failed += 1
            else:
                have[k] = v
            if i % 250 == 0 or i == len(want):
                OUT.write_text(json.dumps(have, indent=0, sort_keys=True) + "\n")
                print(f"{i}/{len(want)} ({failed} to retry)", flush=True)
            time.sleep(float(os.environ.get("SIGNALS_PAUSE", "0.5")))


if __name__ == "__main__":
    sys.exit(main())
