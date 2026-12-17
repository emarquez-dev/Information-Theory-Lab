
import unittest

from src.information_theory_lab.core.compression.huffman import (
    encode,
    pack_bits
)


class TestHuffmanEncoding(unittest.TestCase):

    # encode()

    def test_encode(self):
        data = bytes([65, 66, 65, 67])
        codes = {
            65: "0",
            66: "10",
            67: "11"
        }

        encoded = encode(data, codes)

        self.assertEqual(encoded, "010011")

    def test_encode_single_byte(self):
        data = bytes([65])
        codes = {65: "0"}

        encoded = encode(data, codes)

        self.assertEqual(encoded, "0")

    def test_encode_repeated_bytes(self):
        data = bytes([65, 65, 65])
        codes = {65: "10"}

        encoded = encode(data, codes)

        self.assertEqual(encoded, "101010")

    def test_encode_all_symbols(self):
        data = bytes([65, 66, 67])
        codes = {
            65: "0",
            66: "10",
            67: "11"
        }

        encoded = encode(data, codes)

        self.assertEqual(encoded, "01011")

    def test_encode_empty_data(self):
        data = b""
        codes = {65: "0"}

        encoded = encode(data, codes)

        self.assertEqual(encoded, "")

    # pack_bits()

    def test_pack_bits(self):
        bits = "01001100"

        packed, padding = pack_bits(bits)

        self.assertEqual(packed, bytes([76]))
        self.assertEqual(padding, 0)

    def test_pack_bits_without_padding(self):
        bits = "10101010"

        packed, padding = pack_bits(bits)

        self.assertEqual(packed, bytes([170]))
        self.assertEqual(padding, 0)

    def test_pack_bits_with_padding(self):
        bits = "101"

        packed, padding = pack_bits(bits)

        self.assertEqual(packed, bytes([160]))
        self.assertEqual(padding, 5)

    def test_pack_bits_multiple_bytes(self):
        bits = "010011001010"

        packed, padding = pack_bits(bits)

        self.assertEqual(packed, bytes([76, 160]))
        self.assertEqual(padding, 4)

    def test_pack_bits_empty(self):
        bits = ""

        packed, padding = pack_bits(bits)

        self.assertEqual(packed, b"")
        self.assertEqual(padding, 0)


if __name__ == "__main__":
    unittest.main()
