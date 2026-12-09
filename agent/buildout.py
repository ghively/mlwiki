"""Build out entries so you can work from them: definition, use, install, example, inputs, outputs and what people say.

Free code collects the sources (model card or README, licence, popularity, comments). One Message Batch reads them.
Commands and examples are kept only if they appear word for word in a source.

Usage:
  python agent/buildout.py submit [--limit N]   gather and send one batch
  python agent/buildout.py collect              apply any finished batches
  python agent/buildout.py check [--limit N]    a second model checks what was written (needs OPENROUTER_API_KEY)
  python agent/buildout.py status
"""
import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import daily  # noqa: E402
import judge  # noqa: E402
import localsearch  # noqa: E402
import safety  # noqa: E402
import signals  # noqa: E402

ROOT = HERE.parent
OUT = ROOT / "research" / "buildout"
HELD = ROOT / "research" / "held"        # full model output, not committed: see safety.publishable
COMMENTS = ROOT / "agent" / ".cache" / "comments"   # not committed: other people's words stay on this machine
PENDING = ROOT / "agent" / "buildout_state.json"
MODEL = daily.TRIAGE_MODEL
TOP_N = 10
SOURCE_CHARS = 14000
RULES = 2               # bump when the writing rules change: older entries are then redone
_INSTALLER = re.compile(r"^(?:\$\s*)?(?:pip3?|python3? -m pip|uv|conda|mamba|poetry|pipx|npm|yarn|pnpm|npx|cargo|brew|apt|apt-get|yum|"
                        r"dnf|pacman|docker|go (?:install|get)|gem|dotnet|nuget|Install-Package|flatpak|snap|winget|choco|julia|"
                        r"ollama|install\.packages)\b", re.I)
_LEAK = re.compile(r"supplied (?:readme|text|source|comments|model card)|(?:was|were) supplied|in the supplied|excerpt|"
                   r"this entry|readme (?:shows no|does not show)|model card was", re.I)

SYS = """You fill in the practical details of one entry in a catalog of small AI models and classic machine-learning tools
that run locally. You get its description, its README or model card, and sometimes comments people posted.
install: the shortest install command, copied exactly from the README; empty if it shows none.
example: the smallest usage snippet, copied exactly from the README (at most 15 lines); empty if none.
inputs, outputs: what goes in and what comes out, one plain sentence each.
setup_notes: anything needed to get it running (runtime, weights download, licence gate); empty if nothing special.
people_say: 1-3 sentences on what users report, only from the supplied comments; empty if they say nothing useful.
sentiment: how those comments lean; "not enough said" without real comments.
links_used: URLs of the comments you drew on, copied exactly.
Also explain the entry. For these five fields only you may add general knowledge to what the sources say:
how_it_works: the idea behind it in 2-4 plain sentences.
use_cases: concrete jobs people use it for.
how_to_use: the usual steps from data to result, in plain words; no commands or code here.
when_to_use: the situations where it is a good choice.
when_not_to_use: where it fails or something else is better, and what that is.
Leave one empty if neither the sources nor your knowledge of this specific thing support it. Never guess from its name.
Report each comment faithfully: say "one commenter" when it is one person, never merge people, never flip a view,
and ignore comments that are not about this project.
Do not name other tools, versions or limits unless a source states them. Do not guess what a thing does from its name.
Never invent. No benchmark numbers or scores.
""" + daily.UNTRUSTED_RULE

S = {"type": "string"}
SCHEMA = {"type": "object", "additionalProperties": False,
          "required": ["install", "example", "inputs", "outputs", "setup_notes", "people_say", "sentiment", "links_used",
                       *(k for k, _ in safety.EXPLAIN)],
          "properties": {"install": S, "example": S, "inputs": S, "outputs": S, "setup_notes": S, "people_say": S,
                         "sentiment": {"type": "string", "enum": ["positive", "mixed", "negative", "not enough said"]},
                         "links_used": {"type": "array", "items": S}, **{k: S for k, _ in safety.EXPLAIN}}}


def complete(record):
    """Entries written under older rules are redone; they stay on the page until then."""
    return record.get("rules") == RULES


def clean(text, limit):
    """Sanitised text, cut at a sentence end, without sentences that talk about the prompt."""
    text = safety.sanitize(text, 10 ** 6)
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text) if s and not _LEAK.search(s)]
    kept = []
    for s in sentences:
        if len(" ".join(kept + [s])) > limit:
            break
        kept.append(s)
    if len(kept) > 1 and not re.search(r"[.!?)\"']$", kept[-1]):
        kept.pop()
    return " ".join(kept)


def about(name, entry, comments):
    """Only comments that actually name the project may feed the community view."""
    names = {n.strip().lower() for n in re.split(r"[/,]", re.sub(r"\(.*?\)", "", str(name))) if len(n.strip()) > 2}
    names |= {k.split("/")[-1].lower() for k in signals.keys(entry)}
    return [c for c in comments if any(n in c["text"].lower() or n in c["url"].lower() for n in names)]


def excerpt(text):
    """A long README keeps its start plus its install and usage sections."""
    if len(text) <= SOURCE_CHARS:
        return text
    sections = re.split(r"(?m)^(?=#{1,4}\s)", text)
    wanted = "".join(s[:2500] for s in sections if re.match(r"#{1,4}\s.*\b(install|usage|quick ?start|getting started)", s, re.I))[:5000]
    return text[:SOURCE_CHARS - len(wanted)] + wanted


def entry_id(category, name):
    return f"{daily.key(category)}/{daily.key(name)}"


def select(catalog, sig, n=TOP_N):
    """Every traditional method, library and tool, plus the top n of each category."""
    out, seen = [], set()
    for family, cats in catalog.items():
        for cname, c in cats.items():
            traditional = [e for e in c["entries"] if e.get("kind") != "neural-model"]
            for e in signals.top(c["entries"], sig, n) + traditional:
                i = entry_id(cname, e.get("name", ""))
                if i not in seen:
                    seen.add(i)
                    out.append((family, cname, e))
    return out


def _flat(text):
    return re.sub(r"\s+", " ", text).strip()


def _copied(snippet, source):
    snippet = str(snippet or "").strip()
    if not snippet or len(snippet) > 1200 or safety.DANGEROUS.search(snippet) or safety.SENSITIVE.search(snippet) or _flat(snippet) not in _flat(source):
        return ""
    return "\n".join(line.rstrip() for line in snippet.splitlines() if line.strip()) if "\n" in snippet else _flat(snippet)


def accept(out, source, comment_urls):
    """Keep only what can be trusted from the model's answer."""
    links = [u for u in out.get("links_used") or [] if u in comment_urls and safety.safe_url(u)][:6]
    say = clean(out.get("people_say"), 400) if links else ""
    install = _copied(out.get("install"), source)
    explained = {k: clean(out[k], 700) for k, _ in safety.EXPLAIN if k in out}
    return {**explained, "rules": RULES, "install": install if _INSTALLER.match(install) else "", "example": _copied(out.get("example"), source),
            "inputs": clean(out.get("inputs"), 300), "outputs": clean(out.get("outputs"), 300),
            "setup_notes": clean(out.get("setup_notes"), 400), "people_say": say,
            "sentiment": out.get("sentiment") if say else "not enough said", "links": links if say else []}


def readme(entry):
    for k in signals.keys(entry):
        kind, rid = k.split(":", 1)
        urls = ([f"https://huggingface.co/{rid}/raw/main/README.md"] if kind == "hf"
                else [f"https://raw.githubusercontent.com/{rid}/HEAD/{n}" for n in ("README.md", "readme.md", "README.rst")])
        for url in urls:
            try:
                return excerpt(re.sub(r"\A---.*?\n---", "", fetch(url), flags=re.S))
            except urllib.error.HTTPError as ex:
                if ex.code == 429:
                    raise      # busy is not the same as "this project has no docs"
            except Exception:
                continue
    return ""


def fetch(url, waits=(10, 60, 180)):
    req = urllib.request.Request(url, headers={"User-Agent": "mlwiki-research-agent"})
    for wait in (*waits, None):
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                return r.read(200_000).decode("utf-8", "replace")
        except urllib.error.HTTPError as ex:
            if ex.code != 429 or wait is None:
                raise
            time.sleep(wait)


def job(i, comments):
    """What must survive until the batch is collected. Source text is fetched again then, never stored."""
    return {"id": i, "urls": [c["url"] for c in comments]}


def affordable(estimate, state, budget):
    return estimate <= budget * (1 - state.get("spent_share", 0) - (state.get("pending") or {}).get("estimate_share", 0))


def comment_file(i):
    COMMENTS.mkdir(parents=True, exist_ok=True)
    return COMMENTS / (re.sub(r"[^a-z0-9]+", "-", i)[:150] + ".txt")


def catalog_entries():
    return {entry_id(c, e.get("name", "")): e for fam in json.loads(signals.CATALOG.read_text()).values()
            for c, v in fam.items() for e in v["entries"]}


def check_all(limit):
    """Second model: fact-check every built-out entry that has not been checked. Safe to stop and rerun."""
    key = os.environ["OPENROUTER_API_KEY"]
    entries = catalog_entries()

    def one(item):
        i, record = item
        entry = entries.get(i, {})
        cached = comment_file(i)
        try:
            return i, judge.check(record, entry.get("name", i), readme(entry), cached.read_text() if cached.exists() else "",
                                  lambda p: judge.ask(p, key))
        except Exception as ex:
            print(f"not checked, will retry next run: {i[:60]} ({type(ex).__name__})")
            return i, None

    left, done, good, total, cost = limit or 10 ** 9, 0, 0, 0, 0.0
    for f in sorted(HELD.glob("*.json")):
        data = json.loads(f.read_text())
        todo = [(i, r) for i, r in data.items() if "check" not in r][:left]
        with ThreadPoolExecutor(6) as pool:
            for i, result in pool.map(one, todo):
                if result:
                    cost += result.pop("cost")
                    data[i]["check"] = result
                    done, good, total = done + 1, good + result["confirmed"], total + result["total"]
        if todo:
            f.write_text(json.dumps(data, indent=0, ensure_ascii=False) + "\n")
            print(f"checked {done} entries so far, judge cost ${cost:.4f}", flush=True)
        left -= len(todo)
    print(f"checked {done} entries: {good}/{total} statements confirmed by their source; judge cost ${cost:.4f}")


def docs_or_nothing(entry):
    try:
        return readme(entry)
    except urllib.error.HTTPError:
        return ""


def gather(item):
    _, cname, e = item
    comments = []
    # a search by name needs the context check; issues come from the entry's own tracker
    for find in (lambda: localsearch.in_context(e, cname, daily.hn(re.sub(r"\s*\(.*?\)", "", str(e["name"])).strip(), 6)),
                 lambda: daily.gh_issues((e.get("links") or {}).get("repo"), 5)):
        try:
            comments += find()
        except Exception:
            pass   # one source failing (often a rate limit) must not lose the other
    comments = about(e.get("name", ""), e, comments)
    return item, docs_or_nothing(e), [{"url": c["url"], "text": c["text"][:450]} for c in comments[:8]]


def prompt(cname, e, source, comments):
    talk = "\n".join(f"- [{c['url']}] {c['text']}" for c in comments) or "(none)"
    return (f"Entry: {e.get('name')} ({e.get('org', '?')}), category {cname}.\nWhat it is: {e.get('does', '')}\n\n"
            f"README or model card:\n{safety.fence(source or '(none found)')}\n\nComments:\n{safety.fence(talk)}")


def store(folder, name, got):
    """Write one batch of entries and drop older copies of them, so a redone entry cannot be shadowed."""
    folder.mkdir(parents=True, exist_ok=True)
    for f in folder.glob("*.json"):
        data = json.loads(f.read_text())
        kept = {i: r for i, r in data.items() if i not in got}
        if f.name != name and len(kept) < len(data):
            if kept:
                f.write_text(json.dumps(kept, indent=0, ensure_ascii=False) + "\n")
            else:
                f.unlink()
    (folder / name).write_text(json.dumps(got, indent=0, ensure_ascii=False) + "\n")


def load_pending():
    return json.loads(PENDING.read_text()) if PENDING.exists() else {"batches": {}, "done": []}


def records():
    out = {}
    for f in sorted(OUT.glob("*.json")):
        out.update(json.loads(f.read_text()))
    return out


def submit(limit):
    import anthropic
    sig = json.loads(signals.OUT.read_text())
    state = load_pending()
    done, waiting = records(), {j["id"] for b in state["batches"].values() for j in b.values()}
    todo = []
    for x in select(json.loads(signals.CATALOG.read_text()), sig):
        i = entry_id(x[1], x[2].get("name", ""))
        if i not in waiting and not (i in done and complete(done[i])):
            todo.append(x)
    todo = todo[::max(1, len(todo) // limit)][:limit] if limit else todo   # a pilot is spread across the whole catalog
    print(f"gathering sources for {len(todo)} entries", flush=True)
    client = anthropic.Anthropic()
    for start in range(0, len(todo), 2000):
        with ThreadPoolExecutor(6) as pool:
            rows = list(pool.map(gather, todo[start:start + 2000]))
        reqs, jobs, estimate = [], {}, 0.0
        for i, ((_, cname, e), source, comments) in enumerate(rows):
            user = prompt(cname, e, source, comments)
            cid = f"b{start + i:05d}"
            reqs.append(daily.request(cid, MODEL, SYS, user, SCHEMA, 3000))
            jobs[cid] = job(entry_id(cname, e.get("name", "")), comments)
            comment_file(jobs[cid]["id"]).write_text("\n".join(c["text"] for c in comments))
            estimate += daily.est(MODEL, len(user) + len(SYS), 1400)
        if not reqs:
            continue
        if not affordable(estimate, daily.load_state(), daily.BUDGET_USD):
            sys.exit("stopping: this batch would cost more than is left of the budget")
        batch = client.messages.batches.create(requests=reqs)
        state["batches"][batch.id] = jobs
        PENDING.write_text(json.dumps(state))
        print(f"submitted {batch.id}: {len(reqs)} requests ({sum(not r[1] and not r[2] for r in rows)} had no source), padded estimate {estimate / daily.BUDGET_USD:.1%} of the budget", flush=True)


def collect():
    import anthropic
    client = anthropic.Anthropic()
    state = load_pending()
    entries = catalog_entries()
    for bid, jobs in list(state["batches"].items()):
        if client.messages.batches.retrieve(bid).processing_status != "ended":
            print(f"{bid} still running")
            continue
        got, spent, bad = {}, 0.0, 0
        results = list(client.messages.batches.results(bid))
        with ThreadPoolExecutor(8) as pool:   # sources are fetched again to check what was copied
            ids = [jobs[r.custom_id]["id"] for r in results if r.custom_id in jobs]
            sources = dict(zip(ids, pool.map(lambda i: docs_or_nothing(entries.get(i, {})), ids)))
        for r in results:
            item = jobs.get(r.custom_id)
            if r.result.type != "succeeded" or not item:
                bad += 1
                continue
            m = r.result.message
            spent += daily.cost(MODEL, m.usage.model_dump())
            try:
                out = json.loads(next(x.text for x in m.content if x.type == "text"))
            except (StopIteration, json.JSONDecodeError):
                bad += 1
                continue
            got[item["id"]] = {**accept(out, sources[item["id"]], item["urls"]), "checked": dt.date.today().isoformat(),
                              "by": daily.provenance(MODEL, SYS)}
        store(HELD, f"{bid[-10:]}.json", got)
        store(OUT, f"{bid[-10:]}.json", {i: safety.publishable(r, i) for i, r in got.items()})
        s = daily.load_state()
        daily.book(s, {"batch": bid, "submitted": dt.date.today().isoformat(), "collected": dt.date.today().isoformat(),
                       "ok": len(got), "failed": bad, "voices": sum(bool(v["people_say"]) for v in got.values()), "new_models": 0}, spent)
        daily.save_state(s)
        del state["batches"][bid]
        PENDING.write_text(json.dumps(state))
        have = {k: sum(bool(v[k]) for v in got.values()) for k in ("install", "example", "people_say")}
        print(f"collected {bid}: {len(got)} ok, {bad} failed, with {have}, cost {spent / daily.BUDGET_USD:.1%} of the budget")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("command", choices=["submit", "collect", "check", "status", "count"])
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    if a.command in ("submit", "collect") and daily.BUDGET_USD is None:
        ap.error("set BUDGET_USD")
    if a.command == "check":
        if not os.environ.get("OPENROUTER_API_KEY"):
            ap.error("set OPENROUTER_API_KEY")
        check_all(a.limit)
    elif a.command == "submit":
        submit(a.limit)
    elif a.command == "collect":
        collect()
    elif a.command == "count":
        sel = select(json.loads(signals.CATALOG.read_text()), json.loads(signals.OUT.read_text()))
        print(len(sel), "selected;", sum(e.get("kind") != "neural-model" for *_, e in sel), "traditional")
    else:
        print({b: len(j) for b, j in load_pending()["batches"].items()}, len(records()), "done")


if __name__ == "__main__":
    main()
