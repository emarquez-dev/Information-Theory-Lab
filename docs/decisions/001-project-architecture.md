# ADR 001: Project Architecture

## Status

Accepted

## Context

Information Theory Lab is a Python desktop application designed to explore Information Theory through practical algorithm implementations, text analysis, and data compression.

As the project grows, different responsibilities will emerge, including mathematical calculations, input processing, application workflows, file handling, and graphical presentation.

Keeping all these responsibilities in a single module or mixing them together would make the codebase harder to maintain, test, and extend.

A clear structure is therefore needed to separate responsibilities while keeping the architecture simple enough for the current scope of the project.

## Decision

The project will follow a layered architecture with the following main components:

- **Core:** Contains fundamental mathematical algorithms and information theory calculations. It must remain independent of the user interface and external infrastructure.
- **Analyzer:** Handles input-specific processing, such as text preprocessing, normalization, tokenization, and frequency extraction.
- **Application:** Coordinates application workflows and connects the different components.
- **Infrastructure:** Handles external resources and technical operations, such as file input/output and data persistence.
- **UI:** Contains the graphical interface and presentation logic, implemented using PySide6.

The source code will be organized as a Python package inside `src/information_theory_lab/`.

The `tests/` directory will contain automated tests, while `docs/` will store project documentation, including theoretical references and architectural decisions.

## Consequences

### Positive consequences

- Mathematical algorithms remain independent of the graphical interface.
- Individual components can be tested independently.
- New input formats and analysis capabilities can be added without redesigning the entire application.
- The application can evolve toward more advanced features, such as binary data analysis and compression.
- Responsibilities are easier to understand and maintain.

### Trade-offs

- The architecture introduces more directories and organizational structure than a simple single-module application.
- Communication between components requires clearly defined interfaces and responsibilities.
- Some additional organization is necessary even for relatively small features.

## Architectural Principle

The main principle behind this decision is separation of concerns.

The user interface should not implement mathematical algorithms directly. Instead, it communicates with the application layer, which coordinates the required operations and uses the appropriate components.

The core should remain independent of presentation and infrastructure concerns.

This structure provides a foundation for extending Information Theory Lab while keeping its mathematical engine reusable and independently testable.