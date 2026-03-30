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
