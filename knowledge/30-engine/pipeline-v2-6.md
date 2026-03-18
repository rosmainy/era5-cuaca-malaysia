---
tags: [engine, pipeline, sop]
version: 2.6
updated: 2026-03-19
---

# Pipeline v2.6

## Flow
Claude Web (Brain) → Claude Code (Builder) → Gemini CLI (Reviewer) → Junie (Closer)

## Rules
- Claude Code: code + commit, NOT push
- Gemini: review + research, NOT code
- Junie: fix + test + push (FINAL)
- If Claude Code stalls 20+ min → [[junie-backup-builder]]

## Links
- [[claude-code-builder]]
- [[gemini-cli-researcher]]
- [[junie-editor]]
- [[lesson-51]]