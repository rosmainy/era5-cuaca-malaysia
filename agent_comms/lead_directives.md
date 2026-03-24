---
# LEAD DIRECTIVES — Session 27: Product Factory Activation (Sprint 1)

## Meta
- **Session:** 25 Mac 2026
- **Sprint:** Session 27 (Skill Migration & Hook Harmonization)
- **Status:** ACTIVE

## Strategic Context

**PIPELINE v3.0 ACTIVE:** Everything Claude Code (ECC) has been merged. We are now in "Product Factory Mode". Our focus shifts from building individual features to building **automated workflows** that enable us to build 10x faster.

**Session 27 Goal:** Complete the transition from the old pattern-injection system (`vault_reader.py`) to the new ECC-enhanced "Instinct" and "Skill" system.

---

## Session 27 Goals

### Primary Mission: ECC Skill Migration
Migrate our existing production patterns into the native ECC skill format to enable automated quality gates and parallel agent orchestration.

**Target Deliverables:**
1. 15 curated patterns from `30-engine/` converted to ECC `.md` skills.
2. Verified "Skill Health" for all migrated items.
3. Automated documentation update in the knowledge vault.

### Secondary Mission: Hook Harmonization
Customize the ECC lifecycle hooks to align with FalakTech's communication protocol (`agent_comms/`).

**Target Deliverables:**
1. `session-end.js` modified to append summaries to `TASK_BOARD.md`.
2. `PreToolUse` hook configured to inject relevant vault context based on command type.
3. Cost-tracking hook active and reporting to logs.

---

## Task Sequence

### Part 1: Skill Migration (2 hours)

**Sprint 27A: Conversion (1.5h)**
- Use `node .claude/scripts/skill-create-output.js` or manual conversion.
- Files to convert: `file-tree-abstraction.md`, `retry-pattern.md`, `logging-patterns.md`, etc.
- Target directory: `C:\Users\rosma\.claude\skills\`

**Sprint 27B: Validation (0.5h)**
- Run `/skill-health` on all new skills.
- Test `/learn` command on a small code change to verify instinct generation.

### Part 2: Hook Customization (1 hour)

**Sprint 27C: Task Board Automation (0.5h)**
- Modify `C:\Users\rosma\.claude\scripts\hooks\session-end.js`.
- Add logic to find `TASK_BOARD.md` in the current project root.
- Append the "ECC Session Summary" to the bottom of the DONE section.

**Sprint 27D: Pre-Tool Context Injection (0.5h)**
- Create a new hook in `hooks.json` for `PreToolUse`.
- Map it to a script that runs `VaultReader.search_notes()` based on the tool input.

---

## Architecture Decisions

### Skill Structure
- Every skill must have: `SKILL.md` (instructions) + `agents/*.yaml` (model-specific hints).
- Use kebab-case for skill names (e.g., `falaktech-retry-logic`).

### Hook Strategy
- Keep hooks lightweight (<500ms execution) to avoid latency.
- Use `async: true` for non-blocking operations like cost tracking.

---

## Constraints

- DO NOT remove the original `30-engine/` files (keep as source of truth in vault).
- DO NOT break `proxy_v3.py` connectivity.
- MAINTAIN $0 cost model (no paid API calls).

---

## Success Criteria

- ✅ 15 ECC skills active and healthy.
- ✅ `session-end.js` successfully updates `TASK_BOARD.md`.
- ✅ Instincts auto-generated from at least one test task.
- ✅ Reviewer (Gemini) can see and cite the new skills.

---

## Notes for Agents

**To All:**
We are no longer just "coding" — we are **teaching the team**. Every skill you migrate today becomes a permanent "instinct" for the entire FalakTech portfolio. Move with precision.

---
