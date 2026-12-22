"""End-to-end test of the publish step against a throwaway remote, with a stub `gh`."""
import json, os, shutil, subprocess, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent


def sh(cwd, *a, **kw):
    return subprocess.run(a, cwd=cwd, check=True, capture_output=True, text=True, **kw).stdout


class Publish(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        d = Path(t.name)
        self.remote, self.repo, self.log = d / "remote.git", d / "repo", d / "gh.log"
        sh(d, "git", "init", "-q", "--bare", "-b", "main", str(self.remote))
        sh(d, "git", "clone", "-q", str(self.remote), str(self.repo))
        for f in ("tools/publish.sh", "tools/validate.py", "tools/build_pages.py", "tools/links.py", "tools/tidy.py", "agent/safety.py", "agent/signals.py"):
            (self.repo / f).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(ROOT / f, self.repo / f)
        (self.repo / "research/raw").mkdir(parents=True)
        self.write("research/raw/a.json", {"family": "F", "categories": [{"name": "C", "entries": [{"name": "M"}]}]})
        self.write("agent/state.json", {"pending": None, "ledger": []})
        (self.repo / ".gitignore").write_text("__pycache__/\nrun.log\n")
        sh(self.repo, "python3", "tools/build_pages.py")
        for a in (("config", "user.name", "t"), ("config", "user.email", "t@example.com"), ("add", "-A"),
                  ("commit", "-qm", "init"), ("push", "-q", "origin", "HEAD:main")):
            sh(self.repo, "git", *a)
        stub = d / "bin"
        stub.mkdir()
        (stub / "gh").write_text(f'#!/bin/sh\necho "$@" >> {self.log}\n')
        (stub / "gh").chmod(0o755)
        self.env = {**os.environ, "PATH": f"{stub}:{os.environ['PATH']}"}

    def write(self, f, obj):
        p = self.repo / f
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(obj))

    def result(self, say, code=0):
        self.write("research/raw/a.json", {"family": "F", "categories": [{"name": "C", "entries": [{"name": "M", "people_say": say}]}]})
        self.write("agent/state.json", {"pending": {"id": "batch2"}, "ledger": []})
        r = subprocess.run(["bash", "tools/publish.sh"], cwd=self.repo, env=self.env, capture_output=True, text=True)
        self.assertEqual(r.returncode, code, r.stdout + r.stderr)
        return self.log.read_text() if self.log.exists() else ""

    def on_main(self, f):
        return sh(self.remote, "git", "show", f"main:{f}")

    def test_valid_content_opens_and_merges_a_pr_and_state_lands_on_main(self):
        calls = self.result("Users like it.")
        self.assertIn("batch2", self.on_main("agent/state.json"))
        self.assertNotIn("Users like it", self.on_main("research/raw/a.json"))   # content goes through the PR
        self.assertIn("pr create", calls)
        self.assertIn("pr merge", calls)

    def pr_commit(self):
        branch = [b for b in sh(self.remote, "git", "branch", "--format=%(refname:short)").split() if b.startswith("agent/")]
        return sh(self.remote, "git", "log", "-1", "--format=%B", branch[0])

    def test_content_that_merges_itself_asks_for_no_ci_run(self):
        # the pull request is merged seconds after it opens, so a run GitHub creates for it can only fail
        self.result("Users like it.")
        self.assertIn("[skip ci]", self.pr_commit())

    def test_held_content_still_gets_ci(self):
        self.result("bad <iframe src=x>", code=3)
        self.assertNotIn("[skip ci]", self.pr_commit())

    def test_invalid_content_is_held_for_a_human(self):
        calls = self.result("bad <iframe src=x>", code=3)
        self.assertIn("batch2", self.on_main("agent/state.json"))
        self.assertIn("pr create", calls)
        self.assertNotIn("pr merge", calls)

    def test_batch_with_many_failed_requests_is_held(self):
        # the ledger reaches main before validation runs, so the gate must still see this batch as new
        self.write("research/raw/a.json", {"family": "F", "categories": [{"name": "C", "entries": [{"name": "M", "people_say": "Users like it."}]}]})
        self.write("agent/state.json", {"pending": None, "ledger": [{"batch": "b9", "ok": 1, "failed": 9}]})
        r = subprocess.run(["bash", "tools/publish.sh"], cwd=self.repo, env=self.env, capture_output=True, text=True)
        self.assertEqual(r.returncode, 3, r.stdout + r.stderr)
        self.assertIn("9 of 10 requests failed", r.stdout)
        self.assertIn("b9", self.on_main("agent/state.json"))
        self.assertNotIn("pr merge", self.log.read_text())

    def test_state_that_fails_its_check_is_not_pushed(self):
        self.write("agent/state.json", {"pending": {"id": "batch2"}, "ledger": [], "injected": "<script>"})
        r = subprocess.run(["bash", "tools/publish.sh"], cwd=self.repo, env=self.env, capture_output=True, text=True)
        self.assertEqual(r.returncode, 4, r.stdout + r.stderr)
        self.assertIn("unknown field 'injected'", r.stdout)
        self.assertNotIn("batch2", self.on_main("agent/state.json"))
        self.assertFalse(self.log.exists())

    def test_state_that_forgets_what_was_spent_is_not_pushed(self):
        self.write("agent/state.json", {"pending": None, "ledger": [{"batch": "b1", "share": 0.4}], "spent_share": 0.4})
        sh(self.repo, "git", "commit", "-qam", "spent")
        sh(self.repo, "git", "push", "-q", "origin", "HEAD:main")
        self.write("agent/state.json", {"pending": None, "ledger": [], "spent_share": 0})
        r = subprocess.run(["bash", "tools/publish.sh"], cwd=self.repo, env=self.env, capture_output=True, text=True)
        self.assertEqual(r.returncode, 4, r.stdout + r.stderr)
        self.assertIn("'spent_share' went down", r.stdout)
        self.assertIn("0.4", self.on_main("agent/state.json"))

    def test_an_entry_replaced_from_another_file_is_held(self):
        # the build takes the first value it meets, so a file that sorts earlier can replace an entry without touching it
        self.write("research/raw/0.json", {"family": "F", "researched": "2026-12-22", "categories": [
            {"name": "C", "entries": [{"name": "M", "links": {"repo": "https://github.com/other/m"}}]}]})
        r = subprocess.run(["bash", "tools/publish.sh"], cwd=self.repo, env=self.env, capture_output=True, text=True)
        self.assertEqual(r.returncode, 3, r.stdout + r.stderr)
        self.assertIn("the agent changed 'links' of 'M'", r.stdout)
        self.assertNotIn("pr merge", self.log.read_text())

    def test_held_run_saves_state_and_publishes_no_content(self):
        self.env["HOLD"] = "true"
        calls = self.result("Users like it.")
        self.assertIn("batch2", self.on_main("agent/state.json"))
        self.assertNotIn("Users like it", self.on_main("research/raw/a.json"))
        self.assertEqual(calls, "")
        self.assertEqual(sh(self.remote, "git", "branch", "--format=%(refname:short)").split(), ["main"])

    def test_batch_id_survives_main_moving_during_the_run(self):
        other = self.repo.parent / "other"
        sh(self.repo.parent, "git", "clone", "-q", str(self.remote), str(other))
        (other / "note.txt").write_text("x")
        for a in (("add", "-A"), ("-c", "user.name=o", "-c", "user.email=o@example.com", "commit", "-qm", "other"), ("push", "-q")):
            sh(other, "git", *a)
        self.result("Users like it.")
        self.assertIn("batch2", self.on_main("agent/state.json"))
        self.assertEqual(self.on_main("note.txt"), "x")


if __name__ == "__main__":
    unittest.main()
