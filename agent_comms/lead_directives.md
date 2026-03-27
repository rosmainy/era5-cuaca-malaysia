# LEAD DIRECTIVES — Session 32

## Meta
- **Sprint:** Sprint 32-INFRA → 32A → 32B
- **Generated:** 2026-03-28
- **Status:** ACTIVE

## Sprint Goal
Infrastructure cleanup + first dual-builder review + ERA5 resume preparation.

## Session 32 Plan
1. Sprint 32-INFRA: Fix stale files, REST API auth (20 min)
2. Sprint 32A: Gemini reviews Session 31 code — logger.py + tavily_wrapper.py (30 min)
3. Sprint 32B: Resume ERA5 (64% → higher) with dual builder model (60 min)

## Architecture Decisions
- Pipeline v3.7 ACTIVE: Claude Code = Builder A (500+ lines), Junie = Builder B (medium tasks)
- Gemini reviews BOTH builders' code
- REST API: http://127.0.0.1:27123/ with Bearer token from .env
- All file updates use kebab-case (lesson #63)

## Current Metrics
- Tests: 93/93 (91P, 2S)
- Lessons: 122
- Vault: 54 files
- Skills: 60 (46 ECC + 14 FalakTech)
- Pipeline: v3.7 (Dual Builder Model)

## Constraints
- DO NOT modify proxy_v3.py
- DO NOT commit API keys to git (.env is gitignored)
