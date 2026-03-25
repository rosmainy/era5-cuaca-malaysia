---
name: falaktech-api-design
description: Clean, consistent, and type-safe API architecture patterns for FalakTech projects.
---
# SKILL: FalakTech API Design
**Version:** 1.0.0
**Status:** PRODUCTION
**Pattern:** Clean, consistent, and type-safe API architecture.

## 1. Goal
Standardize function signatures and naming conventions to ensure the codebase remains intuitive and maintainable.

## 2. Requirements
- **Naming:** Verbs for actions (`download`), Nouns for data (`bbox`), Boolean prefixes for checks (`is_valid`).
- **Responsibility:** Each function must have a Single Responsibility.
- **Typing:** Mandatory type hints for all parameters and return values.
- **Ordering:** Mandatory parameters first, then optional parameters with defaults.

## 3. Best Practices
```python
def process_radar_data(
    input_file: Path, 
    output_dir: Path = DATA_DIR, 
    verbose: bool = False
) -> bool:
    """Processes radar data and returns success status."""
    ...
```

## 4. When to Use
- All new function and class definitions.
- Refactoring existing modules.

## 5. Links
- [[api-design-patterns]]
