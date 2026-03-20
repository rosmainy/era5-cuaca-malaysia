---
title: Inbox README
tags: [meta, inbox, workflow]
created: 2026-03-20
session: 23
status: production
---

# 📥 00-INBOX — Capture Layer

This directory serves as the primary landing zone for all agent-generated discoveries, research, and audit logs.

## Curation Workflow
1. **Agent Capture:** Agent saves discovery to `00-inbox/` using `kebab-case.md`.
2. **Review:** Tuan reviews new notes in Obsidian (daily check).
3. **Promotion:** Quality content is moved to `20-codex/` (domain knowledge) or `30-engine/` (SOPs).
4. **Cleanup:** Low-quality or redundant content is deleted or merged into existing notes.
5. **Standardization:** Promoted files must have full YAML frontmatter and 2+ bidirectional [[links]]

## Quality Criteria for Promotion
- [ ] Has YAML frontmatter
- [ ] Has 2+ bidirectional [[links]]
- [ ] Contains actionable knowledge (not just raw notes)
- [ ] Filename is kebab-case.md