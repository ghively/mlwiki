import json, sys, tempfile, unittest
from pathlib import Path
from unittest import mock
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "agent"), str(ROOT / "tools")]
import build_pages, daily, judge  # noqa: E402


class CommunityNotes(unittest.TestCase):
    def test_an_uncited_view_is_labelled_as_such(self):
        out = build_pages.entry_block({"name": "M", "people_say": "Users like it."})
        self.assertIn("**Research note (no link, unverified):** Users like it.", out)
        out = build_pages.entry_block({"name": "M", "people_say": "Users like it.", "community_links": ["https://a.example/1"]})
        self.assertIn("**What people say:** Users like it.", out)

    def test_notes_about_the_research_itself_are_not_shown(self):
        for text in ("No threads read; the card is thin.", "Not researched this session.", "Web search was unavailable."):
            self.assertNotIn(text, build_pages.entry_block({"name": "M", "people_say": text}), text)


class Duplicates(unittest.TestCase):
    def test_a_repository_is_listed_once(self):
        with tempfile.TemporaryDirectory() as t, mock.patch.object(daily, "RAW", Path(t)):
            job = {"repo": "o/m", "family_of": {"A": "F", "B": "F"}}
            with mock.patch.object(daily.safety, "clean_entry", lambda e: dict(e)):
                daily.apply_new([(job, {"category": "A", "entry": {"name": "M"}})])
                daily.apply_new([(job, {"category": "B", "entry": {"name": "M"}})])
            d = json.loads(next(Path(t).glob("daily-*.json")).read_text())
        self.assertEqual(sum(len(c["entries"]) for c in d["categories"]), 1)


class RepeatsOnThePages(unittest.TestCase):
    def test_a_repeat_added_by_the_daily_agent_is_shown_once_but_kept_in_the_data(self):
        with tempfile.TemporaryDirectory() as t, mock.patch.object(build_pages, "RAW", Path(t)):
            link = {"hf": "https://huggingface.co/o/m"}
            (Path(t) / "daily-2026-12.json").write_text(json.dumps({"family": "F", "categories": [
                {"name": "A", "entries": [{"name": "M", "links": link}]}, {"name": "B", "entries": [{"name": "M", "links": link}]}]}))
            fams, _ = build_pages.load()
        self.assertEqual(sum(len(c["entries"]) for cats in fams.values() for c in cats.values()), 1)


class Judging(unittest.TestCase):
    def test_the_demo_judges_the_community_view_against_comments(self):
        sent = []

        def ask(payload, key):
            sent.append(payload)
            return {"answers": {"c0": {"noul": 0.9}}}
        rows = [{"id": "a", "name": "A", "readme": "docs " * 200, "comments": "it is slow",
                 "generated": {"how_it_works": "It works.", "people_say": "It is slow."}}]
        results = judge.run(rows, ask, "k")
        self.assertEqual([p["state"]["source"].split()[0] for p in sent], ["docs", "it"])
        self.assertEqual(results[0]["confirmed"], 2)


if __name__ == "__main__":
    unittest.main()
