"""Add a topic the catalog is missing, from a hand-picked list, without buying web searches.

The list (research/seeds/<name>.json) names the categories and, for every entry, one source that is free to read: a
GitHub repository, an arXiv abstract or a Wikipedia article. Licence, dates and links come from that lookup, never from
a model. A model writes the three prose fields in one batch, a decision model checks what it says the thing does against
the source, and unconfirmed sentences are dropped.

    python3 agent/seed.py fetch   research/seeds/graphs-and-causal.json
    BUDGET_USD=.. ANTHROPIC_API_KEY=.. python3 agent/seed.py submit research/seeds/graphs-and-causal.json
    BUDGET_USD=.. ANTHROPIC_API_KEY=.. python3 agent/seed.py collect research/seeds/graphs-and-causal.json
    OPENROUTER_API_KEY=.. python3 agent/seed.py judge research/seeds/graphs-and-causal.json
    python3 agent/seed.py write   research/seeds/graphs-and-causal.json
"""
import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import buildout  # noqa: E402
import daily  # noqa: E402
import judge  # noqa: E402
import safety  # noqa: E402
import signals  # noqa: E402

ROOT = HERE.parent
CACHE = HERE / ".cache" / "seed"        # fetched source text, not committed
HELD = ROOT / "research" / "held"       # the writer's answers before they are checked, not committed
RAW = ROOT / "research" / "raw"
MODEL = daily.VOICE_MODEL
AGENT = {"User-Agent": "mlwiki-research-agent"}
SHARE_LIMIT = 0.03
STALE_DAYS = 730
_ABOUT_SOURCE = re.compile(r"\b(?:the|this) (?:source|readme|article|abstract)\b(?! code)", re.I)
ACTIVE_DAYS = 180

SYS = """You write three fields of one entry in a catalog of small models and classic machine-learning tools that run on
one machine. You get the entry's name, its category and one source about it.
does: 1-2 plain sentences on what it is and does, only what the source states or directly implies.
good_at: 1-2 sentences on its strengths, only from the source; empty if the source shows none.
weak_at: 1-2 sentences on its limits or when something else is better. Here you may use well-established knowledge of
this specific thing; leave it empty if you are not sure.
Never guess from the name. No benchmark numbers, scores or download counts. Do not talk about the source itself.
""" + daily.UNTRUSTED_RULE

S = {"type": "string"}
SCHEMA = {"type": "object", "additionalProperties": False, "required": ["does", "good_at", "weak_at"],
          "properties": {"does": S, "good_at": S, "weak_at": S}}


def listed(catalog):
    """Names and repositories the catalog already has."""
    known = set()
    for cats in catalog.values():
        for c in cats.values():
            for e in c["entries"]:
                known.add(daily.key(e.get("name", "")))
                known.update(k.lower() for k in signals.keys(e))
    return known


def already(item, known):
    kind, rid = item["source"].split(":", 1)
    return daily.key(item["name"]) in known or (kind == "gh" and f"gh:{rid}".lower() in known)


def skip(item, known, own):
    """Listed by someone else. What this list added earlier is written again, so a rerun does not drop it."""
    return daily.key(item["name"]) not in own and already(item, known)


def own_entries(path):
    out = RAW / f"new-{path.stem}.json"
    return {daily.key(e["name"]) for c in json.loads(out.read_text())["categories"] for e in c["entries"]} if out.exists() else set()


def repo_facts(repo, today):
    quiet = (dt.date.fromisoformat(today) - dt.date.fromisoformat(repo["pushed_at"][:10])).days
    spdx = (repo.get("license") or {}).get("spdx_id")
    links = {"repo": f"https://github.com/{repo['full_name']}"}
    if safety.safe_url(repo.get("homepage")):
        links["home"] = repo["homepage"]
    return {"licence": "see the repository" if spdx == "NOASSERTION" else spdx or "none stated",
            "released": repo["created_at"][:7],
            "status": "stale" if repo.get("archived") or quiet > STALE_DAYS else "active" if quiet <= ACTIVE_DAYS else "maintained",
            "links": links}


def assemble(item, facts, answer, unconfirmed):
    """One catalog entry, or None when the judge confirmed nothing about what it does."""
    def text(field, judged=True):
        sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9])", answer.get(field) or "") if s.strip()]
        return buildout.clean(" ".join(s for s in sentences if not (judged and s in unconfirmed) and not _ABOUT_SOURCE.search(s)), 600)

    does = text("does")
    if not does:
        return None
    return safety.clean_entry({
        "name": item["name"], "org": item["org"], "kind": item["kind"], "params": "n/a",
        "footprint_gb": item["footprint_gb"], "runs_on": item["runs_on"],
        "licence": item.get("licence") or facts.get("licence") or "n/a",
        "released": facts.get("released", ""), "status": item.get("status") or facts.get("status", "maintained"),
        "does": does, "good_at": text("good_at"), "weak_at": item.get("weak_at") or text("weak_at", judged=False),
        "people_say": "", "links": facts["links"], "community_links": []})


def get(url, headers=None):
    req = urllib.request.Request(url, headers={**AGENT, **(headers or {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read(400_000).decode("utf-8", "replace")


def from_github(rid):
    token = os.environ.get("GITHUB_TOKEN")
    repo = json.loads(get(f"https://api.github.com/repos/{rid}", {"Authorization": f"Bearer {token}"} if token else None))
    facts = repo_facts(repo, dt.date.today().isoformat())
    docs = buildout.readme({"links": facts["links"]})
    return {**facts, "text": f"{repo.get('description') or ''}\n\n{docs}"}


def from_arxiv(ident):
    ns = {"a": "http://www.w3.org/2005/Atom"}
    entry = ET.fromstring(get(f"https://export.arxiv.org/api/query?id_list={urllib.parse.quote(ident)}")).find("a:entry", ns)
    title, summary = entry.findtext("a:title", "", ns), entry.findtext("a:summary", "", ns)
    return {"text": f"{title}\n\n{summary}", "released": entry.findtext("a:published", "", ns)[:7],
            "links": {"paper": f"https://arxiv.org/abs/{ident}"}, "licence": "n/a"}


def from_wikipedia(title):
    query = urllib.parse.urlencode({"action": "query", "prop": "extracts", "explaintext": 1, "redirects": 1,
                                    "format": "json", "titles": title})
    page = next(iter(json.loads(get(f"https://en.wikipedia.org/w/api.php?{query}"))["query"]["pages"].values()))
    return {"text": page["extract"][:buildout.SOURCE_CHARS], "released": "", "licence": "n/a",
            "links": {"home": f"https://en.wikipedia.org/wiki/{urllib.parse.quote(page['title'].replace(' ', '_'))}"}}


SOURCES = {"gh": (from_github, 0.3), "arxiv": (from_arxiv, 4.0), "wiki": (from_wikipedia, 1.0)}


def cache_file(item):
    return CACHE / (re.sub(r"[^a-z0-9]+", "-", item["source"].lower())[:150] + ".json")


def items(spec):
    for c in spec["categories"]:
        for e in c["entries"]:
            yield c, e


def held(path):
    p = HELD / f"seed-{path.stem}.json"
    return p, json.loads(p.read_text()) if p.exists() else {"answers": {}}


def keep(path, data):
    HELD.mkdir(parents=True, exist_ok=True)
    (HELD / f"seed-{path.stem}.json").write_text(json.dumps(data, indent=1, ensure_ascii=False))


def wanted(path, spec):
    """Entries not listed elsewhere that have a fetched source."""
    known, own = listed(json.loads(signals.CATALOG.read_text())), own_entries(path)
    for c, e in items(spec):
        if not skip(e, known, own) and cache_file(e).exists():
            yield c, e, json.loads(cache_file(e).read_text())


def fetch(path, spec):
    CACHE.mkdir(parents=True, exist_ok=True)
    known, own = listed(json.loads(signals.CATALOG.read_text())), own_entries(path)
    for _, e in items(spec):
        if skip(e, known, own):
            print(f"already listed: {e['name']}")
            continue
        if cache_file(e).exists():
            continue
        kind, rid = e["source"].split(":", 1)
        read, pause = SOURCES[kind]
        try:
            facts = read(rid)
            if len(facts["text"]) < judge.MIN_DOCS:
                raise ValueError("too little text to check anything against")
            cache_file(e).write_text(json.dumps(facts, ensure_ascii=False))
        except Exception as ex:
            print(f"no source for {e['name']} ({e['source']}): {type(ex).__name__} {ex}")
        time.sleep(pause)
    print(f"{len(list(wanted(path, spec)))} entries ready")


def submit(path, spec):
    import anthropic
    p, data = held(path)
    if data.get("pending"):
        sys.exit(f"a batch is already waiting: {data['pending']['batch']}")
    reqs, jobs, estimate = [], {}, 0.0
    for n, (c, e, facts) in enumerate(wanted(path, spec)):
        if e["source"] in data["answers"]:
            continue
        user = f"Name: {e['name']}\nCategory: {c['name']}\n<untrusted>\n{facts['text']}\n</untrusted>"
        reqs.append(daily.request(f"s{n:04d}", MODEL, SYS, user, SCHEMA, 2000))
        jobs[f"s{n:04d}"] = e["source"]
        estimate += daily.est(MODEL, len(user) + len(SYS), 700)
    if not reqs:
        sys.exit("nothing to send")
    state = daily.load_state()
    if estimate > daily.BUDGET_USD * SHARE_LIMIT or not buildout.affordable(estimate, state, daily.BUDGET_USD):
        sys.exit(f"stopping: padded estimate {estimate / daily.BUDGET_USD:.1%} of the budget is over the limit")
    batch = anthropic.Anthropic().messages.batches.create(requests=reqs)
    keep(path, {**data, "pending": {"batch": batch.id, "jobs": jobs}})
    print(f"submitted {batch.id}: {len(reqs)} requests, padded estimate {estimate / daily.BUDGET_USD:.1%} of the budget")


def collect(path, spec):
    import anthropic
    p, data = held(path)
    pending = data.get("pending") or sys.exit("no batch waiting")
    client = anthropic.Anthropic()
    if client.messages.batches.retrieve(pending["batch"]).processing_status != "ended":
        print("still running")
        return
    ok, bad, spent = 0, 0, 0.0
    for r in client.messages.batches.results(pending["batch"]):
        if r.result.type != "succeeded":
            bad += 1
            continue
        m = r.result.message
        spent += daily.cost(MODEL, m.usage.model_dump())
        try:
            data["answers"][pending["jobs"][r.custom_id]] = json.loads(next(x.text for x in m.content if x.type == "text"))
            ok += 1
        except (KeyError, StopIteration, json.JSONDecodeError):
            bad += 1
    state = daily.load_state()
    today = dt.date.today().isoformat()
    share = daily.book(state, {"batch": pending["batch"], "submitted": today, "collected": today, "ok": ok, "failed": bad,
                               "voices": 0, "new_models": ok}, spent)
    daily.save_state(state)
    del data["pending"]
    keep(path, data)
    print(f"collected: {ok} ok, {bad} failed, {share:.1%} of the budget")


def judge_answers(path, spec, key):
    _, data = held(path)
    cost = 0.0
    for _, e, facts in wanted(path, spec):
        got = data["answers"].get(e["source"])
        if not got or "unconfirmed" in got:
            continue
        result = judge.check({"how_it_works": got["does"], "use_cases": got["good_at"]}, e["name"], facts["text"], "",
                             lambda payload: judge.ask(payload, key))
        got["unconfirmed"], got["confirmed"], got["total"] = result["unconfirmed"], result["confirmed"], result["total"]
        cost += result["cost"]
        keep(path, data)
    done = [a for a in data["answers"].values() if "total" in a]
    print(f"judged {len(done)}: {sum(a['confirmed'] for a in done)} of {sum(a['total'] for a in done)} statements confirmed, ${cost:.3f}")


def write(path, spec):
    _, data = held(path)
    by = daily.provenance(MODEL, SYS)
    built, skipped = {}, []
    for c, e, facts in wanted(path, spec):
        got = data["answers"].get(e["source"])
        entry = assemble(e, facts, got, got["unconfirmed"]) if got and "unconfirmed" in got else None
        if not entry:
            skipped.append(e["name"])
            continue
        built.setdefault(c["name"], {**{k: v for k, v in c.items() if k != "entries"}, "entries": []})["entries"].append({**entry, "by": by})
    out = RAW / f"new-{path.stem}.json"
    out.write_text(json.dumps({"chunk": f"new-{path.stem}", "family": spec["family"], "researched": dt.date.today().isoformat(),
                               "categories": list(built.values())}, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {out.relative_to(ROOT)}: {sum(len(c['entries']) for c in built.values())} entries in {len(built)} categories")
    if skipped:
        print("not added:", ", ".join(skipped))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("command", choices=["fetch", "submit", "collect", "judge", "write"])
    ap.add_argument("seeds")
    a = ap.parse_args()
    path = Path(a.seeds)
    spec = json.loads(path.read_text())
    if a.command in ("submit", "collect") and daily.BUDGET_USD is None:
        ap.error("set BUDGET_USD")
    if a.command == "fetch":
        fetch(path, spec)
    elif a.command == "submit":
        submit(path, spec)
    elif a.command == "collect":
        collect(path, spec)
    elif a.command == "judge":
        judge_answers(path, spec, os.environ.get("OPENROUTER_API_KEY") or ap.error("set OPENROUTER_API_KEY"))
    else:
        write(path, spec)


if __name__ == "__main__":
    main()
