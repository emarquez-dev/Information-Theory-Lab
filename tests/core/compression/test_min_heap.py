
import unittest
from dataclasses import dataclass

from src.information_theory_lab.core.compression.min_heap import MinHeap


@dataclass
class Node:
    frequency: int


class TestMinHeap(unittest.TestCase):

    def test_empty_heap(self):
        heap = MinHeap()

        self.assertTrue(heap.is_empty)
        self.assertEqual(len(heap), 0)

    def test_push(self):
        heap = MinHeap()

        heap.push(Node(5))
        heap.push(Node(2))
        heap.push(Node(8))

        self.assertEqual(len(heap), 3)
        self.assertEqual(heap.peek().frequency, 2)

    def test_peek(self):
        heap = MinHeap()

        heap.push(Node(5))
        heap.push(Node(2))
        heap.push(Node(8))

        minimum = heap.peek()

        self.assertEqual(minimum.frequency, 2)
        self.assertEqual(len(heap), 3)

    def test_pop(self):
        heap = MinHeap()

        heap.push(Node(5))
        heap.push(Node(2))
        heap.push(Node(8))

        minimum = heap.pop()

        self.assertEqual(minimum.frequency, 2)
        self.assertEqual(len(heap), 2)

    def test_pop_returns_nodes_in_ascending_order(self):
        frequencies = [7, 2, 9, 1, 5, 3]
        heap = MinHeap()

        for frequency in frequencies:
            heap.push(Node(frequency))

        result = []

        while not heap.is_empty:
            result.append(heap.pop().frequency)

        self.assertEqual(result, sorted(frequencies))

    def test_heapify(self):
        nodes = [
            Node(7),
            Node(2),
            Node(9),
            Node(1),
            Node(5),
            Node(3)
        ]

        heap = MinHeap(nodes)

        self.assertEqual(heap.peek().frequency, 1)

        result = []

        while not heap.is_empty:
            result.append(heap.pop().frequency)

        self.assertEqual(result, [1, 2, 3, 5, 7, 9])

    def test_heapify_does_not_modify_original_list(self):
        nodes = [Node(5), Node(2), Node(8)]
        original_frequencies = [
            node.frequency for node in nodes
        ]

        heap = MinHeap(nodes)

        self.assertEqual(
            [node.frequency for node in nodes],
            original_frequencies
        )

    def test_pop_single_element(self):
        heap = MinHeap([Node(5)])

        minimum = heap.pop()

        self.assertEqual(minimum.frequency, 5)
        self.assertTrue(heap.is_empty)

    def test_duplicate_frequencies(self):
        heap = MinHeap([
            Node(3),
            Node(1),
            Node(3),
            Node(1),
            Node(2)
        ])

        result = []

        while not heap.is_empty:
            result.append(heap.pop().frequency)

        self.assertEqual(result, [1, 1, 2, 3, 3])

    def test_pop_empty_heap(self):
        heap = MinHeap()

        with self.assertRaises(IndexError):
            heap.pop()

    def test_peek_empty_heap(self):
        heap = MinHeap()

        with self.assertRaises(IndexError):
            heap.peek()


if __name__ == "__main__":
    unittest.main()
