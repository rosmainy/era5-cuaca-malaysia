# LEAD DIRECTIVES — Session 70 📡
## Meta
- Sprint: Session 70 — Integrity & Performance Sprint (Karpathy Protocol)
- Status: ⏳ ACTIVE
- Strategy: Resolving Contradictions & Empirical Validation
- Executor: Claude (Builder A) / Junie (Builder B)
- Reviewer: Gemini (Reviewer)

## Objectives
1. **GIS Integrity (Claude):** Audit `src/` and `tests/` for coordinate order. Enforce `(longitude, latitude)` standard (Lesson #135). Fix all `Point(lat, lon)` occurrences.
2. **Metric Integrity (Junie):** Build `scripts/count_vault.py`. Use it as the Single Source of Truth for `TASK_BOARD.md` and `knowledge/README.md`.
3. **Performance Integrity (Junie):** Migrate/Verify model storage to native Linux paths in WSL (Lesson #194) to avoid 9P I/O bottlenecks.
4. **Empirical Validation (Claude/Junie):**
    - **Claude:** Implement `src/data_sources/sentinel_1_fetcher.py` for Sri Muda Dec 2021 (Ground Truth Audit).
    - **Junie:** Run benchmarks for Abstract CLI vs Node.js and archive to `output/benchmark_abstract_v3.txt`.
5. **Logic Gaps (Junie):** Create `knowledge/30-engine/human-in-the-loop-osint.md` (Decision Matrix for Satellite/OSINT escalation).
6. **Cost Optimization:** Implement pattern for Tavily vs. Agent-Browser selection.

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
