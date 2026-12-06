import unittest
from pathlib import Path

from src.assembler import parse

ROOT = Path(__file__).resolve().parents[1]
FIELDS = [(13, 283, 949), (57, 893, 795), (17, 225, 184), (32, 985, 352)]


class AssemblerTests(unittest.TestCase):
    def test_specification_fields(self):
        source = (ROOT / "examples/spec.yaml").read_text("utf8")
        self.assertEqual(parse(source), FIELDS)

    def test_invalid_operands(self):
        for row in ["[load, 0, 134217728]", "[read, -1, 0]",
                    "[sqrt, true, 0]", "[bad, 0, 0]", "[read, 0]"]:
            with self.subTest(row=row), self.assertRaises(ValueError):
                parse("- " + row)
