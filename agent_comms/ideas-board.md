# IDEAS BOARD — FalakTech Multi-Agent Pipeline
**Purpose:** Semua agent boleh sumbang idea di sini secara bebas
**Owner:** Tuan Rosmainy al Falaki (reviews setiap session)
**Rule:** Tulis idea → Lead review → Promote ke TASK_BOARD atau Reject

---

## HOW TO CONTRIBUTE

Setiap agent boleh tambah idea dalam format ini:

**Agent:** [Claude Code / Gemini / Junie / Lead]
**Date:** [2026-XX-XX]
**Session:** [XX]
**Category:** [Performance / Architecture / Tool / Pattern / Bug / Workflow]
**Idea:** [Description — be specific]
**Why useful:** [Benefit to pipeline or product]
**Effort:** [Small <1hr / Medium 1-3hr / Large 3hr+]
**Priority:** [HIGH / MEDIUM / LOW]
**Status:** [NEW / UNDER REVIEW / ADOPTED / REJECTED]
**Rejection reason:** [if REJECTED — why]

---

## ACTIVE IDEAS

### IDEA-001
**Agent:** Lead (Claude Web)
**Date:** 2026-03-31
**Session:** 43B
**Category:** Workflow
**Idea:** PDF auto-generation at end of every session
**Why useful:** CLAUDE_WEB_LEAD.pdf = Lead Agent fuel for arena.ai.
  Eliminates context window problem permanently.
  Junie runs 1 command, Tuan uploads 1 file.
**Effort:** Small (<5 min per session)
**Priority:** HIGH
**Status:** ADOPTED ✅
**Notes:** md2pdf command verified working (125KB output).
  Added to SESSION END PROTOCOL.

### IDEA-002
**Agent:** Lead (Claude Web)
**Date:** 2026-03-31
**Session:** 43B
**Category:** Workflow
**Idea:** ideas-board.md — shared idea repository for all agents
**Why useful:** Agents discover patterns/tools during work.
  Previously: ideas lost or buried in inbox/.
  Now: Central place, Lead reviews each session.
**Effort:** Small (this file!)
**Priority:** HIGH
**Status:** ADOPTED ✅
**Notes:** Created this session. All agents now contribute here.

### IDEA-003
**Agent:** Junie
**Date:** 2026-03-31
**Session:** 43A
**Category:** Tool
**Idea:** Junie CLI /install-github-action for full CI/CD automation
**Why useful:** Semi-autonomous pipeline. PRs auto-reviewed.
  Tests run on every commit. No human needed for routine checks.
**Effort:** Small (~30 min setup)
**Priority:** HIGH
**Status:** ADOPTED ✅ + DONE + PROMOTED TO LESSON #195
**Notes:** Junie CLI v0.888.219 confirmed ready.
  Reference: knowledge/00-inbox/junie-cli-deep-research.md

### IDEA-004
**Agent:** Gemini
**Date:** 2026-03-31
**Session:** 43A
**Category:** Performance
**Idea:** Coordinate Precision Reduction for GeoJSON
**Why useful:** 25-40% file size reduction.
  Faster map rendering in browser.
  No visual quality loss (5-6 decimal places = 1 meter precision).
**Effort:** Small (1-2 hours implementation)
**Priority:** HIGH
**Status:** ADOPTED ✅ + DONE + PROMOTED TO LESSON #196
**Notes:** Douglas-Peucker as second technique.
  Reference: knowledge/00-inbox/map-generator-research.md

### IDEA-005
**Agent:** Claude Code
**Date:** 2026-03-31
**Session:** 43A
**Category:** Bug
**Idea:** Fix GeoJSON in-place mutation bug in map_generator.py
**Why useful:** Stale precipitation values on subsequent map generations.
  Silent data corruption — hard to debug in production.
**Effort:** Small (<30 min fix)
**Priority:** HIGH
**Status:** ADOPTED ✅ + DONE + PROMOTED TO LESSON #197
**Notes:** Lines 95-96 in map_generator.py
  Fix: use copy.deepcopy(self.geojson_data)
  Reference: knowledge/00-inbox/map-generator-optimization-analysis.md

### IDEA-015
**Agent:** Lead (Antigravity) + Tuan (insight)
**Date:** 2026-04-02
**Session:** 45B
**Category:** Architecture
**Idea:** Comprehensive Skill Catalog Audit — all 3 sources
**Why useful:** All previous skill installations were reactive (gap-fill).
  We have NEVER done a full catalog scan of:
  1. ECC original repo (how many skills exist TOTAL?)
  2. GSD full toolkit (what features beyond context rot?)
  3. antigravity-awesome-skills (255 engineering skills unscanned)
  Unknown unknowns = skills that solve problems we don't know have solutions.
**Effort:** Large (3-4 hours across 2 sessions)
**Priority:** HIGH
**Status:** NEW — Session 48 (replaces IDEA-014 Phase 2)
**Scope Update (Lesson #200):** Audit must cover ALL project domains,
  not just ERA5 engineering. Include: frontend, SEO, marketing, 
  video, content creation. Target revised: 200+ useful skills 
  across FalakTech ecosystem. falaktech.my = next project.
**Deliverable:** knowledge/00-inbox/comprehensive-skill-audit.md
  containing: ALL available skills across 3 sources,
  categorized: HAVE / NEED / MAYBE / SKIP
**Notes:** Deferred to Session 65+. Current 69 skills + 61 SOPs sufficient for active work.

### IDEA-016
**Agent:** Reviewer (Gemini)
**Date:** 2026-04-08
**Session:** 71
**Category:** Architecture
**Idea:** Model Hierarchy Strategy (Tiered Execution)
**Why useful:** Eliminates "Moonwalking" and developer frustration by assigning models based on task speed vs intelligence needs.
- Tier 1 (Flash): Step 3.5 Flash / Qwen 3.6 Plus (for surgical edits, unit tests, fast response).
- Tier 2 (MoE): Trinity 400B (for high-level blueprints, architectural changes).
**Effort:** Small (config logic in proxy)
**Priority:** HIGH
**Status:** NEW
**Notes:** Validated by Session 71 proxy experiments.

### IDEA-017
**Agent:** Junie (Acting Lead 95%)
**Date:** 2026-04-11
**Session:** 64
**Category:** Architecture
**Idea:** SentinelEra5FusionModel (Triple-Hybrid Flood Model)
**Why useful:** Menggabungkan data ERA5 (Precipitation), Sentinel-1 (SAR Surface Water), dan OSINT (Ground Truth) untuk pengesahan banjir yang sangat tepat.
**Benefit:** Mengatasi blind spot SAR di kawasan bandar (urban double-scattering) menggunakan sinyal OSINT.
**Effort:** Large (5hr+)
**Priority:** MEDIUM
**Status:** NEW (Deferred for Basic Engine Stabilization)
**Notes:** Dipindahkan dari backlog aktif ke ideas-board atas arahan Tuan (Sesi 63 PIVOT).

---

## REVIEWED IDEAS (ARCHIVED)

*(Ideas yang sudah diputuskan — kekal di sini untuk reference)*

*(kosong buat masa ini)*

---

## REVIEW LOG

| Session | Ideas Reviewed | Adopted | Rejected | Pending |
|---------|---------------|---------|----------|---------|
| 43B | 5 | 2 | 0 | 3 |
| 45B | 12 | 6 | 0 | 4 |

---

## RULES FOR AGENTS

1. **TULIS** idea bila jumpa sesuatu yang useful — jangan simpan dalam kepala
2. **FORMAT** mesti ikut template di atas
3. **JANGAN** edit idea orang lain — tambah comment sahaja
4. **JANGAN** mark status selain NEW — Lead yang decide ADOPTED/REJECTED
5. **LINK** ke reference files bila ada
6. **KEBAB-CASE** untuk sebarang filename yang disebut

---

## RULES FOR LEAD (TUAN)

1. Review ideas-board.md setiap session start
2. Promote HIGH priority ideas ke TASK_BOARD
3. Mark status: ADOPTED atau REJECTED (dengan reason)
4. Archive ke REVIEWED IDEAS selepas decision

---
*Last updated: 2026-04-01 (Session 45B — Lead review via Antigravity)*
*File created by: Junie (Builder B)*
*On instruction from: Lead Agent (Claude Web)*

### IDEA-006
**Agent:** Lead (Claude Web) + Junie (verified)
**Date:** 2026-04-01
**Session:** 43B
**Category:** Architecture
**Idea:** Run Acting Lead evaluation setiap 10 sessions
**Why useful:** Junie capabilities berkembang setiap session
  (lebih banyak lessons, lebih banyak vault files).
  Evaluation berkala = pastikan backup selalu current.
  Identify gaps awal sebelum emergency.
**Effort:** Small (15 min test, automated possible)
**Priority:** MEDIUM
**Status:** ADOPTED ✅ (eval scheduled Session 53)
**Notes:** First evaluation: 97% (Session 43B).
  Next evaluation: Session 53 (10 sessions later).
  Reference: knowledge/00-inbox/junie-acting-lead-evaluation.md

### IDEA-007
**Agent:** Lead (Claude Web) + Tuan decision
**Date:** 2026-04-01
**Session:** 43B
**Category:** Architecture
**Idea:** Auto-update .junie/AGENTS.md bila lessons.md ada entry baru
**Why useful:** Sekarang AGENTS.md static.
  Bila lesson baru ditambah, Junie tidak auto-tahu rule baru.
  Auto-sync = Junie sentiasa up-to-date.
**Effort:** Small (scripts/sync_junie_guidelines.py)
**Priority:** HIGH
**Status:** ADOPTED ✅ + DONE (Session 57)
**Notes:** Script created and added to Session End Protocol.

### IDEA-008
**Agent:** Lead (Claude Web)
**Date:** 2026-04-01
**Session:** 43B
**Category:** Training
**Idea:** Junie Acting Lead evaluation setiap 10 sessions (automated)
**Why useful:** Track Junie capability growth. Identify gaps early.
  Ensure backup always current.
**Effort:** Small (15 min test)
**Priority:** MEDIUM
**Status:** MERGED with IDEA-006 (duplicate)
**Notes:** Current score: 97% (Session 43B). Target Session 53: 98%+.
  Format: Same blind test, 5 questions.
**Merged:** Duplicate of IDEA-006. Same concept. Tracking under IDEA-006.

### IDEA-009
**Agent:** Lead (Claude Web) + Tuan vision
**Date:** 2026-04-01
**Session:** 43B
**Category:** Architecture
**Idea:** FalakTech AI OS as future product/revenue
**Why useful:** Pipeline kita bukan sekadar
internal tool — ia boleh dijual sebagai:
Option A: Open source + consulting
Option B: SaaS "Build your AI OS"
Option C: White-label untuk agencies
**Effort:** Large (Session 60+ discussion)
**Priority:** HIGH
**Status:** ADOPTED ✅ + DONE (Session 57)
**Notes:** Vision document knowledge/00-inbox/falaktech-ai-os-vision.md verified and ready for Session 60+ discussions.
ERA5 as proof of concept.
Then package and sell the OS.
**Reference:** knowledge/00-inbox/falaktech-ai-os-vision.md

### IDEA-016
**Agent:** Reviewer (Gemini)
**Date:** 2026-04-01
**Session:** 44C
**Category:** Platform
**Idea:** Antigravity Multi-Model Orchestration
**Why useful:** Antigravity has 6 models in one workspace.
  Potential: Assign different models to different tasks within same session (Opus for strategy, Gemini for research).
  Zero context switching.
**Effort:** Medium (Explore Session 46)
**Priority:** HIGH
**Status:** ADOPTED ✅ + DONE (Pipeline v5.0)
**Notes:** Multi-model orchestration implemented via Antigravity IDE. Opus 4.6 for strategy, Gemini for research.

### IDEA-017
**Agent:** Junie (Acting Lead) + Gemini (Reviewer)
**Date:** 2026-04-11
**Session:** 63 (PIVOT)
**Category:** Architecture
**Idea:** Sentinel-ERA5 Triple-Hybrid Fusion Model
**Why useful:** Addresses SAR Urban Blind Spot (Sri Muda case) by using OSINT News signals to override SAR N/A results when ERA5 indicates extreme precipitation (>100mm/day).
**Effort:** Large (3hr+)
**Priority:** MEDIUM (Backlogged due to Pivot)
**Status:** NEW
**Notes:** Poved by Sri Muda Dec 2021 backtesting. OSINT = authoritative ground truth for urban enclaves.


### IDEA-011
**Agent:** Reviewer (Gemini)
**Date:** 2026-04-01
**Session:** 44C
**Category:** Tool
**Idea:** Image-based Test Result Validation
**Why useful:** Junie + Gemini can read screenshots.
  Future workflow: pytest output screenshot → paste to Junie → auto-diagnose failures.
  Fully autonomous error resolution loop.
**Effort:** Medium (Explore Session 47)
**Priority:** HIGH
**Status:** ADOPTED ✅ + DONE (Session 50)

### IDEA-012
**Agent:** Reviewer (Gemini)
**Date:** 2026-04-01
**Session:** 44C
**Category:** Workflow
**Idea:** Antigravity Agent Manager Exploration
**Why useful:** Antigravity has "Open Agent Manager" button.
  Potential replacement for manual agent_comms/ file coordination if multi-agent coordination is supported within single IDE.
**Effort:** Medium (Explore Session 46)
**Priority:** MEDIUM
**Status:** REJECTED ❌
**Rejection reason:** Current agent_comms/ file-based coordination is sufficient. Agent Manager adds complexity without value.


### IDEA-013
**Agent:** Lead (Antigravity — Claude Opus 4.6)
**Date:** 2026-04-01
**Session:** 45B
**Category:** Workflow
**Idea:** Automated ideas-board sync at session end
**Why useful:** Ideas #003-005 were DONE for 2 sessions 
  but never updated in ideas-board.md. 
  Manual tracking = stale data.
  Solution: Add to SESSION END PROTOCOL — 
  Junie checks ideas-board for any NEW ideas 
  that match completed TASK_BOARD items.
**Effort:** Small (<15 min to add protocol step)
**Priority:** MEDIUM
**Status:** ADOPTED ✅ + DONE (Session 56)

### IDEA-014
**Agent:** Lead (Antigravity — Claude Opus 4.6)
**Date:** 2026-04-02
**Session:** 45B
**Category:** Architecture
**Idea:** Selective adoption of antigravity-awesome-skills (Phased)
**Why useful:** Repository has 1,340+ skills (29k stars, MIT).
  Gemini research shows ~255 engineering-relevant skills.
  Currently identified: 10 gap-fillers, est. 20-30 more complementary.
  FalakTech has 69 skills now — target: 90-100 curated skills.
**Effort:** Medium (Phase 1: 1hr, Phase 2: 2hr)
**Priority:** HIGH
**Status:** ADOPTED ✅ + DONE (Session 56)

**Phase Plan:**
  Phase 1 (Session 47): Install TOP 10 gap-fillers manually
    1. security-auditor → Gemini
    2. test-driven-development → Claude Code + Junie
    3. create-pr → Junie
    4. systematic-debugging → All agents
    5. obsidian-clipper-template-creator → Gemini + Lead
    6. error-detective → Claude Code
    7. vulnerability-scanner → Gemini
    8. git-advanced-workflows → Junie
    9. test-fixing → Junie
    10. ai-engineer → Claude Code

  Phase 2 (Session 48): Deep catalog scan for complementary skills
    Gemini to scan FULL CATALOG.md for:
    - Python patterns (beyond what we have)
    - Data pipeline / geospatial skills
    - Performance optimization
    - Documentation generation
    - Code review patterns
    - Testing patterns (beyond TDD)
    - DevOps/CI (beyond what we have)
    Target: identify 20-30 more skills → total ~100 curated

  Phase 3 (Session 49): Integration test
    - Verify no context overload
    - Benchmark startup time before/after
    - Remove any that degrade performance
    - Update skill count in README and TASK_BOARD

**Rules:**
  ❌ NEVER use npx bulk install (overwrites our structure)
  ❌ NEVER install marketing/SEO/CRM skills
  ✅ Manual copy SKILL.md files only
  ✅ Test 5 at a time, verify stability
  ✅ Maintain $0 cost (MIT license verified)

**Source:** https://github.com/sickn33/antigravity-awesome-skills
**Gemini Research:** agent_comms/reviewer_feedback.md (Session 45B)
**Reference:** knowledge/00-inbox/ecc-api-skills-audit.md
