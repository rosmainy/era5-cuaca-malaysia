---
title: "Error Handling Research"
tags: [pattern, research, inbox]
created: 2026-03-20
session: 23
source: github-mcp-research
status: raw
---

# Error Handling Patterns

## Sources
- **psf/requests**: Uses a robust custom exception hierarchy inheriting from a base `RequestException` (itself an `IOError`).
- **urllib3/urllib3**: Implements sophisticated retry logic via a `Retry` class that handles connection errors and HTTP status codes.

## Key Patterns

### 1. Custom Exception Hierarchy
Instead of raising generic built-in exceptions, create a package-specific base exception.
```python
class BaseError(Exception):
    """Base exception for the package."""

class ConnectionError(BaseError):
    """Raised when connection fails."""

class ValidationError(BaseError, ValueError):
    """Raised for input validation errors (inherits from ValueError too)."""
```
**Benefit:** Users can catch `BaseError` to handle all package-related issues or specific ones for granular control.

### 2. Contextual Data in Exceptions
Include relevant objects (request, response, data) in the exception instance.
```python
class APIError(Exception):
    def __init__(self, message, response=None):
        super().__init__(message)
        self.response = response
```

### 3. Graceful Recovery with Retries
Use a dedicated retry manager for network operations.
- Handle specific exceptions (e.g., `Timeout`, `ConnectionError`).
- Exponential backoff (2s, 4s, 8s...).

## Applicability to FalakTech
- **ERA5**: Already uses 3-retry exponential backoff. Can be standardized into a `RetryManager` utility.
- **Future products**: All scrapers and API-based products MUST use a custom exception hierarchy to prevent `Generalist` or `Builder` agents from being confused by unhandled generic errors.

## Links
- [[pattern-injection]]
- [[pipeline-v2-6]]
