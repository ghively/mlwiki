import sys, json, re, os, pathlib
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent/'agent'))
import daily as d
OUT = pathlib.Path(sys.argv[1])   # working folder outside the repo
(OUT/'in').mkdir(parents=True, exist_ok=True); (OUT/'out').mkdir(exist_ok=True)
t = d.voice_targets(10**6)
def one(x):
    _, f, cat, e = x
    c = []
    try: c += d.hn(re.sub(r"\s*\(.*?\)", "", e["name"]).strip())
    except Exception: pass
    try: c += d.gh_issues((e.get("links") or {}).get("repo"))
    except Exception: pass
    return {"file": f, "category": cat, "key": d.key(e["name"]), "name": e["name"], "org": e.get("org"),
            "does": (e.get("does") or "")[:300], "comments": [{"url": y["url"], "text": y["text"][:400]} for y in c[:9]]}
with ThreadPoolExecutor(6) as p: rows = list(p.map(one, t))
for i, r in enumerate(rows): r["id"] = i
for kind, sel, n in (("free", [r for r in rows if r["comments"]], 20), ("web", [r for r in rows if not r["comments"]], 20)):
    for j in range(0, len(sel), n):
        chunk = sel[j:j+n]
        if kind == "web":
            chunk = [{k: v for k, v in r.items() if k != "comments"} for r in chunk]
        slim = [{k: v for k, v in r.items() if k not in ("file", "key")} for r in chunk]
        (OUT/'in'/f'{kind}-{j//n:03d}.json').write_text(json.dumps(slim, indent=0, ensure_ascii=False))
    print(kind, len(sel), "entries", -(-len(sel)//n), "chunks")
(OUT/'rows.json').write_text(json.dumps(rows, ensure_ascii=False))
