# LEAD DIRECTIVES — Session 70 📡
## Meta
- Sprint: Session 70 — Integrity & Performance Sprint (Karpathy Protocol)
- Status: ⏳ ACTIVE
- Strategy: Resolving Contradictions & Empirical Validation
- Executor: Claude (Builder A) / Junie (Builder B)
- Reviewer: Gemini (Reviewer)

## Objectives (Refined v5.1 Role Distribution)
1. **GIS Integrity Audit (Junie):** Audit `src/` and `tests/` for coordinate order. Enforce `(longitude, latitude)` standard (Lesson #135). Fix all `Point(lat, lon)` occurrences found in comments and code.
2. **Sentinel-1 SAR Fetcher (Junie):** Implement `src/data_sources/sentinel_1_fetcher.py`. (Primary technical task moved to Junie for stability).
3. **Metric & Performance (Junie):** Complete `scripts/count_vault.py` and benchmark Abstract CLI.
4. **Minor Coding Support (Claude Code):** Once Junie builds the fetcher, Claude will focus on:
    - Writing **Unit Tests** for `sentinel_1_fetcher.py`.
    - Improving **Documentation** and PEP 8 style for existing constants.
    - Implementing small utility helpers for logging.
5. **Logic Gaps (Junie):** Create Decision Matrices for HITL OSINT and Cost-Benefit.

## Constraints
- Follow Lesson #224 (Context monitoring).
- Follow Lesson #225 (AAAK Memory for new SOPs).
- Use Trinity (Claude 3.5 Sonnet) for coding tasks.

---

# LEAD DIRECTIVES — Session 69 📡
## Meta
- Sprint: Session 69 — OSINT Implementation & Marketing Brief
- Status: ✅ SUCCESSFUL (Reviewer Approved)
- Outcome: OSINT mapped, Marketing Pitch created, KAIROS v3.0 active.
