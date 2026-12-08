import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import build_pages  # noqa: E402


class Counts(unittest.TestCase):
    def test_counts_block_is_filled_and_refreshed(self):
        with tempfile.TemporaryDirectory() as d:
            old, build_pages.ROOT = build_pages.ROOT, Path(d)
            self.addCleanup(setattr, build_pages, "ROOT", old)
            readme = Path(d) / "README.md"
            readme.write_text("a\n<!-- counts -->\n<!-- /counts -->\nb\n")
            build_pages.update_readme(2, 3, 1000, 500)
            build_pages.update_readme(2, 3, 2000, 500)
            text = readme.read_text()
        self.assertIn("2,000 entries", text)
        self.assertNotIn("1,000 entries", text)
        self.assertTrue(text.endswith("<!-- /counts -->\nb\n"))


if __name__ == "__main__":
    unittest.main()
