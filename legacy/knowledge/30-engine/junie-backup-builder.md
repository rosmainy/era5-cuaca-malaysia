---
title: Junie Backup Builder
tags: [agent, builder, backup]
created: 2026-03-20
session: 23
status: active
---

# Junie Backup Builder SOP

This SOP defines the role of Junie (Builder B) as a "Heavy Lifter" and secondary builder in the FalakTech pipeline. While Claude Code is the primary builder, Junie is activated as a backup to ensure 100% project continuity.

## Junie as Builder B (Lesson #38, #51)
- **Role**: Heavy Lifter & Research-Enabled Closer.
- **Track Record**: 100% first-pass test rate in critical modules (Lesson #38).
- **Promotion**: Officially promoted to "Builder B" in Session 31 due to high reliability in complex refactoring tasks.

## Trigger Conditions for Activation (Lesson #122, #124)
Junie takes over the builder role under the following conditions:
1. **Capacity Limits**: Claude Code hits API rate limits (e.g., Error 429).
2. **Performance Stalls**: Primary builder stalls on a task for >20 minutes without progress.
3. **Context Overflow**: Task context exceeds 90% of primary builder's window.
4. **Complexity Check**: Complex multi-file architectural changes requiring research-heavy validation.

## Pipeline v3.7 Dual Builder Validation
In the Dual Builder workflow, Junie and Claude Code operate in a shared context:
- **Shared Memory**: Both agents read from the same `TASK_BOARD.md` and `agent_comms/` files.
- **Validation**: Any code written by one agent can be verified/tested by the other.
- **Continuity**: Junie uses `scripts/pipeline_doctor.py` to ensure the environment is healthy before and after any "Heavy Lifting".

## Evidence of Success
- **MVP-07**: Successful recovery of the data acquisition pipeline after a major crash.
- **MVP-09 + 10**: Concurrent development of the visualization engine while Claude Code focused on core CDS integration.
- **Session 31 Promotion**: Verified 95%+ autonomy in complex script refactoring.

## Reference
- [[pipeline-v3-7-dual-builder]]
- [[claude-code-builder]]
- Lesson #38, #51, #122, #124
