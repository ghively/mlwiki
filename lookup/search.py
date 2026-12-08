"""Search the index. Modes:

keyword  BM25 over each entry's own text
vector   embedding similarity (needs an index built with vectors)
hybrid   both, merged by reciprocal rank
graph    hybrid, then walk the graph: find the categories that fit the question and favour their members
"""
from collections import Counter
import json
import re

from index import connect  # noqa: F401  (re-exported for callers)

STOP = set("a an and are as at be by can for from i in into is it me my of on or so that the this to we what which with".split())
K = 60               # reciprocal-rank constant
POOL = 60            # candidates taken from each ranker
TOP_CATEGORIES = 3
CATEGORY_WEIGHT = 2  # how strongly category fit counts next to the entry's own rank
_cache = {}


def terms(query):
    words = [w for w in re.findall(r"\w+", query.lower()) if w not in STOP and len(w) > 1]
    return " OR ".join(f'"{w}"' for w in words)


def keyword(db, query, table="entry_text", limit=POOL):
    q = terms(query)
    if not q:
        return []
    weights = "5.0, 1.0, 2.0" if table == "entry_text" else "3.0, 1.0"
    sql = f"select rowid from {table} where {table} match ? order by bm25({table}, {weights}) limit ?"
    return [r[0] for r in db.execute(sql, (q, limit))]


def has_vectors(db):
    return db.execute("select 1 from vectors limit 1").fetchone() is not None


def vector(db, query, kind="entry", limit=POOL):
    if not has_vectors(db):
        return []
    import numpy as np
    from fastembed import TextEmbedding
    from index import MODEL
    if "model" not in _cache:
        _cache["model"] = TextEmbedding(MODEL)
    path = db.execute("pragma database_list").fetchone()["file"]
    key = (path, db.execute("select v from meta where k='fingerprint'").fetchone()[0], kind)
    if key not in _cache:
        rows = db.execute("select id, v from vectors where kind=? order by id", (kind,)).fetchall()
        _cache[key] = ([r["id"] for r in rows], np.frombuffer(b"".join(r["v"] for r in rows), dtype="float32").reshape(len(rows), -1))
    ids, matrix = _cache[key]
    qv = np.asarray(next(iter(_cache["model"].query_embed(query))), dtype="float32")
    return [ids[i] for i in np.argsort(matrix @ qv)[::-1][:limit]]


def fuse(*rankings):
    score = {}
    for ranking in rankings:
        for rank, item in enumerate(ranking):
            score[item] = score.get(item, 0) + 1 / (K + rank)
    return score


def ordered(score):
    return sorted(score, key=lambda i: (-score[i], i))


def graph(db, query):
    seeds = fuse(keyword(db, query), vector(db, query))
    # which categories fit: their own description, plus where the seed entries live
    own = fuse(keyword(db, query, "category_text", 10), vector(db, query, "category", 10))
    votes = {}
    for rank, i in enumerate(ordered(seeds)[:20]):
        c = db.execute("select category_id from entries where id=?", (i,)).fetchone()[0]
        votes[c] = votes.get(c, 0) + 1 / (K + rank)
    cats = fuse(ordered(own), ordered(votes))
    best = ordered(cats)[:TOP_CATEGORIES]
    score = dict(seeds)
    for position, c in enumerate(best):
        for row in db.execute("select src from edges where rel='in_category' and dst=?", (f"category:{c}",)):
            i = int(row["src"].split(":")[1])
            score[i] = score.get(i, 0) + CATEGORY_WEIGHT / (K + position * 10)
    return ordered(score)


def record(db, i):
    r = db.execute("select e.data, c.name category, c.family from entries e join categories c on c.id=e.category_id where e.id=?", (i,)).fetchone()
    return {**json.loads(r["data"]), "category": r["category"], "family": r["family"]}


def search(db, query, mode="graph", k=8, max_gb=None, runs_on=None, licence=None):
    ranked = {"keyword": lambda: keyword(db, query, limit=500),
              "vector": lambda: vector(db, query, limit=500),
              "hybrid": lambda: ordered(fuse(keyword(db, query), vector(db, query))),
              "graph": lambda: graph(db, query)}[mode]()
    out = []
    for i in ranked:
        e = record(db, i)
        fp = e.get("footprint_gb")
        if max_gb is not None and not (isinstance(fp, (int, float)) and fp <= max_gb):
            continue
        if runs_on and runs_on.lower() not in [str(r).lower() for r in e.get("runs_on") or []]:
            continue
        if licence and licence.lower() not in str(e.get("licence", "")).lower():
            continue
        out.append(e)
        if len(out) == k:
            break
    return out


def related(db, name, k=10):
    hit = db.execute("select id from entries where lower(name)=lower(?) order by id limit 1", (name,)).fetchone()
    if not hit:
        return None
    node = f"entry:{hit['id']}"

    def neighbours(rel):
        sql = """select distinct b.src from edges a join edges b on b.rel=a.rel and b.dst=a.dst
                 where a.src=? and a.rel=? and b.src!=a.src order by b.rowid limit ?"""
        found = [record(db, int(r["src"].split(":")[1])) for r in db.execute(sql, (node, rel, k))]
        return [{x: e.get(x) for x in ("name", "category", "footprint_gb", "licence")} for e in found]

    return {"entry": record(db, hit["id"]), "same_category": neighbours("in_category"), "same_maker": neighbours("made_by")}


def categories(db, query, k=8):
    ids = ordered(fuse(keyword(db, query, "category_text", 20), vector(db, query, "category", 20)))[:k]
    return [dict(db.execute("select name, family, does, state_of_play, gap from categories where id=?", (i,)).fetchone()) for i in ids]


# Questions about combining tools need the whole library: a search only finds what the asker already knew to ask for.
VERDICTS = ("USE", "MAYBE", "NO")


def survey(db, page=1, budget=30000):
    """Every category with every entry name, in pages of about `budget` characters."""
    pages, size = [[]], 0
    for c in db.execute("select id, name, family, does from categories order by id"):
        names = [r["name"] for r in db.execute("select name from entries where category_id=? order by id", (c["id"],))]
        row = {"id": c["id"], "category": c["name"], "family": c["family"], "does": (c["does"] or "")[:160],
               "entries": len(names), "entry_names": "; ".join(names)}
        length = len(json.dumps(row))
        if pages[-1] and size + length > budget:
            pages.append([])
            size = 0
        pages[-1].append(row)
        size += length
    count = lambda table: db.execute(f"select count(*) from {table}").fetchone()[0]
    out = {"total_categories": count("categories"), "total_entries": count("entries"), "page": page, "pages": len(pages),
           "categories": pages[page - 1] if 1 <= page <= len(pages) else []}
    if 1 <= page < len(pages):
        out["next_page"] = page + 1
    return out


def coverage(db, verdicts):
    """Which categories still lack a verdict. verdicts: {category id: USE, MAYBE or NO}."""
    known = {str(r["id"]): r for r in db.execute("select id, name from categories order by id")}
    good = {k: str(v).upper() for k, v in verdicts.items() if k in known and str(v).upper() in VERDICTS}
    missing = [{"id": r["id"], "category": r["name"]} for k, r in known.items() if k not in good]
    return {"complete": not missing, "total": len(known), "judged": len(good), "counts": dict(Counter(good.values())),
            "missing": missing[:100], "missing_total": len(missing), "not_understood": sorted(set(verdicts) - set(good))}


def category_map(db):
    """Every category by family, with the id category_entries takes: the whole library at a glance."""
    families = {}
    for r in db.execute("select id, name, family from categories order by id"):
        families.setdefault(r["family"], []).append(f"{r['id']} {r['name']}")
    return {"total_categories": sum(map(len, families.values())), "families": families}


BRIEF = (("name", 120), ("does", 170), ("footprint_gb", None), ("runs_on", None), ("licence", 60))


def category_brief(db, category_id):
    """One category with a short row per entry, small enough to be read in one reply. related(name) gives the rest."""
    found = category_entries(db, category_id)
    if found:
        found["entries"] = [{k: str(e[k])[:n] if n else e[k] for k, n in BRIEF if e.get(k) not in (None, "", [])}
                            for e in found["entries"]]
    return found


def category_entries(db, category_id):
    c = db.execute("select name, family from categories where id=?", (category_id,)).fetchone()
    if not c:
        return None
    ids = [r["id"] for r in db.execute("select id from entries where category_id=? order by id", (category_id,))]
    return {"category": c["name"], "family": c["family"], "entries": [record(db, i) for i in ids]}
