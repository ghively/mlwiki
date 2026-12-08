import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "agent")]
import build_pages  # noqa: E402
import excerpts  # noqa: E402
import validate  # noqa: E402

GOOD = {"url": "https://example.org/p", "how_it_works": ["It splits text into words."]}


class Excerpts(unittest.TestCase):
    def test_clean_strips_markup_and_reference_marks(self):
        self.assertEqual(excerpts.clean("**Canary** uses a FastConformer [3] encoder and [[4]](#4) decoder."),
                         "Canary uses a FastConformer encoder and decoder.")

    def test_benchmark_claims_are_refused_by_the_tool_and_the_gate(self):
        for claim in ("It is a state-of-the-art tracker.", "HyenaDNA sets new SotA on 23 tasks.", "Speed is high on the open-asr-leaderboard sets.",
                      "It delivers up to 2.67× speedup.", "It reaches 94.2% accuracy on digits.", "Top-1 accuracy of 81.3 is typical."):
            self.assertEqual(excerpts.clean(claim), "", claim)
            self.assertTrue(validate.excerpt_problems({"a/b": {**GOOD, "how_it_works": [claim]}}), claim)

    def test_ordinary_figures_and_disclaimers_stay(self):
        for fine in ("We cannot guarantee that detection is 100% accurate.", "It generates 720P video at 24 frames a second.",
                     "The model has 2.5 billion parameters."):
            self.assertEqual(excerpts.clean(fine), fine)

    def test_clean_refuses_long_or_sensitive(self):
        self.assertEqual(excerpts.clean("word " * 100), "")
        self.assertEqual(excerpts.clean("Point it at 10.0.0.1 to start."), "")

    def test_each_field_gets_its_own_line(self):
        text = build_pages.excerpt_line({**GOOD, "when_to_use": ["Use it for notes."], "when_not_to_use": ["English only."]})
        self.assertEqual([x.split("**")[1] for x in text.split("\n")], [
            "How it works, from the project's page", "When to use it, from the project's page",
            "When not to use it, from the project's page"])

    def test_only_released_fields_pass(self):
        self.assertEqual(validate.excerpt_problems({"a/b": GOOD}), [])
        self.assertTrue(validate.excerpt_problems({"a/b": {**GOOD, "people_say": ["It is great."]}}))
        self.assertTrue(validate.excerpt_problems({"a/b": {**GOOD, "url": "javascript:x"}}))
        self.assertTrue(validate.excerpt_problems({"a/b": {**GOOD, "how_it_works": ["<b>x</b>"]}}))

    def test_page_quotes_and_links_the_source(self):
        line = build_pages.excerpt_line(GOOD)
        self.assertIn("“It splits text into words.”", line)
        self.assertIn("(https://example.org/p)", line)


if __name__ == "__main__":
    unittest.main()
