#!/usr/bin/env python3
"""Build the encyclopedia pages from research/raw/*.json.

Usage: python3 tools/build_pages.py   (run from the repo root)

Reads every research JSON file, drops entries over the 28 GB limit (32 GB class), tags each entry ≤16 GB or 32 GB class, merges duplicate
entries within a category, and writes:
  encyclopedia/README.md                     families and categories
  encyclopedia/<family>/README.md            one family
  encyclopedia/<family>/<category>.md        one category with every entry
  encyclopedia/INDEX.md                      every entry A-Z
  data/catalog.json                          the merged machine-readable catalog
"""
import json, re, sys, collections
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "agent"))
import links  # noqa: E402
import safety  # noqa: E402
import signals  # noqa: E402
import tidy  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "research" / "raw"
ENC = ROOT / "encyclopedia"
LIMIT_GB = 28        # 32 GB unified-memory class (Apple Silicon GPU wired limit is ~28 GiB)
CORE_GB = 16         # the core tier: fits a 16 GB machine

STRIP = re.compile(r"\s*\((⚠ GAP[^)]*|swept only|risk category)\)", re.I)


CHUNKS_FILE = ROOT / "research" / "chunks.json"
FAMILY_BY_CHUNK = {c["slug"]: c["family"] for c in json.loads(CHUNKS_FILE.read_text())} if CHUNKS_FILE.exists() else {}


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:70]


def anchor(s):
    """GitHub's heading anchor: lowercase, drop punctuation, spaces to hyphens."""
    return re.sub(r"[^\w\- ]", "", str(s).lower()).replace(" ", "-")


def key(name):
    return re.sub(r"[^a-z0-9]", "", name.lower())


def md(s):
    """Third-party text never becomes HTML or a link, and cannot break a table."""
    t = re.sub(r"<(?=[!/]?[A-Za-z])", "&lt;", safety.unlink(s))
    return t.replace("|", "\\|").replace("\n", " ").strip()


def tier(e):
    fp = e.get("footprint_gb")
    if not isinstance(fp, (int, float)):
        return "?"
    return "≤16 GB" if fp <= CORE_GB else "32 GB class"


def size_str(e):
    fp = e.get("footprint_gb")
    if isinstance(fp, (int, float)):
        if fp < 0.1:
            return f"{round(fp * 1000)} MB" if fp > 0 else "<1 MB"
        return f"{fp:g} GB"
    return "?"


def load():
    fams = collections.OrderedDict()
    dropped = []
    repos = set()          # repositories already shown; the daily agent has listed one twice
    for f in sorted(RAW.glob("*.json"), key=lambda p: (p.name.startswith(("band32-", "daily-")), p.name)):
        try:
            d = json.loads(f.read_text())
        except json.JSONDecodeError:
            print(f"skip {f.name}: not valid JSON (being written?)")
            continue
        if not isinstance(d, dict) or "categories" not in d:
            continue
        fam = d.get("family") or FAMILY_BY_CHUNK.get(f.stem) or f.stem
        fam = STRIP.sub("", fam).strip()
        for c in d["categories"]:
            name = STRIP.sub("", c["name"]).strip()
            cfam = STRIP.sub("", c.get("family") or fam).strip()   # daily files carry the family per category
            cat = fams.setdefault(cfam, collections.OrderedDict()).setdefault(name, {
                "name": name, "does": "", "uses": [], "maturity": "", "state_of_play": "",
                "gap": "", "watch": [], "entries": {}, "source": f.stem})
            for k in ("does", "maturity", "state_of_play", "gap"):
                if c.get(k) and len(str(c[k])) > len(str(cat[k])):
                    cat[k] = c[k]
            for k in ("uses", "watch"):
                for v in c.get(k) or []:
                    if v not in cat[k]:
                        cat[k].append(v)
            for e in c.get("entries", []):
                fp = e.get("footprint_gb")
                if isinstance(fp, (int, float)) and fp > LIMIT_GB:
                    dropped.append((name, e.get("name")))
                    continue
                k = key(e.get("name", ""))
                if not k:
                    continue
                repo = (e.get("links") or {}).get("hf")
                if f.name.startswith("daily-") and repo in repos:
                    continue
                if repo:
                    repos.add(repo)
                if k in cat["entries"]:
                    old = cat["entries"][k]
                    for f2, v in e.items():
                        if v and not old.get(f2):
                            old[f2] = v
                else:
                    cat["entries"][k] = e
    return fams, dropped


def tidy_text(fams):
    """Notes the research passes left about their own work (placeholders, first person) are reworded or dropped (tools/tidy.py)."""
    for cats in fams.values():
        for c in cats.values():
            for k in ("does", "state_of_play", "gap"):
                c[k] = tidy.text(c[k], category=True)
            c["uses"] = [u for u in (tidy.text(u, category=True) for u in c["uses"]) if u]
            c["watch"] = [w for w in (w if safety.safe_url(w) else tidy.text(w, category=True) for w in c["watch"]) if w]
            for e in c["entries"].values():
                for k in ("does", "good_at", "weak_at", "licence", "params"):
                    if isinstance(e.get(k), str):
                        e[k] = tidy.text(e[k])
                if "people_say" in e:
                    e["people_say"] = tidy.people_say(e["people_say"])


NO_DISCUSSION = "No community discussion linked yet."


HOW = {"finetune": "fine-tuned from", "quantized": "quantized from", "adapter": "adapter on", "merge": "merged from",
       "built_on": "built on", "superseded_by": "superseded by"}
SHOWN = 6


def family_line(e, where):
    """One line of family links. `where` maps a repository to (entry name, link) for the models this wiki has."""
    def to(repo):
        name, url = where.get(repo.lower(), (repo, f"https://huggingface.co/{repo}"))
        return f"[{md(name)}]({url})"
    parts = [f"{HOW[r]} {to(other)}" for r, other in e.get("lineage", []) if r in HOW]
    built = e.get("variants", [])
    if built:
        more = f" and {len(built) - SHOWN} more" if len(built) > SHOWN else ""
        parts.append("others here built on it: " + ", ".join(to(r) for r in built[:SHOWN]) + more)
    return f"- **Family** (as declared on Hugging Face): {'; '.join(parts)}" if parts else ""


def entry_block(e, where=None):
    links = e.get("links") or {}
    lk = " · ".join(f"[{n}]({u})" for n, u in (("Hugging Face", links.get("hf")), ("Repo", links.get("repo")),
                    ("Paper", links.get("paper")), ("Home", links.get("home"))) if safety.safe_url(u))
    lines = [f"### {md(e.get('name'))}", ""]
    facts = [f"**{md(e.get('kind', '?'))}**", f"by {md(e.get('org')) or '?'}"]
    if e.get("params") and e.get("params") != "n/a":
        facts.append(f"{md(e['params'])} params")
    facts.append(f"needs about {size_str(e)} of memory (estimate)" if size_str(e) != "?" else "memory need unknown")
    if e.get("runs_on"):
        facts.append("runs on " + md(", ".join(e["runs_on"])))
    facts.append(f"licence: {md(e.get('licence')) or '?'}")
    if e.get("released"):
        facts.append(f"released {md(e['released'])}")
    if e.get("status"):
        facts.append(md(e["status"]))
    lines.append(" · ".join(facts))
    lines.append("")
    cited = any(safety.safe_url(u) for u in e.get("community_links") or [])
    for label, k in (("What it does", "does"), ("Good at", "good_at"), ("Weak at", "weak_at")):
        if e.get(k):
            lines.append(f"- **{label}:** {md(tidy.text(str(e[k])))}")
    said = tidy.people_say(e.get("people_say"))
    if said:
        lines.append(f"- **{'What people say' if cited else 'Research note (no link, unverified)'}:** {md(said)}")
    elif not linked(e):   # the same words on every entry with nothing to show, whatever the research wrote
        lines.append(f"- **What people say:** {NO_DISCUSSION}")
    if lk:
        lines.append(f"- **Links:** {lk}")
    family = family_line(e, where or {})
    if family:
        lines.append(family)
    cl = [u for u in e.get("community_links") or [] if safety.safe_url(u)]
    if cl:
        lines.append("- **Discussion:** " + " · ".join(f"[{i + 1}]({u})" for i, u in enumerate(cl[:6])))
    pop = e.get("popularity") or {}
    facts2 = [f"{pop[k]:,} {label}" for k, label in (("stars", "GitHub stars"), ("likes", "Hugging Face likes"), ("downloads", "recent downloads")) if pop.get(k)]
    if pop.get("licence"):
        facts2.append(f"licence on record: {md(pop['licence'])}")
    if facts2:
        lines.append(f"- **Popularity:** {' · '.join(facts2)}")
    quoted = excerpt_line(e.get("excerpt") or {})
    if quoted:
        lines.append(quoted)
    bo = e.get("buildout") or {}
    check = bo.get("check")
    q = e.get("quote") or {}
    if q.get("quote") and safety.safe_url(q.get("url")):
        lines.append(f"- **In someone's words:** “{md(q['quote'])}” [source]({q['url']})")
    known = [] if bo.get("people_say") else bo.get("links") or []
    named = [u for u in dict.fromkeys([*known, *(e.get("found_links") or [])]) if safety.safe_url(u) and u not in cl and u != q.get("url")][:6]
    if named:
        lines.append("- **Discussions that name it:** " + " · ".join(f"[{i + 1}]({u})" for i, u in enumerate(named)))

    def marked(text):
        for sentence in (check or {}).get("unconfirmed", []):
            text = text.replace(sentence, f"{sentence} †")
        return md(text)

    if any(bo.get(k) for k, _ in safety.EXPLAIN):
        if not check:
            note = "AI-written explanation, not checked against a source"
        elif not check.get("docs"):
            note = "AI-written from general knowledge: no project docs could be read to check it"
        else:
            note = (f"AI-written, then fact-checked by a second model: {check['confirmed']} of {check['total']} statements "
                    "confirmed by the source. † = not confirmed there (it may still be true)")
        lines.append(f"- *{note}:*")
        lines += [f"  - **{label}:** {marked(bo[k])}" for k, label in safety.EXPLAIN if bo.get(k)]
    for label, k in (("Takes in", "inputs"), ("Gives back", "outputs"), ("Setup", "setup_notes")):
        if bo.get(k):
            lines.append(f"- **{label}:** {marked(bo[k])}")
    if bo.get("people_say"):
        said = " · ".join(f"[{i + 1}]({u})" for i, u in enumerate(u for u in bo.get("links", []) if safety.safe_url(u)))
        label = md(bo.get("sentiment")) + ("" if (check or {}).get("comments") else ", not fact-checked")
        lines.append(f"- **Community ({label}):** {marked(bo['people_say'])} {said}")
    for label, k in (("Install", "install"), ("Example", "example")):
        if bo.get(k) and "```" not in bo[k]:
            lines += ["", f"**{label}** (copied from the project's own docs, not run here):", "", "```", bo[k], "```"]
    lines.append("")
    return "\n".join(lines)


def excerpt_line(x):
    """Sentences quoted from the project's page, one line per field, each with the link they came from."""
    if not safety.safe_url(x.get("url")):
        return ""
    lines = []
    for k, label in safety.EXPLAIN:
        said = " ".join(f"“{md(s)}”" for s in x.get(k) or [] if k in safety.EXCERPTS_RELEASED)
        if said:
            lines.append(f"- **{label}, from the project's page** (picked by a model, not rewritten): {said} [source]({x['url']})")
    return "\n".join(lines)


def linked(e):
    """Whether the page offers any discussion to read, wherever the link came from."""
    return bool(e.get("community_links") or e.get("found_links") or e.get("quote") or (e.get("buildout") or {}).get("links"))


def update_readme(families, categories, total, with_threads):
    """Keep the numbers in README.md generated, so they cannot go stale."""
    readme = ROOT / "README.md"
    if not readme.exists():
        return
    line = (f"**{families} families · {categories} categories · {total:,} entries** · "
            f"{with_threads:,} entries ({with_threads * 100 // max(total, 1)}%) link to a community discussion")
    readme.write_text(re.sub(r"(<!-- counts -->\n).*?(<!-- /counts -->)", lambda m: m[1] + line + "\n" + m[2], readme.read_text(), flags=re.S))


NEW_DAYS = 30   # how many dates of additions the "What's new" page keeps
# Builds with their refusals edited out are listed, as the category's scope note says, so the catalog is complete about
# what exists, not as a recommendation. On "What's new" they come after the other additions of the day, under that note.
LISTED_APART = re.compile(r"abliterat|uncensored", re.I)


def whats_new(added):
    """Entries the daily agent has added, newest first. Dates come from the data, so rebuilds are repeatable."""
    page = ["# What's new", "", "Models and methods added since the first research, newest first. [All families](README.md)", ""]
    days = sorted({a[0] for a in added}, reverse=True)[:NEW_DAYS]
    if not days:
        page += ["Nothing added yet.", ""]
    head = ["| Name | Category | Memory (est.) | What it does |", "|---|---|---|---|"]

    def row(cat, path, e):
        return f"| [{md(e.get('name'))}]({path.replace(' ', '%20')}#{anchor(e.get('name'))}) | {md(cat)} | {size_str(e)} | {md(e.get('does'))} |"
    for day in days:
        rows = sorted((a for a in added if a[0] == day), key=lambda a: (a[1].lower(), str(a[3].get("name")).lower()))
        main = [a for a in rows if not LISTED_APART.search(a[1])]
        apart = [a for a in rows if LISTED_APART.search(a[1])]
        page.append(f"## {md(day)}")
        if main:
            page += ["", *head, *[row(cat, path, e) for _, cat, path, e in main]]
        if apart:
            note = apart[0][2].replace(" ", "%20")
            page += ["", f"Builds with their refusal behaviour edited out, listed so the catalog is complete, not as a recommendation "
                         f"([what these are]({note})):", "", *head, *[row(cat, path, e) for _, cat, path, e in apart]]
        page.append("")
    return "\n".join(page)


def extras():
    """Popularity signals and build-outs, kept in their own files so refreshing them never rewrites the research."""
    path = ROOT / "research" / "signals.json"
    sig = json.loads(path.read_text()) if path.exists() else {}
    out = {}
    for f in sorted((ROOT / "research" / "buildout").glob("*.json")):
        out.update(json.loads(f.read_text()))
    return sig, out


def discussions(name):
    path = ROOT / "research" / "discussions" / name
    return json.loads(path.read_text()) if path.exists() else {}


def lineage(fams):
    """Attach declared family links to entries and return where each repository's entry lives."""
    path = ROOT / "research" / "family.json"
    known = {k.lower(): v for k, v in (json.loads(path.read_text()) if path.exists() else {}).items()}
    where, mine = {}, {}
    for fam, cats in fams.items():
        for cname, c in cats.items():
            for e in c["entries"].values():
                name = links.repo(e)
                if name and name.lower() not in where:
                    where[name.lower()] = (e.get("name"), f"../{slug(fam)}/{slug(cname)}.md#{anchor(e.get('name'))}")
                    mine[name.lower()] = name
    children = collections.defaultdict(list)
    for low, name in mine.items():
        for relation, other in known.get(low, []):
            if relation != "superseded_by":
                children[other.lower()].append(name)
    for cats in fams.values():
        for c in cats.values():
            for e in c["entries"].values():
                low = (links.repo(e) or "").lower()
                if known.get(low):
                    e["lineage"] = known[low]
                if children.get(low):
                    e["variants"] = sorted(set(children[low]))
    return where


def enrich(fams):
    sig, built = extras()
    found, said = discussions("links.json"), discussions("quotes.json")
    path = ROOT / "research" / "excerpts.json"
    quoted = json.loads(path.read_text()) if path.exists() else {}
    for cats in fams.values():
        for cname, c in cats.items():
            for e in c["entries"].values():
                pop = [sig[k] for k in signals.keys(e) if k in sig and not sig[k].get("missing")]
                if pop:
                    e["popularity"] = {k: v for s in reversed(pop) for k, v in s.items() if v}
                i = f"{key(cname)}/{key(e.get('name', ''))}"
                if i in built:
                    e["buildout"] = built[i]
                if i in found:
                    e["found_links"] = found[i]
                if i in quoted:
                    e["excerpt"] = quoted[i]
                if i in said:
                    e["quote"] = said[i]


def main():
    fams, dropped = load()
    tidy_text(fams)
    enrich(fams)
    where = lineage(fams)
    ENC.mkdir(exist_ok=True)
    for old in ENC.rglob("*.md"):
        old.unlink()
    index = []
    added = []
    total_e = 0
    top = ["# The Small Specialist Model Encyclopedia", "",
           "Every kind of small AI model and classic machine-learning method you can run on your own machine: "
           "the core tier fits in **16 GB of memory**, and the **32 GB class** tier fits a 32 GB unified-memory computer "
           "(about 28 GB usable for models, e.g. Apple Silicon). What exists in each category, what each one does, "
           "and what people who use them say. No cloud models, no benchmark scores.", ""]
    fam_rows = []
    for fam, cats in fams.items():
        fdir = ENC / slug(fam)
        fdir.mkdir(parents=True, exist_ok=True)
        frows = []
        for cname, c in cats.items():
            ents = sorted(c["entries"].values(), key=lambda e: (e.get("status") in ("superseded", "stale"), str(e.get("name")).lower()))
            total_e += len(ents)
            cfile = fdir / f"{slug(cname)}.md"
            when = json.loads((RAW / (c["source"] + ".json")).read_text()).get("researched", "?")
            p = [f"# {md(cname)}", "", f"*Family: [{md(fam)}](README.md) · {len(ents)} entries · maturity: {md(c['maturity']) or '?'} · researched {md(when)}*", ""]
            if c["does"]:
                p += [md(c["does"]), ""]
            if c["uses"]:
                p += ["**Uses:** " + "; ".join(md(u) for u in c["uses"]), ""]
            if c["state_of_play"]:
                p += ["## State of play", "", md(c["state_of_play"]), ""]
            if c["gap"]:
                p += ["## What's still missing", "", md(c["gap"]), ""]
            p += ["## At a glance", "", "| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |", "|---|---|---|---|---|---|---|"]
            for e in ents:
                p.append(f"| [{md(e.get('name'))}](#{anchor(e.get('name'))}) | {md(e.get('kind'))} | {size_str(e)} | {tier(e)} | {md(', '.join(e.get('runs_on') or []))} | {md(e.get('licence'))} | {md(e.get('status'))} |")
                index.append((str(e.get("name")), fam, cname, cfile.relative_to(ENC).as_posix(), anchor(e.get("name"))))
                if e.get("added"):
                    added.append((str(e["added"]), cname, cfile.relative_to(ENC).as_posix(), e))
            p += ["", "## Entries", ""] + [entry_block(e, where) for e in ents]
            if c["watch"]:
                p += ["## Where to watch", "", *[f"- <{w}>" if safety.safe_url(w) else f"- {md(w)}" for w in c["watch"]], ""]
            cfile.write_text("\n".join(p))
            frows.append(f"| [{md(cname)}]({cfile.name}) | {len(ents)} | {md(c['maturity']) or '?'} | {md(c['does'])} |")
        nf = sum(len(c["entries"]) for c in cats.values())
        (fdir / "README.md").write_text("\n".join([f"# {md(fam)}", "", f"{len(cats)} categories · {nf} entries · [all families](../README.md)", "",
                                                    "| Category | Entries | Maturity | What it does |", "|---|---|---|---|", *frows, ""]))
        fam_rows.append(f"| [{md(fam)}]({slug(fam)}/README.md) | {len(cats)} | {nf} |")
    top += [f"**{len(fams)} families · {sum(len(c) for c in fams.values())} categories · {total_e} entries** · [What's new](NEW.md) · [A–Z index of every entry](INDEX.md)", "",
            "| Family | Categories | Entries |", "|---|---|---|", *fam_rows, ""]
    (ENC / "README.md").write_text("\n".join(top))
    (ENC / "NEW.md").write_text(whats_new(added))
    letters = collections.OrderedDict()
    for name, fam, cname, path, anc in sorted(index, key=lambda x: x[0].lower()):
        letter = name[:1].upper() if name[:1].isascii() and name[:1].isalpha() else "#"
        letters.setdefault(letter, []).append(f"- [{md(name)}](../{path.replace(' ', '%20')}#{anc}) — {md(cname)}")
    (ENC / "index").mkdir(exist_ok=True)
    nav = []
    for letter in sorted(letters):   # one page per letter: GitHub will not render a single page this large
        page = "other" if letter == "#" else letter.lower()
        (ENC / "index" / f"{page}.md").write_text("\n".join(
            [f"# {letter}", "", f"{len(letters[letter])} entries. [All letters](../INDEX.md) · [families](../README.md)", "", *letters[letter], ""]))
        nav.append(f"| [{letter}](index/{page}.md) | {len(letters[letter])} |")
    (ENC / "INDEX.md").write_text("\n".join(["# A–Z index", "", f"{len(index)} entries. [Back to families](README.md)", "",
                                             "| Letter | Entries |", "|---|---|", *nav, ""]))
    out = {fam: {cn: {**{k: v for k, v in c.items() if k != "entries"}, "entries": list(c["entries"].values())} for cn, c in cats.items()} for fam, cats in fams.items()}
    every = [e for cats in fams.values() for c in cats.values() for e in c["entries"].values()]
    update_readme(len(fams), sum(len(c) for c in fams.values()), total_e, sum(linked(e) for e in every))
    (ROOT / "data").mkdir(exist_ok=True)
    (ROOT / "data" / "catalog.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print(f"{len(fams)} families, {sum(len(c) for c in fams.values())} categories, {total_e} entries; dropped {len(dropped)} over {LIMIT_GB} GB: {dropped}")


if __name__ == "__main__":
    main()
