import io, json, sys, unittest, urllib.error
from pathlib import Path
from unittest import mock
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "agent"))
import signals  # noqa: E402


class Answer(io.BytesIO):
    headers = {}

    def __init__(self, body):
        super().__init__(json.dumps(body).encode())


class Backoff(unittest.TestCase):
    def test_a_busy_hub_is_waited_out_not_hammered(self):
        busy = urllib.error.HTTPError("u", 429, "busy", {"Retry-After": "90"}, None)
        self.addCleanup(busy.close)
        waits = []
        with mock.patch.object(signals.urllib.request, "urlopen", side_effect=[busy, Answer({"likes": 3})]), \
             mock.patch.object(signals.time, "sleep", waits.append):
            self.assertEqual(signals.fetch("hf:a/b")["likes"], 3)
        self.assertEqual(waits, [90])

    def test_it_gives_up_for_this_run_after_repeated_refusals(self):
        busy = urllib.error.HTTPError("u", 429, "busy", {}, None)
        self.addCleanup(busy.close)
        with mock.patch.object(signals.urllib.request, "urlopen", side_effect=busy), mock.patch.object(signals.time, "sleep"):
            self.assertIsNone(signals.fetch("hf:a/b"))


class Ids(unittest.TestCase):
    def test_repo_ids_from_links(self):
        self.assertEqual(signals.hf_id("https://huggingface.co/org/Model-1.5/tree/main"), "org/Model-1.5")
        self.assertIsNone(signals.hf_id("https://huggingface.co/collections/org/x"))
        self.assertIsNone(signals.hf_id("https://huggingface.co/org"))
        self.assertEqual(signals.gh_id("https://github.com/a/b.git#readme"), "a/b")
        self.assertIsNone(signals.gh_id("https://example.com/a/b"))


class Ranking(unittest.TestCase):
    def entries(self):
        return [{"name": "Old", "status": "stale", "links": {"repo": "https://github.com/a/old"}},
                {"name": "Quiet", "status": "active"},
                {"name": "Loved", "status": "active", "links": {"repo": "https://github.com/a/loved"}},
                {"name": "Talked", "status": "active", "community_links": ["https://x.example/1"]}]

    def test_active_then_popularity_then_discussion(self):
        s = {"gh:a/old": {"stars": 90000}, "gh:a/loved": {"stars": 5000}}
        self.assertEqual([e["name"] for e in signals.top(self.entries(), s, 3)], ["Loved", "Talked", "Quiet"])


class Headroom(unittest.TestCase):
    def test_github_fetching_stops_before_the_limit_is_gone(self):
        self.assertTrue(signals.low({"X-RateLimit-Remaining": "1499"}))
        self.assertFalse(signals.low({"X-RateLimit-Remaining": "4000"}))
        self.assertFalse(signals.low({}))
