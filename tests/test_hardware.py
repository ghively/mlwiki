import json, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "agent"), str(ROOT / "tools")]
import build_pages, daily, safety, validate  # noqa: E402


class Hardware(unittest.TestCase):
    def test_free_text_becomes_fixed_labels(self):
        self.assertEqual(safety.runtimes(["NVIDIA GPU (CUDA)", "CPU via ONNX Runtime"]), ["nvidia", "cpu"])
        self.assertEqual(safety.runtimes(["Apple Silicon (MPS, MLX)", "NVIDIA RTX 4090 (24 GB)", "cpu"]), ["apple", "nvidia", "cpu"])

    def test_things_that_are_not_hardware_or_name_no_vendor_are_dropped(self):
        self.assertEqual(safety.runtimes(["llama.cpp", "Python 3.10+", "consumer GPU", "input pipeline"]), [])

    def test_agent_may_only_answer_with_fixed_labels(self):
        items = daily.new_schema(["C"])["properties"]["entry"]["properties"]["runs_on"]["items"]
        self.assertEqual(sorted(items["enum"]), sorted(safety.RUNTIMES))

    def test_gate_rejects_a_free_text_label(self):
        old = {"a.json": {"categories": []}}
        new = {"a.json": {"categories": [{"name": "C", "entries": [{"name": "M", "runs_on": ["CPU via ONNX"]}]}]}}
        self.assertTrue(any("hardware label" in p for p in validate.problems(old, new, [])))

    def test_every_stored_label_is_a_fixed_one(self):
        for f in (ROOT / "research" / "raw").glob("*.json"):
            for c in json.loads(f.read_text()).get("categories", []):
                for e in c.get("entries", []):
                    self.assertLessEqual(set(e.get("runs_on") or []), set(safety.RUNTIMES), f"{f.name}: {e.get('name')}")


class Estimates(unittest.TestCase):
    def test_memory_is_shown_as_an_estimate(self):
        self.assertIn("about 1.6 GB of memory (estimate)", build_pages.entry_block({"name": "M", "footprint_gb": 1.6}))


if __name__ == "__main__":
    unittest.main()
