---
title: YOLO Risk Matrix Classification
tags: [security, autonomy, watchers]
status: production
created: 2026-04-03
---
# YOLO Risk Matrix Classification

## When to use
When defining proactive watcher systems (like KAIROS v2.0) that run in the background on file modifications to maintain code quality without invoking costly or slow LLM requests.

## Pattern / Rules
1. **Keyword/Regex over LLMs:** Implement a classification system based on standard Regex. Use keywords to categorize tool commands into LOW, MEDIUM, or HIGH risk.
2. **Default Deny:** Default into HIGH risk for any unidentifiable actions to maintain the security gateway.
3. **High-Speed Execution Layer:** For file watcher scripts fetching diagnostic information, prioritize compiled languages (like Rust's `cersei`/`abstract` CLI binary). Background latency must stay below 20-50ms constraint.
4. **Fallback mechanism:** Always use `shutil.which()` to detect if native binaries are compiled and ready. If not, fallback perfectly to the pure Python implementation pipeline.

## Reference
- Lesson #204: KAIROS Proactive Watcher Pattern (15s budget, no LLM call).
- Lesson #205: YOLO Risk Matrix using Regex.
- Lesson #210: KAIROS v2.0 Integrasi Abstract (Rust binary integration & fallback).
