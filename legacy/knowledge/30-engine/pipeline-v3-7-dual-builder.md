---
title: Pipeline v3.8 — Architect & Heavy Lifter Split
tags: [engine, pipeline, architecture, session-32, splitting]
created: 2026-03-28
status: active
links: [[pipeline-v2-6]], [[junie-editor]], [[claude-code-builder]], [[gemini-cli-researcher]]
---

# Pipeline v3.8 — Architect & Heavy Lifter Split

## Summary
Session 32 learning: Claude Code is slow on heavy tasks (multi-file, 300+ lines). Pipeline v3.8 introduces role specialization and task splitting rules. Junie (Gemini 1.5 Flash) is now the designated "Heavy Lifter" due to 1M context and faster execution.

## Evolution: v3.7 → v3.8
- **v3.7:** Dual builder introduced (Junie as Builder B).
- **v3.8:** Role split (Architect vs Heavy Lifter) + Task splitting (Max 1 file per command).

## Role Specialization
### Claude Code (Builder A) — ARCHITECT
- ✅ Complex logic design (single file)
- ✅ Architecture decisions
- ✅ Code under 200 lines
- ❌ DO NOT assign multi-file tasks
- ❌ DO NOT assign heavy test writing

### Junie (Builder B) — HEAVY LIFTER
- ✅ Multi-file implementations (split into 1 file per command)
- ✅ Test writing (all test files)
- ✅ Documentation updates
- ✅ Git commit + push
- ✅ Fixes from review
- ✅ Heavy tasks (300+ lines)

## Task Splitting Rules (Lesson #127)
1. **Max 1 file per command:** For complex tasks, do not bundle multiple file creations/edits.
2. **Atomic Deliverables:** Split "create + test + commit" into 3 separate commands.
3. **Execution speed:** Junie is faster for heavy lifting; use her for volume.

## Architecture
Claude Web (Lead/Brain) — arena.ai, FREE
↓ [writes blueprints]
↓
┌───────────────────────────────────────────────┐
│ DUAL BUILDER LAYER (v3.8) │
│ │
│ Claude Code (Builder A) — ARCHITECT │
│ → Design, single-file complex logic │
│ │
│ Junie (Builder B) — HEAVY LIFTER 🆕 │
│ → Volume coding, multi-file, test suites │
└───────────────────────────────────────────────┘
↓
Gemini CLI (Reviewer) — reviews BOTH builders
↓
Junie (Closer) — pytest + docs + push
↓
Tuan (Final Inspector) — PyCharm inspect

## Task Assignment Rules (v3.8)
| Task Type | Assign To | Reason |
|-----------|-----------|--------|
| Architecture / Design | Claude Code | Architect role |
| Complex logic (single file) | Claude Code | High reasoning |
| Multi-file feature | Junie | Heavy lifter (1 file/cmd) |
| Heavy test suite | Junie | 1M context, fast execution |
| Research + implement | Junie | 3 search methods |
| Documentation updates | Junie | Faster, reliable closer |
| Large tasks (300+ lines) | Junie | 1M context doesn't trigger CC slow-down |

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

## Warm-up Patterns (Session 33 Update)

### Warm-up Integration
Agents should use the following methods for warm-up (pattern injection):
1. **REST API (Preferred for Claude Code):** 
   - Endpoint: `http://127.0.0.1:27123/vault/{path}`
   - Auth: Bearer token from `.env`
   - Advantage: Faster than direct file read for multiple patterns.
   - Note: Requires Obsidian to be running on the host.

2. **Direct File Read (Reliable Fallback):**
   - `VaultReader.read_note(filename, prefer_rest=True)`
   - Automatically falls back to local file if REST API is unavailable.

### WSL Firewall Limitation (Lesson #123)
- **Constraint:** WSL cannot reach Windows localhost (127.0.0.1) services by default due to Windows Firewall rules.
- **Junie Impact:** Junie (running in WSL) will mostly rely on **Direct File Read** (local filesystem) as the REST API connection to the Windows host often fails/times out.
- **Claude Code Impact:** Usually runs in a context where it can reach the REST API (if properly configured), but `VaultReader` ensures it never stalls.

## Version History
- v3.6: REST API + MCP GitHub + Tavily (Session 30)
- v3.7: Dual Builder Model (Session 31)
- v3.8: Architect & Heavy Lifter Split (Session 32) 🔥
