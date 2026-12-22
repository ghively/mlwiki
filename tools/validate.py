#!/usr/bin/env python3
"""Gate for automated content changes: compares research/raw/ in the working tree with a git ref.

Only what changed is judged. Exit status 0 means the change may merge without a human.
Usage: python3 tools/validate.py [--base HEAD]
"""
import argparse, collections, datetime as dt, json, math, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "agent"))
import safety  # noqa: E402

MAX_NEW_ENTRIES = 60
MAX_FAILURE_RATE = 0.2
STATUSES = {"active", "maintained", "stale", "superseded"}
MATURITIES = {"mature", "moving-fast", "early", "research-only", "unsolved"}
KINDS = {"neural-model", "classical-method", "library", "tool-app"}


# Everything a research file may hold. What the build adds itself (quotes, excerpts, build-outs, lineage) has its own files and
# its own gate, so it must never arrive inside an entry.
FILE_FIELDS = {"chunk", "family", "researched", "categories", "new_categories", "notes"}
CATEGORY_FIELDS = {*safety.CATEGORY_TEXT, *safety.CATEGORY_LISTS, "entries"}
ENTRY_FIELDS = {*safety.TEXT_FIELDS, "kind", "footprint_gb", "runs_on", "status", "links", "community_links", "voices_checked",
                "voices_by", "drafted_by", "by", "added"}
DATES = ("added", "voices_checked")
MADE_BY = ("by", "drafted_by", "voices_by")


def repeated(docs):
    """How often each category and entry occurs in its file. Everything below looks entries up by name, so a second copy
    would hide the first one."""
    return collections.Counter(k for f, d in docs.items() for c in d.get("categories", [])
                               for k in [(f, c.get("name")), *((f, c.get("name"), e.get("name")) for e in c.get("entries", []))])


def shape_problems(old_docs, new_docs):
    """Only known fields, each thing once, and page headings that are plain text."""
    before, old = repeated(old_docs), entries(old_docs)
    found = [f"listed more than once: {k}" for k, n in repeated(new_docs).items() if n > max(1, before[k])]
    for f, d in new_docs.items():
        was = old_docs.get(f, {})
        found += [f"unknown field {k!r} in {f}" for k in d if k not in FILE_FIELDS]
        if d.get("researched") != was.get("researched") and not re.fullmatch(r"\d{4}-\d\d-\d\d", str(d.get("researched"))):
            found.append(f"bad 'researched' in {f}: {d.get('researched')!r}"[:200])
        if d.get("family") not in (None, was.get("family")):
            found += text_problems(d["family"], f"family of {f}")
        for c in d.get("categories", []):
            found += [f"unknown field {k!r} in category {c.get('name')!r} of {f}" for k in c if k not in CATEGORY_FIELDS]
            for e in c.get("entries", []):
                had = old.get((f, c.get("name"), e.get("name")), {})
                found += [f"unknown field {k!r} in entry {e.get('name')!r} of {f}" for k in e
                          if k not in ENTRY_FIELDS and not (k in had and e[k] == had[k])]
    return found


# What the daily agent may change in an entry that already exists: only what it writes about community feedback.
AGENT_MAY_CHANGE = {"people_say", "community_links", "voices_by", "voices_checked"}


def rewrite_problems(old_catalog, new_catalog):
    """For the agent's own pull request: it adds entries to categories that exist, and an entry or category that was already
    there keeps its links, licence and description. Compares data/catalog.json, because the build merges the research files
    in a fixed order and the first value wins, so an entry can also be replaced from another file."""
    found = [f"the agent added category {c!r} to {f!r}" for f, cats in new_catalog.items() for c in cats if c not in old_catalog.get(f, {})]
    for f, cats in old_catalog.items():
        for name, was in cats.items():
            now = new_catalog.get(f, {}).get(name)
            if now is None:
                found.append(f"the agent removed category {name!r} from {f!r}")
                continue
            found += [f"the agent changed {k!r} of category {name!r}" for k in sorted(CATEGORY_FIELDS - {"entries"}) if now.get(k) != was.get(k)]
            current = {e.get("name"): e for e in now["entries"]}
            for e in was["entries"]:
                if e.get("name") not in current:
                    found.append(f"the agent removed {e.get('name')!r} from the page of {name!r}")
                    continue
                found += [f"the agent changed {k!r} of {e['name']!r} in {name!r}" for k in sorted(ENTRY_FIELDS - AGENT_MAY_CHANGE)
                          if current[e["name"]].get(k) != e.get(k)]
    return found


def entries(docs):
    out = {}
    for f, d in docs.items():
        for c in d.get("categories", []):
            for e in c.get("entries", []):
                out[(f, c.get("name"), e.get("name"))] = e
    return out


def categories(docs):
    return {(f, c.get("name")): c for f, d in docs.items() for c in d.get("categories", []) if isinstance(c, dict)}


def text_problems(v, where):
    """The rules for model-written prose, wherever it sits: no secrets or private addresses, and plain text only."""
    found = []
    if safety.SENSITIVE.search(json.dumps(v, ensure_ascii=False)):
        found.append(f"sensitive-looking string in {where}")
    if not isinstance(v, str):
        found.append(f"not text in {where}")
    elif v != safety.sanitize(v, 10 ** 6):
        found.append(f"unsafe text in {where}")
    return found


def category_problems(old_docs, new_docs):
    """Category text (what it does, state of play, gap, uses, where to watch) comes from the same untrusted job as entries."""
    old, found = categories(old_docs), []
    for k, c in categories(new_docs).items():
        was = old.get(k, {})
        if c.get("maturity") not in (None, "", was.get("maturity")) and c["maturity"] not in MATURITIES:
            found.append(f"unknown maturity in category {k}: {c['maturity']!r}"[:200])
        for field in safety.CATEGORY_TEXT:
            if field in c and c[field] != was.get(field) and c[field] not in (None, ""):
                found += text_problems(c[field], f"{field} of category {k}")
        for field in safety.CATEGORY_LISTS:
            if field not in c or c[field] == was.get(field) or c[field] in (None, []):
                continue
            if not isinstance(c[field], list):
                found.append(f"not a list in {field} of category {k}")
                continue
            before = was.get(field) or []
            for v in c[field]:
                if v in before or (field == "watch" and safety.safe_url(v)):   # a watch item may be a plain link
                    continue
                if field == "watch" and isinstance(v, str) and re.match(r"\s*[a-z][a-z0-9+.-]*:(?!\s)", v, re.I):
                    found.append(f"unsafe link in watch of category {k}: {v!r}"[:200])
                    continue
                found += text_problems(v, f"{field} of category {k}")
    return found


def problems(old_docs, new_docs, new_ledger):
    old, new = entries(old_docs), entries(new_docs)
    found = [f"entry removed: {k}" for k in old if k not in new]
    found += shape_problems(old_docs, new_docs) + category_problems(old_docs, new_docs)
    added = [k for k in new if k not in old]
    if len(added) > MAX_NEW_ENTRIES:
        found.append(f"too many new entries in one run: {len(added)} > {MAX_NEW_ENTRIES}")
    for k, e in new.items():
        was = old.get(k, {})
        for field, v in e.items():
            if v == was.get(field):
                continue
            blob = json.dumps(v, ensure_ascii=False)
            if safety.SENSITIVE.search(blob):
                found.append(f"sensitive-looking string in {field} of {k}")
            if field in safety.TEXT_FIELDS and v is not None:
                if not isinstance(v, str):
                    found.append(f"not text in {field} of {k}")
                elif v != safety.sanitize(v, 10 ** 6):
                    found.append(f"unsafe text in {field} of {k}")
            if field in ("links", "community_links"):
                urls = v.values() if isinstance(v, dict) else v or []
                found += [f"unsafe link in {field} of {k}: {u!r}" for u in urls if u and not safety.safe_url(u)]
            if field == "status" and v is not None and v not in STATUSES:
                found.append(f"unknown status in {k}: {v!r}"[:200])
            if field == "kind" and v not in KINDS:
                found.append(f"unknown kind in {k}: {v!r}"[:200])
            if field in MADE_BY and v is not None:
                found += text_problems(v, f"{field} of {k}")
            if field in DATES and v is not None and _bad_value(v, "date"):
                found.append(f"bad date in {field} of {k}: {v!r}"[:200])
            if field in ("runs_on", "footprint_gb") and v is not None and not isinstance(v, list if field == "runs_on" else (int, float)):
                found.append(f"bad {field} in {k}: {v!r}"[:200])
            if field == "runs_on" and isinstance(v, list):
                found += [f"unknown hardware label in {k}: {r!r}" for r in v if r not in safety.RUNTIMES]
            if field == "footprint_gb" and isinstance(v, (int, float)) and not 0 <= v <= safety.MAX_FOOTPRINT_GB:
                found.append(f"footprint out of scope in {k}: {v}")
    for run in new_ledger:
        total = run.get("ok", 0) + run.get("failed", 0)
        if total and run.get("failed", 0) / total > MAX_FAILURE_RATE:
            found.append(f"batch {run.get('batch')}: {run['failed']} of {total} requests failed")
    return found


_ID = re.compile(r"[A-Za-z0-9_-]{1,100}")
_LEDGER = {"batch": str, "submitted": "date", "collected": "date", "ok": int, "failed": int, "voices": int, "new_models": int,
           "share": float}
_PENDING = {"id": str, "submitted": "date", "estimate_share": float, "jobs": dict}


def _bad_value(v, kind):
    if kind == "date":
        try:
            dt.date.fromisoformat(v)
            return False
        except (TypeError, ValueError):
            return True
    if kind is int:
        return isinstance(v, bool) or not isinstance(v, int) or v < 0
    if kind is float:
        return isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or v < 0
    return not isinstance(v, kind)


def _record_problems(rec, schema, where, required):
    if not isinstance(rec, dict):
        return [f"{where} is not an object"]
    found = [f"unknown field {k!r} in {where}" for k in rec if k not in schema]
    found += [f"missing {k!r} in {where}" for k in required if k not in rec]
    found += [f"bad {k!r} in {where}: {rec[k]!r}"[:200] for k, kind in schema.items() if k in rec and _bad_value(rec[k], kind)]
    ident = rec.get("batch" if "batch" in schema else "id")
    if isinstance(ident, str) and not _ID.fullmatch(ident):
        found.append(f"bad batch id in {where}")
    return found


def _job_problems(jobs, where):
    found = []
    for cid, job in jobs.items():
        if not isinstance(job, dict):
            found.append(f"job {cid!r} in {where} is not an object")
            continue
        urls = job.get("urls")
        if urls is not None and not (isinstance(urls, list) and all(safety.safe_url(u) for u in urls)):
            found.append(f"unsafe urls in job {cid!r} of {where}")
    return found


def state_problems(state, buildout=None):
    """agent/state.json goes to main before any other check, so its shape is checked first: only the agent's own fields."""
    if not isinstance(state, dict):
        return ["agent/state.json is not an object"]
    blob = json.dumps([state, buildout], ensure_ascii=False)
    found = ["sensitive-looking string in the agent state"] if safety.SENSITIVE.search(blob) else []
    found += [f"unknown field {k!r} in agent/state.json" for k in state if k not in ("started", "spent_share", "pending", "ledger")]
    if "started" in state and _bad_value(state["started"], "date"):
        found.append(f"bad 'started' in agent/state.json: {state['started']!r}"[:200])
    if "spent_share" in state and (_bad_value(state["spent_share"], float) or state["spent_share"] > 2):
        found.append(f"bad 'spent_share' in agent/state.json: {state['spent_share']!r}"[:200])
    if not isinstance(state.get("ledger"), list):
        found.append("agent/state.json has no ledger list")
    else:
        for n, run in enumerate(state["ledger"]):
            found += _record_problems(run, _LEDGER, f"ledger run {n}", ("batch",))
    if state.get("pending") is not None:
        found += _record_problems(state["pending"], _PENDING, "the pending batch", ("id",))
        if isinstance((state["pending"] or {}).get("jobs"), dict):
            found += _job_problems(state["pending"]["jobs"], "the pending batch")
    if buildout is not None:
        if not isinstance(buildout, dict) or set(buildout) != {"batches", "done"} or not isinstance(buildout["batches"], dict) \
                or not isinstance(buildout["done"], list):
            found.append("agent/buildout_state.json must hold exactly 'batches' (an object) and 'done' (a list)")
        else:
            for bid, jobs in buildout["batches"].items():
                if not _ID.fullmatch(bid) or not isinstance(jobs, dict):
                    found.append(f"bad build-out batch {bid!r}"[:200])
                else:
                    found += _job_problems(jobs, f"build-out batch {bid}")
    return found


def spend_problems(old, new):
    """The agent only ever adds to its record: less spent than main says, or a run gone from the ledger, would raise its cap."""
    if not isinstance(new, dict) or not isinstance(new.get("ledger"), list):
        return []   # state_problems has said so
    found = []
    share, had = new.get("spent_share", 0), old.get("spent_share", 0)
    if not _bad_value(share, float) and share < had:
        found.append(f"'spent_share' went down: {had} to {share}")
    if new["ledger"][:len(old.get("ledger", []))] != old.get("ledger", []):
        found.append("a run that is on main is missing from the ledger or was changed")
    if new.get("started") != old.get("started", new.get("started")):
        found.append("'started' was changed")
    return found


def read_state():
    """Both state files, or the problem that stops them being read."""
    try:
        state = json.loads((ROOT / "agent" / "state.json").read_text())
        path = ROOT / "agent" / "buildout_state.json"
        return state, (json.loads(path.read_text()) if path.exists() else None), []
    except (OSError, json.JSONDecodeError) as ex:
        return {}, None, [f"agent state is not readable JSON: {ex}"]


def buildout_problems(built):
    found = []
    for k, b in built.items():
        if safety.publishable(b, k) != b:
            found.append(f"unreleased text or command in build-out {k}")
        if safety.SENSITIVE.search(json.dumps(b, ensure_ascii=False)):
            found.append(f"sensitive-looking string in build-out {k}")
        for field in ("inputs", "outputs", "setup_notes", "people_say", *(k for k, _ in safety.EXPLAIN)):
            if b.get(field) and b[field] != safety.sanitize(b[field], 10 ** 6):
                found.append(f"unsafe text in {field} of build-out {k}")
        found += [f"unsafe command in {f} of build-out {k}" for f in ("install", "example") if safety.DANGEROUS.search(b.get(f) or "")]
        found += [f"unsafe link in build-out {k}: {u!r}" for u in b.get("links") or [] if not safety.safe_url(u)]
    return found


def discussion_problems(links, said):
    found = []
    if links and not safety.SEARCH_LINKS_RELEASED:
        found.append("unreleased search links")
    if said and not safety.QUOTES_RELEASED:
        found.append("unreleased quotes")
    for i, urls in links.items():
        found += [f"not a discussion link for {i}: {u!r}" for u in urls if not safety.is_discussion(u)]
    for i, q in said.items():
        text = str(q.get("quote") or "")
        if text != safety.sanitize(text, 400) or safety.SENSITIVE.search(text) or "context" in q:
            found.append(f"unsafe quote for {i}")
        if not safety.safe_url(q.get("url")):
            found.append(f"unsafe quote link for {i}: {q.get('url')!r}")
    return found


def excerpt_problems(excerpts):
    found = []
    for i, x in excerpts.items():
        if set(x) - {"url"} - safety.EXCERPTS_RELEASED:
            found.append(f"unreleased excerpt field for {i}")
        if not safety.safe_url(x.get("url")):
            found.append(f"unsafe excerpt link for {i}: {x.get('url')!r}")
        for field in safety.EXCERPTS_RELEASED:
            for s in x.get(field) or []:
                if s != safety.sanitize(s, 400) or safety.SENSITIVE.search(s) or safety.BENCHMARK.search(s):
                    found.append(f"unsafe excerpt for {i}")
    return found


def discussions(name):
    p = ROOT / "research" / "discussions" / name
    return json.loads(p.read_text()) if p.exists() else {}


def changed_buildouts(base):
    """Build-outs in the working tree that differ from the ref."""
    changed = {}
    for p in sorted((ROOT / "research" / "buildout").glob("*.json")):
        try:
            before = json.loads(git("show", f"{base}:research/buildout/{p.name}"))
        except subprocess.CalledProcessError:
            before = {}
        changed.update({k: v for k, v in json.loads(p.read_text()).items() if v != before.get(k)})
    return changed


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True, text=True).stdout


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="HEAD")
    # publish.sh pushes the spend ledger before validating, so batches are new relative to the commit before that push
    ap.add_argument("--ledger-base", help="commit whose ledger counts as already seen (default: --base)")
    ap.add_argument("--state-only", action="store_true", help="check only the agent state files, against --base (publish.sh, before it pushes them)")
    ap.add_argument("--agent", action="store_true", help="the change comes from the agent, not a person: existing entries must keep their facts")
    a = ap.parse_args()
    state, built_state, unreadable = read_state()
    if a.state_only:
        try:
            before = json.loads(git("show", f"{a.base}:agent/state.json"))
        except subprocess.CalledProcessError:   # the first run of all
            before = {}
        found = unreadable or state_problems(state, built_state) + spend_problems(before, state)
        for p in found[:50]:
            print(f"- {p}")
        print(f"agent state: {'FAILED, ' + str(len(found)) + ' problem(s)' if found else 'passed'}")
        sys.exit(1 if found else 0)
    old, new, broken = {}, {}, []
    for f in git("ls-tree", "--name-only", a.base, "research/raw/").split():
        old[Path(f).name] = json.loads(git("show", f"{a.base}:{f}"))
    for p in sorted((ROOT / "research" / "raw").glob("*.json")):
        try:
            new[p.name] = json.loads(p.read_text())
        except json.JSONDecodeError as ex:
            broken.append(f"{p.name} is not valid JSON: {ex}")
    broken += unreadable or state_problems(state, built_state)
    try:
        seen = {r["batch"] for r in json.loads(git("show", f"{a.ledger_base or a.base}:agent/state.json"))["ledger"]}
    except (subprocess.CalledProcessError, KeyError):
        seen = set()
    ledger = [r for r in state.get("ledger") or [] if isinstance(r, dict) and r.get("batch") not in seen]
    found = broken + problems(old, new, ledger)
    if a.agent:   # publish.sh has just rebuilt the catalog
        catalog = "data/catalog.json"
        found += rewrite_problems(json.loads(git("show", f"{a.base}:{catalog}")), json.loads((ROOT / catalog).read_text()))
    found += buildout_problems(changed_buildouts(a.base))
    found += discussion_problems(discussions("links.json"), discussions("quotes.json"))
    path = ROOT / "research" / "excerpts.json"
    found += excerpt_problems(json.loads(path.read_text()) if path.exists() else {})
    for p in found[:50]:
        print(f"- {p}")
    print(f"validation: {'FAILED, ' + str(len(found)) + ' problem(s)' if found else 'passed'}")
    sys.exit(1 if found else 0)


if __name__ == "__main__":
    main()
