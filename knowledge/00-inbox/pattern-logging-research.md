---
title: "Logging Patterns Research"
tags: [pattern, research, inbox]
created: 2026-03-20
session: 23
source: github-mcp-research
status: raw
---

# Logging Patterns

## Sources
- **django/django**: Production-grade `dictConfig` setup with multiple handlers (console, file, email).
- **tiangolo/fastapi**: Middleware-based logging for request/response tracking.

## Key Patterns

### 1. Dictionary Configuration (`dictConfig`)
Instead of `logging.basicConfig()`, use a dictionary for better separation of loggers, handlers, and formatters.
```python
LOGGING = {
    "version": 1,
    "formatters": {
        "standard": {"format": "%(asctime)s [%(levelname)s] %(name)s: %(message)s"},
    },
    "handlers": {
        "file": {
            "class": "logging.handlers.RotatingFileHandler",
            "filename": "logs/app.log",
            "maxBytes": 10*1024*1024, # 10MB
            "backupCount": 5,
            "formatter": "standard",
        },
    },
    "loggers": {
        "": {"handlers": ["file"], "level": "INFO"},
    },
}
```

### 2. Rotating File Handlers
Prevent log files from consuming all disk space by using `RotatingFileHandler` (size-based) or `TimedRotatingFileHandler` (time-based).

### 3. Hierarchical Loggers
Use `__name__` when initializing loggers to capture module-level information automatically.
```python
logger = logging.getLogger(__name__)
```

## Applicability to FalakTech
- **ERA5**: Currently uses `src/utils/logger.py`. Migrating to a `dictConfig` approach would make it easier to add rotating logs for large data downloads.
- **Future products**: Mandatory rotating logs to prevent server crashes in production.
- **Junie**: Can monitor log sizes as part of the Closer role.

## Links
- [[pattern-injection]]
- [[pipeline-v2-6]]
