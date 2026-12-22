"""The parts of the lookup server that need no index and no third-party package: guides, skills, licences, lineage,
memory sizing and counts. Standard library only, so the tests and the checker use it as it is.
"""
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "data" / "catalog.json"
GUIDES = ROOT / "docs" / "guides"
SKILLS = ROOT / "lookup" / "skills"
FAMILY = ROOT / "research" / "family.json"

MARK = re.compile(r"\[\[(category|entry|guide|skill):([^\]]+)\]\]")
SKILL_FILE_LIMIT = 200_000   # bytes: a reference file larger than this is not served


# ---------- guides ----------

def slug(heading):
    """GitHub-style anchor of a Markdown heading."""
    return re.sub(r"[^a-z0-9 -]", "", heading.lower()).strip().replace(" ", "-")


def guide_names(folder=None):
    return sorted(p.name for p in Path(folder or GUIDES).glob("*.md"))


def sections(path, levels=(2, 3)):
    """A guide split at its headings: [{guide, slug, heading, level, text}]. Text before the first split goes with the title."""
    path = Path(path)
    out, current, fenced = [], {"guide": path.name, "slug": "", "heading": path.stem, "level": 1, "lines": []}, False
    for line in path.read_text().splitlines():
        if line.startswith("```"):
            fenced = not fenced
        m = None if fenced else re.match(r"^(#{1,6}) (.+?)\s*$", line)
        if m and len(m.group(1)) == 1 and not out and not current["lines"]:
            current["heading"] = m.group(2)
            continue
        if m and len(m.group(1)) in levels:
            out.append(current)
            current = {"guide": path.name, "slug": slug(m.group(2)), "heading": m.group(2), "level": len(m.group(1)), "lines": []}
            continue
        current["lines"].append(line)
    out.append(current)
    for s in out:
        s["text"] = "\n".join(s.pop("lines")).strip()
    return [s for s in out if s["text"] or s["level"] > 1]


def all_sections(folder=None):
    folder = folder or GUIDES
    return [s for name in guide_names(folder) for s in sections(Path(folder) / name)]


def find_guide(name, folder=None):
    """A guide by file name, with or without .md, or by a unique part of its name."""
    folder = folder or GUIDES
    names = guide_names(folder)
    want = name.strip().lower().removesuffix(".md")
    exact = [n for n in names if n.lower().removesuffix(".md") == want]
    loose = [n for n in names if want and want in n.lower()]
    hit = exact or (loose if len(loose) == 1 else [])
    return Path(folder) / hit[0] if hit else None


# ---------- skills ----------

def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}, text
    meta = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":")
        if k.strip() and not line.startswith((" ", "\t", "-")):
            meta[k.strip()] = v.strip().strip('"')
    return meta, text[m.end():]


def skills(folder=None):
    """Every bundled skill: {name: {name, description, body, path}}."""
    out = {}
    for p in sorted(Path(folder or SKILLS).glob("*/SKILL.md")):
        meta, body = frontmatter(p.read_text())
        name = meta.get("name") or p.parent.name
        out[name] = {"name": name, "description": meta.get("description", ""), "body": body, "path": p}
    return out


def markers(text):
    return [(kind, value.strip()) for kind, value in MARK.findall(text)]


def skill_files(skill_dir):
    """Reference files a skill ships besides SKILL.md, as paths relative to its folder."""
    base = Path(skill_dir)
    return sorted(str(p.relative_to(base)) for p in base.rglob("*") if p.is_file() and not p.is_symlink() and p.name != "SKILL.md"
                  and not any(part.startswith(".") for part in p.relative_to(base).parts))


def read_skill_file(skill_dir, rel, limit=SKILL_FILE_LIMIT):
    """One file inside a skill's folder. Refuses absolute paths, '..', hidden files, symlinks and files over `limit` bytes."""
    base = Path(skill_dir).resolve()
    parts = Path(rel).parts
    if not rel or Path(rel).is_absolute() or ".." in parts or any(p.startswith(".") for p in parts):
        raise ValueError("give a path inside the skill, as list_skills or get_skill shows it")
    target = base / rel
    if target.is_symlink() or not target.resolve().is_relative_to(base):
        raise ValueError("that path leaves the skill's folder")
    if not target.is_file():
        raise FileNotFoundError(rel)
    if target.stat().st_size > limit:
        raise ValueError(f"{rel} is larger than {limit} bytes")
    return target.read_text(errors="replace")


# ---------- licences ----------

KINDS = ("permissive", "copyleft", "non-commercial", "custom or gated", "not applicable", "unknown")
_NC = re.compile(r"non[- ]?commercial|\bNC\b|-NC\b|\bNC-|research[- ]only|academic use|not for commercial", re.I)
_COPYLEFT = re.compile(r"\b(A?GPL|LGPL|MPL|EPL|EUPL|OSL|CDDL|CeCILL)|CC[- ]?BY[- ]SA|copyleft|ODbL", re.I)
_CUSTOM = re.compile(r"proprietary|gemma|llama|openrail|rail-m|nvidia|lfm|community licen|terms of use|qwen|tongyi|"
                     r"deepseek licen|falcon|custom|commercial licen|accesskey|gated|bigscience|eula", re.I)
_PERMISSIVE = re.compile(r"apache|\bMIT\b|\bBSD|\bISC\b|zlib|unlicense|CC0|CC[- ]?BY[- ]?(4|3|2)|\bPSF|python software|"
                         r"BSL-1\.0|boost|public domain|openmdw|\bX11\b|\bwtfpl", re.I)
# Terms of the owner's own, named as a licence. They decide even when the code beside the weights is Apache or MIT.
_OWN_TERMS = re.compile(r"openrail|rail-m|commercial use only|community licen[cs]e|accesskey|us(?:e|age) restrictions|"
                        r"\beula\b|terms of use|licen[cs]e agreement|custom[\w .'-]{0,25} licen[cs]e|commercial licen[cs]e|"
                        r"(?:gemma|llama|nvidia|lfm|qwen|tongyi|deepseek|falcon)[\w .'-]{0,25}(?:licen[cs]e|terms|agreement)", re.I)
_NA = re.compile(r"^n/?a\b|^method|published method|algorithm", re.I)


def licence_kind(text):
    """One of KINDS. A rough reading of the licence text recorded in the catalog: always check the source."""
    t = str(text or "").strip()
    if not t or re.match(r"^(unknown|not (stated|shown|declared)|none stated|unspecified|no licen|see )", t, re.I):
        return "unknown"
    if _NC.search(t):
        return "non-commercial"
    if _NA.search(t):
        return "not applicable"
    if _COPYLEFT.search(t):
        return "copyleft"
    if re.search(r"proprietary|gated", t, re.I) or _OWN_TERMS.search(t) or (_CUSTOM.search(t) and not _PERMISSIVE.search(t)):
        return "custom or gated"
    if _PERMISSIVE.search(t):
        return "permissive"
    return "unknown"


LICENCE_NOTES = {
    "permissive": "Use, change and ship, commercially too, keeping the notice. Check the model card for extra terms on weights.",
    "copyleft": "Shipping it, or with GPL-family code linking to it, can oblige you to release your own source under the same "
                "terms. AGPL also covers software used over a network. Calling it as a separate program is usually different.",
    "non-commercial": "Not for commercial use. Research and personal use only, unless the owner grants another licence.",
    "custom or gated": "The owner's own terms: often an acceptable-use policy, a user cap or a sign-up. Read them before shipping.",
    "not applicable": "A published method rather than a release: the licence is that of whichever implementation is used.",
    "unknown": "No licence recorded. Without one, the default is all rights reserved: ask the owner or choose another.",
}


# ---------- lineage ----------

HF = re.compile(r"huggingface\.co/(?!datasets/|spaces/|docs/|blog/|papers/)([\w.-]+/[\w.-]+)")


def hf_repo(entry):
    for url in (entry.get("links") or {}).values():
        m = HF.search(str(url))
        if m:
            return m.group(1).lower()
    return None


def lineage_maps(entries, family_path=None):
    """(repo -> entry names, repo -> [(relation, other repo)], other repo -> [(relation, repo)]) from research/family.json."""
    by_repo = {}
    for e in entries:
        r = hf_repo(e)
        if r:
            by_repo.setdefault(r, []).append(e["name"])
    up, down = {}, {}
    p = Path(family_path or FAMILY)
    family = json.loads(p.read_text()) if p.exists() else {}
    for repo, rels in family.items():
        for rel, other in rels:
            up.setdefault(repo.lower(), []).append((rel, other.lower()))
            down.setdefault(other.lower(), []).append((rel, repo.lower()))
    return by_repo, up, down


# ---------- memory ----------

SOURCES = {
    "training": "https://huggingface.co/docs/transformers/model_memory_anatomy",
    "inference": "https://huggingface.co/docs/transformers/llm_tutorial_optimization",
    "qlora": "https://huggingface.co/docs/peft/developer_guides/quantization",
}
MODES = ("inference", "lora", "qlora", "full")


def estimate_memory(params_billion, mode="inference", bits=16, context_tokens=4096, batch=1, layers=None, kv_heads=None,
                    head_dim=None, kv_bits=16, optimizer="adamw"):
    """Rough memory in GB (10^9 bytes). Weights from bits per parameter; KV cache only when the shape is given;
    training from the per-parameter bytes in Hugging Face's memory-anatomy guide. Activations are not modelled."""
    if mode not in MODES:
        raise ValueError(f"mode must be one of {', '.join(MODES)}")
    if not 0 < params_billion <= 2000:
        raise ValueError("params_billion must be between 0 and 2000")
    if bits not in (2, 3, 4, 5, 6, 8, 16, 32):
        raise ValueError("bits must be 2, 3, 4, 5, 6, 8, 16 or 32")
    shape = {"context_tokens": context_tokens, "batch": batch, "layers": layers, "kv_heads": kv_heads, "head_dim": head_dim}
    bad = [k for k, v in shape.items() if v is not None and v < 1]
    if bad:
        raise ValueError(f"{', '.join(bad)} must be 1 or more")
    p, parts, notes = params_billion, {}, []
    if mode == "inference":
        parts["weights"] = p * bits / 8
        if bits < 16:
            parts["quantization overhead"] = p * 0.5 / 8   # scales and zero points: about half a bit per weight
            notes.append("Quantized files also keep some layers at higher precision, so real files run a little larger.")
    elif mode == "full":
        opt = {"adamw": 8, "adamw-8bit": 2, "sgd": 4}.get(optimizer)
        if opt is None:
            raise ValueError("optimizer must be adamw, adamw-8bit or sgd")
        parts["weights (mixed precision: 16-bit copy and 32-bit main copy)"] = p * 6
        parts[f"optimizer states ({optimizer})"] = p * opt
        parts["gradients (32-bit)"] = p * 4
    else:
        base_bits = 4 if mode == "qlora" else 16
        if mode == "qlora" and bits != 4:
            notes.append("QLoRA loads the frozen base in 4-bit NF4; bits is ignored.")
        parts[f"frozen base ({base_bits}-bit)"] = p * base_bits / 8 + (p * 0.5 / 8 if base_bits == 4 else 0)
        trainable = p * 0.01   # adapters are often well under 1% of the base
        parts["adapters, their gradients and optimizer states (about 1% of the base, mixed precision AdamW)"] = trainable * 18
        notes.append("Adapter size depends on rank and target modules; 1% is a generous assumption.")
    if layers and kv_heads and head_dim:
        kv = 2 * context_tokens * batch * layers * kv_heads * head_dim * kv_bits / 8 / 1e9
        parts[f"KV cache ({context_tokens} tokens x {batch})"] = kv
    else:
        notes.append("KV cache not counted: give layers, kv_heads and head_dim (from the model's config.json) to include it. "
                     "For long contexts it can rival the weights.")
    if mode != "inference":
        notes.append("Activations are not counted: they grow with batch size and sequence length. Gradient checkpointing cuts them.")
    parts["runtime overhead (CUDA context, buffers; rough)"] = 0.5 if mode == "inference" else 1.0
    total = sum(parts.values())
    return {"mode": mode, "params_billion": params_billion, "total_gb": round(total, 1),
            "parts_gb": {k: round(v, 2) for k, v in parts.items()},
            "say_it_fits_if": f"you have at least {round(total * 1.2, 1)} GB free (20% headroom)",
            "notes": notes, "how": "Per-parameter bytes from the sources; a planning figure, not a measurement.",
            "sources": [SOURCES["training"] if mode != "inference" else SOURCES["inference"]] + ([SOURCES["qlora"]] if mode == "qlora" else [])}


# ---------- counts ----------

def entries_of(catalog):
    for family, cats in catalog.items():
        for cname, c in cats.items():
            for e in c.get("entries", []):
                yield family, cname, e


def stats(catalog):
    rows = list(entries_of(catalog))
    fields = ("does", "good_at", "weak_at", "people_say", "licence", "released", "footprint_gb", "links")

    def blank(e, f):
        v = e.get(f)
        return v in (None, "", [], {}) or (f in ("licence", "released") and str(v).lower() in ("unknown", "n/a"))

    neural = [e for _, _, e in rows if e.get("kind") == "neural-model"]
    return {
        "families": len(catalog), "categories": sum(len(c) for c in catalog.values()), "entries": len(rows),
        "by_family": {f: sum(len(c.get("entries", [])) for c in cats.values()) for f, cats in catalog.items()},
        "by_kind": dict(Counter(e.get("kind") or "unknown" for _, _, e in rows)),
        "by_status": dict(Counter(e.get("status") or "unknown" for _, _, e in rows)),
        "by_licence_kind": dict(Counter(licence_kind(e.get("licence")) for _, _, e in rows)),
        "by_release_year": dict(sorted(Counter(str(e.get("released", ""))[:4] for _, _, e in rows
                                               if re.match(r"\d{4}", str(e.get("released", "")))).items())),
        "blank_fields": {f: sum(blank(e, f) for _, _, e in rows) for f in fields if f != "footprint_gb"}
                        | {"footprint_gb (neural models)": sum(blank(e, "footprint_gb") for e in neural)},
        "smallest_categories": sorted(((len(c.get("entries", [])), n) for cats in catalog.values() for n, c in cats.items()))[:10],
    }


# ---------- playbooks: scenario stacks and report planning ----------

PLAYBOOKS = ROOT / "lookup" / "playbooks.json"
WORD = re.compile(r"[a-z0-9][a-z0-9/+-]*")


def playbooks(path=None):
    return json.loads(Path(path or PLAYBOOKS).read_text())


def _has(text, phrase):
    """A phrase as whole words, allowing common endings: "crash" matches "crashing", "spike" matches "spikes"."""
    return re.search(r"(?<![a-z0-9])" + re.escape(phrase) + r"(?:s|es|ing|ed|ly|y)?(?![a-z0-9])", text) is not None


def match_playbooks(problem, book=None):
    """Playbooks ranked by fit to a problem in plain words: trigger phrases count most, then shared words."""
    book = book or playbooks()
    text = problem.lower()
    words = set(WORD.findall(text)) - {"the", "and", "for", "with", "why", "what", "how", "my", "our", "a", "is", "it", "to", "of", "in"}
    ranked = []
    for p in book["playbooks"]:
        hits = [t for t in p["triggers"] if _has(text, t)]
        overlap = words & set(WORD.findall((p["title"] + " " + p["when"]).lower()))
        score = 3 * len(hits) + len(overlap)
        if score:
            ranked.append({"name": p["name"], "title": p["title"], "score": score, "matched": hits})
    ranked.sort(key=lambda r: (-r["score"], r["name"]))
    return ranked


INTENT_WORDS = {
    "anomaly": ["anomal", "outlier", "spike", "unusual", "abnormal", "suspicious", "glitch"],
    "change-over-time": ["over time", "trend", "since", "daily", "weekly", "monthly", "history", "timeline", "when did",
                         "this week", "this month", "last week", "last month", "per day", "per week", "grew",
                         "slower", "faster", "rising", "falling", "increas", "decreas", "dropped", "got worse"],
    "ranking": ["top ", "rank", "most", "least", "best", "worst", "biggest", "largest", "smallest",
                "which ", "slowest", "fastest", "highest", "lowest"],
    "distribution": ["distribution", "spread", "histogram", "range of values", "typical", "variance", "skew"],
    "correlation": ["relationship", "correlat", " vs ", "versus", "affect", "related to", "depends on"],
    "part-to-whole": ["share", "proportion", "breakdown", "composition", "percent of", "mix", "split by"],
    "deviation": ["target", "expected", "budget", "above", "below", "deviation", "plan vs", "difference from"],
    "flow": ["flow", "path", "journey", "funnel", "sankey", "route", "from one", "transitions"],
    "spatial": ["map", "region", "country", "city", "where", "location", "geograph"],
    "uncertainty": ["uncertain", "interval", "confidence", "forecast", "how sure", "error bars"],
    "before-after": ["before", "after", "compare two", "change between", "then and now"],
    "magnitude": ["how much", "how many", "total", "count", "amount", "compare"],
}


def infer_intents(question):
    q = f" {question.lower()} "
    found = [k for k, words in INTENT_WORDS.items() if any(w in q for w in words)]
    return found or ["magnitude"]


def plan_report(question, data_kind=None, audience="engineer", intents=None, book=None):
    """Which charts, displays, outline and format suit a question, a kind of data and a reader."""
    book = book or playbooks()
    if audience not in book["audiences"]:
        raise ValueError(f"audience must be one of {', '.join(book['audiences'])}")
    if data_kind and data_kind not in book["data_kinds"]:
        raise ValueError(f"data_kind must be one of {', '.join(book['data_kinds'])}")
    bad = sorted(set(intents or []) - set(book["charts"]))
    if bad:
        raise ValueError(f"unknown intents {bad}; use any of {', '.join(book['charts'])}")
    intents = intents or infer_intents(question)
    present = next(p for p in book["playbooks"] if p["name"] == "present-findings")
    return {"question": question, "intents": intents,
            "charts": {i: book["charts"][i] for i in intents},
            "displays_for_this_data": book["displays"].get(data_kind, []),
            "outline": book["audiences"][audience], "audience": audience,
            "formats": book["formats"], "pitfalls": present["pitfalls"],
            "rules": ["Headline states the finding, not the topic.", "One chart per point; label it directly.",
                      "Show uncertainty and the expected value next to anything flagged.",
                      "Use colour-blind safe palettes and add alt text.", "Keep the code that made each figure with the report."],
            "sources": book["chart_sources"]}


def ordered_steps(playbook, data_kind=None, symptom=None):
    """The steps that apply to this data kind; for a symptom the playbook lists, the most telling steps come first."""
    steps = [s for s in playbook["steps"] if not data_kind or not s.get("data_kinds") or data_kind in s["data_kinds"]]
    votes = {}
    if symptom and playbook.get("symptoms"):
        text = symptom.lower()
        for key, ids in playbook["symptoms"].items():
            if _has(text, key):            # every matching symptom votes; its own first step counts most
                for rank, i in enumerate(ids):
                    votes[i] = votes.get(i, 0) + 1 / (rank + 1)
    first = sorted(votes, key=lambda i: -votes[i])
    if not first:
        return steps
    head = steps[:1]   # the playbook's own first step (writing the symptom down) always leads
    by_id = {s["id"]: s for s in steps}
    lead = [by_id[i] for i in first if i in by_id and by_id[i] not in head]
    rest = [s for s in steps if s not in head and s not in lead]
    return head + lead + rest
