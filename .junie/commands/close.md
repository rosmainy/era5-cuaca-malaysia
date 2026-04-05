---
name: close
description: Execute session end protocol (Lesson #198)
---
1. Update TASK_BOARD.md — session status, lesson count
2. Update agent_comms/lead_directives.md — append SPRINT CLOSED
3. Update agent_comms/builder_output.md — summarize build
4. Verify vault count and lesson count match
5. Run: python3 -m pytest tests/ -q
6. Run: git add -A && git commit -m "chore: session end sync"
7. DO NOT git push
