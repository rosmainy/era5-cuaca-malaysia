---
title: API Design Patterns
tags: [engine, patterns, api, design, architecture]
status: active
created: 2026-03-20
session: 24C
links: [retry-pattern, error-handling-patterns]
---

# API Design Patterns

## 1. Consistent Naming
Maintain a logical structure throughout the project:
- **Verbs** for actions: `download()`, `process()`, `validate()`.
- **Nouns** for data objects: `bbox`, `date`, `result`.
- **Boolean Prefixes** for status checks: `is_valid()`, `has_data()`.

## 2. Single Responsibility
Each method/class should perform ONE specific function to minimize complexity.

```python
# GOOD: Separation of concerns
def download(): ...
def parse(): ...

# BAD: Over-coupled responsibilities
def download_and_parse(): ...
```

## 3. Explicit Return Types
Use type hinting to communicate expected output formats clearly.

```python
def download(date: datetime) -> Path:      # Clear return type: Path
def get_states() -> list[str]:             # Clear return type: list of strings
```

## 4. Specific Exception Handling
Raise meaningful exceptions that indicate the exact nature of the failure.

```python
# Avoid generic Exception
raise ValueError("Invalid date format: Use YYYY-MM-DD")
```

## 5. Parameter Ordering
Define mandatory parameters first, followed by optional parameters with default values.

```python
# Recommended pattern
def download(date: datetime, output_dir: Path = DATA_DIR): ...
```

**Reference:** [[pattern-api-design-research]] (full research data)
