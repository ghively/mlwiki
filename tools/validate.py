#!/usr/bin/env python3
"""Gate for automated content changes: compares research/raw/ in the working tree with a git ref.

Only what changed is judged. Exit status 0 means the change may merge without a human.
Usage: python3 tools/validate.py [--base HEAD]
"""
import argparse, json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "agent"))
import safety  # noqa: E402

MAX_NEW_ENTRIES = 60
MAX_FAILURE_RATE = 0.2
def entries(docs):
    out = {}
    for f, d in docs.items():
        for c in d.get("categories", []):
            for e in c.get("entries", []):
                out[(f, c.get("name"), e.get("name"))] = e
    return out


def problems(old_docs, new_docs, new_ledger):
    old, new = entries(old_docs), entries(new_docs)
    found = [f"entry removed: {k}" for k in old if k not in new]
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
            if field in safety.TEXT_FIELDS and isinstance(v, str):
                if v != safety.sanitize(v, 10 ** 6):
                    found.append(f"unsafe text in {field} of {k}")
            if field in ("links", "community_links"):
                urls = v.values() if isinstance(v, dict) else v or []
                found += [f"unsafe link in {field} of {k}: {u!r}" for u in urls if u and not safety.safe_url(u)]
            if field == "runs_on" and isinstance(v, list):
                found += [f"unknown hardware label in {k}: {r!r}" for r in v if r not in safety.RUNTIMES]
            if field == "footprint_gb" and isinstance(v, (int, float)) and not 0 <= v <= safety.MAX_FOOTPRINT_GB:
                found.append(f"footprint out of scope in {k}: {v}")
    for run in new_ledger:
        total = run.get("ok", 0) + run.get("failed", 0)
        if total and run.get("failed", 0) / total > MAX_FAILURE_RATE:
            found.append(f"batch {run.get('batch')}: {run['failed']} of {total} requests failed")
    return found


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
    a = ap.parse_args()
    old, new, broken = {}, {}, []
    for f in git("ls-tree", "--name-only", a.base, "research/raw/").split():
        old[Path(f).name] = json.loads(git("show", f"{a.base}:{f}"))
    for p in sorted((ROOT / "research" / "raw").glob("*.json")):
        try:
            new[p.name] = json.loads(p.read_text())
        except json.JSONDecodeError as ex:
            broken.append(f"{p.name} is not valid JSON: {ex}")
    state = json.loads((ROOT / "agent" / "state.json").read_text())
    try:
        seen = {r["batch"] for r in json.loads(git("show", f"{a.ledger_base or a.base}:agent/state.json"))["ledger"]}
    except (subprocess.CalledProcessError, KeyError):
        seen = set()
    found = broken + problems(old, new, [r for r in state.get("ledger", []) if r["batch"] not in seen])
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
