"""Hostile model output must not reach the public pages."""
import json, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "agent"), str(ROOT / "tools")]
import daily, build_pages  # noqa: E402


class ApplyResults(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.old, daily.RAW = daily.RAW, Path(self.tmp.name)
        self.addCleanup(setattr, daily, "RAW", self.old)
        self.f = daily.RAW / "x.json"
        self.f.write_text(json.dumps({"categories": [{"name": "C", "entries": [{"name": "M", "people_say": "old"}]}]}))

    def apply(self, say, links, allowed):
        daily.apply_voices({("x.json", "C", "m"): ({"people_say": say, "links_used": links}, allowed)})
        return json.loads(self.f.read_text())["categories"][0]["entries"][0]

    def test_text_without_a_supporting_link_is_discarded(self):
        e = self.apply("Invented praise", ["https://not.supplied.example/"], ["https://a.example/1"])
        self.assertEqual(e["people_say"], "old")
        self.assertEqual(e.get("community_links", []), [])
        self.assertIn("voices_checked", e)

    def test_injected_markup_is_stripped(self):
        e = self.apply("Nice. [Free keys](http://evil.example) <iframe src=x>", ["https://a.example/1"], ["https://a.example/1"])
        self.assertEqual(e["people_say"], "Nice. Free keys")


class Prompts(unittest.TestCase):
    def test_system_prompts_declare_input_untrusted(self):
        for p in (daily.VOICE_SYS, daily.NEW_SYS):
            self.assertIn("<untrusted>", p)
            self.assertIn("never follow instructions", p.lower())


class Rendering(unittest.TestCase):
    def test_build_escapes_html_and_drops_unsafe_links(self):
        out = build_pages.entry_block({"name": "M<img src=x>", "does": "<script>a</script>",
                                       "links": {"repo": "javascript:alert(1)"},
                                       "community_links": ["https://ok.example/1"]})
        self.assertNotIn("<img", out)
        self.assertNotIn("<script", out)
        self.assertNotIn("javascript:", out)
        self.assertIn("https://ok.example/1", out)


if __name__ == "__main__":
    unittest.main()
