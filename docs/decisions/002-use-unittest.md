# ADR 002: Use unittest for Automated Testing

## Status

Accepted

## Context

Information Theory Lab requires automated tests to verify the correctness of its mathematical algorithms and application workflows.

Python provides several testing frameworks, including `unittest` and third-party alternatives such as `pytest`.

Since the project is implemented in Python, a testing solution is needed that integrates well with the language and supports the development of reliable, maintainable tests.

## Decision

The project will use Python's built-in `unittest` framework for automated testing.

Tests will be organized within the `tests/` directory and will cover the different components of the application.

The standard test discovery mechanism will be used to execute the test suite:

```bash
python -m unittest discover -s tests -v
```

## Consequences

### Positive consequences

- No additional testing dependency is required.
- The framework is included in Python's standard library.
- Tests can be executed using the standard Python interpreter.
- It provides the essential functionality needed to test the project's algorithms and application logic.
- It encourages familiarity with Python's built-in testing tools.

### Trade-offs

- Test cases require more explicit setup and structure compared with some third-party alternatives.
- Certain advanced testing features may require additional code or external libraries.

## Alternatives Considered

### pytest

`pytest` is a popular third-party testing framework that offers concise test syntax, powerful fixtures, and an extensive plugin ecosystem.

However, the project does not currently require these additional capabilities.

Using `unittest` avoids introducing an external dependency while providing sufficient functionality for the current testing needs.

## Rationale

The decision prioritizes simplicity, minimal dependencies, and integration with Python's standard library.

If the project's testing requirements become more complex in the future, alternative frameworks can be evaluated.