import json, re, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import build_pages  # noqa: E402


class WhatsNew(unittest.TestCase):
    def test_newest_first_only_dated_entries_and_links_resolve(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "research/raw").mkdir(parents=True)
            (root / "research/raw/a.json").write_text(json.dumps({"family": "F", "categories": [{"name": "C", "entries": [
                {"name": "Original"}, {"name": "Older", "added": "2026-01-01", "does": "x"},
                {"name": "Newer", "added": "2026-02-01", "does": "reads <b>things</b>"}]}]}))
            saved = build_pages.ROOT, build_pages.RAW, build_pages.ENC
            self.addCleanup(lambda: [setattr(build_pages, n, v) for n, v in zip(("ROOT", "RAW", "ENC"), saved)])
            build_pages.ROOT, build_pages.RAW, build_pages.ENC = root, root / "research/raw", root / "encyclopedia"
            build_pages.main()
            page = (root / "encyclopedia/NEW.md").read_text()
            self.assertNotIn("Original", page)
            self.assertLess(page.index("2026-02-01"), page.index("2026-01-01"))
            self.assertNotIn("<b>", page)
            for link in re.findall(r"\]\(([^)#]+)", page):
                self.assertTrue((root / "encyclopedia" / link).exists(), link)
            self.assertIn("(NEW.md)", (root / "encyclopedia/README.md").read_text())


    def test_refusal_edited_builds_come_after_the_days_other_additions(self):
        added = [("2026-02-01", "Abliterated / uncensored builds", "f/a.md", {"name": "Aaa uncensored", "does": "x"}),
                 ("2026-02-01", "Speech to text", "f/s.md", {"name": "Zed ASR", "does": "y"})]
        page = build_pages.whats_new(added)
        self.assertLess(page.index("Zed ASR"), page.index("Aaa uncensored"))
        self.assertLess(page.index("not as a recommendation ([what these are](f/a.md))"), page.index("Aaa uncensored"))
        self.assertEqual(page.count("## 2026-02-01"), 1)


if __name__ == "__main__":
    unittest.main()
