---
tags: [pattern, production, agent-strategy]
created: 2026-03-30
status: active
source: lessons #139, #140
---

# Pre-Sprint Analyst Pattern

## Context
When planning a new sprint, use a high-latency but free model (e.g., OpenCode/GLM-5) to analyze requirements and identify potential issues BEFORE assigning the task to the primary builder. This reduces wasted expensive builder cycles on poorly scoped tasks.

## Problem
Primary builders (Claude Code, Junie) are expensive in token terms and slow when given ambiguous requirements. Unclear scoping leads to:
- Rework after code review
- Missed edge cases
- Multiple iterations to clarify requirements

## Solution
Assign the pre-sprint analyst role to a free or background-capable model. The analyst:
1. Reads the full project context (CLAUDE.md, tasks/lessons.md)
2. Analyzes the task for complexity, dependencies, and risks
3. Produces a scoped brief with explicit assumptions
4. Identifies 2-3 alternative approaches with tradeoffs

The primary builder then receives a clear, well-scoped task.

## Code Example
```python
# Pre-sprint analyst output format (from tasks/lessons.md #139)
ANALYST_BRIEF = """
Task: [One-line summary]
Complexity: LOW/MEDIUM/HIGH
Estimated files: N
Dependencies: [list]
Risks: [identified edge cases]
Assumptions: [explicit]
Recommended builder: Claude Code / Junie
"""
```

## Evidence
- Lesson #139: OpenCode + GLM-5 pilot identified as background reviewer
- Lesson #140: OpenCode CANNOT replace Claude Code due to speed (12+ min vs 30 sec) and ECC Skills exclusion
- Session 38: Analyst role validated — OpenCode kept as specialist tool

## Related Patterns
- [[junie-backup-builder]]
- [[pipeline-v3-7-dual-builder]]
- [[gemini-warm-up-optimization]]