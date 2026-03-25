---
name: falaktech-backup-builder
description: Protocol for activating backup agents (Junie) when the primary builder (Claude Code) stalls.
---
# SKILL: FalakTech Backup Builder
**Version:** 1.0.0
**Status:** PRODUCTION
**Pattern:** Activating Junie when Claude Code stalls.

## 1. Goal
Ensure continuous project progress when the primary builder agent is unavailable or reaches an impasse.

## 2. Activation Triggers
- **Stall:** Primary builder (Claude Code) churns for 20+ min without output.
- **Capacity:** API 429 rate limits or token exhaustion.
- **Impasse:** Primary builder fails to resolve a test error after 3 attempts.

## 3. Handover Protocol
1. **Gemini CLI** (Reviewer) signals a builder stall in `reviewer_feedback.md`.
2. **Junie** (Backup) reviews `TASK_BOARD.md` and `lead_directives.md`.
3. **Junie** takes over code implementation and testing.
4. **Junie** documents all changes in `editor_fixes.md`.

## 4. When to Use
- Whenever Claude Code (Step 3.5 Flash) is blocked or unresponsive.

## 5. Links
- [[junie-backup-builder]]
- [[pipeline-v2-6]]
- [[claude-code-builder]]
