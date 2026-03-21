---
title: Logging Patterns
tags: [engine, patterns, logging, debugging, monitoring]
status: active
created: 2026-03-20
session: 24C
links: [pipeline-v2-6]
---

# Logging Patterns

## 1. Log Levels
Use the standard Python levels consistently:
- **DEBUG:** Diagnostic information for troubleshooting.
- **INFO:** Confirms major system events (Start, End, Milestone).
- **WARNING:** Unexpected behavior but the system continues to run.
- **ERROR:** A failure in a specific operation (e.g., one state failed).
- **CRITICAL:** Full system-level failure (e.g., disk full, no network).

## 2. Structured & Contextual Logging
Always provide enough data to understand the event without reading the code.

```python
# GOOD: Context provided
logger.info(f"Downloaded {file_size}MB of radar data for {date}")

# BAD: Vague message
logger.info("Download completed successfully")
```

## 3. Data Privacy (Secrets)
Never log sensitive information such as API keys, passwords, or tokens.

```python
# GOOD
logger.debug(f"Initiating connection to endpoint: {url}")

# BAD: Security vulnerability
logger.debug(f"Authentication header: {auth_token}")
```

## 4. Log Exceptions with Chain
Log the failure message along with the context, and re-raise if necessary.

```python
try:
    download_radar_data()
except Exception as e:
    logger.error(f"Download process failed for {date}: {e}")
    raise
```

## 5. Frequency Management (Loops)
Avoid high-volume logging inside tight loops to prevent log bloat.

```python
# RECOMMENDED: Log summary info
logger.info(f"Beginning processing for {len(states)} states...")
for state in states:
    process_state(state)
logger.info("Processing sequence complete.")
```

**Reference:** [[pattern-logging-research]] (full research data)
