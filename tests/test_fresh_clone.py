import re, unittest
from pathlib import Path

LOOKUP = Path(__file__).resolve().parent.parent / "lookup"


def declared(name):
    head = re.search(r"(?ms)^# /// script$(.*?)^# ///$", (LOOKUP / name).read_text())
    return re.search(r"dependencies = (\[.*\])", head.group(1)).group(1) if head else None


class FreshClone(unittest.TestCase):
    def test_the_documented_commands_bring_their_own_packages(self):
        self.assertIsNotNone(declared("server.py"))
        self.assertEqual(declared("index.py"), declared("server.py"))


if __name__ == "__main__":
    unittest.main()
