
import unittest

from src.information_theory_lab.core.compression.huffman import (
    build_huffman_tree,
    generate_codes
)


class TestHuffmanCodes(unittest.TestCase):

    def test_generate_codes(self):
        frequency_table = {
            "A": 5,
            "B": 9,
            "C": 12
        }

        root = build_huffman_tree(frequency_table)
        codes = generate_codes(root)

        self.assertEqual(len(codes), 3)
        self.assertIn("A", codes)
        self.assertIn("B", codes)
        self.assertIn("C", codes)

    def test_prefix_free_property(self):
        frequency_table = {
            "A": 5,
            "B": 9,
            "C": 12,
            "D": 13
        }

        root = build_huffman_tree(frequency_table)
        codes = generate_codes(root)

        for symbol, code in codes.items():
            for other_symbol, other_code in codes.items():
                if symbol != other_symbol:
                    self.assertFalse(other_code.startswith(code))

    def test_single_symbol_code(self):
        frequency_table = {"A": 10}

        root = build_huffman_tree(frequency_table)
        codes = generate_codes(root)

        self.assertEqual(codes, {"A": "0"})

    def test_codes_with_integer_symbols(self):
        frequency_table = {
            65: 5,
            66: 9,
            67: 12
        }

        root = build_huffman_tree(frequency_table)
        codes = generate_codes(root)

        self.assertEqual(len(codes), 3)
        self.assertIn(65, codes)
        self.assertIn(66, codes)
        self.assertIn(67, codes)

    def test_codes_are_binary(self):
        frequency_table = {
            "A": 5,
            "B": 9,
            "C": 12
        }

        root = build_huffman_tree(frequency_table)
        codes = generate_codes(root)

        for code in codes.values():
            self.assertTrue(all(bit in "01" for bit in code))


if __name__ == "__main__":
    unittest.main()
