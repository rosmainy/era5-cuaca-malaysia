---
# LEAD DIRECTIVES — Session 20: Agent Upgrade Foundation

## Meta
- **Session:** 20 Mac 2026
- **Sprint:** Agent Framework Development (Phase 1)
- **Status:** ACTIVE

## Strategic Context

**MAJOR PIVOT:** ERA5 project paused at 64% to upgrade agent team capabilities.

**Old Mission:** Complete ERA5 Cuaca Malaysia (14 MVP tasks)  
**New Mission:** Build self-upgrading multi-agent product factory

**Rationale:**
- ERA5 validated multi-agent pipeline works (45/45 tests, 64% complete)
- Better to upgrade agents ONCE → build 10+ products 10x faster
- Than finish one project slowly with current agent capabilities

**Business Model:**
- Keep agent framework INTERNAL (competitive advantage, secret weapon)
- Sell PRODUCTS externally (FalakTech portfolio, revenue streams)
- Target: 10 products, $750K ARR, Year 1

---

## Session 20 Goals

### Primary Mission
Upgrade agent team with MCP GitHub + Memory capabilities

**Target Deliverables:**
1. Gemini CLI can search GitHub repos independently
2. Claude Code can reference repos while building
3. MCP Memory feasibility determined
4. First pattern library entries auto-generated
5. All agents tested on multi-domain tasks

### Secondary Mission
Audit legacy FalakTech projects for upgrade queue

**Target Deliverables:**
1. List all existing FalakTech projects
2. Agent scan of codebases (where available)
3. Upgrade recommendations generated
4. Priority ranking established

---

## Task Sequence

### Part 1: Agent Upgrade (4 hours)

**EXP-10: Gemini CLI + MCP GitHub (1.5h)**
- Install MCP GitHub server (Remote mode)
- Authenticate with GitHub PAT
- Test: Search "weather visualization python stars:>1000"
- Extract: Top 10 repos metadata
- Generate: references/research/weather-viz-patterns.md

**EXP-11: Claude Code + MCP GitHub (1.5h)**
- Install MCP GitHub server (Remote mode)
- Authenticate with GitHub PAT
- Test: Search "python logging best practices"
- Apply: Learned pattern to src/utils/logger.py
- Verify: Tests still pass, code improved

**EXP-12: MCP Memory Research (1h)**
- Find MCP Memory server documentation
- Test basic store/retrieve operations
- Assess: Can replace tasks/lessons.md?
- Decision: Go/No-Go for implementation
- Plan: Migration approach if viable

### Part 2: Product Planning (1 hour)

**Legacy Project Audit:**
- Review Tuan's project list (docs/LEGACY_PROJECTS.md)
- Scan codebases (if provided)
- Generate upgrade recommendations
- Estimate effort with vs without agent upgrade

**Documentation:**
- Create: docs/PRODUCT_STRATEGY.md
- Update: TASK_BOARD.md (pivot context)
- Commit: "Session 20: Strategic pivot to agent upgrade"

---

## Architecture Decisions

### MCP Integration
- **Mode:** Remote (not Local/Docker)
- **Scope:** Project-only (not global)
- **Auth:** GitHub Personal Access Token (90-day expiry)
- **Storage:** PyCharm project config (.idea/), NOT in git

### Pattern Library
- **Location:** references/github-patterns/
- **Format:** Markdown files per domain
- **Source:** Auto-extracted from top GitHub repos
- **Usage:** Agents cite patterns in code comments

### Memory Strategy
- **If viable:** Migrate lessons.md → Memory MCP
- **If not viable:** Keep lessons.md, add Memory for new learnings
- **Goal:** Zero file-reading overhead per session start

---

## Constraints

- DO NOT resume ERA5 tasks (paused until Session 25+)
- DO NOT commit GitHub PAT to git (use .gitignore)
- DO NOT install Local MCP servers (use Remote only)
- DO NOT modify existing agent role boundaries (yet)
- DO keep all agents on FREE tiers ($0 cost maintained)

---

## Success Criteria

By end of Session 20:
- ✅ Gemini can search GitHub repos
- ✅ Claude Code can reference repos
- ✅ Memory MCP decision made (Yes/No + plan)
- ✅ 3+ pattern documents generated
- ✅ 1+ pattern applied to existing code
- ✅ Legacy project audit complete
- ✅ Product strategy documented

If ALL ✅: Continue to Session 21 (pattern library expansion)  
If blocked: Reassess, possibly hybrid approach

---

## Notes for Agents

**To Gemini CLI:**
You are becoming a RESEARCH AGENT. Your new superpower: search 100M+ GitHub repos 
for best practices, then teach other agents what you learned.

**To Claude Code:**
You are becoming a PATTERN-AWARE BUILDER. Your new superpower: reference proven 
implementations while coding, not just following instructions blindly.

**To Junie:**
You remain EDITOR + TESTER + CLOSER + BACKUP BUILDER. Your role expands: you'll 
also verify that learned patterns are correctly applied and tests still pass.

**To All:**
This upgrade benefits EVERYONE. Gemini researches → Claude Code builds better → 
Junie tests smarter → ALL projects benefit. This is TEAM leveling up.

---