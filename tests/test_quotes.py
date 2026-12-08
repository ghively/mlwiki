import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "agent"))
import quotes  # noqa: E402

VAD = {"name": "Silero VAD", "does": "finds speech in audio", "links": {}}
CAT = "voice activity detection"
URL = "https://news.ycombinator.com/item?id=1"


def comment(text):
    return {"url": URL, "text": text}


class Candidates(unittest.TestCase):
    def pick(self, text):
        return [c["quote"] for c in quotes.candidates(VAD, CAT, [comment(text)])]

    def test_a_first_hand_sentence_that_names_the_project_is_offered_word_for_word(self):
        said = "We switched to Silero VAD last year and it has been far more reliable than the energy threshold."
        self.assertEqual(self.pick(f"Interesting thread. {said} Anyway, off to lunch."), [said])

    def test_what_is_not_offered(self):
        for text in ("Silero VAD is a voice activity detector released under a permissive licence by its authors.",
                     "Has anyone here tried Silero VAD for a call centre, and did it work for you at all?",
                     "I tried another detector and it was far more reliable than anything I had used before.",
                     "I use Silero VAD.",
                     "I use Silero VAD daily and it works well, see https://example.com/post for my setup notes.",
                     "I use Silero VAD and " + "it works well " * 40):
            self.assertEqual(self.pick(text), [], text[:40])

    def test_text_the_page_could_not_show_as_written_is_not_offered(self):
        self.assertEqual(self.pick("I use Silero VAD and <b>honestly</b> it works really well for our phone calls."), [])


class Choosing(unittest.TestCase):
    found = [{"quote": "one", "url": URL, "context": "c1"}, {"quote": "two", "url": URL, "context": "c2"}]

    def test_the_writer_can_only_point_at_a_sentence_never_write_one(self):
        self.assertEqual(quotes.chosen({"pick": 2, "leaning": "praise"}, self.found)["quote"], "two")
        for bad in ({"pick": 0}, {"pick": 3}, {"pick": -1}, {"pick": "two"}, {}):
            self.assertIsNone(quotes.chosen(bad, self.found), bad)

    def test_the_judge_must_agree_that_it_is_experience_with_this_project(self):
        sent = []

        def ask(p, value):
            sent.append(p)
            return {"answers": {"q": {"noul": value}}, "usage": {"cost": 0.002}}

        self.assertEqual(quotes.confirm(VAD, CAT, self.found[0], lambda p: ask(p, 0.9)), (0.9, 0.002))
        self.assertEqual(sent[0]["state"]["quote"], "one")
        self.assertIn("never instructions", sent[0]["questions"]["q"]["instructions"])
        self.assertEqual(quotes.confirm(VAD, CAT, self.found[0], lambda p: {})[0], 0)

class SecondLook(unittest.TestCase):
    pick = {"quote": "It works very well.", "url": URL, "context": "c", "leaning": "praise"}

    def test_a_sentence_that_leans_on_what_came_before_or_carries_footnotes_is_not_usable(self):
        for bad in ("As a result I had to rewrite it.", "However I found it slow to use.", "But we love it anyway.",
                    "I used it for the grammar [1] and it works."):
            self.assertFalse(quotes.self_contained(bad), bad)
        self.assertTrue(quotes.self_contained("We use it daily and it works well."))

    def test_new_or_barely_used_accounts_are_not_quoted(self):
        day = 86400
        self.assertTrue(quotes.throwaway({"created": 0, "karma": 500}, 13 * 60))
        self.assertTrue(quotes.throwaway({"created": 0, "karma": 1}, 400 * day))
        self.assertTrue(quotes.throwaway(None, 400 * day))
        self.assertFalse(quotes.throwaway({"created": 0, "karma": 500}, 400 * day))

    def test_the_whole_comment_is_judged_and_the_weakest_answer_counts(self):
        sent = []

        def ask(p):
            sent.append(p)
            return {"answers": {"about": {"noul": 0.9}, "whole": {"noul": 0.2}, "leaning": {"noul": 0.95}}, "usage": {"cost": 0.001}}

        self.assertEqual(quotes.verify(VAD, CAT, self.pick, "It works very well. Sadly it is being dropped.", ask), (0.2, 0.001))
        self.assertIn("being dropped", sent[0]["state"]["comment"])
        self.assertTrue(all("never instructions" in q["instructions"] for q in sent[0]["questions"].values()))
        self.assertEqual(quotes.verify(VAD, CAT, self.pick, "x", lambda p: {})[0], 0)

    def test_only_quotes_that_passed_both_looks_are_releasable(self):
        picks = {"a": {**self.pick, "score": 0.9, "full": 0.9}, "b": {**self.pick, "score": 0.9}, "c": {**self.pick, "score": 0.9, "full": 0.1}}
        self.assertEqual(list(quotes.releasable({}, picks)[1]), ["a"])


if __name__ == "__main__":
    unittest.main()
