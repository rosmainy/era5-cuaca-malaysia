---
tags: [pattern, production, workflow]
created: 2026-03-30
status: active
source: lessons #121
---

# Agent Session Timekeeping

## Context
Agents cannot self-enforce time limits due to low context awareness. Tuan must set explicit timers (phone/watch) to prevent token waste and context degradation. If an agent exceeds its stated time limit, switch to backup immediately.

## Problem
Running agents without time limits causes:
- Context degradation (auto-compaction at ~6% remaining)
- Silly errors from low context
- Wasted tokens on stalled tasks
- Difficulty rescuing ("rescue commands fail more than regular ones")

## Solution
Implement honor-system timekeeping:
1. **Before sprint**: Set explicit time limit (25 min default)
2. **During sprint**: Tuan monitors — if exceeded, call rescue
3. **Rescue commands**: Use shorter limits (5 min vs 25 min)
4. **Backup switch**: Have Junie ready if Claude Code stalls

## Code Example
```
# From tasks/lessons.md #121
| 2026-03-28 | Enforce Time Limits | #121: Sprint time limits are honor system —
agents cannot self-enforce. Tuan must set phone/watch timer. If agent exceeds
stated time limit, switch to backup immediately. Claude Code at 6% auto-compact
is dangerous — low context causes errors. Rescue commands should have shorter
limits (5 min) than regular sprints (25 min). |
```

## Evidence
- Lesson #121: Honor system timer rule established
- Session 34: Claude Code slow on heavy tasks → task splitting introduced
- Pipeline v3.8: Role split (Architect vs Heavy Lifter) + max 1 file/command

## Related Patterns
- [[pre-sprint-analyst-pattern]]
- [[pipeline-v3-7-dual-builder]]
- [[junie-backup-builder]]