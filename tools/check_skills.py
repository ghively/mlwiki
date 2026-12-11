#!/usr/bin/env python3
"""Check the skills bundled with the lookup server (lookup/skills/*/SKILL.md). Standard library only.

A skill is plain Markdown with Agent Skills frontmatter (name, description, license). Inside, it links to the catalog with
wiki-style markers that the server resolves when it serves the skill:

    [[category:Exact category name]]    a category of data/catalog.json
    [[entry:Exact entry name]]          an entry of data/catalog.json
    [[guide:file.md#heading]]           a section of docs/guides/
    [[skill:other-skill-name]]          another bundled skill

Rules in a prompt are requests; these checks are what make them hold. Usage:
    python3 tools/check_skills.py            # every skill; exit 1 on any problem
    python3 tools/check_skills.py --links    # also check that every URL loads (needs network)
    python3 tools/check_skills.py --only NAME [--only NAME]  [--assume-skills a,b]   # some skills; names planned but unwritten
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "lookup" / "skills"
GUIDES = ROOT / "docs" / "guides"
CATALOG = ROOT / "data" / "catalog.json"
SERVER = ROOT / "lookup" / "server.py"

NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MARK = re.compile(r"\[\[(category|entry|guide|skill):([^\]]+)\]\]")
TOOL_CALL = re.compile(r"`([a-z_]+)\(")
URL = re.compile(r"https?://[^\s)>\]\"'`]+")
# no scores or leaderboard claims (same spirit as the catalog rules)
BENCH = re.compile(r"\b(\d{1,3}(\.\d+)?\s?%\s*(accuracy|on|top-1|f1|win)|state[- ]of[- ]the[- ]art|SOTA|leaderboard|beats\s+\w+\s+on|"
                   r"MMLU|HumanEval|GSM8K|SWE-bench Verified score)\b", re.I)
FIRST_PERSON = re.compile(r"\b(I|I'm|I've)\b|\b(?i:we|we're|our|ours|my)\b")
# install lines go stale and are copied blindly (docs/decisions.md): point to the official quickstart instead
INSTALL = re.compile(r"\b(pip3?|uv pip|npm|pnpm|yarn|brew|apt(-get)?|conda|cargo|go) (install|add|get)\b|curl [^\n|]*\|\s*(ba)?sh", re.I)
MAX_LINES = 400
FENCE = re.compile(r"```.*?```", re.S)


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, text
    meta = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":")
        if k.strip() and not line.startswith((" ", "\t", "-")):
            meta[k.strip()] = v.strip().strip('"')
    return meta, text[m.end():]


def slug(heading):
    return re.sub(r"[^a-z0-9 -]", "", heading.lower()).strip().replace(" ", "-")


def guide_anchors():
    out = {}
    for p in GUIDES.glob("*.md"):
        out[p.name] = {slug(h) for h in re.findall(r"^#{1,4} (.+)$", p.read_text(), re.M)}
    return out


def server_tools():
    src = SERVER.read_text()
    return set(re.findall(r"@server\.tool\([^)]*\)\s*\ndef (\w+)\(", src))


def catalog_names():
    cats, entries = set(), set()
    for family in json.loads(CATALOG.read_text()).values():
        for cname, c in family.items():
            cats.add(cname)
            entries.update(str(e.get("name")) for e in c.get("entries", []))
    return cats, entries


def check(path, cats, entries, anchors, skills, tools, links=False):
    found = []
    text = path.read_text()
    meta, body = frontmatter(text)
    where = path.relative_to(ROOT)
    if meta is None:
        return [f"{where}: no frontmatter"]
    name = meta.get("name", "")
    if not NAME.match(name) or len(name) > 64:
        found.append(f"{where}: bad name {name!r}")
    if name != path.parent.name:
        found.append(f"{where}: name {name!r} differs from folder {path.parent.name!r}")
    if not 20 <= len(meta.get("description", "")) <= 1024:
        found.append(f"{where}: description must be 20-1024 characters")
    if meta.get("license") != "CC-BY-4.0":
        found.append(f"{where}: license must be CC-BY-4.0 (the repository's text licence)")
    if len(text.splitlines()) > MAX_LINES:
        found.append(f"{where}: longer than {MAX_LINES} lines; move detail into references/")
    prose = FENCE.sub("", body)
    for kind, value in MARK.findall(body):
        value = value.strip()
        if kind == "category" and value not in cats:
            found.append(f"{where}: unknown category {value!r}")
        elif kind == "entry" and value not in entries:
            found.append(f"{where}: unknown entry {value!r}")
        elif kind == "skill" and value not in skills:
            found.append(f"{where}: unknown skill {value!r}")
        elif kind == "guide":
            file, _, anchor = value.partition("#")
            if file not in anchors or (anchor and anchor not in anchors[file]):
                found.append(f"{where}: unknown guide section {value!r}")
    if not MARK.search(body):
        found.append(f"{where}: links to nothing in the catalog; use [[category:...]] markers")
    for call in set(TOOL_CALL.findall(prose)):
        if call not in tools:
            found.append(f"{where}: names tool {call}() that the server does not offer")
    if m := INSTALL.search(body):
        found.append(f"{where}: install command {m.group(0)!r}; link the official quickstart instead")
    if m := BENCH.search(prose):
        found.append(f"{where}: benchmark or ranking claim {m.group(0)!r}")
    if m := FIRST_PERSON.search(prose):
        found.append(f"{where}: first person {m.group(0)!r}")
    if "<" in re.sub(r"`[^`]*`", "", prose) and re.search(r"<[a-zA-Z/]", re.sub(r"`[^`]*`", "", prose)):
        found.append(f"{where}: raw HTML or angle-bracket markup")
    for ref in re.findall(r"\]\((references/[^)]+)\)", body):
        if not (path.parent / ref).is_file():
            found.append(f"{where}: missing file {ref}")
    if links:
        for url in sorted(set(URL.findall(text))):
            url = url.rstrip(".,;")
            code = subprocess.run(["curl", "-sL", "-o", "/dev/null", "-w", "%{http_code}", "--max-time", "20", "-A",
                                   "Mozilla/5.0", url], capture_output=True, text=True).stdout
            if code not in ("200", "401", "403", "405", "429") and "github.com" not in url:
                found.append(f"{where}: dead link {url} ({code})")
    return found


PLAYBOOKS = ROOT / "lookup" / "playbooks.json"


def check_references(path):
    """Reference files inside a skill follow the same content rules as SKILL.md."""
    found = []
    for ref in sorted(path.parent.rglob("*")):
        if ref.is_symlink():
            found.append(f"{ref.relative_to(ROOT)}: symlinks are not served")
            continue
        if not ref.is_file() or ref.name == "SKILL.md" or ref.suffix not in (".md", ".txt"):
            continue
        text = ref.read_text()
        prose = FENCE.sub("", text)
        where = ref.relative_to(ROOT)
        for rx, what in ((INSTALL, "install command"), (BENCH, "benchmark or ranking claim"), (FIRST_PERSON, "first person")):
            if m := rx.search(text if rx is INSTALL else prose):
                found.append(f"{where}: {what} {m.group(0)!r}")
        if len(text.splitlines()) > MAX_LINES:
            found.append(f"{where}: longer than {MAX_LINES} lines")
    return found


def check_playbooks(cats, skills):
    """lookup/playbooks.json: every category and skill exists, step ids are unique and symptoms name real steps."""
    if not PLAYBOOKS.exists():
        return []
    book = json.loads(PLAYBOOKS.read_text())
    found, where = [], "lookup/playbooks.json"
    kinds = set(book["data_kinds"])
    for fmt, spec in book.get("formats", {}).items():
        found += [f"{where}: format {fmt!r}: unknown category {c!r}" for c in spec["categories"] if c not in cats]
    names = [p["name"] for p in book["playbooks"]]
    found += [f"{where}: duplicate playbook {n!r}" for n in set(names) if names.count(n) > 1]
    for p in book["playbooks"]:
        ids = [s["id"] for s in p["steps"]]
        found += [f"{where}: {p['name']}: duplicate step {i!r}" for i in set(ids) if ids.count(i) > 1]
        found += [f"{where}: {p['name']}: unknown skill {s!r}" for s in p.get("skills", []) if s not in skills]
        for s in p["steps"]:
            found += [f"{where}: {p['name']}/{s['id']}: unknown category {c!r}" for c in s["categories"] if c not in cats]
            found += [f"{where}: {p['name']}/{s['id']}: unknown data kind {k!r}" for k in s.get("data_kinds", []) if k not in kinds]
            if not s["categories"]:
                found.append(f"{where}: {p['name']}/{s['id']}: no categories")
        for symptom, steps in p.get("symptoms", {}).items():
            found += [f"{where}: {p['name']}: symptom {symptom!r} names unknown step {i!r}" for i in steps if i not in ids]
        for i in p.get("report", {}).get("intents", []):
            if i not in book["charts"]:
                found.append(f"{where}: {p['name']}: unknown report intent {i!r}")
        blob = json.dumps(p)
        for rx, what in ((BENCH, "benchmark claim"), (FIRST_PERSON, "first person"), (INSTALL, "install command")):
            if m := rx.search(blob):
                found.append(f"{where}: {p['name']}: {what} {m.group(0)!r}")
    found += [f"{where}: displays for unknown data kind {k!r}" for k in book.get("displays", {}) if k not in kinds]
    return found


def main(argv):
    cats, entries = catalog_names()
    anchors, tools = guide_anchors(), server_tools()
    paths = sorted(SKILLS.glob("*/SKILL.md"))
    skills = {p.parent.name for p in paths}
    for i, arg in enumerate(argv[:-1]):
        if arg == "--assume-skills":
            skills |= set(argv[i + 1].split(","))
    only = {argv[i + 1] for i, arg in enumerate(argv[:-1]) if arg == "--only"}
    if only:
        missing = only - {p.parent.name for p in paths}
        paths = [p for p in paths if p.parent.name in only]
        if missing:
            print(f"no skill folder for {', '.join(sorted(missing))}")
            return 1
    problems = [p for path in paths for p in check(path, cats, entries, anchors, skills, tools, "--links" in argv)]
    problems += [p for path in paths for p in check_references(path)]
    if not only:
        problems += check_playbooks(cats, skills)
    for p in problems:
        print(p)
    print(f"{len(paths)} skills, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
