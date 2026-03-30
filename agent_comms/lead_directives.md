# LEAD DIRECTIVES — Session 40 READY

## Meta
- Sprint: Session 40 — ECC +20 Skills
- Status: PENDING (awaiting session start)
- Strategy: System-First (Quality → Reusable → Scale)

## Next Session Goal
Upgrade Claude Code from 60 → 80 skills (59% of full ECC)
Install 4 batches × 5 skills = 20 new capabilities

## Sprint Sequence (Session 40)
40A: Security batch (5 skills)
     /security-review, /audit-credentials,
     /xss-check, /sql-injection-check,
     /encryption-helper

40B: CI/CD batch (5 skills)
     /setup-ci, /dockerize,
     /deploy-streamlit, /env-setup,
     /health-check

40C: Quality batch (5 skills)
     /complexity-check, /smell-detect,
     /coverage-report, /dead-code-detect,
     /lint-fix

40D: API/Backend batch (5 skills)
     /api-scaffold, /endpoint-test,
     /cors-setup, /rate-limit,
     /auth-helper

40E: Validate all 20 skills
     Claude Code tests each skill
     Gemini reviews + approves

## Architecture Decisions
- Install method: ECC installer (Session 26 pattern)
- Test each batch before next (stability first)
- Commit after each batch (atomic changes)
- Reference: Lesson #144 (selective install strategy)

## Current State (Session 39 Final)
- Vault: 79 files
- Lessons: 149
- SOPs: 38
- Skills: 60 (target: 80 after Session 40)
- Tests: 144/144
- Cost: $0.00

## Constraints
- DO NOT install all 20 at once (batch of 5!)
- DO NOT skip validation between batches
- MAINTAIN $0 cost (all free tier)
- COMMIT after each batch

## After Session 40
→ Session 41: GSD Pilot (context rot fix)
→ Session 42: ERA5 ships (production-grade)
