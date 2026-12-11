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

    def test_unknown_status_and_kind(self):
        self.assertFlags(changed(lambda es: es[0].update(status="early")), "unknown status")
        self.assertFlags(changed(lambda es: es[0].update(kind="model")), "unknown kind")
        self.assertEqual(validate.problems(OLD, changed(lambda es: es[0].update(status="stale", kind="library")), []), [])

    def test_unknown_maturity(self):
        new = copy.deepcopy(OLD)
        new["a.json"]["categories"][0]["maturity"] = "growing"
        self.assertFlags(new, "unknown maturity")

    def test_secret_or_private_address(self):
        for s in ("key sk-ant-abc123def456ghi789", "host at 192.168.1.20"):
            self.assertFlags(changed(lambda es: es[0].update(people_say=s)), "sensitive")

    def test_too_many_new_entries(self):
        self.assertFlags(changed(lambda es: es.extend({"name": f"N{i}"} for i in range(61))), "new entries")

    def test_footprint_out_of_scope(self):
        self.assertFlags(changed(lambda es: es.append({"name": "Big", "footprint_gb": 70})), "footprint")

    def test_high_failure_rate(self):
        self.assertFlags(copy.deepcopy(OLD), "failed", led(5, 5))


def recategorised(**fields):
    new = copy.deepcopy(OLD)
    new["a.json"]["categories"][0].update(fields)
    return new


class Categories(unittest.TestCase):
    """Category text comes from the same untrusted job as entries and gets the same rules."""
    def flags(self, word, **fields):
        found = validate.problems(OLD, recategorised(**fields), [])
        self.assertTrue(any(word in p for p in found), found)

    def test_clean_category_text_passes(self):
        new = recategorised(state_of_play="Two tools lead.", gap="No phone build.", uses=["Invoices"],
                            watch=["The project's issue tracker", "https://github.com/a/b"])
        self.assertEqual(validate.problems(OLD, new, []), [])

    def test_markup_and_links_in_category_text(self):
        for field in ("does", "state_of_play", "gap"):
            self.flags("unsafe text", **{field: "See [this](https://evil.example) now."})
            self.flags("unsafe text", **{field: "x <img src=y onerror=z>"})

    def test_list_items_are_checked(self):
        self.flags("unsafe text", uses=["fine", "[click](https://evil.example)"])
        self.flags("unsafe link", watch=["javascript:alert(1)"])
        self.flags("not a list", watch="https://github.com/a/b")

    def test_secrets_in_category_text(self):
        self.flags("sensitive", gap="token ghp_abcdefghijklmnopqrstuvwxyz123456")

    def test_unchanged_category_text_is_not_judged(self):
        old = recategorised(gap="legacy [x](http://old.example)")
        self.assertEqual(validate.problems(old, copy.deepcopy(old), []), [])


GOOD_STATE = {"started": "2026-12-03", "spent_share": 0.4, "ledger": [
    {"batch": "msgbatch_01abc", "submitted": "2026-12-04", "collected": "2026-12-05", "ok": 3, "failed": 0, "voices": 2,
     "new_models": 1, "share": 0.01}],
    "pending": {"id": "msgbatch_02def", "submitted": "2026-12-06", "estimate_share": 0.02,
                "jobs": {"v0001": {"type": "voice", "urls": ["https://news.ycombinator.com/item?id=1"]}}}}


class State(unittest.TestCase):
    def test_real_shape_passes(self):
        self.assertEqual(validate.state_problems(GOOD_STATE, {"batches": {"msgbatch_x": {"c1": {"id": "a/b", "urls": []}}}, "done": []}), [])
        self.assertEqual(validate.state_problems({"pending": None, "ledger": []}), [])

    def bad(self, state, word, buildout=None):
        found = validate.state_problems(state, buildout)
        self.assertTrue(any(word in p for p in found), found)

    def test_unknown_or_missing_fields(self):
        self.bad({**GOOD_STATE, "note": "hi"}, "unknown field")
        self.bad({k: v for k, v in GOOD_STATE.items() if k != "ledger"}, "no ledger")
        self.bad({**GOOD_STATE, "ledger": [{"ok": 1}]}, "missing 'batch'")
        self.bad({**GOOD_STATE, "pending": {"jobs": {}}}, "missing 'id'")

    def test_wrong_types_and_values(self):
        self.bad({**GOOD_STATE, "started": "yesterday"}, "bad 'started'")
        self.bad({**GOOD_STATE, "spent_share": "0.1"}, "bad 'spent_share'")
        self.bad({**GOOD_STATE, "spent_share": float("nan")}, "bad 'spent_share'")
        self.bad({**GOOD_STATE, "ledger": [{"batch": "b", "failed": -1}]}, "bad 'failed'")
        self.bad({**GOOD_STATE, "ledger": [{"batch": "b; rm -rf /"}]}, "bad batch id")
        self.bad([], "not an object")

    def test_secrets_and_unsafe_job_urls(self):
        self.bad({**GOOD_STATE, "ledger": [{"batch": "b", "note": "sk-ant-abcdefghijklmnop"}]}, "sensitive")
        self.bad({**GOOD_STATE, "pending": {"id": "b", "jobs": {"v1": {"urls": ["javascript:1"]}}}}, "unsafe urls")

    def test_buildout_state_shape(self):
        self.bad(GOOD_STATE, "exactly", {"batches": {}, "done": [], "extra": 1})
        self.bad(GOOD_STATE, "bad build-out batch", {"batches": {"../x": {}}, "done": []})


if __name__ == "__main__":
    unittest.main()
