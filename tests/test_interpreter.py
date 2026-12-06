import unittest

from src.assembler import encode, parse
from src.interpreter import execute
from test_assembler import ROOT


def run_example(name):
    """Собирает и исполняет пример из каталога examples."""
    source = (ROOT / "examples" / f"{name}.yaml").read_text("utf8")
    return execute(b"".join(map(encode, parse(source))))


class InterpreterTests(unittest.TestCase):
    def test_array_copy(self):
        memory = run_example("copy")
        for start in [100, 110]:
            self.assertEqual([memory[start + i] for i in range(3)],
                             [8, 13, 21])

    def test_shared_memory(self):
        words = [(57, 1, 2), (13, 100, 7), (13, 101, 9)]
        memory = execute(b"".join(map(encode, words)))
        self.assertNotIn(100, memory)
        self.assertEqual(memory[101], 9)

    def test_invalid_binary(self):
        for binary in [b"!", bytes(8), bytes.fromhex("0d00000000000080")]:
            with self.subTest(binary=binary), self.assertRaises(ValueError):
                execute(binary)
