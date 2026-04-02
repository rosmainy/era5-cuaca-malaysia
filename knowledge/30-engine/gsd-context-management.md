---
title: GSD Context Management SOP
tags: [pipeline, gsd, context-management, production]
status: production
session: 41
lessons: [159, 160, 161, 163]
---

# GSD Context Management SOP

## Problem: Context Rot
Long AI sessions (60+ min) suffer context rot (degraded intelligence):
- Manual approach: 68% → 85-95% (quality degrades after 1 hour)
- Agents become "stupid" when context fills (context rot solution required)
- Requires session restart to maintain quality

## Solution: GSD (Get Shit Done) Framework
- Version: v1.30.0 (installed Session 41)
- Method: Fresh 200k context per plan (subagent isolation)
- Result: Context stays <80% indefinitely

## Installation
```bash
npx get-shit-done-cc@latest --local
# Installs to: .claude/gsd/
# Commands: 57 available
# Hooks: 4 active
```

## Configuration for FalakTech Stack
- Profile: "inherit" (respects ANTHROPIC_BASE_URL)
- Model: MiniMax M2.5 via proxy_v3.py
- Cost: $0 maintained (free tier inheritance)
- Skills: All 69 ECC skills accessible

## Core Commands
- `/gsd:new-project`     # Questions → Research → Roadmap
- `/gsd:map-codebase`    # Analyze existing project
- `/gsd:plan-phase N`    # Create atomic PLAN.md for phase N
- `/gsd:execute-phase N` # Execute with fresh context
- `/gsd:verify-work`     # Automated UAT
- `/gsd:quick`           # Ad-hoc tasks (replaces Sprint X-FIX)

## Context Monitoring Protocol
1. Start session: Record context %
2. Phase boundary: Record context %
3. Threshold: Trigger /gsd:plan-phase when approaching 75%
4. Target: Stay below 80% throughout session
- Evidence: Session 41 maintained 68% → 78% (3 complex sprints)

## File Tree Integration
- `.planning/` = GSD session artifacts (gitignored)
- `knowledge/` = Long-term memory (persists, grows)
- `agent_comms/` = Coordination (unchanged)
- GSD ADDS to file tree, never replaces it

## Execution Method (Lead Blueprint Standard)

### Task Size Decision Matrix
| Task Size | Duration | ECC | GSD | Command |
|-----------|----------|-----|-----|---------|
| SMALL | < 30 min | ✅ Direct | ❌ Skip | Use ECC skill directly |
| MEDIUM | 30-60 min | ✅ Direct | ⚠️ Optional | Check context % first |
| LARGE | > 60 min | ✅ Inside GSD | ✅ Required | /gsd:plan-phase first |
| MARATHON | 90+ min | ✅ Inside GSD | ✅ Critical | GSD from beginning |

### ECC Skills Always Available
- /security-review — any task touching auth/API/data
- /mcp-server-patterns — if MCP development involved
- /setup-ci — if deployment or GitHub Actions work
- /verification-loop — after any build task
- /git-workflow — before any commit sequence

### GSD Trigger Conditions
Activate GSD when ANY of these are true:
1. Session context > 60% at task start
2. Task has 3+ distinct phases
3. Task duration estimated > 60 min
4. Multiple files across different folders
5. Previous sprint already ran > 40 min

### How They Work Together
ECC = Toolbox (69 skills, always loaded)
GSD = Orchestrator (fresh context per phase)

GSD subagents INHERIT all 69 ECC skills automatically
via "inherit" profile → proxy_v3.py → MiniMax M2.5

Result: Fresh context + Full skill library = No degradation

## Proven Results (Session 41)
- Sprint 41A: GSD installed (33 min)
- Sprint 41B: Prayer Time MCP created (24 min, fresh context)
- Sprint 41C: ERA5 Streamlit UI 280+ lines (13 min, quality sustained)
- Total: 70 min, context 68%→78%, zero degradation

## Compatibility Matrix
| Component | Status | Notes |
| :--- | :--- | :--- |
| proxy_v3.py | ✅ Compatible | Subagents inherit ANTHROPIC_BASE_URL |
| MiniMax M2.5 | ✅ Compatible | "inherit" profile respects proxy |
| 69 ECC Skills | ✅ Compatible | ECC=infra, GSD=execution layer |
| Obsidian vault | ✅ Additive | .planning/ ≠ knowledge/ |
| $0 cost | ✅ Maintained | Free tier inheritance |

## Related
- [[pipeline-v2-6]] — Overall pipeline architecture
- [[file-tree-abstraction]] — Core coordination principle
- [[mcp-server-patterns]] — MCP development (used in Sprint 41B)
