---
title: "API Design Research"
tags: [pattern, research, inbox]
created: 2026-03-20
session: 23
source: github-mcp-research
status: raw
---

# API Design Patterns

## Sources
- **urllib3/urllib3**: Implements a dedicated `Retry` object that manages the state of retries across multiple requests.
- **psf/requests**: Uses a high-level `Session` object to persist cookies, connection pooling, and configuration.

## Key Patterns

### 1. Robust Retry Objects
Instead of simple `for` loops with `sleep`, use a configuration-based retry object.
```python
from urllib3.util.retry import Retry
from requests.adapters import HTTPAdapter

retries = Retry(total=5, backoff_factor=1, status_forcelist=[502, 503, 504])
adapter = HTTPAdapter(max_retries=retries)
session.mount("https://", adapter)
```
**Benefit:** Centralizes retry configuration (total attempts, backoff factor, status codes).

### 2. Status-Aware Error Handling
Different HTTP status codes require different recovery strategies:
- **4xx (Client Error)**: Do NOT retry (log the error and fail).
- **5xx (Server Error)**: Retry with exponential backoff.
- **429 (Rate Limit)**: Wait for `Retry-After` header.

### 3. Session Isolation
Encapsulate third-party API clients in a dedicated class that manages sessions and authentication.
```python
class WeatherClient:
    def __init__(self, api_key):
        self.session = requests.Session()
        self.session.headers.update({"Authorization": f"Bearer {api_key}"})
```

## Applicability to FalakTech
- **ERA5**: The `era5_api.py` implementation currently uses a manual loop. Refactoring it to use `urllib3.util.Retry` would simplify the code and follow production standards.
- **Future products**: All scrapers MUST use a standard `Session` and `Retry` configuration.

## Links
- [[pattern-injection]]
- [[pipeline-v2-6]]
