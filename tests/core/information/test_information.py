
import unittest
from math import isclose, log2

from information_theory_lab.core.information.information import (
    self_information,
    shannon_entropy
)


class TestSelfInformation(unittest.TestCase):

    def test_self_information(self):
        self.assertAlmostEqual(
            self_information("a", "banana"),
            1.0
        )

    def test_character_not_present(self):
        with self.assertRaises(ValueError):
            self_information("z", "banana")

    def test_empty_text(self):
        with self.assertRaises(ValueError):
            self_information("a", "")


class TestShannonEntropy(unittest.TestCase):

    def test_zero_entropy(self):
        self.assertEqual(shannon_entropy("aaaa"), 0.0)

    def test_binary_entropy(self):
        self.assertEqual(shannon_entropy("abab"), 1.0)

    def test_uniform_entropy(self):
        self.assertEqual(shannon_entropy("abcd"), 2.0)

    def test_non_uniform_entropy(self):
        expected = (3/6 * -log2(3/6) + 2/6 * -log2(2/6) + 1/6 * -log2(1/6))
        self.assertTrue(isclose(shannon_entropy("aaabbc"), expected))

    def test_empty_text(self):
        with self.assertRaises(ValueError):
            shannon_entropy("")


if __name__ == "__main__":
    unittest.main()
