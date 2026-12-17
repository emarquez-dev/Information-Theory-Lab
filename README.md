# Information Theory Lab

**Information Theory Lab** is a Python-based desktop application designed to explore, analyze, and experiment with the fundamental concepts of Information Theory.

The project aims to combine mathematical foundations with practical software implementations, providing an interactive environment for understanding how information can be represented, measured, and compressed.

## Project Goals

- Implement fundamental Information Theory algorithms from scratch.
- Explore the mathematical principles behind information measurement and data compression.
- Develop a modular and maintainable software architecture.
- Provide an interactive desktop application for experimenting with theoretical concepts.

## Current Development Status

The project is currently focused on developing its core mathematical algorithms and establishing the foundations for the desktop application.

**Phase 1 – Text Analysis and Information Measurement**

Implemented core functionality:

- Character frequency analysis.
- Symbol probability calculation.
- Self-information calculation.
- Shannon entropy calculation.

**Phase 2 – Data Compression Fundamentals**

Implemented compression components:

- Generic Min-Heap data structure.
- Huffman tree construction.
- Huffman code generation.
- Byte-oriented encoding and decoding.
- Bit packing and padding management.

These components provide the foundations for lossless data compression. A complete compressed file format and integration with the graphical interface have not yet been implemented.

## Planned Features

The project is expected to evolve through several development phases:

| Phase | Description | Status |
|---|---|---|
| 1 | Text analysis and information measurement | In progress |
| 2 | Data compression fundamentals | In progress |
| 3 | Entropy coding and arithmetic coding | Planned |
| 4 | N-gram analysis and statistical language models | Planned |
| 5 | Advanced information analysis and model-based comparisons | Planned |

These phases represent the development roadmap and are not necessarily available in the current version.

## Architecture

The application is designed around four main layers:

- **UI:** Graphical interface and user interaction.
- **Application:** Coordinates application workflows and connects the interface with the core engine.
- **Core Engine:** Contains the fundamental algorithms and mathematical operations.
- **Infrastructure:** Handles external resources, file operations, and supporting services.

The architecture aims to keep the mathematical logic independent of the graphical interface and external dependencies.

## Technologies

- **Language:** Python
- **GUI Framework:** PySide6
- **Testing:** Python unittest
- **Version Control:** Git and GitHub

## Getting Started

Installation and execution instructions will be added as the initial application structure and dependencies are established.

## Testing

The project uses Python's built-in `unittest` framework to validate the correctness of its mathematical implementations and core functionality.

To run the test suite:

```bash
python -m unittest discover -s tests -v
```

## Learning Objectives

Information Theory Lab is also a learning-oriented project. Its development emphasizes understanding and implementing the underlying algorithms rather than relying exclusively on pre-built solutions.

## License

License information will be added once the project's distribution terms are defined.

---

*Information Theory Lab is an ongoing project. Features, documentation, and architecture may evolve throughout development.*