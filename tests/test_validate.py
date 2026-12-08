import copy, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import validate

OLD = {"a.json": {"categories": [{"name": "C", "entries": [{"name": "M", "does": "legacy [x](http://old.example)"}]}]}}


def changed(fn):
    new = copy.deepcopy(OLD)
    fn(new["a.json"]["categories"][0]["entries"])
    return new


def led(ok, failed):
    return [{"batch": "b", "ok": ok, "failed": failed}]


class Validate(unittest.TestCase):
    def test_clean_change_passes_and_old_content_is_not_judged(self):
        new = changed(lambda es: es[0].update(people_say="Users like it.", community_links=["https://a.example/1"]))
        self.assertEqual(validate.problems(OLD, new, led(10, 0)), [])

    def assertFlags(self, new, word, ledger=()):
        found = validate.problems(OLD, new, list(ledger))
        self.assertTrue(any(word in p for p in found), found)

    def test_removed_entry(self):
        self.assertFlags(changed(lambda es: es.clear()), "removed")

    def test_markup_in_changed_text(self):
        self.assertFlags(changed(lambda es: es[0].update(people_say="x <iframe src=y>")), "unsafe text")

    def test_unsafe_link(self):
        self.assertFlags(changed(lambda es: es[0].update(community_links=["javascript:1"])), "unsafe link")

    def test_secret_or_private_address(self):
        for s in ("key sk-ant-abc123def456ghi789", "host at 192.168.1.20"):
            self.assertFlags(changed(lambda es: es[0].update(people_say=s)), "sensitive")

    def test_too_many_new_entries(self):
        self.assertFlags(changed(lambda es: es.extend({"name": f"N{i}"} for i in range(61))), "new entries")

    def test_footprint_out_of_scope(self):
        self.assertFlags(changed(lambda es: es.append({"name": "Big", "footprint_gb": 70})), "footprint")

    def test_high_failure_rate(self):
        self.assertFlags(copy.deepcopy(OLD), "failed", led(5, 5))


if __name__ == "__main__":
    unittest.main()
