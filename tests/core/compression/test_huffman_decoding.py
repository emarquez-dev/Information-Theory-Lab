
import unittest

from information_theory_lab.core.information.frequency import build_frequency_table
from src.information_theory_lab.core.compression.huffman import (
    build_huffman_tree,
    generate_codes,
    encode,
    pack_bits,
    decode
)


class TestHuffmanDecoding(unittest.TestCase):

    def test_decode(self):
        data = b"ABAC"
        frequency_table = build_frequency_table(data)

        root = build_huffman_tree(frequency_table)
        codes = generate_codes(root)

        encoded = encode(data, codes)
        packed, padding = pack_bits(encoded)

        decoded = decode(packed, root, padding)

        self.assertEqual(decoded, data)

    def test_decode_without_padding(self):
        data = b"ABABABAB"
        frequency_table = build_frequency_table(data)

        root = build_huffman_tree(frequency_table)
        codes = generate_codes(root)

        encoded = encode(data, codes)
        packed, padding = pack_bits(encoded)

        self.assertEqual(padding, 0)

        decoded = decode(packed, root, padding)

        self.assertEqual(decoded, data)

    def test_decode_multiple_bytes(self):
        data = b"HELLO WORLD"
        frequency_table = build_frequency_table(data)

        root = build_huffman_tree(frequency_table)
        codes = generate_codes(root)

        encoded = encode(data, codes)
        packed, padding = pack_bits(encoded)

        decoded = decode(packed, root, padding)

        self.assertEqual(decoded, data)

    def test_decode_single_symbol(self):
        data = b"AAAAAA"
        frequency_table = build_frequency_table(data)

        root = build_huffman_tree(frequency_table)
        codes = generate_codes(root)

        encoded = encode(data, codes)
        packed, padding = pack_bits(encoded)

        decoded = decode(packed, root, padding)

        self.assertEqual(decoded, data)

    def test_decode_empty_data(self):
        root = build_huffman_tree({65: 1})

        decoded = decode(b"", root, 0)

        self.assertEqual(decoded, b"")

    def test_encode_decode_round_trip(self):
        data = b"Information Theory Lab - Huffman Compression"

        frequency_table = build_frequency_table(data)
        root = build_huffman_tree(frequency_table)
        codes = generate_codes(root)

        encoded = encode(data, codes)
        packed, padding = pack_bits(encoded)
        decoded = decode(packed, root, padding)

        self.assertEqual(decoded, data)


if __name__ == "__main__":
    unittest.main()
