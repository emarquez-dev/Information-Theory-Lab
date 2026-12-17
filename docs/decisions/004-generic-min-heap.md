# ADR 004: Implement a Generic MinHeap

## Status

Accepted

## Context

Huffman coding requires a priority queue to efficiently retrieve the two nodes with the lowest frequencies during the construction of the Huffman tree.

Python provides the built-in `heapq` module, which offers heap-based priority queue operations.

However, implementing a heap data structure directly provides an opportunity to understand its internal mechanics and develop a reusable data structure that can be used independently of Huffman coding.

The implementation should also avoid depending on the specific `Node` class used by the Huffman algorithm, allowing the heap to work with different objects that expose the frequency attribute.

## Decision

The project will implement a custom generic **MinHeap** data structure.

The implementation will use Python's `Generic`, `TypeVar`, and `Protocol` features to define a reusable heap that operates on objects exposing a `frequency` attribute.

The MinHeap will provide the following operations:

- `push()`: Inserts an element while maintaining the heap property.
- `pop()`: Removes and returns the element with the lowest frequency.
- `peek()`: Returns the element with the lowest frequency without removing it.
- `is_empty`: Indicates whether the heap contains any elements.
- `__len__()`: Returns the number of elements.

The initial elements will be organized using a bottom-up heap construction process (`heapify`).

The implementation will be independent of the Huffman coding algorithm and will reside in the `core/compression/` package.

## Consequences

### Positive consequences

- Provides a practical implementation of a fundamental data structure.
- Allows a deeper understanding of heap properties and operations.
- Makes the priority queue reusable with different object types.
- Avoids coupling the heap implementation to Huffman-specific nodes.
- Uses Python's type system to express the requirements of the elements stored in the heap.
- Provides a foundation for other algorithms that require priority-based element retrieval.

### Trade-offs

- Requires implementing and maintaining heap operations manually.
- Introduces additional code compared with using Python's built-in `heapq` module.
- Requires dedicated tests to verify that the heap property is maintained after insertions and removals.
- The custom implementation does not automatically provide all the functionality and optimizations available in established libraries.

## Alternatives Considered

### Python's heapq

Python's built-in `heapq` module provides an efficient and well-tested implementation of a heap-based priority queue.

It was considered as an alternative because it would reduce the amount of code required and provide a standard solution for priority queue operations.

However, implementing a custom MinHeap was preferred to reinforce the understanding of data structures and provide a reusable implementation within the project's core.

## Rationale

The decision prioritizes learning, control over the underlying implementation, and reusability.

Although `heapq` would be a suitable solution for Huffman coding, implementing a generic MinHeap provides an opportunity to study heap construction, insertion, removal, and heap property maintenance in practice.

Using `Protocol`, `TypeVar`, and `Generic` also allows the data structure to remain independent of the Huffman implementation while preserving type safety.

The resulting MinHeap serves both as an educational implementation and as a reusable component of Information Theory Lab.