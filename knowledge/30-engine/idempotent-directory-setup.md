---
tags: [sop, pattern, production, 30-engine]
created: 2026-03-28
status: active
lesson: [#42]
---

# Idempotent Directory Setup

## Context
When an application or script requires specific folder structures to be present before execution (e.g., `logs/`, `data/`, `output/`).

## Problem
Hardcoding directory creation or failing when a directory already exists creates fragile scripts. Manual directory creation is error-prone and not scalable for CI/CD or new environment deployments.

## Solution
Use `pathlib.Path.mkdir` with `parents=True` and `exist_ok=True` to ensure the directory exists without raising an error if it's already there. This should be handled at the module level (e.g., in a `constants.py` or `__init__.py`).

```python
from pathlib import Path

# Define base paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
LOGS_DIR = BASE_DIR / "logs"

# Ensure directories exist (Idempotent)
DATA_DIR.mkdir(parents=True, exist_ok=True)
LOGS_DIR.mkdir(parents=True, exist_ok=True)

# Usage
log_file = LOGS_DIR / "app.log"
```

## Benefits
- **Idempotency**: Running the script multiple times produces the same result without errors.
- **Portability**: Automatically sets up the environment on any machine.
- **Automation-Ready**: Ideal for headless environments and automated agents.

## Anti-patterns
- **Manual setup instructions**: Requiring the user to `mkdir` manually before running.
- **Not checking existence**: Using `os.mkdir()` without checking `os.path.exists()`.
- **Hardcoded Absolute Paths**: Failing when the project is moved to a different directory.

## References
- Lesson #42 (Standard practice in ERA5 project)
- [[src/utils/constants.py]]
- [[src/utils/logger.py]]
