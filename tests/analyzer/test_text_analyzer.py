
import unittest
from math import log2

from src.information_theory_lab.application.text_analyzer import analyze_text


class TestAnalyzeText(unittest.TestCase):

    def test_analyze_text(self):
        result = analyze_text("aab")

        self.assertAlmostEqual(result.entropy, -(2/3 * log2(2/3) + 1/3 * log2(1/3)))
        self.assertEqual(result.alphabet_size, 2)
        self.assertEqual(result.total_characters, 3)

        self.assertEqual(len(result.frequencies), 2)

        self.assertEqual(result.frequencies[0].character, "a")
        self.assertEqual(result.frequencies[0].count, 2)
        self.assertAlmostEqual(result.frequencies[0].relative_frequency, 2/3)

        self.assertEqual(result.frequencies[1].character, "b")
        self.assertEqual(result.frequencies[1].count, 1)
        self.assertAlmostEqual(result.frequencies[1].relative_frequency, 1/3)

    def test_single_character_text(self):
        result = analyze_text("aaaa")

        self.assertEqual(result.entropy, 0.0)
        self.assertEqual(result.alphabet_size, 1)
        self.assertEqual(result.total_characters, 4)

        self.assertEqual(len(result.frequencies), 1)
        self.assertEqual(result.frequencies[0].character, "a")
        self.assertEqual(result.frequencies[0].count, 4)
        self.assertEqual(result.frequencies[0].relative_frequency, 1.0)

    def test_empty_text(self):
        with self.assertRaises(ValueError):
            analyze_text("")


if __name__ == "__main__":
    unittest.main()
