# ADR 005: Use Byte-Oriented Huffman Encoding

## Status

Accepted

## Context

Information Theory Lab aims to explore data compression through practical implementations of information theory algorithms.

Huffman coding is a variable-length encoding algorithm that assigns binary codes to symbols according to their frequencies.

To support general-purpose file compression in the future, the implementation should operate on binary data rather than being restricted to text characters.

The encoding process also needs to distinguish between the generation of a binary sequence and its representation as actual bytes, since Huffman codes do not necessarily produce a sequence whose length is a multiple of eight.

## Decision

The Huffman coding implementation will use a byte-oriented approach.

The encoding and decoding operations will work with Python's `bytes` type, treating each byte value (0–255) as a symbol.

The compression workflow will separate the following responsibilities:

- **Code generation:** Generate a binary code for each symbol based on its position in the Huffman tree.
- **Encoding:** Convert the input bytes into a sequence of bits using the generated codes.
- **Bit packing:** Group the resulting bits into 8-bit units and convert them into bytes.
- **Decoding:** Reconstruct the original byte sequence by traversing the Huffman tree using the encoded bits.

The bit-packing process will append zero bits when necessary to complete the final byte. The number of appended bits (padding) will be returned alongside the packed data so that the decoder can distinguish padding from actual encoded information.

The Huffman tree must also be retained during the decoding process, since it is required to interpret the encoded bit sequence.

## Consequences

### Positive consequences

- Allows the Huffman implementation to process arbitrary binary data rather than only text.
- Separates the logical encoding process from the physical representation of the compressed data.
- Provides a clear distinction between bit sequences and byte sequences.
- Makes the implementation suitable as a foundation for future file compression features.
- Allows the decoder to reconstruct the original data using the Huffman tree and padding information.

### Trade-offs

- Requires additional handling to pack bits into bytes.
- The decoder needs access to the original Huffman tree and padding information.
- The current implementation does not define a complete compressed file format.
- The Huffman tree and associated metadata must be stored or transmitted separately to support independent decoding.

## Alternatives Considered

### Character-oriented encoding

The Huffman implementation could operate directly on text characters instead of bytes.

This approach would simplify some text-based use cases, but it would restrict the implementation to character sequences and require additional considerations when handling different text encodings.

### Using a complete compression library

An existing compression library could provide ready-to-use encoding, decoding, and binary storage functionality.

However, implementing the fundamental Huffman operations directly was preferred to reinforce understanding of the algorithm and maintain control over the compression workflow.

## Rationale

The byte-oriented approach was selected to make the Huffman implementation independent of text-specific representations and provide a foundation for general binary data compression.

Separating encoding, bit packing, and decoding makes the workflow easier to understand, test, and extend.

Although the current implementation does not yet produce a standalone compressed file format, retaining the Huffman tree and padding information provides the necessary information to reconstruct the original byte sequence.

This design establishes a foundation for future improvements, including serialization of the Huffman tree, compression metadata, and file-based compression.