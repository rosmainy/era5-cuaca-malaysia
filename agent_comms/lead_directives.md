# LEAD DIRECTIVES — Session 34 Prep

## Meta
- **Sprint:** Session 34 — Pipeline v3.9 Upgrade
- **Generated:** 2026-03-28
- **Status:** PENDING (awaiting Tuan)

## Session 34 Goal
Upgrade pipeline from v3.8 to v3.9 with live VaultBridge testing, warm-up REST integration, and headless/CI readiness.

## Task Sequence
1. Sprint 34A: VaultBridge REST Live Test ✅ COMPLETE
   - Gemini verified REST API working (auth, listing, retrieval all pass)
   - Matrix: Claude Code ✅, Gemini ✅, Junie ❌ (WSL)
   - VaultBridge pattern validated (REST-first, file-fallback)
   - Lesson #129 documented

2. Sprint 34B: Warm-up REST Integration
   - Update Claude Code/Gemini warm-up prompts with REST API check (Windows agents)
   - Update Junie warm-up prompt with WSL limitation note (file-based read)
   - Test new warm-up flow end-to-end
   - Time: ~10 min

3. Sprint 34C: Headless/CI Readiness
   - Reference: knowledge/00-inbox/headless-ci-readiness.md
   - Implement safe items from checklist
   - Document blockers that need Tuan decision
   - Time: ~30 min

4. Stretch: Streamlit MVP Architecture
   - If time permits, Claude Code designs Streamlit app structure
   - Blueprint only — no implementation
   - Prep for Session 35 shipping sprint

## Architecture Decisions
- Builder engine: MiniMax M2.5 (upgraded from Step 3.5 Flash)
- Revert command if issues: (Get-Content proxy_v3.py) -replace 'minimax/minimax-m2.5', 'stepfun/step-3.5-flash:free' | Set-Content proxy_v3.py
- VaultBridge REST = optional, file fallback always works
- Pipeline v3.9 = v3.8 + REST warm-up + CI readiness
- $0 cost maintained — no new services or subscriptions
- File Tree Abstraction remains core pattern

## Sprint 34-TEST
- NOTE: M2.5 already tested basic (Session 33). Session 34 tests on REAL sprint task.
- Builder engine: MiniMax M2.5 (upgraded from Step 3.5 Flash)
- Revert command if issues: (Get-Content proxy_v3.py) -replace 'minimax/minimax-m2.5', 'stepfun/step-3.5-flash:free' | Set-Content proxy_v3.py

## Constraints
- DO NOT activate paid models
- DO NOT change pipeline roles (Architect/Heavy Lifter/Reviewer)
- DO NOT deploy anything to production yet
- All coordination through files and Obsidian vault
