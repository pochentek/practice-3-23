import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from test_assembler import ROOT


class VectorTests(unittest.TestCase):
    def test_three_cli_programs(self):
        for number in range(1, 4):
            with (self.subTest(number=number),
                  tempfile.TemporaryDirectory() as d):
                folder = Path(d)
                source = ROOT / "examples" / f"vector{number}.yaml"
                binary = folder / "vector.bin"
                dump = folder / "dump.json"
                subprocess.run([sys.executable, ROOT / "src/assembler.py",
                                source, binary], check=True,
                               capture_output=True)
                subprocess.run([sys.executable, ROOT / "src/interpreter.py",
                                binary, dump, "100", "104"], check=True)
                actual = json.loads(dump.read_text("utf8"))
                expected = json.loads(source.with_suffix(".json").read_text())
                self.assertEqual(actual.keys(), expected.keys())
                for key in expected:
                    self.assertAlmostEqual(actual[key], expected[key])
