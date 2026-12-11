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
        with self.assertRaises(ToolError):
            server.whats_new("last week")

    def test_licences(self):
        got = server.check_licences(["Chatty 1B", "Chatty 1B GGUF", "Tagger", "Basemodel 1B"])
        self.assertEqual({e["name"]: e["kind"] for e in got["entries"]},
                         {"Chatty 1B": "non-commercial", "Chatty 1B GGUF": "copyleft", "Tagger": "unknown", "Basemodel 1B": "permissive"})
        self.assertEqual(set(got["check_before_shipping"]), {"Chatty 1B", "Tagger"})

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
                 "": "unknown"}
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
