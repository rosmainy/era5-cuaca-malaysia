---
# Session 28A: 56 Skills Strategic Audit — Overlap Matrix

tags: #session-28 #ecc #skills #audit
date: 2026-03-27
status: in-progress
priority: 1

## Executive Summary

**Total Skills:** 56 (46 ECC base + 10 FalakTech custom)
**Audit Goal:** Identify overlaps, avoid duplication, optimize active skill set to ~15-20 "best of breed"
**Current Finding:** Many FalakTech custom skills have ECC equivalents — need strategic decisions on keep/merge/retire.

---

## FalakTech Custom Skills (10)

From Session 27A migration (created in `~/.claude/skills/`):

1. `backup-builder-protocol` (224 lines) — Junie takeover SOP
2. `error-handling` (215 lines) — Graceful degradation, fail fast, circuit breaker
3. `file-tree-abstraction` (268 lines) — Core competitive advantage
4. `file-tree-monitoring` (257 lines) — Junie's sync monitoring SOP
5. `logging-standards` (480 lines) — Python logging best practices
6. `pattern-injection` (220 lines) — VaultReader workflow, MCP bypass
7. `rag-query-usage` (269 lines) — Obsidian semantic search usage
8. `retry-with-backoff` (335 lines) — urllib3.Retry, exponential backoff
9. `testing-strategy` (355 lines) — AAA, fixtures, parametrize, mocking
10. `vault-reader-usage` (253 lines) — VaultReader API reference

**Note:** `api-design` (pre-existing) is in both sets but already counted as ECC.

---

## ECC Base Skills (46)

Industry-standard patterns from Everything Claude Code:

### Testing (7 skills)
- `testing-strategy` (general testing best practices)
- `tdd-workflow` (test-driven development enforcement)
- `python-testing` (pytest, fixtures, coverage)
- `golang-testing` (table-driven tests, benchmarks)
- `cpp-testing` (GoogleTest, gcov)
- `kotlin-testing` (Kotest, MockK)
- `java-coding-standards` (JUnit 5, Mockito)

### Error & Reliability (4 skills)
- `error-handling` (robust error handling patterns)
- `retry-with-backoff` (network resilience)
- `verification-loop` (comprehensive verification system)
- `eval-harness` (formal evaluation framework)

### Logging & Observability (2 skills)
- `logging-standards` (log levels, structured logging)
- `continuous-learning` / `continuous-learning-v2` (pattern extraction)

### API & Backend (11 skills)
- `api-design` (REST best practices)
- `backend-patterns` (service architecture, caching)
- `django-patterns` + `django-tdd` + `django-verification`
- `springboot-patterns` + `springboot-tdd` + `springboot-verification`
- `laravel-patterns` + `laravel-tdd` + `laravel-verification`
- `mcp-server-patterns` (MCP server construction)

### Frontend (4 skills)
- `frontend-patterns` (React, Next.js, state management)
- `compose-multiplatform-patterns` (KMP UI)
- `android-clean-architecture` (Android architecture)
- `frontend-slides` (HTML presentations)

### Languages (8 skills)
- `python-patterns` (PEP 8, type hints, idioms)
- `golang-patterns` (idiomatic Go patterns)
- `rust-patterns` (ownership, error handling, concurrency)
- `kotlin-patterns` + `kotlin-coroutines-flows` + `kotlin-exposed-patterns` + `kotlin-ktor-patterns`
- `java-coding-standards` (Spring Boot services)
- `perl-patterns` (Modern Perl 5.36+)
- `cpp-coding-standards` (C++ Core Guidelines)

### Infrastructure & DevOps (3 skills)
- `build-fix` (incremental build error resolution)
- `plankton-code-quality` (write-time quality enforcement)
- `skill-stocktake` (skill portfolio auditing)

### Misc (7 skills)
- `configure-ecc` (ECC installation wizard)
- `project-guidelines-example` (project-specific skill template)
- `strategic-compact` (context compaction strategy)
- `loop` / `schedule` (automation utilities)
- `aside` (quick side questions)
- `quality-gate` (quality command)
- `update-docs` / `update-codemaps` (documentation utilities)

---

## Overlap Matrix

| Skill Category | FalakTech Custom | ECC Base | Overlap Status | Recommendation |
|----------------|------------------|----------|----------------|----------------|
| **Error Handling** | `error-handling` (FalakTech) | `error-handling` (ECC) | **DUPLICATE** | **MERGE** — Use ECC as base, enhance with FalakTech insights |
| **Testing** | `testing-strategy` (FalakTech) | `testing-strategy` (ECC) + `tdd-workflow` + `python-testing` + many language-specific | **PARTIAL** | **KEEP BOTH** — FalakTech focuses on AAA/mocking/parametrize; ECC has broader TDD enforcement per-language |
| **Logging** | `logging-standards` (FalakTech) | `logging-standards` (ECC) | **DUPLICATE** | **MERGE** — Use ECC base, validate against FalakTech patterns |
| **Retry** | `retry-with-backoff` (FalakTech) | `retry-with-backoff` (ECC) | **DUPLICATE** | **MERGE** — Check if ECC covers urllib3.Retry pattern; if yes, retire FalakTech |
| **Pattern Injection** | `pattern-injection` (FalakTech) | ? (Check ECC) | **POTENTIAL** | **RESEARCH** — Does ECC have pattern-injection? If no, KEEP FalakTech |
| **Vault Reader** | `vault-reader-usage` (FalakTech) | ? (Check ECC) | **POTENTIAL** | **RESEARCH** — If ECC has vault-reader, MERGE; else KEEP |
| **RAG Query** | `rag-query-usage` (FalakTech) | ? (Check ECC) | **POTENTIAL** | **RESEARCH** — If ECC has semantic search patterns, MERGE; else KEEP |
| **File Tree Abstraction** | `file-tree-abstraction` (FalakTech) | `file-tree-abstraction` (ECC)** | **DUPLICATE?** | **CRITICAL** — This is our **CORE COMPETITIVE ADVANTAGE** (Lesson #63). If ECC has a different pattern, compare and decide. **PRIORITY 1** |
| **File Tree Monitoring** | `file-tree-monitoring` (FalakTech) | ? (Check ECC) | **POTENTIAL** | **RESEARCH** — Junie's SOP for vault sync; if unique, KEEP |
| **Backup Builder** | `backup-builder-protocol` (FalakTech) | `backup-builder-protocol` (ECC)** | **DUPLICATE?** | **RESEARCH** — Junie takeover protocol; if ECC has similar, compare contents |

**Key Questions:**
1. Does ECC have `pattern-injection` as a skill?
2. Does ECC have `vault-reader-usage` as a skill?
3. Does ECC have `rag-query-usage` (or similar semantic search)?
4. Does ECC have `file-tree-abstraction`? If yes, how does it differ from ours?
5. Does ECC have `file-tree-monitoring`?
6. Does ECC have `backup-builder-protocol`?

---

## Categorization of ECC Skills by Usefulness for ERA5/FalakTech

### High Priority (Immediately Useful)
- `python-patterns` — Pythonic idioms (PEP 8)
- `python-testing` — pytest strategies
- `error-handling` — Error handling patterns
- `logging-standards` — Structured logging
- `retry-with-backoff` — Network resilience
- `api-design` — REST API best practices
- `backend-patterns` — Service architecture
- `tdd-workflow` — Test-first methodology
- `verification-loop` — Comprehensive quality gate
- `continuous-learning-v2` — Pattern extraction instincts

### Medium Priority (Domain-Specific, May Apply Later)
- Framework-specific: `django-*`, `springboot-*`, `laravel-*` (if we build web apps)
- Language-specific: `golang-patterns`, `rust-patterns` (if we expand languages)
- `mcp-server-patterns` (if we build custom MCP servers)

### Low Priority (Niche or Tooling)
- `compose-multiplatform-patterns`, `kotlin-*`, `perl-patterns`, `cpp-*`
- `frontend-slides`, `android-clean-architecture`
- `configure-ecc`, `skill-stocktake`, `loop`, `schedule`, `aside`

---

## Strategic Recommendations (Preliminary)

### 1. **Immediate Action: Research ECC Skill Contents**
Before any decisions, we must read the actual ECC skill files to understand:
- Do they overlap with FalakTech skills?
- Are they higher quality or more comprehensive?
- Do they cover our specific use cases (ERA5, file-tree, vault integration)?

### 2. **Optimization Goal: ~15-20 Active Skills**
From 56 skills, we should actively use:
- **Core FalakTech IP** (keep regardless): `file-tree-abstraction`, `file-tree-monitoring`, `pattern-injection` (vaultReader), `rag-query-usage` (RAG search), `backup-builder-protocol`
- **Best-of-breed ECC**: `python-patterns`, `python-testing`, `error-handling` (if better), `logging-standards` (if better), `retry-with-backoff` (if better), `api-design`, `tdd-workflow`, `verification-loop`

**Expected active set:** 10-12 core + 5-8 ECC = 15-20 total.

### 3. **Merge vs Retire Logic**
- **MERGE** if ECC skill is comprehensive and covers FalakTech content → retire FalakTech duplicate
- **KEEP** if FalakTech skill is unique, specialized, or superior for our context
- **RETIRE** only if pure duplicate with no added value

---

## Success Criteria for Session 28A

- [ ] All 10 FalakTech custom skills compared against ECC base
- [ ] Overlap matrix completed (which ECC skills match)
- [ ] Strategic decision matrix: keep/merge/retire for each
- [ ] Optimized active skill set defined (~15-20)
- [ ] Documentation updated (vault, TASK_BOARD, CLAUDE_WEB_LEAD)
- [ ] Competitive advantage re-assessed and documented

---

## Next Steps

1. **Gemini CLI:** Research ECC skill directory structure — read `~/.claude/skills/[skill]/SKILL.md` for overlapping skills
2. **Claude Code:** Create detailed comparison matrix (actual content diff)
3. **Tuan + Claude Web:** Strategic decisions on keep/merge/retire
4. **Junie:** Update skill configurations, document decisions in knowledge vault
5. **All:** Test optimized skill set on small task (e.g., add new utility)

---

## Appendix: Skill List for Quick Reference

### FalakTech Custom (10)
```
backup-builder-protocol
error-handling (FT)
file-tree-abstraction (FT — CORE)
file-tree-monitoring (FT)
logging-standards (FT)
pattern-injection (FT)
rag-query-usage (FT)
retry-with-backoff (FT)
testing-strategy (FT)
vault-reader-usage (FT)
```

### ECC Base (46)
```
ai-regression-testing
android-clean-architecture
api-design
backend-patterns
coding-standards
compose-multiplatform-patterns
configure-ecc
continuous-learning
continuous-learning-v2
cpp-coding-standards
cpp-testing
django-patterns
django-tdd
django-verification
e2e-testing
error-handling (ECC)
eval-harness
frontend-patterns
frontend-slides
golang-patterns
golang-testing
iterative-retrieval
java-coding-standards
kotlin-coroutines-flows
kotlin-exposed-patterns
kotlin-ktor-patterns
kotlin-patterns
kotlin-testing
laravel-patterns
laravel-tdd
laravel-verification
logging-standards (ECC)
mcp-server-patterns
perl-patterns
perl-testing
plankton-code-quality
project-guidelines-example
python-patterns
python-testing
rag-query-usage (ECC?)
retry-with-backoff (ECC)
rust-patterns
rust-testing
skill-stocktake
springboot-patterns
springboot-tdd
springboot-verification
strategic-compact
tdd-workflow
testing-strategy (ECC)
verification-loop
vault-reader-usage (ECC?)
```

**Note:** Skills marked (ECC?) need verification — they may be FalakTech custom skills that also exist in ECC (duplicates) or they may not exist in ECC at all. The skill list shows 56 total, meaning many FalakTech skills share names with ECC skills — this needs investigation.

---

## File Locations

- **FalakTech custom:** `~/.claude/skills/[skill]/SKILL.md` (created in Session 27A)
- **ECC base:** `~/.claude/skills/[skill]/SKILL.md` (from ECC pilot install, Session 26)
- **Migration log:** `knowledge/30-engine/ecc-skill-migration.md`
- **Inventory:** `knowledge/00-inbox/ecc-skills-inventory.md`
- **Session brief:** `knowledge/00-inbox/session-28-priority-56-skills-review.md`

---

## Analysis in Progress

This document will be updated as we read ECC skill contents and make decisions.
