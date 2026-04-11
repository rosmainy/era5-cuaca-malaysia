---
title: Claude Code Inbox
agent: claude-code
role: Builder A
---
# Claude Code Inbox
- [ ] **[SYS] Proxy Update (Session 64):** `proxy_v3.py` has been updated to `v3.9`.
    - `TARGET_MODEL` is now `openrouter/free` (rotating free models with 200K context).
    - `PORT` has been changed from `4005` to `4000`.
    - Ensure your `ANTHROPIC_BASE_URL` is set to `http://localhost:4000`.
    - SICA pruning for system messages has been relaxed to 100K characters.
