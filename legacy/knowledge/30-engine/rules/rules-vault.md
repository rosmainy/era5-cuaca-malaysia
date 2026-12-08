---
tags: [rules, knowledge, obsidian]
date: 2026-04-03
status: production
---

### Domain Rules: Knowledge Vault & Coordination

Rules for editing `knowledge/` or `agent_comms/` files.

#### Obsidian Vault Standards
- **Naming.** `kebab-case.md` filenames are mandatory for the knowledge vault.
- **YAML Frontmatter.** Every note must have a YAML frontmatter block (tags, date, status).
- **Linking.** Use bidirectional `[[links]]` for cross-referencing notes.
- **#201: Vault Access.** Wrap file I/O in try-except (to handle Windows/Obsidian file locks).
- **Vault Statistics.** Use direct file counting (e.g., `find | wc -l`) as the source of truth for counts.
- **REST-First (Lesson #265).** Use Obsidian REST API for real-time file listing and advanced search.
- **RRF Boost.** Implement 1.2x boost for technical patterns (||AAAK||) in Hybrid Search.
- **Hybrid CAG/RAG (Lesson #254).** Use CAG (1M+ context) for rules/SOPs and RAG for large datasets.

#### Coordination Standards
- **#164: Folder Workflow.** Folders are workflow stages. Follow the path to determine the next task.
- **#198: End-of-Session Sync.** Update `TASK_BOARD.md` and `agent_comms/` files before closing.
- **Reviewer Feedback.** Address all issues from `reviewer_feedback.md` and log fixes in `editor_fixes.md`.

#### Training and Growth
- **#108: Config Integrity.** Avoid manual edits to agent JSON configs; use scripts or tools instead.
- **Lesson Updates.** Add a lesson to `tasks/lessons.md` after every correction or discovery.
- **Skills Audit.** Perform a periodic skills audit to keep the agent capability matrix current.
