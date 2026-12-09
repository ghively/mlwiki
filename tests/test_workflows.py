"""GitHub drops a job output that contains a secret's text, so a commit id must not be passed between jobs as it is."""
import re, unittest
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


class PythonVersion(unittest.TestCase):
    def test_dependabot_resolves_on_the_python_the_workflows_use(self):
        """Dependabot reads agent/.python-version; without it, it resolves on a Python onnxruntime has no build for."""
        pinned = (WORKFLOWS.parent.parent / "agent" / ".python-version").read_text().split()[0]
        self.assertRegex(pinned, r"^3\.\d+\.\d+$")   # Dependabot accepts only a full version that pyenv lists
        minor = pinned.rsplit(".", 1)[0]
        for name in ("ci.yml", "daily-research.yml", "build-out.yml"):
            used = set(re.findall(r'python-version: "(3\.\d+)"', (WORKFLOWS / name).read_text()))
            self.assertEqual(used, {minor}, name)
        header = (WORKFLOWS.parent.parent / "agent" / "requirements.txt").read_text()
        self.assertIn(f"--python-version {minor}", header)


if __name__ == "__main__":
    unittest.main()
