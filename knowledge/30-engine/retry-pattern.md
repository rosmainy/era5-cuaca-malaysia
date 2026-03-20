---
title: Retry Pattern
tags: [architecture, robustness, network]
created: 2026-03-20
session: 23
status: stub
---

Description of 3-retry exponential backoff pattern used for network robustness in `era5_api.py` and other external service integrations.

Connected to [[pipeline-v2-6]].

## Pattern Specification
- **Retries:** 3
- **Algorithm:** Exponential backoff with jitter.
- **Backoff factor:** 1.5x to 2x between attempts.

## TODO
- Document `urllib3.Retry` configuration used in production.
- Add error types that trigger a retry vs. immediate failure.
