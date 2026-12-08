---
title: Gemini Warm-up Optimization
tags: [engine, gemini, warm-up, optimization, session-31]
created: 2026-03-28
status: active
links: [[gemini-cli-researcher]], [[pipeline-v2-6]], [[file-tree-abstraction]]
---

# Gemini Warm-up Optimization

## Problem
Gemini CLI v0.35.1 reads 9 files at session start. 6 are static (never change between sessions). This causes:
- 30-minute warm-up (should be 5 min)
- Token waste on unchanged content
- Throttling from Gemini traffic prioritization
- /mcp list command triggers 3-min timeout via cli_help sub-agent

## Solution
Mirror Claude Code Session 29 fix:
- Static context → save_memory (persistent across sessions)
- Dynamic files only → read at startup (3 files)
- No /mcp list at startup

## Memory Keys
| Key | Source | Content |
|-----|--------|---------|
| gemini-role | GEMINI.md | Role boundaries |
| vault-structure | knowledge/README.md | Vault layout |
| gemini-profile | gemini-cli-researcher.md | Capabilities |
| weather-domain | weather-visualization.md | ERA5 patterns |
| file-tree-pattern | file-tree-abstraction.md | Architecture |
| lessons-critical | tasks/lessons.md | Top 15 lessons |

## New Warm-up Prompt (3 files)
Read 3 files: lead_directives.md, TASK_BOARD.md, reviewer_feedback.md
Static context already in your memory (saved Session 31).

## Metrics
- Before: 9 files, ~30 min warm-up
- After: 3 files, ~5 min warm-up
- Reduction: 67% files, 83% time

## Related
- [[pipeline-v2-6]] — Pipeline architecture
- [[gemini-cli-researcher]] — Agent profile
- Session 29: Claude Code warm-up fix (same pattern)
