# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["mcp==2.3.0", "fastembed==0.9.1", "numpy==2.5.5"]
# ///
"""Build a single-file SQLite index of the library: full text, a graph, and (optionally) embeddings.

Four kinds of node are searched: catalog entries, categories, guide sections (docs/guides) and bundled skills
(lookup/skills). No language model is involved: every edge comes from a field, a recorded relation or an exact name.

Edges (src, rel, dst):
  entry    in_category    category       entry    made_by       org
  entry    runs_on        runtime        entry    licence_kind  licence
  entry    finetune_of / quantized_of / adapter_of / merge_of / superseded_by   entry   (research/family.json)
  entry    also_in        entry          (the same name listed in another category)
  category in_family      family
  section  in_guide       guide          section  mentions      category | entry
  skill    uses           category | entry | section | skill   (its [[...]] markers)
"""
import hashlib
import json
import os
import re
import shutil
import sqlite3
import sys
import threading
import time
from pathlib import Path

import library

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "data" / "catalog.json"
DB = ROOT / "lookup" / ".cache" / "index.db"
VECTORS = ROOT / "lookup" / ".cache" / "vectors.db"   # embeddings kept by text, so a changed catalog only embeds what is new
MODEL = "BAAI/bge-small-en-v1.5"
BUILDING = threading.RLock()
STALE = 3600   # seconds after which a temporary index is nobody's
VERSION = "4"

SCHEMA = """
create table meta(k text primary key, v text);
create table categories(id integer primary key, name text, family text, does text, state_of_play text, gap text);
create table entries(id integer primary key, category_id integer, name text, org text, footprint_gb real, runs_on text, licence text, data text);
create table edges(src text, rel text, dst text);
create index edges_src on edges(src, rel);
create index edges_dst on edges(dst, rel);
create virtual table entry_text using fts5(name, body, category, tokenize='porter unicode61');
create virtual table category_text using fts5(name, body, tokenize='porter unicode61');
create table sections(id integer primary key, guide text, slug text, heading text, level integer, text text);
create virtual table section_text using fts5(heading, body, tokenize='porter unicode61');
create table skills(id integer primary key, name text, description text, body text);
create virtual table skill_text using fts5(name, description, body, tokenize='porter unicode61');
create table vectors(kind text, id integer, v blob, primary key(kind, id));
"""


def extra_files():
    """Everything besides the catalog that goes into the index, so a change to any of them rebuilds it."""
    files = sorted(library.GUIDES.glob("*.md")) + sorted(library.SKILLS.glob("*/SKILL.md"))
    return files + ([library.FAMILY] if library.FAMILY.exists() else [])


def fingerprint(source, embed):
    h = hashlib.sha256(Path(source).read_bytes())
    for f in extra_files():
        h.update(f.name.encode() + f.read_bytes())
    return f"{VERSION}:{int(embed)}:{h.hexdigest()}"


# lineage relations in research/family.json, read as "this entry is a <rel> of that one"
LINEAGE = {"finetune": "finetune_of", "quantized": "quantized_of", "adapter": "adapter_of", "merge": "merge_of",
           "superseded_by": "superseded_by"}
MIN_MENTION = 6   # shorter entry names ("BERT", "SAM") are too often plain words to count as a mention


def mention_index(names):
    """name -> compiled pattern for a mention with word edges (names and text are both lower-cased)."""
    return {n: re.compile(r"(?<![\w-])" + re.escape(n) + r"(?![\w-])") for n in names}


# aliases too common in prose to mean a catalog item
GENERIC = {"python", "models", "method", "methods", "library", "tools", "others", "similar", "agents", "server", "servers",
           "memory", "search", "status", "testing", "classic", "official", "browser", "browsers", "plugins", "evaluation",
           "general", "context", "prompts", "resources", "skills", "openai", "anthropic", "google", "microsoft", "routing",
           "tracing", "logging", "guardrails", "workflows", "planning", "graphs", "summary", "default", "pattern", "patterns"}


def mention_aliases(cats, by_name):
    """lower-case alias -> category ids: the name, the name before its brackets, and each tool listed in the brackets."""
    out = {}
    for name, cid in cats.items():
        short, _, rest = name.partition(" (")
        names = {name} | ({short} if len(short.split()) >= 2 else set())
        names |= {x.strip() for x in re.split(r"[,;/]| and ", rest.rstrip(")")) if proper(x.strip())}
        for a in names:
            a = a.strip().lower()
            if len(a) >= MIN_MENTION and a not in GENERIC and not a.startswith(("e.g", "including", "plus ")):
                out.setdefault(a, set()).add(cid)
    return out


def proper(name):
    """Looks like a product or project name rather than a plain word: a capital or digit after the first letter, or
    several words starting with capitals; not a shouted plain word such as ACCESS."""
    if not name or (name.isupper() and name.isalpha()):
        return False
    words = name.split()
    return bool(re.search(r"[A-Z0-9]", name[1:])) or (len(words) >= 2 and all(w[:1].isupper() for w in words))


def graph_extras(db):
    """Edges and rows that need the whole catalog in place: lineage, cross-listing, guides and skills."""
    entries = {r["id"]: (r["name"], json.loads(r["data"])) for r in db.execute("select id, name, data from entries")}
    by_name = {}
    for i, (name, _) in entries.items():
        by_name.setdefault(name, []).append(i)
    edges = []
    for ids in by_name.values():
        edges += [(f"entry:{a}", "also_in", f"entry:{b}") for a in ids for b in ids if a != b]
    for i, (_, e) in entries.items():
        edges.append((f"entry:{i}", "licence_kind", f"licence:{library.licence_kind(e.get('licence'))}"))
    repo_ids = {}
    for i, (_, e) in entries.items():
        r = library.hf_repo(e)
        if r:
            repo_ids.setdefault(r, []).append(i)
    _, up, _ = library.lineage_maps([])
    for repo, ids in repo_ids.items():
        for rel, other in up.get(repo, []):
            for a in ids:
                edges += [(f"entry:{a}", LINEAGE.get(rel, rel), f"entry:{b}") for b in repo_ids.get(other, []) if b != a]
    cats = {r["name"]: r["id"] for r in db.execute("select id, name from categories")}
    category_aliases = mention_aliases(cats, by_name)
    entry_aliases = {}
    for n, ids in by_name.items():
        for a in {n, n.split(" (")[0]}:
            if len(a) >= MIN_MENTION and a.lower() not in GENERIC and proper(a):
                entry_aliases.setdefault(a.lower(), ids[0])
    patterns = mention_index(set(category_aliases) | set(entry_aliases))
    section_ids = {}
    for sid, s in enumerate(library.all_sections(), 1):
        db.execute("insert into sections values(?,?,?,?,?,?)", (sid, s["guide"], s["slug"], s["heading"], s["level"], s["text"]))
        db.execute("insert into section_text(rowid, heading, body) values(?,?,?)", (sid, s["heading"], s["text"]))
        section_ids[(s["guide"], s["slug"])] = sid
        node, text = f"section:{sid}", (s["heading"] + "\n" + s["text"]).lower()
        edges.append((node, "in_guide", f"guide:{s['guide']}"))
        targets = {f"category:{c}" for a, cs in category_aliases.items() if a in text and patterns[a].search(text) for c in cs}
        targets |= {f"entry:{i}" for a, i in entry_aliases.items() if a in text and patterns[a].search(text)}
        edges += [(node, "mentions", dst) for dst in sorted(targets)]
    skill_ids = {}
    for kid, (name, sk) in enumerate(library.skills().items(), 1):
        db.execute("insert into skills values(?,?,?,?)", (kid, name, sk["description"], sk["body"]))
        db.execute("insert into skill_text(rowid, name, description, body) values(?,?,?,?)",
                   (kid, name.replace("-", " "), sk["description"], library.MARK.sub(lambda m: m.group(2), sk["body"])))
        skill_ids[name] = kid
    for name, kid in skill_ids.items():
        for kind, value in library.markers(db.execute("select body from skills where id=?", (kid,)).fetchone()[0]):
            if kind == "category" and value in cats:
                dst = f"category:{cats[value]}"
            elif kind == "entry" and value in by_name:
                dst = f"entry:{by_name[value][0]}"
            elif kind == "guide" and tuple(value.split("#", 1) + [""])[:2] in section_ids:
                dst = f"section:{section_ids[tuple((value.split('#', 1) + [''])[:2])]}"
            elif kind == "skill" and value in skill_ids:
                dst = f"skill:{skill_ids[value]}"
            else:
                continue
            edges.append((f"skill:{kid}", "uses", dst))
    db.executemany("insert into edges values(?,?,?)", edges)


def connect(path):
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    return db


def build(source=CATALOG, path=DB, embed=False):
    """Build the index unless an up-to-date one exists. Returns its path."""
    if embed:
        add_vectors(source, path)
        return Path(path)
    with BUILDING:
        return _build(Path(source), Path(path))


def _build(source, path):
    want = fingerprint(source, False)
    if path.exists():
        db = connect(path)
        try:
            row = db.execute("select v from meta where k='fingerprint'").fetchone()
        except sqlite3.DatabaseError:
            row = None
        finally:
            db.close()
        if row and row["v"] in (want, fingerprint(source, True)):   # one with vectors also satisfies a quick build
            return path
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(f".{os.getpid()}.tmp")
    tmp.unlink(missing_ok=True)
    db = connect(tmp)
    db.executescript(SCHEMA)
    cid = eid = 0
    for family, cats in json.loads(source.read_text()).items():
        for cname, c in cats.items():
            cid += 1
            db.execute("insert into categories values(?,?,?,?,?,?)",
                       (cid, cname, family, c.get("does", ""), c.get("state_of_play", ""), c.get("gap", "")))
            db.execute("insert into category_text(rowid, name, body) values(?,?,?)", (cid, cname, c.get("does", "")))
            db.execute("insert into edges values(?,?,?)", (f"category:{cid}", "in_family", f"family:{family}"))
            for e in c.get("entries", []):
                eid += 1
                runs = [str(r).lower() for r in e.get("runs_on") or []]
                fp = e.get("footprint_gb") if isinstance(e.get("footprint_gb"), (int, float)) else None
                db.execute("insert into entries values(?,?,?,?,?,?,?,?)",
                           (eid, cid, str(e.get("name", "")), str(e.get("org") or ""), fp, " ".join(runs),
                            str(e.get("licence") or ""), json.dumps(e, ensure_ascii=False)))
                body = " ".join(str(e.get(k) or "") for k in ("does", "good_at"))
                db.execute("insert into entry_text(rowid, name, body, category) values(?,?,?,?)", (eid, e.get("name", ""), body, cname))
                node = f"entry:{eid}"
                edges = [(node, "in_category", f"category:{cid}")]
                org = str(e.get("org") or "").strip().lower()
                if org and org not in ("community", "unknown", "various"):
                    edges.append((node, "made_by", f"org:{org}"))
                edges += [(node, "runs_on", f"runtime:{r}") for r in runs]
                db.executemany("insert into edges values(?,?,?)", edges)
    graph_extras(db)
    db.execute("insert into meta values('fingerprint', ?)", (want,))
    db.commit()
    db.close()
    tmp.replace(path)
    return path


def fastembed(texts):
    """The default embedder: one float32 vector per text, as bytes."""
    from fastembed import TextEmbedding
    import numpy as np
    return [np.asarray(v, dtype="float32").tobytes() for v in TextEmbedding(MODEL).embed(texts, batch_size=64)]


def has_vectors(source, path):
    if not Path(path).exists():
        return False
    db = connect(path)
    try:
        row = db.execute("select v from meta where k='fingerprint'").fetchone()
        return bool(row) and row["v"] == fingerprint(source, True)
    except sqlite3.DatabaseError:
        return False
    finally:
        db.close()


def add_vectors(source=CATALOG, path=DB, cache=VECTORS, embedder=fastembed):
    """Give the index its embeddings, computing only those not seen before. Works on a copy and swaps it in, so searches
    carry on meanwhile and a failure leaves the index as it was. Returns how many were computed."""
    source, path, cache = Path(source), Path(path), Path(cache)
    build(source, path)
    if has_vectors(source, path):
        return 0
    for left in path.parent.glob(f"{path.stem}.*tmp"):   # from a session that ended mid-build
        if time.time() - left.stat().st_mtime > STALE:
            left.unlink(missing_ok=True)
    tmp = path.with_suffix(f".{os.getpid()}.vtmp")
    with BUILDING:
        shutil.copyfile(path, tmp)
    db, kept = connect(tmp), sqlite3.connect(cache, timeout=60)
    # named after the copy's own catalog, in case the catalog changes while the vectors are computed
    version, _, digest = db.execute("select v from meta where k='fingerprint'").fetchone()[0].split(":")
    want = f"{version}:1:{digest}"
    try:
        kept.execute("create table if not exists vectors(key text primary key, v blob)")
        rows = [("entry", r[0], f"{r[1]} ({r[3]}). {r[2]}") for r in db.execute("select rowid, name, body, category from entry_text")]
        rows += [("category", r[0], f"{r[1]}. {r[2]}") for r in db.execute("select rowid, name, body from category_text")]
        rows += [("section", r[0], f"{r[1]}. {r[2][:1500]}") for r in db.execute("select id, heading, text from sections")]
        rows += [("skill", r[0], f"{r[1]}: {r[2]}") for r in db.execute("select id, name, description from skills")]
        keys = [hashlib.sha256(f"{MODEL}\n{text}".encode()).hexdigest() for _, _, text in rows]
        have = {r[0] for r in kept.execute("select key from vectors")}
        new = {k: text for k, (_, _, text) in zip(keys, rows) if k not in have}
        pending = list(new)
        for i in range(0, len(pending), 256):   # saved as it goes: a session that ends early resumes here
            chunk = pending[i:i + 256]
            kept.executemany("insert or replace into vectors values(?,?)", zip(chunk, embedder([new[k] for k in chunk])))
            kept.commit()
        db.execute("delete from vectors")
        for key, (kind, i, _) in zip(keys, rows):
            db.execute("insert into vectors values(?,?,?)", (kind, i, kept.execute("select v from vectors where key=?", (key,)).fetchone()[0]))
        db.execute("update meta set v=? where k='fingerprint'", (want,))
        db.commit()
        db.close()
        with BUILDING:
            tmp.replace(path)
        return len(new)
    finally:
        db.close()
        kept.close()
        tmp.unlink(missing_ok=True)


class Vectors:
    """Builds the embeddings in the background, so the first question is answered at once."""

    def __init__(self, source=CATALOG, path=DB, cache=VECTORS, embedder=fastembed):
        self.args, self.thread, self.error = (source, path, cache, embedder), None, None

    def ensure(self):
        if self.error or (self.thread and self.thread.is_alive()) or has_vectors(*self.args[:2]):
            return
        self.thread = threading.Thread(target=self._run, daemon=True)
        self.thread.start()

    def _run(self):
        try:
            add_vectors(*self.args)
        except Exception as e:   # no model or no network: keyword and graph search still work
            self.error = str(e) or type(e).__name__
            print(f"mlwiki: meaning search unavailable: {self.error}", file=sys.stderr)

    def wait(self):
        if self.thread:
            self.thread.join()

    def status(self):
        """None when meaning search is in place."""
        if self.error:
            return f"unavailable: {self.error}"
        return "building" if self.thread and self.thread.is_alive() else None


if __name__ == "__main__":
    p = build(embed="--no-vectors" not in sys.argv)
    d = connect(p)
    counts = {t: d.execute(f"select count(*) from {t}").fetchone()[0] for t in ("categories", "entries", "sections", "skills", "edges", "vectors")}
    counts["edges by kind"] = dict(d.execute("select rel, count(*) from edges group by rel").fetchall())
    print(p, counts)
