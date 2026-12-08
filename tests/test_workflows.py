"""GitHub drops a job output that contains a secret's text, so a commit id must not be passed between jobs as it is."""
import unittest
from pathlib import Path

WORKFLOWS = Path(__file__).resolve().parent.parent / ".github" / "workflows"


class HandOver(unittest.TestCase):
    def test_the_commit_id_is_encoded_and_a_lost_one_fails_loudly(self):
        for name in ("daily-research.yml", "build-out.yml"):
            text = (WORKFLOWS / name).read_text()
            self.assertIn("git rev-parse HEAD | sed 's/./&./g'", text, name)
            self.assertIn("ref: ${{ steps.base.outputs.sha }}", text, name)
            self.assertNotIn("needs.research.outputs.sha != ''", text, name)
            self.assertNotIn("needs.work.outputs.sha != ''", text, name)
            self.assertIn("exit 1", text, name)


if __name__ == "__main__":
    unittest.main()
