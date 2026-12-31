import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ProgramTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "orders"
        shutil.copytree(ROOT / "assets/program", self.path)

    def check(self, error=None):
        result = subprocess.run(
            [sys.executable, ROOT / "scripts/check_program.py", self.path],
            capture_output=True, text=True)
        self.assertEqual(result.returncode, int(error is not None), result.stderr)
        if error:
            self.assertIn(error, result.stderr)

    def test_example(self):
        self.check()

    def test_defects(self):
        path = self.path / "slices.md"
        source = path.read_text()
        for old, new, error in [
            ("R1 | -", "- | -", "R1"),
            ("R1 | -", "R1 | S2", "cycle"),
            ("R2 | S1", "R2 | S9", "S9"),
            ("| S2 |", "| S1 |", "duplicate S1"),
            ("| Outcome |", "| Result |", "header"),
            ("Receive CSV", " ", "S2"),
            ("Receive CSV", "-", "S2"),
            ("R2 | S1", "R9 | S1", "R9"),
            ("| R4 | deferred", "| R1 | deferred", "R1"),
        ]:
            with self.subTest(error=error):
                self.assertIn(old, source)
                path.write_text(source.replace(old, new, 1))
                self.check(error)
