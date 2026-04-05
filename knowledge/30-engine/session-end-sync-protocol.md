---
title: Session End Sync Protocol
tags: [workflow, synchronization, documentation]
status: production
created: 2026-04-03
---
# Session End Sync Protocol

## When to use
Mandatory end-of-session requirement before transitioning tasks, going offline, or concluding a sprint. This prevents metric drift across files and ensures the next session can resume transparently.

## Pattern / Rules
Whenever triggered by a "sync all files" command, or at the end of a session, perform updates strictly in this order:

1. `TASK_BOARD.md` (Update session status, lesson counts, file metrics)
2. `agent_comms/lead_directives.md` (Close sprint, append next objectives)
3. `agent_comms/builder_output.md` (Record final builder outputs blocks)
4. `tasks/lessons.md` (Ensure any new findings are cataloged in correct tables)
5. `knowledge/README.md` (Update vault file count dynamically using filesystem count)
6. `CLAUDE_WEB_LEAD.md` (Sync metrics matching TASK_BOARD)
7. `agent_comms/ideas-board.md` (Log any new ideas spawned during the session)
8. `agent_comms/reviewer_feedback.md` (Append final review status blocks)

**Commit Message:** `chore: session end sync [SESSION_ID]`

## Reference
- Lesson #170: End-of-session sync mandatory before rest.
- Lesson #178: `agent_comms/*.md` WAJIB Update End-of-Session.
- Lesson #198: "Update semua fail" specifies the 8 exact files sequence.
