import json, re, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import build_pages  # noqa: E402


class Index(unittest.TestCase):
    def test_index_is_split_by_letter_and_links_resolve(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "research/raw").mkdir(parents=True)
            (root / "research/raw/a.json").write_text(json.dumps({"family": "F", "categories": [
                {"name": "C", "entries": [{"name": "Alpha"}, {"name": "Beta"}, {"name": "3D thing"}]}]}))
            saved = build_pages.ROOT, build_pages.RAW, build_pages.ENC
            self.addCleanup(lambda: [setattr(build_pages, n, v) for n, v in zip(("ROOT", "RAW", "ENC"), saved)])
            build_pages.ROOT, build_pages.RAW, build_pages.ENC = root, root / "research/raw", root / "encyclopedia"
            build_pages.main()
            enc = root / "encyclopedia"
            top = (enc / "INDEX.md").read_text()
            self.assertNotIn("Alpha", top)
            for page in ("index/a.md", "index/b.md", "index/other.md"):
                self.assertIn(f"({page})", top)
                for link in re.findall(r"\]\(([^)#]+)", (enc / page).read_text()):
                    self.assertTrue(((enc / page).parent / link).resolve().exists(), f"{page}: {link}")


if __name__ == "__main__":
    unittest.main()
