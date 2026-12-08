import sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "agent"), str(ROOT / "tools"), str(ROOT)]
import build_pages, daily, links  # noqa: E402


class Categories(unittest.TestCase):
    CAT = {"F": {"Speech": {"does": "pictures", "entries": [{"name": "A", "does": "audio"}]},
                 "Vision": {"does": "audio", "entries": [{"name": "B", "does": "pictures"}]},
                 "Empty": {"does": "tables", "entries": []}}}

    def embed(self, texts):
        self.seen = getattr(self, "seen", []) + list(texts)
        axis = lambda t: [float("audio" in t), float("pictures" in t), float("tables" in t)]
        return [axis(t) for t in texts]

    def test_existing_entries_outrank_the_category_description(self):
        cands = [{"name": "N", "tag": "x", "tags": [], "card": "audio model"}]
        daily.match_categories(cands, self.CAT, self.embed)
        self.assertEqual(cands[0]["guesses"][0], "Speech")

    def test_a_category_without_entries_is_found_by_its_description(self):
        cands = [{"name": "N", "tag": "x", "tags": [], "card": "tables"}]
        daily.match_categories(cands, self.CAT, self.embed)
        self.assertEqual(cands[0]["guesses"][0], "Empty")

    def test_only_the_start_of_the_card_is_used_and_markup_is_dropped(self):
        cands = [{"name": "N", "tag": "x", "tags": [], "card": "<img src='a'> ![b](https://x/y.png) audio " + "z" * 2000 + " pictures"}]
        daily.match_categories(cands, self.CAT, self.embed)
        query = self.seen[-1]
        self.assertTrue("audio" in query and "pictures" not in query and "<img" not in query and "https" not in query)


class Lineage(unittest.TestCase):
    META = {"o/child": {"tags": ["base_model:o/base", "base_model:finetune:o/base", "license:mit"], "new_version": None},
            "o/old": {"tags": [], "new_version": "o/child"},
            "o/plain": {"tags": ["base_model:o/base"]},
            "o/bad": {"tags": ["base_model:finetune:not a repo", "base_model:exploit:o/base"], "new_version": ["x"]},
            "o/gone": {"err": 404}}

    def test_declared_relations_are_kept_and_anything_odd_is_dropped(self):
        self.assertEqual(links.relations(self.META), {"o/child": [["finetune", "o/base"]], "o/old": [["superseded_by", "o/child"]],
                                                       "o/plain": [["built_on", "o/base"]]})

    def test_repo_comes_only_from_a_model_page(self):
        self.assertEqual(links.repo({"links": {"hf": "https://huggingface.co/o/m/tree/main"}}), "o/m")
        self.assertIsNone(links.repo({"links": {"hf": "https://huggingface.co/datasets/o/d"}}))
        self.assertIsNone(links.repo({"links": {}}))

    def test_a_page_links_to_the_entry_when_the_wiki_has_it_and_to_the_hub_when_not(self):
        where = {"o/base": ("Base model", "../fam/cat.md#base-model")}
        line = build_pages.family_line({"lineage": [["finetune", "o/base"], ["merge", "o/other"]]}, where)
        self.assertIn("fine-tuned from [Base model](../fam/cat.md#base-model)", line)
        self.assertIn("merged from [o/other](https://huggingface.co/o/other)", line)
        self.assertIn("declared on Hugging Face", line)

    def test_models_built_on_an_entry_are_listed_and_capped(self):
        line = build_pages.family_line({"variants": [f"o/v{i}" for i in range(9)]}, {f"o/v{i}": (f"V{i}", f"#v{i}") for i in range(9)})
        self.assertIn("[V0](#v0)", line)
        self.assertIn("and 3 more", line)

    def test_no_relations_means_no_line(self):
        self.assertEqual(build_pages.family_line({}, {}), "")


if __name__ == "__main__":
    unittest.main()
