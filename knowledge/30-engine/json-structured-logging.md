---
tags: [sop, pattern, production, 30-engine]
created: 2026-03-28
status: active
lesson: [#119]
---

# JSON Structured Logging

## Context
When an application needs to be production-ready and monitored by machines (e.g., ELK stack, Datadog, or cloud logs) while remaining readable by developers.

## Problem
Standard text logs are hard to parse programmatically and lack structured metadata (e.g., context IDs, user IDs, or environment info).

## Solution
Implement a structured JSON formatter for the standard library `logging` module. Combine it with `QueueHandler` to ensure logging is non-blocking for the main application thread.

```python
import logging
import json
from datetime import datetime

class JSONFormatter(logging.Formatter):
    def format(self, record):
        log_data = {
            "timestamp": datetime.fromtimestamp(record.created).isoformat(),
            "level": record.levelname,
            "message": record.getMessage(),
            "module": record.module,
            "line": record.lineno,
        }
        if record.exc_info:
            log_data["exception"] = self.formatException(record.exc_info)
        return json.dumps(log_data)

# Setup
logger = logging.getLogger("app")
handler = logging.StreamHandler()
handler.setFormatter(JSONFormatter())
logger.addHandler(handler)

# Usage
logger.info("Data download started", extra={"dataset": "era5"})
```

## Benefits
- **Machine-Readable**: Perfectly structured for automated analysis and dashboards.
- **Searchable**: Easy to filter logs based on specific JSON keys.
- **Observability**: Enables tracking of context/request IDs throughout the application.

## Anti-patterns
- **Mixing formats**: Mixing raw text and JSON in the same log stream.
- **Blocking I/O**: Performing slow disk writes in the main thread during high-frequency logging.

## References
- Lesson #119 (Production logging upgrade)
- [[knowledge/30-engine/logging-patterns.md]]
- [[src/utils/logger.py]]
