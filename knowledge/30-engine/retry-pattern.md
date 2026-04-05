---
title: Retry Pattern
tags: [architecture, robustness, network]
created: 2026-03-20
session: 23
status: active
---

# Retry Pattern SOP

The retry pattern ensures network robustness when interacting with external APIs, particularly the Copernicus Climate Data Store (CDS). It is implemented using `urllib3.Retry` integrated with `requests` via `HTTPAdapter`.

## Configuration (Lesson #137)

As seen in `src/data_sources/era5_api.py`, the standard configuration for API interactions is:

```python
retry_strategy = Retry(
    total=3,
    backoff_factor=2,
    status_forcelist=[429, 500, 502, 503, 504],
    allowed_methods=["HEAD", "GET", "OPTIONS", "POST"]
)
```

### Key Parameters:
- **Total Retries**: 3 attempts after the initial failure.
- **Backoff Factor**: 2 (Exponential backoff: {backoff factor} * (2 ** ({number of total retries} - 1))).
- **Status Forcelist**: A list of HTTP status codes that should trigger a retry.

## Error Handling Logic

### Errors that trigger a RETRY:
- **Network Issues**: `ConnectionError`, `TimeoutError`, `ReadTimeout`.
- **Server-side Issues (5xx)**: 
    - `500 Internal Server Error`
    - `502 Bad Gateway`
    - `503 Service Unavailable`
- **Rate Limiting**: `429 Too Many Requests`.

### Errors that FAIL IMMEDIATELY:
- **Client Errors (4xx)** (except 429):
    - `400 Bad Request` (Invalid parameters)
    - `401 Unauthorized` (Invalid API key)
    - `403 Forbidden` (No access to dataset)
    - `404 Not Found` (Resource does not exist)

## Implementation Details

The retry logic is mounted to a `requests.Session` to ensure all calls made within that session benefit from the automatic retry mechanism:

```python
adapter = HTTPAdapter(max_retries=retry_strategy)
session = requests.Session()
session.mount("https://", adapter)
session.mount("http://", adapter)
```

## Reference
- `src/data_sources/era5_api.py`
- Lesson #137
- [[pipeline-v2-6]]
