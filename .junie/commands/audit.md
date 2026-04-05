---
name: audit
description: Run semantic code check and quality verification on a specific file
---
Perform a deep semantic audit on: $file

1. Check for PEP 8 compliance and Google-style docstrings.
2. Ensure pathlib.Path is used.
3. Verify no high-risk YOLO patterns (e.g., hardcoded secrets, dangerous commands).
Output an actionable report.
