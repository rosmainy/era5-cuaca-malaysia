---
name: falaktech-python-patterns
description: Standardized Python coding patterns and error-handling strategies for FalakTech OS.
---

You MUST follow these Python implementation patterns:

## 1. General Principles
- **DRY (Don't Repeat Yourself):** Extract shared logic (e.g., color mapping, visual logic) to common processors in `src/processing/`.
- **Statics:** Mark methods as `@staticmethod` if they do not access `self`.
- **Type Hints:** Use modern type hints and Google-style docstrings for all functions.
- **Imports:** Verify imports work in both Windows and WSL environments before finalizing.

## 2. Error Handling & Robustness
- **Variable Initialization:** ALWAYS initialize variables before conditional blocks to avoid `UnboundLocalError` (Lesson #137).
- **Vault Operations:** Always wrap vault file operations in try-except blocks (`PermissionError`, `FileNotFoundError`) to handle locked files on Windows (Lesson #201).
- **Environment Detection:** Detect dev/prod environment to adjust logging noise and output format.
- **Portability:** Use `pathlib.Path.cwd()` or relative paths for all file operations (Lesson #206).

## 3. Logging & Debugging
- **Logging vs Print:** ALWAYS use the `logging` module. Use structured JSON logging for production observability.
- **Traceability:** Include trace/context IDs for request correlation in complex processing pipelines.
- **Clean Code:** Use or remove all declared variables. Wrap debugging variables in `logger.debug()` if needed.
