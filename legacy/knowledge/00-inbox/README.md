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
1. **Agent saves discovery to 00-inbox/**
   - Use `kebab-case.md` for all new files (Lesson #63).
2. **Tuan reviews in Obsidian (daily check)**
   - Visual inspection using the Graph View and local note review.
3. **Quality content promoted to 20-codex/ or 30-engine/**
   - Domain knowledge goes to `20-codex/`.
   - SOPs, pipelines, and technical patterns go to `30-engine/`.
4. **Low quality content deleted or merged**
   - Redundant or transient notes are cleaned up regularly.
5. **Promoted files get full YAML + [[links]]**
   - Standardization is required before a note leaves the inbox.

## Quality Criteria for Promotion
- [ ] Has YAML frontmatter
- [ ] Has 2+ bidirectional [[links]]
- [ ] Contains actionable knowledge (not just notes)
- [ ] Filename is kebab-case.md