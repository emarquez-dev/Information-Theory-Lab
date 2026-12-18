
import unittest

from information_theory_lab.core.information.frequency import (
    relative_frequency,
    build_frequency_table
)


class TestRelativeFrequency(unittest.TestCase):

    def test_relative_frequency(self):
        self.assertEqual(relative_frequency("a", "banana"), 0.5)

    def test_character_not_present(self):
        self.assertEqual(relative_frequency("z", "banana"), 0.0)

    def test_empty_text(self):
        with self.assertRaises(ValueError):
            relative_frequency("a", "")


class TestBuildFrequencyTable(unittest.TestCase):

    def test_build_frequency_table(self):
        self.assertEqual(
            build_frequency_table("banana"),
            {"b": 1, "a": 3, "n": 2}
        )

    def test_single_character(self):
        self.assertEqual(build_frequency_table("aaaa"), {"a": 4})

    def test_empty_text(self):
        with self.assertRaises(ValueError):
            build_frequency_table("")


if __name__ == "__main__":
    unittest.main()
