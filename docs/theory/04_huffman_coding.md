# Huffman Coding

## 1. Introduction

Huffman coding is a lossless data compression algorithm that assigns variable-length binary codes to symbols based on their frequencies of occurrence.

The central idea is to represent frequently occurring symbols with shorter codes and less frequent symbols with longer codes.

This reduces the average number of bits required to represent a sequence of symbols.

Huffman coding is a **prefix-free encoding algorithm**, meaning that no symbol's code is a prefix of another symbol's code. This property allows encoded data to be decoded unambiguously without requiring separators between codes.

## 2. Variable-Length Encoding

In a fixed-length encoding scheme, every symbol is represented using the same number of bits.

For example, if an alphabet contains four symbols, each symbol can be represented using two bits:

| Symbol | Code |
|---|---|
| A | 00 |
| B | 01 |
| C | 10 |
| D | 11 |

However, not every symbol necessarily occurs with the same frequency.

If some symbols appear much more frequently than others, assigning shorter codes to those symbols can reduce the total encoded size.

Consider the following frequency distribution:

| Symbol | Frequency |
|---|---:|
| A | 8 |
| B | 4 |
| C | 2 |
| D | 1 |

A variable-length encoding can assign shorter codes to A and B, while using longer codes for C and D.

The challenge is to construct such codes while ensuring that the encoded sequence can still be decoded unambiguously.

## 3. Prefix-Free Codes

A binary code is prefix-free if no codeword is the prefix of another codeword.

For example, consider this encoding:

| Symbol | Code |
|---|---|
| A | 0 |
| B | 10 |
| C | 110 |
| D | 111 |

This encoding is prefix-free because none of the codewords is the beginning of another codeword.

In contrast, consider:

| Symbol | Code |
|---|---|
| A | 0 |
| B | 01 |
| C | 10 |

This encoding is not prefix-free because the codeword for A (`0`) is a prefix of the codeword for B (`01`).

Prefix-free codes solve this problem by allowing the decoder to identify the end of each codeword as soon as it is reached.

A binary tree provides a natural representation of prefix-free codes: each symbol is stored in a leaf, and its codeword corresponds to the path from the root to that leaf.

## 4. Huffman Coding Algorithm

Huffman coding constructs an optimal prefix-free binary code for a given set of symbol frequencies.

The algorithm builds a binary tree by repeatedly combining the two nodes with the lowest frequencies.

### 4.1 Initial Nodes

First, create one leaf node for each symbol.

Each node stores:
- The symbol.
- Its frequency.
- References to its left and right children, which are initially empty for leaf nodes.

Consider the following frequency table:

| Symbol | Frequency |
|---|---:|
| A | 8 |
| B | 4 |
| C | 2 |
| D | 1 |

Initially, each symbol represents an independent leaf node.

### 4.2 Repeatedly Combine the Two Lowest Frequencies

At each iteration:

1. Select the two nodes with the lowest frequencies.
2. Create a new parent node.
3. Set its frequency to the sum of the two selected frequencies.
4. Connect the selected nodes as its children.
5. Insert the new node back into the collection.

Repeat this process until only one node remains.

That final node becomes the root of the Huffman tree.

### 4.3 Example

Using the frequency distribution:

| Symbol | Frequency |
|---|---:|
| A | 8 |
| B | 4 |
| C | 2 |
| D | 1 |

The algorithm proceeds as follows:

**Iteration 1**

Combine D (1) and C (2):

$$
1 + 2 = 3
$$

The new node has frequency 3.

The remaining nodes are:

$$
\{A:8,\ B:4,\ DC:3\}
$$

**Iteration 2**

Combine DC (3) and B (4):

$$
3 + 4 = 7
$$

The remaining nodes are:

$$
\{A:8,\ BDC:7\}
$$

**Iteration 3**

Combine BDC (7) and A (8):

$$
7 + 8 = 15
$$

Only one node remains, so the tree is complete.

### 4.4 Constructing the Binary Codes

Once the tree has been constructed, assign a binary value to each edge:

- Left edges represent `0`.
- Right edges represent `1`.

The codeword of a symbol is obtained by following the path from the root to its leaf and recording the edge values.

For the construction above, the resulting codes are:

| Symbol | Code | Frequency |
|---|---|---:|
| A | 1 | 8 |
| B | 01 | 4 |
| C | 001 | 2 |
| D | 000 | 1 |

The codes are prefix-free because every symbol is represented by a leaf in the tree.

The specific codes may differ if left and right branches are swapped, or if there are ties between frequencies. However, the resulting code lengths and compression cost remain optimal.

## 5. Measuring Compression Efficiency

The total number of bits required to encode a sequence can be calculated by multiplying each symbol's frequency by the length of its codeword and summing the results.

For the example:

| Symbol | Frequency | Code length | Total bits |
|---|---:|---:|---:|
| A | 8 | 1 | 8 |
| B | 4 | 2 | 8 |
| C | 2 | 3 | 6 |
| D | 1 | 3 | 3 |
| **Total** | **15** | | **25** |

Therefore, encoding the entire sequence requires:

$$
L = \sum_{x \in \mathcal{X}} n(x)l(x)
$$

Where:
- \(n(x)\) is the frequency of symbol \(x\).
- \(l(x)\) is the length of its codeword.

The average number of bits per symbol is:

$$
\bar{L} = \frac{L}{N}
$$

For this example:

$$
\bar{L} = \frac{25}{15} \approx 1.667
$$

The average encoded length is approximately 1.667 bits per symbol.

For comparison, a fixed-length encoding of four symbols requires two bits per symbol, resulting in:

$$
15 \times 2 = 30 \text{ bits}
$$

Huffman coding therefore reduces the encoded size from 30 bits to 25 bits in this example, excluding the overhead required to store or transmit the coding tree.

## 6. Relationship Between Huffman Coding and Shannon Entropy

Shannon entropy measures the theoretical uncertainty of a probability distribution:

$$
H(X) = -\sum_{x \in \mathcal{X}} P(x)\log_2(P(x))
$$

It also provides a lower bound on the average code length achievable by an ideal lossless encoding under the corresponding source model.

For a binary prefix-free code, the average code length is bounded by:

$$
H(X) \leq \bar{L}
$$

Huffman coding produces an optimal prefix-free binary code for a given set of symbol frequencies, minimizing the average code length among such codes.

However, the average code length is not necessarily equal to Shannon entropy. It is generally greater than or equal to entropy.

This distinction is important:

- **Shannon entropy:** theoretical lower bound on average information per symbol.
- **Huffman coding:** a practical algorithm that constructs an optimal prefix-free binary code for the given symbol distribution.

## 7. Implementation in Information Theory Lab

The Huffman implementation is located in the project's core compression module:

- `core/compression/huffman.py`
- `core/compression/min_heap.py`

The implementation separates tree construction, code generation, bit encoding, and binary packing into individual functions.

### 7.1 Node Representation

The `Node` class represents the elements of the Huffman tree.

Each node contains:

- `symbol`: the symbol represented by the node. Internal nodes use `None`.
- `frequency`: the sum of the frequencies represented by the node.
- `left`: reference to the left child.
- `right`: reference to the right child.

Leaf nodes represent individual symbols, while internal nodes combine the frequencies of their children.

This representation allows the same structure to be used throughout the tree construction and decoding processes.

### 7.2 Priority Queue and MinHeap

The construction algorithm needs to repeatedly retrieve the two nodes with the lowest frequencies.

For this purpose, the project implements a generic `MinHeap` data structure in `min_heap.py`.

The heap provides the following operations:

| Operation | Purpose |
|---|---|
| `push(node)` | Inserts a node while preserving the heap property. |
| `pop()` | Removes and returns the node with the lowest frequency. |
| `peek()` | Returns the node with the lowest frequency without removing it. |
| `is_empty` | Indicates whether the heap is empty. |

The heap uses the node's `frequency` attribute to maintain its ordering.

A `FrequencyNode` protocol defines the required interface for objects stored in the heap. This allows `MinHeap` to work with different node types, provided they expose a frequency attribute.

### 7.3 Building the Huffman Tree

The function `build_huffman_tree(frequency_table)` receives a frequency table and constructs the Huffman tree.

The process is divided into two stages:

1. Create one leaf node for each symbol and initialize a `MinHeap` with those nodes.
2. Delegate the recursive construction to `_build_tree(heap)`.

The recursive function follows the Huffman algorithm:

1. If only one node remains, return it as the root.
2. Remove the two nodes with the lowest frequencies using `pop()`.
3. Create a parent node whose frequency is the sum of both children.
4. Insert the parent node using `push()`.
5. Repeat recursively.

The resulting tree contains all symbols from the original frequency table.

The function also validates its input, raising a `ValueError` if the frequency table is empty or contains non-positive frequencies.

### 7.4 Generating the Binary Codes

The function `generate_codes(root)` traverses the completed tree recursively.

It maintains a string representing the current path:

- Traversing left appends `0`.
- Traversing right appends `1`.

When a leaf is reached, its accumulated path is stored as the code for that symbol.

The function returns a dictionary mapping each symbol to its binary code.

A special case occurs when the tree contains only one symbol. Since the root is also a leaf, its code would otherwise be an empty string. The implementation assigns the code `0` in this situation.

### 7.5 Encoding and Packing Bits

The encoding process is divided into two functions.

**`encode(data, codes)`**

Receives a byte sequence and a dictionary mapping integer byte values to binary strings.

It iterates through the input bytes, retrieves each corresponding code, and concatenates the codes into a single binary string.

**`pack_bits(bits)`**

Converts the resulting binary string into a sequence of actual bytes.

Since the binary string may not have a length divisible by eight, the function calculates the required padding:

$$
p = (8 - (L \bmod 8)) \bmod 8
$$

Where:
- \(L\) is the original number of encoded bits.
- \(p\) is the number of padding bits.

The function appends the required number of zero bits, divides the string into groups of eight, and converts each group into an integer between 0 and 255.

It returns a tuple containing:

- The packed binary data as `bytes`.
- The number of padding bits added.

Keeping the padding value is essential because the decoder must distinguish actual encoded bits from the additional zeros.

### 7.6 Decoding

The function `decode(encoded_data, root, padding)` reconstructs the original byte sequence using the packed data and the Huffman tree.

The process consists of the following steps:

1. Convert each byte into its eight-bit binary representation using `format(byte, "08b")`.
2. Concatenate the resulting bit strings.
3. Remove the padding bits using the provided padding value.
4. Traverse the Huffman tree according to each bit:
   - `0` moves to the left child.
   - `1` moves to the right child.
5. Whenever a leaf is reached, append its symbol to the decoded output and return to the root.
6. Return the reconstructed data as `bytes`.

The implementation also handles the single-symbol case separately, since its Huffman tree contains only one node and has no children.

If the encoded sequence ends before reaching a leaf, the function raises a `ValueError` because the encoded data is incomplete.

### 7.7 Overall Compression Workflow

The implemented functions can be combined into the following workflow:

1. Build a frequency table from the input byte sequence.
2. Construct the Huffman tree using `build_huffman_tree()`.
3. Generate the symbol-to-code mapping using `generate_codes()`.
4. Encode the original data using `encode()`.
5. Pack the encoded bits using `pack_bits()`.
6. Store or transmit the packed bytes together with the information required for decoding.

To reverse the process, the decoder needs the Huffman tree (or an equivalent representation of the code table) and the padding value.

**Implementation note:** The current implementation provides the individual building blocks for Huffman compression and decompression. It operates on byte sequences and does not yet define a complete file format for storing the tree, padding metadata, and compressed payload together.

## 8. Summary

Huffman coding is a lossless compression algorithm that constructs variable-length, prefix-free binary codes based on symbol frequencies.

By assigning shorter codes to frequent symbols and longer codes to rare symbols, it minimizes the average code length among binary prefix-free codes for a given frequency distribution.

Its construction relies on a greedy strategy: repeatedly combining the two nodes with the lowest frequencies until a single binary tree remains.

In Information Theory Lab, the algorithm is implemented through a collection of reusable components: a generic minimum heap, a binary tree representation, recursive code generation, bit encoding, binary packing, and decoding.

Together with frequency analysis and Shannon entropy, Huffman coding establishes an important foundation for understanding and implementing data compression.