import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lookup"))
import evaluate  # noqa: E402


class Gate(unittest.TestCase):
    def test_passes_at_the_floor(self):
        self.assertEqual(evaluate.shortfalls(evaluate.FLOOR), [])

    def test_names_the_measure_that_regressed(self):
        low = (evaluate.FLOOR[0] - 0.01, evaluate.FLOOR[1], evaluate.FLOOR[2])
        found = evaluate.shortfalls(low)
        self.assertEqual(len(found), 1)
        self.assertIn("first result", found[0])


if __name__ == "__main__":
    unittest.main()
