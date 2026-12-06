import math
import unittest

from test_interpreter import run_example


class RootTests(unittest.TestCase):
    def test_fractional_result(self):
        memory = run_example("root")
        self.assertEqual(memory[100], 2)
        self.assertAlmostEqual(memory[101], math.sqrt(2))
