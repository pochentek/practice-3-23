import unittest
from pathlib import Path

from src.assembler import encode, parse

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

    def test_specification_bytes(self):
        expected = bytes.fromhex(
            "CD 46 00 00 D4 0E 00 00  79 DF 00 00 6C 0C 00 00 "
            "51 38 00 00 E0 02 00 00  60 F6 00 00 80 05 00 00"
        )
        self.assertEqual(b"".join(map(encode, FIELDS)), expected)
