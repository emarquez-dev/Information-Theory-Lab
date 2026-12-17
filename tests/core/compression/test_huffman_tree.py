
import unittest

from src.information_theory_lab.core.compression.huffman import (
    Node,
    build_huffman_tree
)


class TestHuffmanTree(unittest.TestCase):

    def test_build_tree(self):
        frequency_table = {
            "A": 5,
            "B": 9,
            "C": 12,
            "D": 13
        }

        root = build_huffman_tree(frequency_table)

        self.assertIsInstance(root, Node)
        self.assertIsNone(root.symbol)

    def test_root_frequency(self):
        frequency_table = {
            "A": 5,
            "B": 9,
            "C": 12,
            "D": 13
        }

        root = build_huffman_tree(frequency_table)

        self.assertEqual(root.frequency, 39)

    def test_leaf_nodes(self):
        frequency_table = {
            "A": 5,
            "B": 9,
            "C": 12
        }

        root = build_huffman_tree(frequency_table)

        def collect_leaves(node):
            if node.left is None and node.right is None:
                return [node.symbol]

            return (
                collect_leaves(node.left)
                + collect_leaves(node.right)
            )

        leaves = collect_leaves(root)

        self.assertCountEqual(leaves, ["A", "B", "C"])

    def test_internal_nodes(self):
        frequency_table = {
            "A": 5,
            "B": 9,
            "C": 12
        }

        root = build_huffman_tree(frequency_table)

        def check_internal_nodes(node):
            if node.left is None and node.right is None:
                return

            self.assertIsNone(node.symbol)
            self.assertIsNotNone(node.left)
            self.assertIsNotNone(node.right)

            check_internal_nodes(node.left)
            check_internal_nodes(node.right)

        check_internal_nodes(root)

    def test_empty_frequency_table(self):
        with self.assertRaises(ValueError):
            build_huffman_tree({})

    def test_single_symbol(self):
        frequency_table = {"A": 10}

        root = build_huffman_tree(frequency_table)

        self.assertEqual(root.symbol, "A")
        self.assertEqual(root.frequency, 10)
        self.assertIsNone(root.left)
        self.assertIsNone(root.right)

    def test_tree_with_integer_symbols(self):
        frequency_table = {
            65: 5,
            66: 9,
            67: 12
        }

        root = build_huffman_tree(frequency_table)

        self.assertEqual(root.frequency, 26)

    def test_repeated_frequencies(self):
        frequency_table = {
            "A": 5,
            "B": 5,
            "C": 5,
            "D": 5
        }

        root = build_huffman_tree(frequency_table)

        self.assertEqual(root.frequency, 20)

    def test_zero_frequency(self):
        frequency_table = {
            "A": 5,
            "B": 0
        }

        with self.assertRaises(ValueError):
            build_huffman_tree(frequency_table)

    def test_negative_frequency(self):
        frequency_table = {
            "A": 5,
            "B": -3
        }

        with self.assertRaises(ValueError):
            build_huffman_tree(frequency_table)


if __name__ == "__main__":
    unittest.main()
