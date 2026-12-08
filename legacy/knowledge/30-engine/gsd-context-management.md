---
title: GSD Context Management Pattern
tags: [architecture, orchestration, context]
status: production
created: 2026-04-03
---
# GSD Context Management Pattern

## When to use
Use the Ghost Subagent Deployment (GSD) pattern during long development sessions (exceeding 60 minutes) to prevent LLM Context Rot. Context rot occurs when the session context window is filled past 80%, degrading the model's reasoning capabilities and increasing error rates.

## Pattern / Rules
1. **Inheritance over repetition:** GSD runs at the project level (`.claude/gsd/`) and inherits environment variables (like configured API proxies or model selections) seamlessly.
2. **Atomic Contexts:** Delegate phases of the development pipeline to subagents. Each subagent runs with a pristine 200k token context, removing the overhead of previous tasks.
3. **Session Artifacts:** Use `.planning/` folder to store session boundaries and artifacts. All session context resides here rather than memory.
4. **Context Trigger:** If the main agent context passes 60-75%, transition the current task into an atomic sub-plan and invoke GSD.

## Reference
- Lesson #159: GSD installs at project level (`--local`).
- Lesson #160: Subagents inherit `ANTHROPIC_BASE_URL` and `TARGET_MODEL`.
- Lesson #163: Long sessions (70+ min) sustainable with GSD.
- Lesson #165: ECC + GSD are complementary. ECC is the Toolbox, GSD is the Orchestrator.
