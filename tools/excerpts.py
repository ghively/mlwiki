#!/usr/bin/env python3
"""Turn sentences copied from projects' pages into research/excerpts.json, which the pages quote.

Input is a JSON Lines file of {"id", "field", "sentence"}. Only released fields are kept (agent/safety.py).
Usage: python3 tools/excerpts.py <released.jsonl>   then python3 tools/build_pages.py
"""
import json
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "agent")]
import safety  # noqa: E402

OUT = ROOT / "research" / "excerpts.json"
MAX_SENTENCE = 400


def clean(sentence):
    """The sentence without markup or reference marks, or "" if it should not be published."""
    t = re.sub(r"\[\[\d+\]\]\([^)]*\)|\s*\[\d+\]", "", sentence)
    t = safety.sanitize(re.sub(r"\*\*|__|`", "", t), 10 ** 6)
    return "" if len(t) > MAX_SENTENCE or safety.SENSITIVE.search(t) or safety.BENCHMARK.search(t) else t


def source(links):
    """The page the sentence was read from: the model card if it has a README, else the repository."""
    hf, repo = links.get("hf") or "", links.get("repo") or ""
    card = re.match(r"https://huggingface\.co/(?!datasets/|spaces/|collections/)([^/?#]+/[^/?#]+)", hf)
    if card and repo:
        try:
            urllib.request.urlopen(urllib.request.Request(f"https://huggingface.co/{card[1]}/raw/main/README.md",
                                                          method="HEAD", headers={"User-Agent": "mlwiki"}), timeout=20)
        except urllib.error.HTTPError as e:
            if e.code == 429:
                raise
            return repo
    return hf if card else repo


def main():
    import build_pages
    found = {}
    for line in open(sys.argv[1]):
        r = json.loads(line)
        text = clean(r["sentence"])
        if r["field"] in safety.EXCERPTS_RELEASED and text:
            kept = found.setdefault(r["id"], {}).setdefault(r["field"], [])
            if text not in kept:
                kept.append(text)
    links = {f"{build_pages.key(c)}/{build_pages.key(e.get('name', ''))}": e.get("links") or {}
             for cats in build_pages.load()[0].values() for c, block in cats.items() for e in block["entries"].values()}
    ids = sorted(i for i in found if i in links)
    with ThreadPoolExecutor(4) as pool:
        urls = dict(zip(ids, pool.map(lambda i: source(links[i]), ids)))
    out = {i: {"url": urls[i], **found[i]} for i in ids if safety.safe_url(urls[i])}
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=0, sort_keys=True) + "\n")
    print(f"{len(out)} entries quoted; {len(found) - len(out)} skipped (no longer in the catalog or no safe link)")


if __name__ == "__main__":
    main()
