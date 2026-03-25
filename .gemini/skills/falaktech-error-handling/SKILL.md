---
name: falaktech-error-handling
description: Graceful degradation, fail-fast, and circuit breaker patterns for robust error handling.
---
# SKILL: FalakTech Error Handling
**Version:** 1.0.0
**Status:** PRODUCTION
**Pattern:** Graceful degradation, fail-fast, and circuit breakers.

## 1. Goal
Ensure the system remains stable and informative during partial or complete failures.

## 2. Patterns
- **Graceful Degradation:** Use cache or default values if non-critical services fail.
- **Fail Fast:** Validate inputs and state early; raise specific exceptions.
- **Exponential Backoff:** Standardized retry for transient network errors.
- **Circuit Breaker:** Prevent cascading failures for repeated service timeouts.
- **Context Preservation:** Use `raise ... from e` to keep original traceback.

## 3. Best Practices
```python
try:
    process_state(state)
except ProcessingError as e:
    # Preserve original chain for debugging
    raise StateProcessingError(f"Failed processing state {state}") from e
```

## 4. Links
- [[error-handling-patterns]]
- [[retry-pattern]]
