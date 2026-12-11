import json, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lookup"))
import index, library, search  # noqa: E402
from unittest import mock  # noqa: E402


def only_catalog(test, folder):
    """Index the test catalog alone: no guides, skills or lineage from the repository."""
    empty = Path(folder) / "empty"
    empty.mkdir(exist_ok=True)
    for name, value in (("GUIDES", empty), ("SKILLS", empty), ("FAMILY", empty / "family.json")):
        patch = mock.patch.object(library, name, value)
        patch.start()
        test.addCleanup(patch.stop) if isinstance(test, unittest.TestCase) else test.addClassCleanup(patch.stop)

CATALOG = {"Speech": {
    "Speech to text": {"does": "turns spoken audio into written text", "state_of_play": "", "gap": "", "entries": [
        {"name": "Tiny Whisper", "org": "A", "does": "transcribes audio", "footprint_gb": 1, "runs_on": ["cpu"], "licence": "MIT"},
        {"name": "Big Scribe", "org": "B", "does": "transcribes long meetings", "footprint_gb": 20, "runs_on": ["nvidia"], "licence": "CC-BY-NC"},
        {"name": "Quietnet", "org": "A", "does": "a small recognizer", "footprint_gb": 0.5, "runs_on": ["cpu"], "licence": "Apache-2.0"}]}},
    "Vision": {"Object detection": {"does": "finds objects in pictures", "state_of_play": "", "gap": "", "entries": [
        {"name": "Spotter", "org": "C", "does": "boxes around things", "footprint_gb": 0.2, "runs_on": ["cpu"], "licence": "MIT"}]}}}


class Lookup(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        t = tempfile.TemporaryDirectory()
        cls.addClassCleanup(t.cleanup)
        only_catalog(cls, t.name)
        src = Path(t.name) / "catalog.json"
        src.write_text(json.dumps(CATALOG))
        cls.db = index.connect(index.build(src, Path(t.name) / "i.db"))
        cls.addClassCleanup(cls.db.close)

    def names(self, *a, **kw):
        return [r["name"] for r in search.search(self.db, *a, **kw)]

    def test_keyword_search(self):
        self.assertIn("Tiny Whisper", self.names("transcribes audio", mode="keyword"))

    def test_graph_reaches_a_sibling_that_shares_no_words(self):
        q = "spoken audio into written"
        self.assertNotIn("Quietnet", self.names(q, mode="keyword"))
        self.assertIn("Quietnet", self.names(q, mode="graph"))
        self.assertNotIn("Spotter", self.names(q, mode="graph"))

    def test_filters(self):
        got = self.names("spoken audio text", mode="graph", max_gb=2, runs_on="cpu")
        self.assertNotIn("Big Scribe", got)
        self.assertIn("Tiny Whisper", got)

    def test_a_survey_pages_through_every_category_with_every_entry_name(self):
        first = search.survey(self.db, budget=10)
        self.assertEqual((first["total_categories"], first["total_entries"], first["pages"]), (2, 4, 2))
        seen = [c for p in range(1, first["pages"] + 1) for c in search.survey(self.db, p, budget=10)["categories"]]
        self.assertEqual([c["category"] for c in seen], ["Speech to text", "Object detection"])
        self.assertIn("Quietnet", seen[0]["entry_names"])
        self.assertIsNone(search.survey(self.db, 9, budget=10).get("next_page"))

    def test_coverage_names_what_has_not_been_judged(self):
        got = search.coverage(self.db, {"1": "use", "99": "NO", "2": "perhaps"})
        self.assertEqual((got["complete"], got["judged"], got["counts"]), (False, 1, {"USE": 1}))
        self.assertEqual([m["id"] for m in got["missing"]], [2])
        self.assertEqual(got["not_understood"], ["2", "99"])
        self.assertTrue(search.coverage(self.db, {"1": "USE", "2": "NO"})["complete"])

    def test_a_chosen_category_can_be_read_in_full(self):
        got = search.category_entries(self.db, 1)
        self.assertEqual([e["name"] for e in got["entries"]], ["Tiny Whisper", "Big Scribe", "Quietnet"])
        self.assertIsNone(search.category_entries(self.db, 99))

    def test_query_punctuation_is_safe(self):
        self.assertEqual(search.search(self.db, '") OR (*:', mode="keyword"), [])

    def test_related_follows_edges(self):
        r = search.related(self.db, "tiny whisper")
        self.assertIn("Quietnet", [x["name"] for x in r["same_category"]])
        self.assertIn("Quietnet", [x["name"] for x in r["same_maker"]])
        self.assertIsNone(search.related(self.db, "nope"))

    def test_quick_build_keeps_an_index_that_already_has_vectors(self):
        with tempfile.TemporaryDirectory() as d:
            src, out = Path(d) / "c.json", Path(d) / "i.db"
            src.write_text(json.dumps(CATALOG))
            index.build(src, out)
            db = index.connect(out)
            db.execute("update meta set v=? where k='fingerprint'", (index.fingerprint(src, True),))
            db.commit()
            db.close()
            index.build(src, out)
            db = index.connect(out)
            self.assertEqual(db.execute("select v from meta").fetchone()[0], index.fingerprint(src, True))
            db.close()


if __name__ == "__main__":
    unittest.main()
