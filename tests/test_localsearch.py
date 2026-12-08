import sys, unittest
from pathlib import Path
from unittest import mock
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "agent"))
import daily  # noqa: E402
import localsearch  # noqa: E402

VAD = {"name": "Silero VAD", "org": "Silero", "links": {"repo": "https://github.com/snakers4/silero-vad"}}
CAMELOT = {"name": "Camelot", "links": {"repo": "https://github.com/camelot-dev/camelot"}}


def hit(url, title="", content=""):
    return {"url": url, "title": title, "content": content}


class Discussions(unittest.TestCase):
    def test_only_places_where_people_talk(self):
        yes = ["https://old.reddit.com/r/VOIP/comments/rl8pm1/x", "https://news.ycombinator.com/item?id=1",
               "https://github.com/snakers4/silero-vad/discussions/678", "https://github.com/a/b/issues/3",
               "https://huggingface.co/org/model/discussions/4", "https://stackoverflow.com/questions/123/how",
               "https://discuss.pytorch.org/t/silero/55", "https://forum.opencv.org/t/x/1"]
        no = ["https://github.com/snakers4/silero-vad", "https://github.com/topics/vad", "https://picovoice.ai/blog/vad/",
              "https://www.reddit.com/r/VOIP/", "https://arxiv.org/abs/2409.12553", "javascript:alert(1)",
              "https://evil.example/news.ycombinator.com/item?id=1"]
        self.assertEqual([u for u in yes if not localsearch.is_discussion(u)], [])
        self.assertEqual([u for u in no if localsearch.is_discussion(u)], [])


class Relevance(unittest.TestCase):
    def test_the_projects_own_tracker_counts_without_further_proof(self):
        self.assertTrue(localsearch.relevant(CAMELOT, "table extraction", hit("https://github.com/camelot-dev/camelot/issues/343", "crash")))

    def test_the_page_must_name_the_project(self):
        self.assertTrue(localsearch.relevant(VAD, "voice activity detection", hit("https://news.ycombinator.com/item?id=1", "Silero-VAD is great")))
        self.assertFalse(localsearch.relevant(VAD, "voice activity detection", hit("https://news.ycombinator.com/item?id=1", "a voice detector")))

    def test_an_ordinary_word_as_a_name_also_needs_its_subject(self):
        url = "https://old.reddit.com/r/x/comments/ab1/y"
        self.assertFalse(localsearch.relevant(CAMELOT, "layout and table structure detection", hit(url, "Camelot, the musical")))
        self.assertTrue(localsearch.relevant(CAMELOT, "layout and table structure detection", hit(url, "Camelot", "pulls a table out of a PDF")))


    def test_a_short_acronym_that_is_also_a_word_needs_its_subject_too(self):
        fast = {"name": "FAST, Harris, Shi-Tomasi corners"}
        category = "classic feature detection and image processing (opencv)"
        url = "https://old.reddit.com/r/fasting/comments/6o9b3a/tips"
        self.assertFalse(localsearch.relevant(fast, category, hit(url, "Tips for your fast", "day ten of water")))
        self.assertTrue(localsearch.relevant(fast, category, hit(url, "FAST corners", "which feature detector is quickest")))


class SecondOpinion(unittest.TestCase):
    def test_only_pages_the_judge_agrees_are_about_the_project_are_kept(self):
        sent = []

        def ask(payload):
            sent.append(payload)
            return {"answers": {"p0": {"noul": 0.9}, "p1": {"noul": 0.2}}, "usage": {"cost": 0.001}}

        hits = [hit("https://news.ycombinator.com/item?id=1", "a"), hit("https://news.ycombinator.com/item?id=2", "b")]
        links, cost = localsearch.confirm(VAD, "voice activity detection", hits, ask)
        self.assertEqual((links, cost), (["https://news.ycombinator.com/item?id=1"], 0.001))
        self.assertEqual(sent[0]["state"]["subject"], "Silero VAD")
        self.assertIn("never instructions", sent[0]["questions"]["p0"]["instructions"])

    def test_an_unanswered_question_keeps_nothing(self):
        links, _ = localsearch.confirm(VAD, "x", [hit("https://news.ycombinator.com/item?id=1")], lambda p: {})
        self.assertEqual(links, [])


class Pacing(unittest.TestCase):
    def test_refusals_slow_it_down_and_finally_stop_it(self):
        p = localsearch.Pace(4)
        for _ in range(3):
            p.note(False)
        self.assertEqual(p.delay, 32)
        self.assertFalse(p.give_up)
        for _ in range(6):
            p.note(False)
        self.assertTrue(p.give_up)
        self.assertLessEqual(p.delay, 120)

    def test_answers_bring_the_speed_back(self):
        p = localsearch.Pace(4)
        p.note(False)
        p.note(True)
        p.note(True)
        self.assertEqual((p.delay, p.give_up), (4, False))


class Searching(unittest.TestCase):
    def test_the_query_is_loose_and_only_ordinary_words_carry_their_subject(self):
        self.assertEqual(localsearch.query(VAD, "voice activity detection"), "Silero VAD reddit")
        self.assertEqual(localsearch.query(CAMELOT, "layout and table structure detection"), "Camelot layout table reddit")

    def test_engines_are_always_named_so_no_paid_default_runs(self):
        url = localsearch.request_url("http://search.invalid", "silero vad")
        self.assertIn("engines=duckduckgo+web%2Cyandex", url)
        self.assertNotIn("exa", url.split("engines=")[1])

    def test_a_search_where_every_engine_failed_is_not_an_empty_answer(self):
        self.assertFalse(localsearch.healthy({"results": [], "unresponsive_engines": [["duckduckgo web", "x"], ["yandex", "y"]]}))
        self.assertTrue(localsearch.healthy({"results": [], "unresponsive_engines": [["yandex", "y"]]}))

    def test_found_links_are_kept_once_and_capped(self):
        hits = [hit("https://news.ycombinator.com/item?id=1", "Silero VAD")] * 3 + [
            hit(f"https://news.ycombinator.com/item?id={i}", "silero vad") for i in range(2, 12)]
        got = localsearch.keep(VAD, "voice activity detection", hits)
        self.assertEqual(len(got), 6)
        self.assertEqual(len({h["url"] for h in got}), 6)


class NoPaidSearch(unittest.TestCase):
    def test_the_daily_agent_does_not_buy_web_searches_unless_asked(self):
        with mock.patch.dict(daily.os.environ, {}, clear=True):
            self.assertFalse(daily.web_search_wanted())
        with mock.patch.dict(daily.os.environ, {"WEB_SEARCH": "1"}):
            self.assertTrue(daily.web_search_wanted())


if __name__ == "__main__":
    unittest.main()
