"""Index v2 and the server's newer tools, on a tiny library: guides, skills, lineage, licences, memory, recency."""
import json, sys, tempfile, unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lookup"))
import index, library, search  # noqa: E402
from test_server import server, ToolError  # noqa: E402

CATALOG = {"Text": {
    "Small chat models": {"does": "general chat on a laptop", "entries": [
        {"name": "Basemodel 1B", "org": "Acme", "kind": "neural-model", "footprint_gb": 2, "runs_on": ["cpu"], "licence": "Apache-2.0",
         "released": "2025-01", "does": "a small base model", "links": {"hf": "https://huggingface.co/acme/base-1b"}},
        {"name": "Chatty 1B", "org": "Fans", "kind": "neural-model", "footprint_gb": 2, "runs_on": ["cpu"], "licence": "CC-BY-NC-4.0",
         "released": "2025-06", "does": "a chat fine-tune of the base", "links": {"hf": "https://huggingface.co/fans/chatty-1b"}},
        {"name": "Chatty 1B GGUF", "org": "Quant", "kind": "neural-model", "footprint_gb": 0.8, "runs_on": ["cpu"], "licence": "GPL-3.0",
         "released": "2025-07", "does": "4-bit files of the chat model", "links": {"hf": "https://huggingface.co/quant/chatty-1b-gguf"}}]},
    "Classifiers": {"does": "label short texts", "entries": [
        {"name": "Basemodel 1B", "org": "Acme", "footprint_gb": 2, "licence": "Apache-2.0", "released": "2025-01", "does": "also classifies"},
        {"name": "Tagger", "org": "B", "footprint_gb": 0.1, "licence": "unknown", "released": "2019", "does": "tags text with labels"}]}}}

FAMILY = {"fans/chatty-1b": [["finetune", "acme/base-1b"]], "quant/chatty-1b-gguf": [["quantized", "fans/chatty-1b"]]}

GUIDE = """# Building things

Intro text.

## 1. Serving chat models

Use Chatty 1B GGUF on a laptop. See Small chat models.

### Ports

Pick a port.

## 2. Labels

Tagger labels text.
"""

SKILL = """---
name: pick-chat
description: Choose a small chat model for a laptop and check its licence before shipping.
license: CC-BY-4.0
---

# Pick a chat model

Start at [[category:Small chat models]], compare [[entry:Chatty 1B]] with `compare_models(`, and read
[[guide:building.md#1-serving-chat-models]]. Missing: [[category:No such thing]].
"""


class Library(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        t = tempfile.TemporaryDirectory()
        cls.addClassCleanup(t.cleanup)
        root = Path(t.name)
        (root / "guides").mkdir()
        (root / "guides" / "building.md").write_text(GUIDE)
        (root / "skills" / "pick-chat" / "references").mkdir(parents=True)
        (root / "skills" / "pick-chat" / "SKILL.md").write_text(SKILL)
        (root / "skills" / "pick-chat" / "references" / "notes.md").write_text("notes")
        (root / "secret.txt").write_text("outside")
        (root / "family.json").write_text(json.dumps(FAMILY))
        (root / "catalog.json").write_text(json.dumps(CATALOG))
        cls.root = root
        for name, value in (("GUIDES", root / "guides"), ("SKILLS", root / "skills"), ("FAMILY", root / "family.json")):
            p = mock.patch.object(library, name, value)
            p.start()
            cls.addClassCleanup(p.stop)
        cls.path = index.build(root / "catalog.json", root / "i.db")
        cls.db = index.connect(cls.path)
        cls.addClassCleanup(cls.db.close)
        def with_db(fn):
            db = index.connect(cls.path)
            try:
                return fn(db)
            finally:
                db.close()
        for target, name, value in ((server, "with_db", with_db), (index, "CATALOG", root / "catalog.json")):
            p = mock.patch.object(target, name, value)
            p.start()
            cls.addClassCleanup(p.stop)

    def edges(self, rel):
        return self.db.execute("select count(*) from edges where rel=?", (rel,)).fetchone()[0]

    # ---- index ----
    def test_graph_has_lineage_cross_listing_licences_guides_and_skills(self):
        self.assertEqual((self.edges("finetune_of"), self.edges("quantized_of")), (1, 1))
        self.assertEqual(self.edges("also_in"), 2)            # Basemodel 1B is in two categories, both ways
        self.assertEqual(self.edges("licence_kind"), 5)
        self.assertEqual(self.db.execute("select count(*) from sections").fetchone()[0], 4)
        mentioned = {r[0] for r in self.db.execute("select dst from edges where rel='mentions'")}
        self.assertTrue(any(m.startswith("category:") for m in mentioned) and any(m.startswith("entry:") for m in mentioned))
        self.assertEqual(self.edges("uses"), 3)               # the missing category is not linked

    def test_a_changed_guide_rebuilds_the_index(self):
        before = index.fingerprint(self.root / "catalog.json", False)
        g = self.root / "guides" / "building.md"
        g.write_text(GUIDE + "\nmore\n")
        self.addCleanup(g.write_text, GUIDE)
        self.assertNotEqual(before, index.fingerprint(self.root / "catalog.json", False))

    # ---- search ----
    def test_search_all_returns_each_kind(self):
        got = search.search_all(self.db, "serving chat models on a laptop")
        self.assertEqual(set(got), {"entries", "categories", "guide_sections", "skills"})
        self.assertEqual(got["guide_sections"][0]["slug"], "1-serving-chat-models")
        self.assertEqual(got["skills"][0]["name"], "pick-chat")

    def test_lineage_both_ways(self):
        got = server.model_lineage("Chatty 1B")
        self.assertEqual([x["name"] for x in got["finetune_of"]], ["Basemodel 1B"])
        self.assertEqual([x["name"] for x in got["quantizations"]], ["Chatty 1B GGUF"])
        self.assertIn("Classifiers", server.model_lineage("Basemodel 1B")["also_listed_in"])

    def test_compare_and_unknown_names(self):
        got = server.compare_models(["Chatty 1B", "tagger", "Nothing"])
        self.assertEqual([r["name"] for r in got["entries"]], ["Chatty 1B", "Tagger"])
        self.assertEqual(got["not_found"][0]["asked"], "Nothing")
        self.assertEqual(got["entries"][0]["licence_kind"], "non-commercial")

    def test_whats_new(self):
        got = server.whats_new("2025-06")
        self.assertEqual([e["name"] for e in got["entries"]], ["Chatty 1B GGUF", "Chatty 1B"])
        self.assertEqual(got["same_year_month_unknown"], 0)
        got = server.whats_new("2019-03")                      # Tagger is dated only "2019": counted, not silently left out
        self.assertNotIn("Tagger", [e["name"] for e in got["entries"]])
        self.assertEqual(got["same_year_month_unknown"], 1)
        with self.assertRaises(ToolError):
            server.whats_new("last week")

    def test_unknown_hardware_is_an_error_not_an_empty_answer(self):
        for call in (lambda: server.find_models("chat", runs_on="gpu"), lambda: server.fit_stack(["chat"], 8, runs_on="gpu")):
            with self.assertRaisesRegex(ToolError, "unknown runs_on 'gpu'"):
                call()
        self.assertTrue(server.find_models("chat", runs_on="CPU")["results"])

    def test_licences(self):
        got = server.check_licences(["Chatty 1B", "Chatty 1B GGUF", "Tagger", "Basemodel 1B"])
        self.assertEqual({e["name"]: e["kind"] for e in got["entries"]},
                         {"Chatty 1B": "non-commercial", "Chatty 1B GGUF": "copyleft", "Tagger": "unknown", "Basemodel 1B": "permissive"})
        self.assertEqual(set(got["check_before_shipping"]), {"Chatty 1B", "Chatty 1B GGUF", "Tagger"})

    def test_fit_stack_keeps_within_memory(self):
        got = server.fit_stack(["chat model", "tag text with labels"], 2.5)
        self.assertLessEqual(got["total_gb"], 2.5)
        self.assertEqual(len(got["pick"]), 2)
        self.assertEqual(server.fit_stack(["chat model"], 0.01)["pick"], [])

    # ---- guides and skills ----
    def test_read_guide(self):
        toc = server.read_guide("building")
        self.assertEqual([s["anchor"] for s in toc["sections"]], ["1-serving-chat-models", "ports", "2-labels"])
        chapter = server.read_guide("building.md", "1-serving-chat-models")
        self.assertIn("Pick a port", chapter["text"])          # a chapter brings its subsections
        with self.assertRaises(ToolError):
            server.read_guide("building", "nowhere")

    def test_get_skill_resolves_links(self):
        got = server.get_skill("pick-chat")
        links = {l["name"]: l for l in got["links"]}
        self.assertIn("category_entries(", links["Small chat models"]["next"])
        self.assertEqual(links["Chatty 1B"]["category"], "Small chat models")
        self.assertTrue(links["No such thing"]["missing"])
        self.assertEqual(got["files"], ["references/notes.md"])

    def test_skill_files_stay_inside_the_skill(self):
        self.assertEqual(server.read_skill_file("pick-chat", "references/notes.md")["text"], "notes")
        for bad in ("../../secret.txt", "/etc/passwd", ".hidden", "references/../../../secret.txt"):
            with self.assertRaises(ToolError, msg=bad):
                server.read_skill_file("pick-chat", bad)
        link = self.root / "skills" / "pick-chat" / "references" / "link.md"
        link.symlink_to(self.root / "secret.txt")
        self.addCleanup(link.unlink)
        with self.assertRaises(ToolError):
            server.read_skill_file("pick-chat", "references/link.md")

    def test_completions(self):
        ref = mock.Mock(uri="skill://{name}")
        self.assertEqual(server.completions(ref, mock.Mock(value="pi", **{"name": "name"})), ["pick-chat"])


class Pure(unittest.TestCase):
    def test_licence_kinds(self):
        cases = {"Apache-2.0": "permissive", "MIT": "permissive", "AGPL-3.0": "copyleft", "CC-BY-SA-4.0": "copyleft",
                 "CC-BY-NC-4.0 (non-commercial)": "non-commercial", "Gemma Terms of Use (gated)": "custom or gated",
                 "proprietary; SDK Apache-2.0": "custom or gated", "n/a (method)": "not applicable", "see model card": "unknown",
                 "": "unknown",
                 # the owner's own terms decide, whatever licence the code beside the weights has
                 "Code Apache-2.0; weights NVIDIA Open Model License": "custom or gated",
                 "LFM Open License v1.0 (commercial use only for entities under $10M annual revenue); dataset CC-BY-4.0": "custom or gated",
                 "Code Apache-2.0; model under Datalab OpenRAIL-M style terms": "custom or gated",
                 "Apache-2.0 for the ROS packages; weights come under NVIDIA's own model terms": "custom or gated",
                 "code MIT; model weights under a custom model licence": "custom or gated",
                 "MIT (as part of llama.cpp)": "permissive", "Apache-2.0 (Qwen3.5 and Gemma 4 on the Hub)": "permissive"}
        self.assertEqual({k: library.licence_kind(k) for k in cases}, cases)

    def test_memory_follows_the_cited_rules(self):
        full = library.estimate_memory(1, "full")
        self.assertEqual(full["total_gb"], 19.0)                # 6 + 8 + 4 bytes a parameter, plus 1 GB overhead
        bf16 = library.estimate_memory(7, "inference", 16)
        self.assertEqual(bf16["parts_gb"]["weights"], 14.0)      # about 2 bytes a parameter
        kv = library.estimate_memory(8, "inference", 4, 8192, layers=32, kv_heads=8, head_dim=128)
        self.assertAlmostEqual(kv["parts_gb"]["KV cache (8192 tokens x 1)"], 1.07, places=2)
        with self.assertRaises(ValueError):
            library.estimate_memory(7, "magic")
        for bad in ({"context_tokens": -1}, {"batch": 0}, {"layers": 0}, {"kv_heads": -8}, {"head_dim": 0}):
            with self.assertRaisesRegex(ValueError, f"{next(iter(bad))} must be 1 or more"):
                library.estimate_memory(7, **{"layers": 32, "kv_heads": 8, "head_dim": 128, **bad})

    def test_sections_ignore_headings_in_code(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "g.md"
            p.write_text("# T\n\n## A\n\n```\n## not a heading\n```\n\n## B\n\nb\n")
            self.assertEqual([s["slug"] for s in library.sections(p)], ["a", "b"])


if __name__ == "__main__":
    unittest.main()


class BundledSkills(unittest.TestCase):
    """Every skill shipped in lookup/skills passes the checker (offline: links are checked by hand with --links)."""

    def test_check_skills_passes(self):
        import subprocess
        root = Path(__file__).resolve().parent.parent
        got = subprocess.run([sys.executable, str(root / "tools" / "check_skills.py")], capture_output=True, text=True)
        self.assertEqual(got.returncode, 0, got.stdout + got.stderr)


BOOK = {"version": 1,
        "data_kinds": {"tabular": "rows", "system": "a computer", "logs": "lines"},
        "playbooks": [
            {"name": "find-anomalies", "title": "Find anomalies", "when": "odd rows", "triggers": ["outlier", "anomaly"],
             "skills": ["pick-chat"], "pitfalls": ["p"], "report": {"intents": ["anomaly"], "audience": "engineer"},
             "steps": [{"id": "load", "do": "load", "why": "w", "categories": ["Classifiers"], "query": "tags text", "check": "c"},
                       {"id": "logs", "do": "logs", "why": "w", "categories": ["Classifiers"], "query": "x", "check": "c",
                        "data_kinds": ["logs"]},
                       {"id": "chat", "do": "chat", "why": "w", "categories": ["Small chat models", "Not in catalog"],
                        "query": "chat model", "check": "c", "prefer_kinds": ["neural-model"]}]},
            {"name": "troubleshoot-computer", "title": "Troubleshoot a computer", "when": "slow or crashing",
             "triggers": ["slow", "crash"], "steps": [
                 {"id": "symptom", "do": "write it down", "why": "w", "categories": ["Classifiers"], "query": "q", "check": "c"},
                 {"id": "resources", "do": "r", "why": "w", "categories": ["Classifiers"], "query": "q", "check": "c"},
                 {"id": "hardware", "do": "h", "why": "w", "categories": ["Classifiers"], "query": "q", "check": "c"}],
             "symptoms": {"crash": ["hardware"]}},
            {"name": "present-findings", "title": "Present findings", "when": "show results", "triggers": ["report"],
             "pitfalls": ["pies"], "steps": [{"id": "q", "do": "q", "why": "w", "categories": ["Classifiers"], "query": "q", "check": "c"}]}],
        "charts": {"anomaly": {"use": ["band"], "avoid": "a", "check": "c"}, "ranking": {"use": ["bar"], "avoid": "a", "check": "c"},
                   "magnitude": {"use": ["bar"], "avoid": "a", "check": "c"}, "change-over-time": {"use": ["line"], "avoid": "a", "check": "c"}},
        "displays": {"logs": ["template counts"]},
        "audiences": {"engineer": ["Summary"], "executive": ["Headline"]},
        "formats": {"document": {"categories": ["Small chat models"], "what": "a chart"}},
        "chart_sources": ["https://www.data-to-viz.com/"]}


class Playbooks(Library):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        (cls.root / "playbooks.json").write_text(json.dumps(BOOK))
        p = mock.patch.object(library, "PLAYBOOKS", cls.root / "playbooks.json")
        p.start()
        cls.addClassCleanup(p.stop)

    def test_problem_picks_a_playbook(self):
        self.assertEqual(library.match_playbooks("find the outliers in my table")[0]["name"], "find-anomalies")
        self.assertEqual(library.match_playbooks("laptop keeps crashing")[0]["name"], "troubleshoot-computer")
        self.assertEqual(library.match_playbooks("zzz"), [])

    def test_stack_filters_steps_and_candidates(self):
        got = server.recommend_stack("outlier rows", data_kind="tabular")
        self.assertEqual([s["step"] for s in got["steps"]], ["load", "chat"])     # the logs step is for logs only
        chat = got["steps"][1]
        self.assertEqual(chat["missing_categories"], ["Not in catalog"])
        self.assertTrue(all(c["category"] == "Small chat models" for c in chat["candidates"]))
        small = server.recommend_stack("outlier rows", data_kind="tabular", max_memory_gb=1)
        self.assertEqual([c["name"] for c in small["steps"][1]["candidates"]], ["Chatty 1B GGUF"])
        permissive = server.recommend_stack("outlier rows", data_kind="tabular", licence_kinds=["permissive"])
        self.assertEqual([c["name"] for c in permissive["steps"][1]["candidates"]], ["Basemodel 1B"])
        with self.assertRaises(ToolError):
            server.recommend_stack("outlier rows", data_kind="weather")
        with self.assertRaisesRegex(ToolError, "unknown runs_on"):
            server.recommend_stack("outlier rows", runs_on="gpu")
        with self.assertRaises(ToolError):
            server.recommend_stack("zzz")

    def test_an_unknown_size_or_hardware_does_not_count_as_a_fit(self):
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "catalog.json"
            src.write_text(json.dumps({"F": {"C": {"does": "d", "entries": [
                {"name": "Sized", "footprint_gb": 1, "runs_on": ["cpu"]}, {"name": "Unsized", "footprint_gb": None, "runs_on": ["cpu"]},
                {"name": "Anywhere", "footprint_gb": 1}]}}}))
            db = index.connect(index.build(src, Path(d) / "i.db"))
            self.addCleanup(db.close)
            names = lambda **kw: {e["name"] for e in search.step_candidates(db, ["C"], "x", 5, **kw)[0]}
            self.assertEqual(names(), {"Sized", "Unsized", "Anywhere"})
            self.assertEqual(names(max_gb=2), {"Sized", "Anywhere"})
            self.assertEqual(names(runs_on="cpu"), {"Sized", "Unsized"})

    def test_troubleshoot_puts_telling_steps_first(self):
        got = server.troubleshoot("it keeps crashing")
        self.assertEqual([s["step"] for s in got["steps"]], ["symptom", "hardware", "resources"])

    def test_plan_report(self):
        got = server.plan_report("top anomalies over time", data_kind="logs")
        self.assertEqual(set(got["intents"]), {"anomaly", "ranking", "change-over-time"})
        self.assertEqual(got["displays_for_this_data"], ["template counts"])
        self.assertIn("candidates", got["formats"]["document"])
        self.assertEqual(server.plan_report("how many", intents=["ranking"])["intents"], ["ranking"])
        for bad in ({"audience": "board"}, {"data_kind": "weather"}, {"intents": ["vibes"]}):
            with self.assertRaises(ToolError):
                server.plan_report("q", **bad)

    def test_list_playbooks_ranks_by_query(self):
        self.assertEqual(server.list_playbooks("slow laptop")["playbooks"][0]["name"], "troubleshoot-computer")

    def test_kinds_filter(self):
        self.assertTrue(all(e.get("kind") == "neural-model" for e in server.find_models("chat", kinds=["neural-model"])["results"]))
        with self.assertRaises(ToolError):
            server.find_models("chat", kinds=["robot"])


class RealPlaybooks(unittest.TestCase):
    def test_every_step_names_categories_and_every_symptom_a_step(self):
        book = library.playbooks()
        for p in book["playbooks"]:
            ids = {s["id"] for s in p["steps"]}
            for steps in p.get("symptoms", {}).values():
                self.assertTrue(set(steps) <= ids, p["name"])
            self.assertTrue(all(s["categories"] for s in p["steps"]), p["name"])


class PlaybookChecker(unittest.TestCase):
    def test_catches_broken_playbooks(self):
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
        import check_skills
        bad = json.loads(json.dumps(BOOK))
        p = bad["playbooks"][1]
        p["steps"].append(dict(p["steps"][0]))                       # duplicate step id
        p["symptoms"]["freeze"] = ["nowhere"]
        p["steps"][1]["data_kinds"] = ["weather"]
        p["report"] = {"intents": ["vibes"]}
        p["pitfalls"] = ["pip install something"]
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "playbooks.json"
            f.write_text(json.dumps(bad))
            with mock.patch.object(check_skills, "PLAYBOOKS", f):
                found = "\n".join(check_skills.check_playbooks({"Classifiers", "Small chat models"}, {"pick-chat"}))
        for what in ("duplicate step 'symptom'", "unknown step 'nowhere'", "unknown data kind 'weather'",
                     "unknown report intent 'vibes'", "install command", "unknown category 'Not in catalog'"):
            self.assertIn(what, found)


class Mentions(unittest.TestCase):
    def test_only_distinctive_names_count(self):
        for name in ("DuckDB", "Great Expectations", "Qwen3", "PyRCA"):
            self.assertTrue(index.proper(name), name)
        for name in ("static", "legacy", "ACCESS", "Reliability"):
            self.assertFalse(index.proper(name), name)


class Intents(unittest.TestCase):
    def test_reads_change_and_ranking_from_plain_words(self):
        got = library.infer_intents("which services got slower this week")
        self.assertIn("change-over-time", got)
        self.assertIn("ranking", got)
        self.assertEqual(library.infer_intents("hello"), ["magnitude"])

    def test_several_symptoms_vote(self):
        book = {"steps": [{"id": i} for i in ("symptom", "resources", "process", "hardware", "logs")],
                "symptoms": {"slow": ["resources", "process", "logs"], "fan": ["hardware", "resources"]}}
        got = [s["id"] for s in library.ordered_steps(book, symptom="slow, and the fan is loud")]
        self.assertEqual(got, ["symptom", "resources", "hardware", "process", "logs"])
