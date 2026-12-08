# ECC QUALITY SKILLS AUDIT REPORT — 2026-03-30

## 1. QUALITY SKILLS INVENTORY (EMPIRICAL)

| Requested Skill | Actual ECC Skill | Path | Risk Level |
|-----------------|------------------|------|------------|
| `/complexity-check` | `verification-loop` (Types/Lint section) | `skills/verification-loop/` | 🟢 SAFE |
| `/smell-detect` | `plankton-code-quality` | `skills/plankton-code-quality/` | 🟢 SAFE |
| `/coverage-report` | `python-testing` / `verification-loop` | `skills/python-testing/` | 🟢 SAFE |
| `/dead-code-detect` | `verification-loop` (Diff Review section) | `skills/verification-loop/` | 🟢 SAFE |
| `/lint-fix` | `verification-loop` (Lint Check section) | `skills/verification-loop/` | 🟢 SAFE |
| **(BONUS)** | `quality-nonconformance` | `skills/quality-nonconformance/` | 🟢 SAFE |
| **(BONUS)** | `rules-distill` | `skills/rules-distill/` | 🟢 SAFE |

## 2. SECURITY FINDINGS

### /verification-loop
- **Findings:** A comprehensive meta-skill that handles linting, type-checking, testing, and basic secret scanning. Highly recommended as the "orchestrator" for quality.
- **Risk:** 🟢 SAFE. Runs standard local commands (ruff, pytest, pyright).

### /python-testing
- **Findings:** Detailed guide for pytest, coverage, and mocking. Essential for maintaining high-quality code in the ERA5 project.
- **Risk:** 🟢 SAFE. Standard documentation and best practices.

### /plankton-code-quality
- **Findings:** Specialized skill for identifying code smells and quality issues.
- **Risk:** 🟢 SAFE. Low-risk static analysis patterns.

### /quality-nonconformance
- **Findings:** Industry-grade pattern for tracking and resolving quality issues.
- **Risk:** 🟢 SAFE.

## 3. RECOMMENDATION
- **Verdict:** ✅ PROCEED WITH INSTALLATION.
- **Strategy:** Map requested quality tasks to `verification-loop` and `python-testing`. These provide better project-wide integration than standalone tools.
- **Action:** Install the 5 identified skills in Sprint 40C.
