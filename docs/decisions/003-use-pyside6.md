# ADR 003: Use PySide6 for the Graphical User Interface

## Status

Accepted

## Context

Information Theory Lab is intended to be a desktop application that allows users to interact with information theory algorithms through a graphical interface.

The application needs a GUI framework that supports desktop development, provides reusable interface components, and allows the interface to communicate with the application's underlying logic.

The framework should also support the development of a modular interface that can evolve as new analysis and compression features are introduced.

## Decision

The project will use **PySide6** as its graphical user interface framework.

PySide6 provides Python bindings for Qt, a cross-platform framework for developing desktop applications.

The graphical interface will be implemented within the `ui/` package and will communicate with the application layer rather than implementing mathematical calculations directly.

## Consequences

### Positive consequences

- Provides tools for building native desktop application interfaces.
- Supports Windows, Linux, and macOS.
- Offers a wide range of interface components and layouts.
- Allows the interface to be organized into reusable components.
- Integrates directly with Python application logic.
- Provides flexibility for developing more advanced interfaces as the project grows.

### Trade-offs

- Introduces an external dependency.
- Requires familiarity with Qt concepts, including widgets, layouts, signals, and slots.
- Desktop interface development involves additional complexity compared with a simple command-line application.
- Packaging and distributing the application requires additional configuration.

## Alternatives Considered

### Tkinter

Tkinter is included with standard Python distributions and provides basic functionality for building graphical interfaces.

It was considered as a simpler alternative, but PySide6 offers a broader set of components and greater flexibility for developing a more extensive desktop application.

### CustomTkinter

CustomTkinter provides a modern appearance while retaining an interface based on Tkinter.

However, PySide6 was selected because of its broader Qt ecosystem and its flexibility for building more complex desktop interfaces.

## Rationale

PySide6 was selected to provide a flexible foundation for the graphical interface while keeping presentation concerns separate from the mathematical engine and application logic.

Its cross-platform capabilities and extensive widget system make it suitable for the planned evolution of Information Theory Lab.