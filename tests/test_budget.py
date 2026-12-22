"""The budget amount is private: nothing written to the repo or the logs may show money figures."""
import contextlib, datetime as dt, io, os, re, sys, unittest
from pathlib import Path
from unittest import mock
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "agent"))
import daily  # noqa: E402


class Budget(unittest.TestCase):
    def setUp(self):
        old = daily.BUDGET_USD, daily.BUDGET_DAYS
        daily.BUDGET_USD, daily.BUDGET_DAYS = 100.0, 10
        self.addCleanup(lambda: [setattr(daily, "BUDGET_USD", old[0]), setattr(daily, "BUDGET_DAYS", old[1])])

    def test_todays_cap_spreads_the_unspent_share_over_remaining_days(self):
        s = {"started": dt.date.today().isoformat(), "spent_share": 0.4, "pending": {"estimate_share": 0.1}}
        self.assertAlmostEqual(daily.todays_cap(s), 5.0)

    def test_a_run_after_the_budget_days_are_over_does_not_take_all_that_is_left(self):
        s = {"started": (dt.date.today() - dt.timedelta(days=40)).isoformat(), "spent_share": 0.4, "pending": None}
        self.assertAlmostEqual(daily.todays_cap(s), 10.0)

    def test_booking_stores_a_share_not_an_amount(self):
        s = {"spent_share": 0.1, "pending": None, "ledger": []}
        daily.book(s, {"batch": "b"}, 5.0)
        self.assertAlmostEqual(s["spent_share"], 0.15)
        self.assertEqual(s["ledger"], [{"batch": "b", "share": 0.05}])

    def test_status_line_has_no_money(self):
        line = daily.status_line({"spent_share": 0.25}, 2.0)
        self.assertNotIn("$", line)
        self.assertIn("25.0%", line)

    def test_a_real_run_refuses_to_start_without_a_budget(self):
        daily.BUDGET_USD = None
        argv, sys.argv = sys.argv, ["daily.py"]
        self.addCleanup(setattr, sys, "argv", argv)
        with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
            daily.main()

    def test_a_real_run_refuses_to_start_without_a_key(self):
        err = io.StringIO()
        with mock.patch.object(sys, "argv", ["daily.py"]), mock.patch.dict(os.environ), self.assertRaises(SystemExit), \
                contextlib.redirect_stderr(err):
            os.environ.pop("ANTHROPIC_API_KEY", None)
            daily.main()
        self.assertIn("set ANTHROPIC_API_KEY", err.getvalue())


class NoFigures(unittest.TestCase):
    def test_repo_does_not_state_the_amount(self):
        for f in ("agent/daily.py", ".github/workflows/daily-research.yml", "agent/state.json", "tools/summary.py", "AGENTS.md", "README.md"):
            text = (ROOT / f).read_text()
            self.assertIsNone(re.search(r"BUDGET_USD[\"':= ]+\d|_usd\b|\$\d+ (credit|budget|kept)|capped at \$", text), f)


if __name__ == "__main__":
    unittest.main()
