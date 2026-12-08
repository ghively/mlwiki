import sys, json, pathlib, subprocess, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent/'agent'))
import daily as d
V = pathlib.Path(sys.argv[1])   # the same working folder
rows = {r["id"]: r for r in json.loads((V/'rows.json').read_text())}
(V/'done').mkdir(exist_ok=True)
def alive(u):
    try:
        urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=12); return True
    except urllib.error.HTTPError as e: return e.code in (401, 403, 429)
    except Exception: return False
items, bad, files = [], [], []
for p in sorted((V/'out').glob('*.json')):
    kind = p.stem.split('-')[0]
    allowed_ids = {r["id"] for r in json.loads((V/'in'/p.name).read_text())}
    try:
        data = json.loads(p.read_text()); assert isinstance(data, list)
    except Exception: bad.append(p.name); continue
    files.append(p)
    for o in data:
        if o.get("id") in allowed_ids: items.append((kind, o))
web_urls = sorted({u for k, o in items if k == "web" for u in o.get("links", [])})
with ThreadPoolExecutor(8) as ex: ok = dict(zip(web_urls, ex.map(alive, web_urls)))
voices, dropped = {}, 0
for kind, o in items:
    r = rows[o["id"]]; links = o.get("links") or []
    good = [u for u in links if (u in {c["url"] for c in r["comments"]} if kind == "free" else ok.get(u))]
    dropped += len(links) - len(good)
    text = (o.get("people_say") or "").strip()
    if text and not good: text = ""   # unsupported text is not kept
    voices[(r["file"], r["category"], r["key"])] = ({"people_say": text, "links_used": good}, good)
d.apply_voices(voices)
for p in files: p.rename(V/'done'/p.name)
print("files", len(files), "bad", bad, "entries", len(voices), "with text", sum(bool(v[0]["people_say"]) for v in voices.values()), "links dropped", dropped, "web urls", len(web_urls))
