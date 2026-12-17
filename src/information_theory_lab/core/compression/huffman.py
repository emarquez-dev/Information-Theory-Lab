
from __future__ import annotations

from src.information_theory_lab.core.compression.min_heap import MinHeap


class Node:

    def __init__(
        self,
        symbol: str | int | None,
        frequency: int,
        left: Node | None = None,
        right: Node | None = None
    ):
        self.symbol = symbol
        self.frequency = frequency
        self.left = left
        self.right = right


def build_huffman_tree(
    frequency_table: dict[str | int, int]
) -> Node:

    if not frequency_table:
        raise ValueError("Frequency table cannot be empty")

    if any(frequency <= 0 for frequency in frequency_table.values()):
        raise ValueError("Frequencies must be positive")

    nodes = [
        Node(symbol, frequency)
        for symbol, frequency in frequency_table.items()
    ]

    heap = MinHeap[Node](nodes)

    return _build_tree(heap)


def _build_tree(heap: MinHeap[Node]) -> Node:

    if len(heap) == 1:
        return heap.pop()

    left = heap.pop()
    right = heap.pop()

    parent = Node(
        symbol=None,
        frequency=left.frequency + right.frequency,
        left=left,
        right=right
    )

    heap.push(parent)

    return _build_tree(heap)


def generate_codes(root: Node) -> dict[str | int, str]:
    codes = {}

    def traverse(node: Node, current_code: str) -> None:
        # Check if the node is a leaf
        if node.left is None and node.right is None:
            codes[node.symbol] = current_code or "0"
            return

        # Traverse left
        if node.left is not None:
            traverse(node.left, current_code + "0")

        # Traverse right
        if node.right is not None:
            traverse(node.right, current_code + "1")

    traverse(root, "")

    return codes


def encode(data: bytes, codes: dict[int, str]) -> str:
    encoded = []

    for byte in data:
        encoded.append(codes[byte])

    return "".join(encoded)


def pack_bits(bits: str) -> tuple[bytes, int]:
    
    if any(bit not in "01" for bit in bits):
        raise ValueError("Bits must contain only 0 and 1")

    padding = (8 - len(bits) % 8) % 8

    bits += "0" * padding

    byte_values = []

    for i in range(0, len(bits), 8):
        byte_group = bits[i:i + 8]
        byte_value = int(byte_group, 2)
        byte_values.append(byte_value)

    return bytes(byte_values), padding


def decode(encoded_data: bytes, root: Node, padding: int) -> bytes:
    bits = "".join(format(byte, "08b") for byte in encoded_data)

    if (not 0 <= padding <= 7) or (padding > 0 and not encoded_data):
        raise ValueError("Invalid padding")

    if padding > 0:
        bits = bits[:-padding]

    decoded_data = bytearray()

    # Handle the single-symbol case
    if root.left is None and root.right is None:
         
        if "1" in bits:
            raise ValueError("Invalid encoded data")

        valid_bits = len(bits)

        for _ in range(valid_bits):
            decoded_data.append(root.symbol)

        return bytes(decoded_data)

    current_node = root

    for bit in bits:
        if bit == "0":
            current_node = current_node.left
        else:
            current_node = current_node.right
        
        # Check if we reached a leaf
        if current_node.left is None and current_node.right is None:
            decoded_data.append(current_node.symbol)
            current_node = root

    if current_node != root:
        raise ValueError("Incomplete encoded data")

    return bytes(decoded_data)
