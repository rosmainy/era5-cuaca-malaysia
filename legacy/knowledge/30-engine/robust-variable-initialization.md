---
tags: [pattern, production, python]
created: 2026-03-30
status: active
source: lessons #137
---

# Robust Variable Initialization

## Context
When agent-generated Python code has conditional logic paths, always initialize variables at the start of the function or before conditional blocks. This prevents UnboundLocalError when code paths diverge unexpectedly.

## Problem
Python's scoping rules mean a variable assigned inside an `if` block is considered local for the entire function. If any code path doesn't execute the assignment:
- UnboundLocalError at runtime
- Hard to debug in production
- Breaks test coverage

## Solution
Initialize variables with default values before any conditional logic:
```python
def read_note(path: str, prefer_rest: bool = False) -> dict:
    frontmatter = {}  # Initialize BEFORE conditional blocks
    body = ""

    if HAS_YAML and content.startswith('---'):
        parts = content.split('---', 2)
        if len(parts) >= 3:
            try:
                frontmatter = yaml.safe_load(parts[1]) or {}
                body = parts[2].strip()
            except yaml.YAMLError:
                frontmatter = {}  # Also initialize in except block
                body = content.strip()
        else:
            frontmatter = {}  # Initialize in else block
            body = content.strip()
    else:
        frontmatter = {}  # Initialize in else block
        body = content.strip()

    return {"frontmatter": frontmatter, "body": body}
```

## Code Example
```python
# From src/utils/vault_reader.py lines 114-132
def read_note(self, filename: str, prefer_rest: bool = False) -> dict:
    content = self._read_file(filename)
    frontmatter = {}  # CRITICAL: Initialize before all paths
    body = ""

    if HAS_YAML and content.startswith('---'):
        parts = content.split('---', 2)
        if len(parts) >= 3:
            try:
                frontmatter = yaml.safe_load(parts[1]) or {}
                body = parts[2].strip()
            except yaml.YAMLError:
                frontmatter = {}  # Initialize in except path
                body = content.strip()
        else:
            frontmatter = {}  # Initialize in else path
            body = content.strip()
    else:
        frontmatter = {}  # Initialize in else path
        body = content.strip()
```

## Evidence
- Lesson #137: Fixed UnboundLocalError in vault_reader.py during frontmatter parsing
- Session 34: Regression test added to verify initialization in all paths
- Result: No more parse failures on files without frontmatter

## Related Patterns
- [[error-handling-patterns]]
- [[testing-patterns]]
- [[vaultbridge-pattern]]