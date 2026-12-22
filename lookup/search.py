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
CATEGORY_WEIGHT = 0.5  # how strongly category fit counts next to the entry's own rank; chosen on the silver set (evaluate.py)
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
    try:
        import numpy as np
        from fastembed import TextEmbedding
    except ImportError:   # vectors built elsewhere, but no embedder here: keyword and graph search still answer
        return []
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


def search(db, query, mode="graph", k=8, max_gb=None, runs_on=None, licence=None, kinds=None):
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
        if kinds and e.get("kind") not in kinds:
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


BRIEF = (("name", 120), ("kind", None), ("does", 170), ("footprint_gb", None), ("runs_on", None), ("licence", 60))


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


# ---------- v2: the whole library, lineage, comparison, recency ----------

KINDS = ("entry", "category", "section", "skill")
TABLES = {"entry": ("entry_text", "5.0, 1.0, 2.0"), "category": ("category_text", "3.0, 1.0"),
          "section": ("section_text", "3.0, 1.0"), "skill": ("skill_text", "4.0, 3.0, 1.0")}


def ranked(db, query, kind, limit=20):
    table, weights = TABLES[kind]
    q = terms(query)
    kw = [r[0] for r in db.execute(f"select rowid from {table} where {table} match ? order by bm25({table}, {weights}) limit ?",
                                   (q, limit))] if q else []
    return ordered(fuse(kw, vector(db, query, kind, limit)))


def search_all(db, query, kinds=KINDS, limit=5):
    """The best few of each kind for one question: entries (graph search), categories, guide sections and skills."""
    out = {}
    if "entry" in kinds:
        out["entries"] = [{k: e.get(k) for k in ("name", "category", "family", "footprint_gb", "licence", "does") if e.get(k) not in (None, "")}
                          for e in search(db, query, k=limit)]
    if "category" in kinds:
        out["categories"] = [dict(db.execute("select id, name, family, does from categories where id=?", (i,)).fetchone())
                             for i in ranked(db, query, "category")[:limit]]
    if "section" in kinds:
        out["guide_sections"] = [{**dict(r), "text": r["text"][:300]} for r in (
            db.execute("select guide, slug, heading, text from sections where id=?", (i,)).fetchone()
            for i in ranked(db, query, "section")[:limit])]
    if "skill" in kinds:
        out["skills"] = [dict(db.execute("select name, description from skills where id=?", (i,)).fetchone())
                         for i in ranked(db, query, "skill")[:limit]]
    return out


def find_entry(db, name):
    """An entry id by exact name, then case-insensitive, then a unique part of a name. None if none or ambiguous."""
    for sql, arg in (("name=?", name), ("lower(name)=lower(?)", name)):
        hit = db.execute(f"select id from entries where {sql} order by id limit 1", (arg,)).fetchone()
        if hit:
            return hit["id"]
    hits = db.execute("select id, name from entries where lower(name) like ? order by length(name), id limit 2",
                      (f"%{name.lower()}%",)).fetchall()
    return hits[0]["id"] if len(hits) == 1 else None


def similar_names(db, name, k=5):
    words = [w for w in re.findall(r"\w+", name.lower()) if len(w) > 2]
    if not words:
        return []
    q = " OR ".join(f'"{w}"' for w in words)
    return [r[0] for r in db.execute("select name from entry_text where entry_text match ? order by bm25(entry_text, 10.0, 0.1, 0.1) limit ?", (q, k))]


def _brief(db, node):
    i = int(node.split(":")[1])
    e = record(db, i)
    return {k: e.get(k) for k in ("name", "category", "released", "footprint_gb", "licence") if e.get(k) not in (None, "")}


def lineage(db, i):
    """What an entry was made from, what was made from it, what replaced it, and where else it is listed."""
    node, out = f"entry:{i}", {"entry": _brief(db, f"entry:{i}")}
    for rel in ("finetune_of", "quantized_of", "adapter_of", "merge_of", "superseded_by"):
        up = [_brief(db, r[0]) for r in db.execute("select distinct dst from edges where src=? and rel=?", (node, rel))]
        down = [_brief(db, r[0]) for r in db.execute("select distinct src from edges where dst=? and rel=?", (node, rel))]
        if up:
            out[rel] = up
        if down:
            out[{"finetune_of": "finetunes", "quantized_of": "quantizations", "adapter_of": "adapters",
                 "merge_of": "merges_using_it", "superseded_by": "supersedes"}[rel]] = down
    also = [_brief(db, r[0]) for r in db.execute("select dst from edges where src=? and rel='also_in'", (node,))]
    if also:
        out["also_listed_in"] = [a["category"] for a in also]
    return out


COMPARE = ("name", "category", "family", "org", "kind", "params", "footprint_gb", "runs_on", "licence", "released", "status",
           "does", "good_at", "weak_at")


def compare(db, names):
    rows, missing = [], []
    for n in names:
        i = find_entry(db, n)
        if i is None:
            missing.append({"asked": n, "did_you_mean": similar_names(db, n)})
            continue
        e = record(db, i)
        rows.append({k: e.get(k) for k in COMPARE if e.get(k) not in (None, "", [])})
    shared = sorted(set.intersection(*[set(r.get("runs_on") or []) for r in rows])) if rows else []
    sizes = [r["footprint_gb"] for r in rows if isinstance(r.get("footprint_gb"), (int, float))]
    return {"entries": rows, "not_found": missing, "runs_on_all": shared,
            "total_footprint_gb": round(sum(sizes), 2) if sizes else None}


_MONTH = re.compile(r"\d{4}-(?:0[1-9]|1[0-2])(?!\d)")


def whats_new(db, since, family=None, limit=30):
    """Entries whose release month is on or after `since` (YYYY or YYYY-MM), newest first. Asked for a month, entries of that
    year that record no month cannot be placed, so they are counted instead of listed."""
    rows, year_only = [], 0
    for r in db.execute("select e.id, e.data, c.name category, c.family from entries e join categories c on c.id=e.category_id"):
        if family and family.lower() not in r["family"].lower():
            continue
        e = json.loads(r["data"])
        rel = str(e.get("released") or "")
        if len(since) == 7 and rel.startswith(since[:4]) and not _MONTH.match(rel):
            year_only += 1
        elif re.match(r"\d{4}", rel) and rel[:len(since)] >= since:
            rows.append((rel, e.get("name"), r["category"], r["family"], e.get("does", "")[:200]))
    rows.sort(key=lambda x: (x[0], x[1]), reverse=True)
    return {"since": since, "total": len(rows), "same_year_month_unknown": year_only,
            "entries": [dict(zip(("released", "name", "category", "family", "does"), x)) for x in rows[:limit]]}


def entries_for_licence(db, names, kind_of):
    found, missing = [], []
    for n in names:
        i = find_entry(db, n)
        if i is None:
            missing.append(n)
            continue
        e = record(db, i)
        found.append({"name": e["name"], "licence": e.get("licence") or "unknown", "kind": kind_of(e.get("licence")),
                      "links": e.get("links") or {}})
    return found, missing


# ---------- v3: candidates for a step of a playbook ----------

STATUS_BONUS = {"active": 2, "maintained": 1}


def step_candidates(db, categories, query, k=3, prefer_kinds=None, max_gb=None, runs_on=None, licence_ok=None):
    """The best entries for one step, from its categories only: relevance to the question first, then preferred kinds,
    then entries that are still active."""
    cat_ids = {r["id"]: r["name"] for name in categories
               for r in db.execute("select id, name from categories where name=?", (name,))}
    if not cat_ids:
        return [], []
    marks = ",".join("?" * len(cat_ids))
    members = [r["id"] for r in db.execute(f"select id from entries where category_id in ({marks}) order by id", tuple(cat_ids))]
    member_set = set(members)
    relevance = fuse([i for i in keyword(db, query, limit=2000) if i in member_set],
                     [i for i in vector(db, query, limit=2000) if i in member_set])
    rows = []
    for position, i in enumerate(members):
        e = record(db, i)
        fp = e.get("footprint_gb")
        # as in search(): an unknown size or unknown hardware does not count as a fit
        if max_gb is not None and not (isinstance(fp, (int, float)) and fp <= max_gb):
            continue
        if runs_on and runs_on.lower() not in [str(r).lower() for r in e.get("runs_on") or []]:
            continue
        if licence_ok and not licence_ok(e.get("licence")):
            continue
        score = relevance.get(i, 0) * 100 + (1 if prefer_kinds and e.get("kind") in prefer_kinds else 0) \
            + 0.1 * STATUS_BONUS.get(e.get("status"), 0) - position * 1e-6
        rows.append((score, e))
    rows.sort(key=lambda x: -x[0])
    found = [{k2: e.get(k2) for k2 in ("name", "category", "kind", "footprint_gb", "runs_on", "licence", "status", "does")
              if e.get(k2) not in (None, "", [])} for _, e in rows[:k]]
    return found, [{"id": i, "name": n} for i, n in cat_ids.items()]


def by_kind(db, kinds):
    return {r[0] for r in db.execute(f"select id from entries where json_extract(data, '$.kind') in ({','.join('?' * len(kinds))})",
                                     tuple(kinds))}
