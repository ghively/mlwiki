import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "agent"))
import seed  # noqa: E402

SEED = {"name": "wordsplit", "org": "Example", "kind": "library", "source": "gh:example/wordsplit",
        "footprint_gb": 1, "runs_on": ["cpu"]}
FACTS = {"text": "wordsplit splits run-together text. " * 30, "licence": "MIT", "released": "2024-03", "status": "active",
         "links": {"repo": "https://github.com/example/wordsplit"}}
ANSWER = {"does": "Splits run-together text. Reads minds.", "good_at": "Works offline.", "weak_at": "English only."}


class Assemble(unittest.TestCase):
    def test_facts_come_from_the_lookup_and_prose_from_the_writer(self):
        e = seed.assemble(SEED, FACTS, {**ANSWER, "licence": "WTFPL", "links": {"repo": "https://evil.test"}}, [])
        self.assertEqual((e["licence"], e["released"], e["links"]), ("MIT", "2024-03", FACTS["links"]))
        self.assertEqual((e["name"], e["params"], e["people_say"], e["community_links"]), ("wordsplit", "n/a", "", []))

    def test_sentences_the_judge_did_not_confirm_are_dropped(self):
        e = seed.assemble(SEED, FACTS, ANSWER, ["Reads minds.", "Works offline."])
        self.assertEqual((e["does"], e["good_at"], e["weak_at"]), ("Splits run-together text.", "", "English only."))

    def test_an_entry_with_nothing_confirmed_is_not_added(self):
        self.assertIsNone(seed.assemble(SEED, FACTS, ANSWER, ["Splits run-together text.", "Reads minds."]))

    def test_a_sentence_that_talks_about_the_source_is_dropped(self):
        e = seed.assemble(SEED, FACTS, {**ANSWER, "weak_at": "English only. Per the source, it ranks first."}, [])
        self.assertEqual(e["weak_at"], "English only.")

    def test_a_correction_in_the_list_overrides_the_writer_and_the_lookup(self):
        item = {**SEED, "weak_at": "Needs a model download.", "status": "stale", "licence": "MIT or Apache-2.0"}
        e = seed.assemble(item, FACTS, ANSWER, [])
        self.assertEqual((e["weak_at"], e["status"], e["licence"]), ("Needs a model download.", "stale", "MIT or Apache-2.0"))

    def test_markup_from_the_writer_is_removed(self):
        e = seed.assemble(SEED, FACTS, {**ANSWER, "does": "Splits [text](https://evil.test) apart."}, [])
        self.assertEqual(e["does"], "Splits text apart.")


class Known(unittest.TestCase):
    catalog = {"Fam": {"Cat": {"entries": [{"name": "Word Split", "links": {"repo": "https://github.com/Other/Thing"}}]}}}

    def test_an_entry_already_listed_by_name_or_repository_is_recognised(self):
        known = seed.listed(self.catalog)
        self.assertTrue(seed.already({"name": "word split", "source": "arxiv:1"}, known))
        self.assertTrue(seed.already({"name": "thing", "source": "gh:other/thing"}, known))
        self.assertFalse(seed.already({"name": "other-tool", "source": "gh:example/other"}, known))


class Rerun(unittest.TestCase):
    def test_entries_this_list_added_itself_are_written_again_not_dropped(self):
        known = seed.listed(Known.catalog)
        self.assertTrue(seed.skip({"name": "word split", "source": "arxiv:1"}, known, own=set()))
        self.assertFalse(seed.skip({"name": "word split", "source": "arxiv:1"}, known, own={"wordsplit"}))


class Sources(unittest.TestCase):
    def test_repository_facts(self):
        f = seed.repo_facts({"full_name": "Example/wordsplit", "license": {"spdx_id": "NOASSERTION"}, "created_at": "2024-03-05T00:00:00Z",
                             "pushed_at": "2023-01-01T00:00:00Z", "archived": False, "homepage": "javascript:alert(1)"}, "2026-12-03")
        self.assertEqual((f["released"], f["status"], f["licence"]), ("2024-03", "stale", "see the repository"))
        self.assertEqual(f["links"], {"repo": "https://github.com/Example/wordsplit"})

    def test_an_archived_repository_is_stale(self):
        f = seed.repo_facts({"full_name": "a/b", "license": None, "created_at": "2020-01-01", "pushed_at": "2026-01-01", "archived": True}, "2026-12-03")
        self.assertEqual((f["status"], f["licence"]), ("stale", "none stated"))


if __name__ == "__main__":
    unittest.main()
