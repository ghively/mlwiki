import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "agent"))
import judge  # noqa: E402

RECORD = {"how_it_works": "It splits text. It uses Rust.", "inputs": "A string.", "install": "pip install x", "when_to_use": ""}


class Claims(unittest.TestCase):
    def test_each_sentence_of_the_written_fields_is_one_claim(self):
        self.assertEqual([c for _, c in judge.claims(RECORD)], ["It splits text.", "It uses Rust.", "A string."])

    def test_request_asks_one_yes_no_question_per_claim(self):
        body = judge.body("SOURCE", "M", judge.claims(RECORD))
        self.assertEqual(len(body["questions"]), 3)
        self.assertEqual({q["type"] for q in body["questions"].values()}, {"noul"})
        self.assertEqual(body["state"]["source"], "SOURCE")


class Verdicts(unittest.TestCase):
    def test_answers_become_probabilities_in_claim_order(self):
        got = judge.scores({"answers": {"c0": {"noul": 0.9}, "c1": {"noul": 0.2}}}, 3)
        self.assertEqual(got, [0.9, 0.2, None])

    def test_support_rate_ignores_unanswered(self):
        self.assertEqual(judge.supported([0.9, 0.2, None], 0.5), (1, 2))


class Check(unittest.TestCase):
    def test_community_view_is_judged_against_comments_not_docs(self):
        record = {"how_it_works": "It splits text.", "people_say": "People like it."}
        seen = []

        def ask(payload):
            seen.append((payload["state"]["source"], len(payload["questions"])))
            return {"answers": {"c0": {"noul": 0.9}}}

        result = judge.check(record, "M", "D" * 900, "COMMENTS", ask)
        self.assertEqual(seen, [("D" * 900, 1), ("COMMENTS", 1)])
        self.assertEqual((result["confirmed"], result["total"], result["unconfirmed"]), (2, 2, []))

    def test_without_real_docs_nothing_counts_as_confirmed_and_nothing_is_asked(self):
        result = judge.check({"how_it_works": "It splits text."}, "M", "tiny", "", lambda p: self.fail("asked"))
        self.assertFalse(result["docs"])
        self.assertEqual(result["total"], 0)

    def test_unconfirmed_sentences_are_listed(self):
        result = judge.check({"how_it_works": "A is true. B is odd."}, "M", "D" * 900, "",
                             lambda p: {"answers": {"c0": {"noul": 0.8}, "c1": {"noul": 0.1}}})
        self.assertEqual(result["unconfirmed"], ["B is odd."])
