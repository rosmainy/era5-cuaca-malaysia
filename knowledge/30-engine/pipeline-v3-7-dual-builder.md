---
title: Pipeline v3.7 — Dual Builder Model
tags: [engine, pipeline, architecture, session-31, game-changer]
created: 2026-03-28
status: active
links: [[pipeline-v2-6]], [[junie-editor]], [[claude-code-builder]], [[gemini-cli-researcher]]
---

# Pipeline v3.7 — Dual Builder Model

## Summary
Session 31 coding validation proved Junie (Gemini 1.5 Flash) is equal or superior to Claude Code (Claude 3.5 Sonnet) for medium-complexity tasks. Pipeline upgraded from single-builder to dual-builder architecture.

## Evidence (Session 31 Side-by-Side)
| Metric | Claude Code | Junie |
|--------|-------------|-------|
| Task | Logger upgrade (1 file) | Tavily wrapper + bugfix (5 files) |
| Tests first run | FAILED (multiple) | 7/7 PASS first try |
| Time | 14 min (exceeded limit) | 12 min (2 missions) |
| Bug introduced? | Yes (vault_reader) | Found AND fixed CC's bug |
| Context health | 6% (dangerous) | Healthy |

## Architecture
Claude Web (Lead/Brain) — arena.ai, FREE
↓ [writes blueprints]
↓
┌─────────────────────────────────────┐
│ DUAL BUILDER LAYER │
│ │
│ Claude Code (Builder A) │
│ → Complex/large refactors (500+) │
│ → Bug fixes from review │
│ → Git push (Windows) │
│ │
│ Junie (Builder B) 🆕 │
│ → Medium features (50-200 lines) │
│ → Research + implement │
│ → Test writing (100% first-try) │
│ → Git push (WSL) │
│ → Backup for Builder A │
└─────────────────────────────────────┘
↓
Gemini CLI (Reviewer) — reviews BOTH builders
↓
Junie (Closer) — pytest + docs + push
↓
Tuan (Final Inspector) — PyCharm inspect

## Task Assignment Rules
| Task Type | Assign To | Reason |
|-----------|-----------|--------|
| Large refactor (500+ lines) | Claude Code | Larger context window |
| Medium feature (50-200 lines) | Junie | Better first-try rate |
| Research + implement | Junie | Has 3 search methods |
| Bug fix from review | Claude Code | Fast targeted fix |
| Test writing | Junie | 100% first-try pass |
| Docs + close | Junie | Standard closer duty |
| Both agents free | Junie first | More reliable |

## Key Principle
File Tree Abstraction = FalakTech competitive advantage.
All agents coordinate through files, not frameworks.
Obsidian vault (2nd Brain) is the shared knowledge layer.
Cost: $0. Moat: 18-24 months to replicate.

## Obsidian Links (All Agents → 2nd Brain)
| Agent | Access Method | Status |
|-------|--------------|--------|
| Claude Code | Direct file read + REST API (localhost:27123) | ✅ ACTIVE |
| Gemini CLI | read_file + REST API + MCP GitHub + Tavily MCP | ✅ ACTIVE |
| Junie | Direct file read + bash + 3 research methods | ✅ ACTIVE |
| Claude Web | Via Tuan paste (1st Brain) | ✅ ACTIVE |
| Tuan | Obsidian app (Graph View, Ctrl+G) | ✅ ACTIVE |

## Version History
- v2.0: AI + IDE combined (Session 15)
- v2.4: Claude Code = main workhorse (Session 16)
- v2.6: Junie backup builder confirmed (Session 19)
- v3.0: ECC pilot merged (Session 26)
- v3.6: REST API + MCP GitHub + Tavily (Session 30)
- v3.7: Dual Builder Model (Session 31) 🔥
