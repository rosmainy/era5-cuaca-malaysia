---
title: Automated Ideas Board Sync SOP
date: 2026-04-05
session: 59
tags: [automation, workflow, ideas-board]
lesson_ref: 213
---

### 1. Purpose
To prevent "Context Rot" in `agent_comms/ideas-board.md` by automating the synchronization of completed tasks from `TASK_BOARD.md`.

### 2. Protocol
- The script `scripts/sync_ideas_board.py` must be executed as part of the **Session End Protocol**.
- It identifies tasks tagged with `IDEA-XXX` in the `DONE` or `COMPLETE` sections of `TASK_BOARD.md`.
- It updates the corresponding status in `ideas-board.md` to reflect completion.

### 3. Benefits
- Eliminates manual updates.
- Ensures parity between task management and idea tracking.
- Maintains a clean and up-to-date backlog.

### 4. Usage
```bash
python3 scripts/sync_ideas_board.py
```
This command is now baked into the standard session closure workflow.
