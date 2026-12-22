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


class MissingSecrets(unittest.TestCase):
    """Without the secrets a scheduled run is skipped, not failed, and nothing downstream runs or opens an issue."""
    text = (WORKFLOWS / "daily-research.yml").read_text()

    def test_the_check_never_holds_a_secret_value(self):
        job = self.text.split("\n  configured:", 1)[1].split("\n  research:", 1)[0]
        self.assertIn("permissions: {}", job)
        for use in re.findall(r"\$\{\{ secrets\.[^}]*\}\}", job):
            self.assertRegex(use, r"!= '' \}\}$")

    def test_a_skipped_run_publishes_nothing(self):
        self.assertIn("needs.configured.outputs.ready == 'true' || inputs.dry_run", self.text)
        self.assertIn("needs.research.result != 'skipped'", self.text)
        self.assertIn("needs.work.result != 'skipped'", (WORKFLOWS / "build-out.yml").read_text())


class TheGateItself(unittest.TestCase):
    def test_the_publish_job_refuses_a_commit_with_older_checks(self):
        for name in ("daily-research.yml", "build-out.yml"):
            self.assertIn("""git diff --quiet "$SHA" origin/main -- tools 'agent/*.py' ||""", (WORKFLOWS / name).read_text(), name)

    def test_the_agents_changes_are_judged_as_the_agents(self):
        self.assertIn("validate.py --agent ", (WORKFLOWS.parent.parent / "tools" / "publish.sh").read_text())


class RealServer(unittest.TestCase):
    def test_ci_installs_the_mcp_version_the_server_declares(self):
        """Without it the tests fall back to a stand-in and the handshake is skipped."""
        declared = re.search(r'"(mcp==[\d.]+)"', (WORKFLOWS.parent.parent / "lookup" / "server.py").read_text())[1]
        self.assertIn(f"pip install coverage==7.10.7 {declared}\n", (WORKFLOWS / "ci.yml").read_text())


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
