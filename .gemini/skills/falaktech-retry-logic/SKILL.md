---
name: falaktech-retry-logic
description: Robust network retries with exponential backoff and jitter for resilient service communication.
---
# SKILL: FalakTech Retry Logic
**Version:** 1.0.0
**Status:** PRODUCTION
**Pattern:** Robust network retries with exponential backoff and jitter.

## 1. Goal
Implement resilient service communication by automatically recovering from transient network or service failures.

## 2. Requirements
- **Retries:** 3 attempts by default.
- **Algorithm:** Exponential backoff with jitter.
- **Backoff Factor:** 1.5x to 2x between attempts.
- **Trigger:** Only retry on idempotent operations and specific error types (e.g., 500, 502, 503, 504, ConnectionError, TimeoutError).

## 3. Reference Implementation (urllib3.Retry)
```python
from urllib3.util import Retry
from requests.adapters import HTTPAdapter
import requests

def get_retry_session(retries=3, backoff_factor=1.5, status_forcelist=(500, 502, 503, 504)):
    session = requests.Session()
    retry = Retry(
        total=retries,
        read=retries,
        connect=retries,
        backoff_factor=backoff_factor,
        status_forcelist=status_forcelist,
        raise_on_status=False
    )
    adapter = HTTPAdapter(max_retries=retry)
    session.mount('http://', adapter)
    session.mount('https://', adapter)
    return session
```

## 4. When to Use
- All external API calls (CDS API, MET Malaysia, etc.).
- Network-bound operations with transient failure risk.
- Idempotent GET/PUT requests.

## 5. When NOT to Use
- Non-idempotent POST requests where data duplication is a risk.
- Local file operations (unless network-mounted).
- Critical security or authentication failures.

## 6. Links
- [[retry-pattern]]
- [[error-handling-patterns]]
