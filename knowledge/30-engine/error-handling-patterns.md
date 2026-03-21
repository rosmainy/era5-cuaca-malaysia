---
title: Error Handling Patterns
tags: [engine, patterns, error-handling, exceptions, retry]
status: active
created: 2026-03-20
session: 24C
links: [retry-pattern, pipeline-v2-6]
---

# Error Handling Patterns

## 1. Graceful Degradation
**When:** A non-critical service dependency might fail.
**Pattern:**

```python
try:
    result = external_service.call()
except ServiceUnavailable:
    result = fallback_cache.get()  # Degrade gracefully by using stale or default data
```

## 2. Fail Fast
**When:** Invalid input or unrecoverable state is detected early.
**Pattern:**

```python
def process(data):
    if not validate(data):
        raise ValueError("Invalid data")  # Don't waste resources on invalid operations
```

## 3. Retry with Exponential Backoff
Standardizes recovery for transient network or service failures.
**See:** [[retry-pattern]] for full implementation details.

## 4. Circuit Breaker
**When:** Repeated failures to an external service occur, to prevent cascading failures.
**Pattern:**
1. After **N** consecutive failures, stop trying (Circuit **OPEN**).
2. Wait for a **cooldown** period.
3. Try a single request (Circuit **HALF-OPEN**).
4. If successful, resume normal operations (Circuit **CLOSED**).

## 5. Context Preservation
**When:** Re-raising or wrapping exceptions while maintaining the original traceback.
**Pattern:**

```python
try:
    dangerous_operation()
except OriginalError as e:
    # Preserve the chain for easier debugging
    raise CustomError("Additional context info") from e
```

**Reference:** [[pattern-error-handling-research]] (full research data)
