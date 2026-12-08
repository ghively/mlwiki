import sys, unittest
from pathlib import Path
from unittest import mock
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "agent"))
import build_pages  # noqa: E402
import quotes  # noqa: E402
import safety  # noqa: E402
import validate  # noqa: E402

URL = "https://news.ycombinator.com/item?id=1"
SAID = "We use Silero VAD daily and it works really well on phone audio."
QUOTE = {"quote": SAID, "url": URL, "context": "long comment", "leaning": "praise", "score": 0.9, "full": 0.9, "by": "m/abc"}


class Release(unittest.TestCase):
    def setUp(self):
        self.found = {"c/a": {"links": [URL], "judged": "j"}, "c/b": {"links": [URL]}, "c/d": {"links": [], "judged": "j"}}
        self.picks = {"c/a": QUOTE, "c/b": {**QUOTE, "score": 0.2}, "c/d": {}, "_pending": {"id": "x"}}

    def test_only_judged_links_and_confirmed_quotes_are_released_without_the_whole_comment(self):
        links, said = quotes.releasable(self.found, self.picks)
        self.assertEqual(links, {"c/a": [URL]})
        self.assertEqual(said, {"c/a": {"quote": SAID, "url": URL, "leaning": "praise", "score": 0.9, "full": 0.9, "by": "m/abc"}})

    def test_nothing_is_accepted_into_the_repo_while_the_gate_is_shut(self):
        with mock.patch.object(safety, "SEARCH_LINKS_RELEASED", False), mock.patch.object(safety, "QUOTES_RELEASED", False):
            found = validate.discussion_problems({"c/a": [URL]}, {"c/a": QUOTE})
        self.assertEqual(sum("unreleased" in p for p in found), 2)

    def test_released_content_still_has_to_be_safe(self):
        with mock.patch.object(safety, "SEARCH_LINKS_RELEASED", True), mock.patch.object(safety, "QUOTES_RELEASED", True):
            self.assertEqual(validate.discussion_problems({"c/a": [URL]}, {"c/a": {k: v for k, v in QUOTE.items() if k != "context"}}), [])
            bad = validate.discussion_problems({"c/a": ["https://shop.example/buy"]},
                                               {"c/a": {"quote": "see [this](http://x.example) now", "url": "javascript:1"}})
        self.assertEqual(len(bad), 3, bad)


class Shown(unittest.TestCase):
    def test_a_quote_appears_in_quotation_marks_with_its_source(self):
        page = build_pages.entry_block({"name": "Silero VAD", "quote": QUOTE, "found_links": [URL, "https://news.ycombinator.com/item?id=2"]})
        self.assertIn(f"- **In someone's words:** “{SAID}” [source]({URL})", page)
        self.assertIn("**Discussions that name it:** [1](https://news.ycombinator.com/item?id=2)", page)

    def test_released_links_are_attached_to_their_entry_even_when_it_has_popularity_figures(self):
        entry = {"name": "A", "links": {"hf": "https://huggingface.co/o/a"}}
        files = {"links.json": {"c/a": [URL]}, "quotes.json": {}}
        sig = {k: {"likes": 3} for k in build_pages.signals.keys(entry)}
        self.assertTrue(sig)
        with mock.patch.object(build_pages, "extras", return_value=(sig, {})), \
                mock.patch.object(build_pages, "discussions", side_effect=files.get):
            build_pages.enrich({"F": {"C": {"entries": {"a": entry}}}})
        self.assertEqual(entry.get("popularity"), {"likes": 3})
        self.assertEqual(entry.get("found_links"), [URL])


if __name__ == "__main__":
    unittest.main()
