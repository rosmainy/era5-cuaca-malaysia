---
name: falaktech-logging
description: Structured, contextual, and secure logging standards for auditing and debugging.
---
# SKILL: FalakTech Logging
**Version:** 1.0.0
**Status:** PRODUCTION
**Pattern:** Structured, contextual, and secure logging.

## 1. Goal
Provide a comprehensive audit trail for system behavior, failures, and performance.

## 2. Requirements
- **Standard Levels:** DEBUG (diagnostic), INFO (milestones), WARNING (unexpected), ERROR (localized failure), CRITICAL (system failure).
- **Context:** Always include relevant metadata (filenames, state names, sizes, counts).
- **Security:** NEVER log secrets, API keys, or personal tokens.
- **Efficiency:** Avoid high-volume logging in tight loops; use summary logs.
- **Traceback:** Log exceptions with their context and traceback.

## 3. Best Practices
```python
# GOOD: Context provided
logger.info(f"Successfully processed {len(valid_states)} states from {total_count}")

# GOOD: Log exception with context
try:
    download_radar()
except DownloadError as e:
    logger.error(f"Download failed for {date}: {e}")
    raise
```

## 4. Links
- [[logging-patterns]]
