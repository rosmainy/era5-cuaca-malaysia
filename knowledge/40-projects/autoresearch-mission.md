---
title: autoresearch Pattern — Primary Mission
tags: [mission, autoresearch, karpathy, autonomous, optimization]
status: active
session: 42
priority: highest
date: 2026-03-30
---

# autoresearch Pattern — FalakTech Primary Mission

## Origin
- **Source:** github.com/karpathy/autoresearch
- **Discovered:** Session 42 (Gemini deep research)
- **Score:** 48/50 FalakTech fit
- **Decision:** Tuan confirmed PRIMARY mission 2026-03-30

## The Pattern
Define metric (measurable, objective)
↓
Agent iterates N times autonomously
↓
Each iteration: build → measure → compare
↓
Keep best result, discard rest
↓
Git commit = safety net (rollback per iteration)

## Why This Changes Everything
| Before autoresearch | After autoresearch |
|--------------------|--------------------|
| Tuan judges quality (subjective) | Metric judges quality (objective) |
| Agent guesses "good enough" | Agent proves "good enough" |
| One attempt per sprint | 10-20 attempts per sprint |
| Human bottleneck | Autonomous optimization |

## FalakTech Implementation Plan

### Phase 1: Pilot (Session 43)
- Target: src/visualization/map_generator.py
- Metric: Render time (ms) + test coverage %
- Iterations: 10-20x
- Agents: Claude Code (builds) + Junie (measures)
- Safety: Git commit per iteration

### Phase 2: Production (Session 44+)
- Apply to: All new products from day one
- Metric types: Performance, coverage, quality score
- Integration: Part of standard sprint blueprint

### Phase 3: Compound (Session 50+)
- autoresearch + ECC skills = self-improving skill library
- autoresearch + GSD = fresh context per optimization loop
- autoresearch + Obsidian vault = metric history persists

## Metric Design Guide (Tuan's New Role)
Good metrics:
- Measurable in seconds (pytest timing, render time)
- Binary pass/fail possible (test coverage %)
- Reproducible (same code = same metric)

Bad metrics:
- "Code quality" (subjective)
- "Readability" (unmeasurable)
- "Elegance" (opinion)

## Sessions on Hold
All non-ERA5, non-autoresearch sessions deferred:
- GSD expansion: HOLD
- New MCP servers: HOLD
- Legacy upgrades: HOLD
- New products: HOLD until autoresearch proven

## References
- [[autoresearch-evaluation]] — Full Gemini research note
- [[gsd-context-management]] — Complementary pattern
- [[pipeline-v2-6]] — Pipeline architecture

## Tomorrow's Plan (Session 43)

### Junie Role (Confirmed)
Junie = PRIMARY engine for both patterns:
- autoresearch: bash loop controller
- OpenSpace: trigger detector

### Session 43 Sprint Plan
Sprint 43A: Define metric for map_generator.py
- Metric 1: Render time (ms) via pytest --durations
- Metric 2: Test coverage %
- Baseline: Run once, record current score

Sprint 43B: Build autoresearch loop script
- File: scripts/autoresearch_loop.sh
- Junie writes bash loop (20 iterations)
- Claude Code writes code improvements per iteration
- Git commit if metric improves

Sprint 43C: Run pilot (10 iterations)
- Junie executes loop autonomously
- Record metric per iteration
- Best result: auto-committed

Sprint 43D: Results analysis
- Gemini reviews: best vs baseline
- Decision: ADOPT full 20 iterations / MODIFY / STOP

Sprint 43E: OpenSpace triggers (if time permits)
- Junie implements FIX/CAPTURED triggers
- Test on one skill file in 30-engine/

### Tuan's Role Tomorrow
Design these metrics before session:
1. What is "good" for map_generator.py?
   - Render time < X ms?
   - Coverage > X%?
   - Both?
2. How many iterations? (suggest: 10 for pilot)
3. Which file first? (suggest: map_generator.py)

---
## Session 42-DIAGNOSTIC: Junie CLI Ready + Tavily Fixed

### Discovery
Junie CLI v0.888.219 already integrated in PyCharm.
GitHub Actions activation ready via /install-github-action.
Tavily DNS issue resolved: Use Python wrapper fallback.

### Updated Timeline
- **Session 42:** ✅ Diagnostic complete
- **Session 43:** 🔬 autoresearch Pilot (STARTING NOW)
  - Metric: map_generator.py render time
  - Method: 20-iteration bash loop
  - Outcome: Paradigm shift to metric-driven
- **Session 44:** ⚡ GitHub Actions (IMMEDIATE AFTER 43)
  - Activate: /install-github-action
  - Test: @junie-agent on GitHub
  - Production: CI/CD automation ready
- **Session 45+:** ✨ Full Autonomy Active

### Junie CLI + autoresearch Integration
GitHub issue: "Optimize map_generator.py"
↓
@junie-agent trigger
↓
Junie CLI runs autoresearch loop (20 iterations)
↓
Best result → auto-PR created
↓
Gemini reviews PR inline
↓
Tuan approves → merged

HUMAN ROLE: Metric designer + Final approver
AUTOMATION: Everything else

### Files Sync
- Tavily: Python wrapper fallback active
- Junie CLI: GitHub Actions ready
- autoresearch: Direct start (no setup)
- File Tree: Obsidian Vault synchronized
