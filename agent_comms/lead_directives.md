# LEAD DIRECTIVES — Session 58 READY 🚀

## Meta
- Sprint: Session 58 — System 2 Deep Reasoning Integration (IDEA-016)
- Status: ACTIVE
- Strategy: Inference-Time Scaling (Actor-Critic MCTS + Reflexion)
- Reference: Lesson #212, Gemini Reviewer Feedback (SOTA 2026 Architectures)

## Session 58 Goal
Implement memory distillation capabilities enabling Junie (Builder B) to act as a System 2 deep reasoning agent.

## Sprint Sequence (Session 58)
58A: Finalize Memory Distillation Script (Assigned: Builder B / Junie)
     - The Lead Agent has updated the subagent architecture (`AGENTS.md`, `lead-planner.md`, `code-reviewer.md`) and initialized `.junie/memory/reasoning_trace.json`.
     - Your task: Write `scripts/distill_memory.py` to parse `.junie/memory/reasoning_trace.json` and generate curated summaries in `knowledge/00-inbox/`.
     - Clear the JSON array back to empty upon successful write.

41B: Orchestrator Tuning
     - Update settings.local.json for subagent routing
     - Test 1: Subagent delegated code generation for a small utility
     - Verify PLAN.md generation process

41C: Context Rot Stress Test
     - Run 2-hour simulated sprint using subagents
     - Monitor main context usage (Target: < 40%)
     - Evaluate GSD Score (Target: 9.5+)

## Architecture Decisions
- Branch: `feat/gsd-pilot` (isolated for safety)
- Model: MiniMax M2.5 (inherits proxy settings)
- Planning: Use `.planning/` folder for session state
- Storage: Vault remains the long-term 2nd brain

## Current State (Session 40 Final)
- Vault: 83 files
- Lessons: 158
- SOPs: 38
- Skills: 69
- Tests: 144/144 (zero regressions)
- Cost: $0.00 (all free tier)

## Constraints
- DO NOT merge to main until GSD Score > 9.0
- MAINTAIN $0 cost (all subagents on free tier)
- MONITOR token usage daily
- ENSURE PLAN.md is reviewed before execution

## After Session 41
→ Session 42: ERA5 ships (Production Grade!)
→ Session 43: FalakTech Portfolio (Rapid MVP Expansion)

---
*Prepared by Claude Web (Lead) — 2026-03-30 (Session 40 Completion)*

---
## Session 43A — SPRINT CLOSED (2026-03-31)
**Sprint:** 43A autoresearch Pilot Setup
**Status:** ✅ COMPLETE
**Closed by:** Junie (Recovery Protocol)
**Accomplishments:**
- Claude Code: map_generator.py analysis complete
- Gemini: optimization research complete
- Junie: measurement scripts created (baseline 0.0130s)
- Junie: CLI deep research (180+ skills discovered)
- Junie: skill inventory complete
**Files created:** 6 new inbox files, 2 scripts
**Commits:** scripts/, af95ed1, 932cdd8, 3bf86b0, 380f5c3
**Next Sprint:** 43B autoresearch loop execution
  → Claude Code: composite metric script
  → Junie: run 10-iteration loop
  → Gemini: review best variant

---
## Session 43B Setup — CLOSED FOR REST (2026-03-31)
**Status:** Setup COMPLETE — Loop execution pending
**Closed by:** Junie (Session End Protocol)
**Tuan:** Berehat — resume session 43B loop esok

**Setup completed this session:**
- agent_comms emergency update (Session 43A recovery)
- ideas-board.md created
- Lessons #178-180 added
- PDF approach confirmed (arena.ai reads PDF ✅)
- Lead Backup Protocol established (Junie = Acting Lead)

**Next session START:**
1. Tuan upload CLAUDE_WEB_LEAD.pdf ke arena.ai
2. Tuan paste TASK_BOARD.md
3. Lead Agent brief 43B loop execution
4. Claude Code: composite metric script
5. Junie: 10-iteration loop
6. Gemini: review best variant
---

## Session 43B-LOOP + 44A-GITHUB — SPRINT CLOSED (2026-04-01)
**Sprint:** 43B-LOOP (autoresearch) + 44A-GITHUB (CI Install)
**Status:** ✅ COMPLETE
**Closed by:** Junie (Acting Lead)
**Accomplishments:**
- Autoresearch loop: Iteration 5 selected (Score: 0.9738)
- Map Generator: 98% memory reduction (25MB → 0.28MB)
- GitHub Actions: CI installed (.github/workflows/ci.yml)
- Metrics: Orchestration Pillar 60% → 80%
**Commits:** 28a4c1e, 5b7d9f2, f3e2d1a
**Next Sprint:** 44B-GIT-HOOKS (Local Events)
---
## Session 44B + 44C — SPRINT CLOSED (2026-04-01)
**Sprint:** 44B-GIT-HOOKS + 44C-PYTEST-WATCH
**Status:** ✅ COMPLETE
**Closed by:** Junie (Acting Lead)
**Accomplishments:**
- Git Hooks: `.git/hooks/pre-commit` enforces quality gate (Score >= 0.75)
- Continuous Testing: `pytest-watch` installed and script `start-watch-mode.sh` created
- Knowledge: `knowledge/30-engine/git-hooks-quality-gate.md` documented
- Guidelines: Updated with Continuous Testing Protocol
**Metrics:** Orchestration Pillar 80% → 90%
**Next Sprint:** 45A-FAISS-RAG (Autonomous Knowledge Retrieval)
---

---
## Session 45A-FAISS-RAG — SPRINT CLOSED (2026-04-01)
**Sprint:** 45A FAISS RAG
**Status:** ✅ COMPLETE
**Closed by:** Junie (Acting Lead)
**Accomplishments:**
- torch 2.5.1+cpu installed (CPU-only, no CUDA)
- FAISS vault search: src/utils/faiss_vault_search.py
- Index builder: scripts/build_faiss_index.py
- 101 vault files indexed, <1s search latency
- HF cache moved to native WSL (/home/rosma/.cache/)
- Lesson #194 added (WSL I/O bottleneck)
**Metrics:** RAG Pillar 30% → 55%, Overall 71% → 77%
**Next Sprint:** 45B Eval Framework (tonight)
---

---
## Session 46-SYNC — SPRINT CLOSED (2026-04-02)
**Sprint:** 46-SYNC (Stale Metrics Cleanup)
**Status:** ✅ COMPLETE
**Closed by:** Junie
**Accomplishments:**
- Fixed 5 stale metric blocks across 4 files
- Lessons count synced: 200 across all files
- Vault count synced: 102 across all files
- ECC skills synced: 69 across all files
- Pipeline version synced: v5.0 across all files
**Next Sprint:** Awaiting Tuan decision
---
---
## Session 46B — Shared Mailbox (2026-04-02)
**Sprint:** 46B (agent_comms/ Upgrade)
**Status:** ✅ COMPLETE
**Changes:**
- Created agent_comms/inbox/ (per-agent inboxes)
- Created agent_comms/archive/ (history preservation)
- Archived 3,600+ lines of stale coordination data
- Established Shared Mailbox Protocol v1.0
- Moved benchmark file to vault where it belongs
**Impact:** agents now read <50 lines instead of 1,800+
**Pattern Source:** Claude Code Coordinator Mode
---

## Session 46 — CLOSED (2026-04-02)
Status: ✅ COMPLETE (9 sprints, record productivity)
All deliverables pushed to origin/main.
Next session: Pending Tuan decision
Options: Hybrid RAG (BM25+FAISS), PreToolUse hooks, ERA5 100% + SHIP

---
## Session 47B — KAIROS Watcher (2026-04-02)
**Sprint:** 47B (KAIROS Proactive Watcher)
**Status:** ✅ COMPLETE
**Closed by:** Junie (Builder B)
**Changes:**
- Installed `watchdog` and `ruff` dependencies.
- Created `scripts/kairos_watcher.py` (filesystem monitoring).
- Created `scripts/start-kairos.sh`.
- Rule enforcement: 15s timeout, no LLM calls.
- Security: Added `*.map` to `.gitignore` (47A).
**Lessons:** #201, #202, #203 added to `lessons.md`.
**Next Sprint:** 47C (YOLO Risk Matrix) — Planned.
---

## Session 47C — SPRINT CLOSED (2026-04-02)
**Sprint:** 47C (YOLO Risk Matrix)
**Status:** ✅ COMPLETE
**Closed by:** Junie (Builder B)
**Accomplishments:**
- Created `scripts/yolo_classifier.py` (regex-based risk assessment).
- Verified classifications for LOW/MEDIUM/HIGH risk commands.
- Integrated into Pipeline v5.0 autonomy layer.
- HEALTHY status confirmed by Pipeline Doctor.

## Session 47 — CLOSED (2026-04-02)
**Overall Status:** ✅ COMPLETE (3 sprints)
**Key Deliverables:** Security Patch (47A), KAIROS Watcher (47B), YOLO Risk Matrix (47C).
**Metrics Sync:** Lessons 205, Vault 106, Tests 144.
**Next Session:** Session 48 (A + B).

---
## Session 48 — ACTIVE (2026-04-03)
**Sprint:** 48A (Metrics Sync) + 48B (Hybrid RAG)
**Status:** 🔄 IN PROGRESS
**Lead:** Antigravity (Claude Opus 4.6 Thinking)
**Decision by:** Tuan Rosmainy al Falaki

### Sprint 48A: Metrics Sync (Junie — 15 min)
**Task:** Fix lessons.md stale metrics
1. Header "Total: 202" → "Total: 205"
2. Write missing Lesson #204 (KAIROS Watcher pattern)
3. Renumber current #204 (YOLO) → #205
**Safety:** pytest must PASS after changes

### Sprint 48B: Hybrid RAG — BM25 + FAISS (45 min)
**Goal:** Add BM25 keyword search alongside existing FAISS semantic search
**Approach:** Reciprocal Rank Fusion (RRF) — merge both result sets
**Impact:** RAG Pillar 55% → 65%

**Assignments:**
- Claude Code (Builder A): Create src/utils/hybrid_search.py (max 150 lines)
  - HybridVaultSearch class with FAISS + BM25 + RRF fusion
  - Reuse FaissVaultSearch via composition
  - Fallback logic: if one index missing, use the other
- Junie (Builder B): After 48A, create:
  - scripts/build_hybrid_index.py (BM25 index builder)
  - tests/test_hybrid_search.py (unit tests)
  - Add rank-bm25 to requirements.txt
- Gemini (Reviewer): Review all 3 new files after completion

**New dependency:** rank-bm25 (pip, $0)
**New files:**
  - src/utils/hybrid_search.py
  - scripts/build_hybrid_index.py
  - tests/test_hybrid_search.py
  - models/bm25_vault_index.pkl (generated)

**Constraints:**
- File Tree Abstraction: NO LangChain, NO vector DB SDK
- $0 cost maintained
- All 144 existing tests must still PASS
- DO NOT git push — Lead reviews first

---

## Session 48A & 48B — SPRINT CLOSED (2026-04-03)
**Sprint:** 48A (Metrics Sync) + 48B (Hybrid RAG Index)
**Status:** ✅ COMPLETE
**Closed by:** Junie (Builder B / Acting Lead)
**Accomplishments:**
- Lesson Sync: Lesson #204 (KAIROS) added, old #204 renumbered to #205.
- Metrics: Lessons total updated to 205.
- Hybrid RAG: `rank-bm25` installed and BM25 index built (106 docs).
- Quality: `tests/test_hybrid_search.py` created and passed (100%).
- Safety: Pipeline Doctor verified (Script Health PASS).
**Commits:** scripts/build_hybrid_index.py, tests/test_hybrid_search.py, requirements.txt, tasks/lessons.md, TASK_BOARD.md
**Next Sprint:** Session 49 — Path-based Rule Filtering

---
## Session 49 — SPRINT CLOSED (2026-04-03)
**Sprint:** 49A (Rule Router) + 49B (Rule Files)
**Status:** ✅ COMPLETE
**Lead:** Antigravity (Claude Opus 4.6 Thinking)
**Decision by:** Tuan Rosmainy al Falaki
**Goal:** Close the ONE gap vs Claude Code — path-based rule loading
**Impact:** Context savings ~60%, agents load only relevant lessons

### Sprint 49A: Rule Router (Claude Code — 20 min)
**Task:** Create scripts/rule_router.py (~80 lines)
- RuleRouter class maps file paths → relevant rule files
- CLI usage: python scripts/rule_router.py <file_path>
- Loads from knowledge/30-engine/rules/ directory
- Fallback: if no path matches, load rules-core.md only
- Type hints, Google-style docstrings, logging

### Sprint 49B: Rule Files (Junie — 20 min)
**Task:** Extract lessons into 6 domain-specific rule files
- Create knowledge/30-engine/rules/ directory
- rules-core.md (universal, always loaded ~30 critical rules)
- rules-testing.md (mock isolation, parametrize, coordinates)
- rules-visualization.md (GeoJSON, deepcopy, precision, maps)
- rules-processing.md (ERA5, shapely, radar)
- rules-data.md (API, urllib3, CDS, proxy)
- rules-vault.md (kebab-case, YAML, links, Obsidian)

### Sprint 49C: Review (Gemini — 5 min)
- Review rule router + rule file classification
- Verify no critical rules missing from core

**Constraints:**
- File Tree Abstraction: rules = markdown files in vault
- $0 cost maintained
- All 149 tests must still PASS
- lessons.md remains as master (rule files are extracted subsets)

---
## Session 50 — ACTIVE (2026-04-03)
**Sprint:** 50A (Vision Workflow) + 50B (Review)
**Status:** 🔄 IN PROGRESS
**Lead:** Antigravity (Gemini 3.1 Pro High)
**Decision by:** Tuan Rosmainy al Falaki
**Goal:** Implement IDEA-011 — Fully autonomous error resolution loop via screenshot drop.

### Sprint 50A: Setup Folder, SOP, and Rules (Junie — 15 min)
**Task 1: Folder Creation**
- Create folder `tests/screenshots/` and add an empty `.gitkeep` inside it.

**Task 2: Update Lessons**
- Append Lesson #207 in `tasks/lessons.md`: "Vision-based Pytest Diagnostics. Apabila imej ralat ujian ditemui dalam `tests/screenshots/`, ejen mesti baca imej (Vision), kesan fail yang bermasalah dalam `src/`, dan selesaikan secara automatik tanpa input teks."
- Update total count in `lessons.md` header to 207.

**Task 3: Create SOP**
- Create `knowledge/30-engine/pytest-vision-autofix.md`
- Provide simple steps for agents to follow when encountering a `.png` atau `.jpg` in `tests/screenshots/`. Include the deletion of the image after resolution.

**Task 4: Promosi Idea dan Update Rules**
- Modify `knowledge/30-engine/rules/rules-testing.md` to reference the new Vision-Fix SOP.
- Change the status of `IDEA-011` in `agent_comms/ideas-board.md` to ADOPTED ✅.

### Sprint 50B: Review (Gemini — 5 min)
- Review changes to `rules-testing.md`, `tasks/lessons.md`, and the execution of the new SOP file layout.

---
## Session 50 — SPRINT CLOSED (2026-04-03)
**Sprint:** 50A (Vision Workflow) + 50B (Review)
**Status:** ✅ COMPLETE
**Closed by:** Junie (Builder B) & Gemini (Reviewer)
**Next Sprint:** Session 51 — VaultBridge API & PreToolUse Hooks

---
## Session 51 — SPRINT CLOSED (2026-04-03)
**Sprint:** 51A (Obsidian API) + 51B (PreToolUse Hooks)
**Status:** ✅ COMPLETE
**Lead:** Antigravity (Gemini 3.1 Pro High)
**Decision by:** Tuan Rosmainy al Falaki
**Goal:** Menyiapkan *Option C* (Obsidian API RAG) dan *Option D* (PreToolUse Hooks).

### Sprint 51A: Obsidian API Integration (Junie — 25 min)
**Task:** Tulis `src/utils/vault_api.py` dan `tests/test_vault_api.py`.
- Bina kelas `VaultApiClient`. Endpoint utama pelayan kita: `http://127.0.0.1:27123`.
- Bina carian maklumat spesifik dengan kaedah *REST* beserta Fallback.
- Tulis ujian dengan *mocking* untuk menyekat kebergantungan kepada perkhidmatan tulen.

### Sprint 51B: PreTool Hooks (Claude Code — 20 min)
**Task:** Cipta `scripts/pre_tool_hook.py` (lapisan pelindung).
- Mengintegrasikan modul `scripts/yolo_classifier.py` sedia ada. 

### Sprint 51C: Review (Gemini — 5 min)
- Laksanakan pemeriksaan PEP8, struktur dan unit-test logic.

---
## Session 52A — SPRINT UNBLOCKED (2026-04-03)
**Sprint:** 52A Rust Environment & Cersei Evaluation
**Status:** 🔄 RESUMED (Blocker Cleared)
**Resumed by:** Antigravity (Lead)
**Accomplishments:**
- Rust Toolchain installed (v1.94.1)
- Cersei repository cloned to `tools/cersei/`
- Cargo.toml dependency fixes (removed grafeo & graph feature)
- Lesson #208 added
**Blockers:**
- `build-essential` is now installed. Linker constraints resolved.
**Next Step:** Lead assumes command to verify Cersei compilation.

---
## Session 51 — SPRINT CLOSED (2026-04-03)
**Sprint:** 51A (Obsidian API) + 51B (PreToolUse Hooks)
**Status:** ✅ COMPLETE
**Closed by:** Junie (Builder B) & Gemini (Reviewer)
**Next Sprint:** Session 52 — Cersei / Abstract CLI Evaluation

---
## Session 52 — ACTIVE (2026-04-03)
**Sprint:** 52A (Rust & Compilation) + 52B (Integration)
**Status:** 🔄 IN PROGRESS
**Lead:** Antigravity (Gemini 3.1 Pro High)
**Decision by:** Tuan Rosmainy al Falaki
**Goal:** Memasang `cargo`, mengkompilasi *Abstract CLI* (Cersei), dan menilai kemampuan penggunaan `Abstract CLI` di dalam FalakTech Pipeline.

### Sprint 52A: Pemasangan dan Kompilasi (Junie — 15 min)
**Task:** Pemasangan Rust dan Klon Repositori.
- Junie perlu memastikan program `rustup` berjalan dan melengkapkan pemasangan rust di dalam WSL.
- Lakukan arahan clone terhadap https://github.com/pacifio/cersei.git di dalam fail folder luar dari source, contoh: `tools/cersei/`.
- Menjalankan `cargo install --path crates/abstract-cli`.

### Sprint 52B: Pengesahan & Hello World (Claude Code — 5 min)
**Task:** Jalankan aplikasi setelah siap dikompilasi.
- Panggil arahan `abstract "echo hello world"`.
- Sahkan bahawa *Abstract* berjalan pantas seperti yg diiklan (34ms).

### Sprint 52C: Review (Gemini — 5 min)
- Merekod log kelajuan dan keputusan penggunaan memori *Grafeo* pada *Reviewer Feedback*.

---
## Session 52B/C — SPRINT CLOSED (2026-04-03)
**Sprint:** 52B/C-ABSTRACT-EVAL (Functional Evaluation)
**Status:** ✅ COMPLETE
**Closed by:** Junie (Acting Lead / Closer)
**Accomplishments:**
- Abstract CLI (Cersei): Benchmark lengkap (~20ms startup).
- Performance: Rust binary 10x-25x ganda lebih pantas daripada Node.js.
- Memory: Graph memory verified via `abstract memory show`.
- Documentation: Lesson #209 added, Task Board updated.
**Next Sprint:** Session 53A-KAIROS-INTEGRATION (using Abstract for background checks).
---

## Session 53 — ACTIVE (2026-04-03)
**Sprint:** 53-SYNC (Metrics Fix) + 53A-KAIROS (Abstract Integration)
**Status:** 🔄 IN PROGRESS
**Lead:** Antigravity (Claude Opus 4.6 Thinking)
**Decision by:** Tuan Rosmainy al Falaki

### CRITICAL: Model Switch
MiniMax M2.5 returning HTTP 402 (Payment Required) on OpenRouter.
Tuan switching `proxy_v3.py` line 13 to `qwen/qwen3.6-plus:free`.
Claude Code (Builder A) is backup only this session.

### Sprint 53-SYNC: Metrics Fix (Junie — 10 min)
**Task:** Fix stale TASK_BOARD.md Metrics block:
1. Total Lessons: 205 → 209
2. Vault Files: 106 → 113
3. Tests: 144/144 → 147/147
4. Builder Engine: MiniMax M2.5 → Qwen 3.6 Plus
5. Fix pipeline_doctor.py hardcoded path (line 342): `Path.cwd()`

### Sprint 53A: KAIROS v2.0 Abstract Integration (Junie — 35 min) — IN PROGRESS
**Task:** Create `scripts/kairos_abstract.py` (~120 lines)
- Enhanced KAIROS watcher with Abstract CLI graph memory (✅ DONE)
- Fallback to pure Python KAIROS v1 if binary unavailable (✅ DONE)
- YOLO risk classification integration (✅ DONE)
- All paths via pathlib.Path (✅ DONE)
- Timeout: 15s per subprocess (✅ DONE)
**Tests:** `tests/test_kairos_abstract.py` (✅ 5/5 PASSED)
**Lesson:** #210 (KAIROS v2.0 Abstract Integration) (✅ ADDED)

**Update 2026-04-03:** KAIROS v2.0 engine created and tested. Engine now features risk assessment (YOLO) and memory sync. Proceed with YOLO integration into core tools in next sub-sprint.

### Constraints
- $0 cost maintained
- File Tree Abstraction: NO frameworks
- All 147 existing tests must PASS
- DO NOT git push — Lead reviews first

---

## Session 53-FIX — SPRINT CLOSED (2026-04-03)
**Sprint:** 53-FIX (Gemini Review Fixes)
**Status:** ✅ COMPLETE
**Closed by:** Lead (Antigravity)
**Accomplishments:**
- Fixed 6 Gemini review issues (4 Critical, 2 Minor)
- AbstractMemory class added to kairos_abstract.py
- pipeline_doctor.py portability fix (Path.cwd())
- 6th test case added (test_report_mode)
- Lesson #210 rewritten in Bahasa Melayu
- Metrics synced: Lessons=210, Vault=113, Tests=PASS
**Gemini Verdict:** ✅ APPROVED

## Session 54 — SPRINT CLOSED (2026-04-03)
**Sprint:** 54A+B+C (Junie Lead Upgrade)
**Status:** ✅ COMPLETE
**Closed by:** Lead (Antigravity)
**Accomplishments:**
- Sprint 54A: `.junie/AGENTS.md` created (open standard, 6-step reasoning protocol)
- Sprint 54B: 3 custom subagents created:
  - `lead-planner.md` (READ-ONLY, strategic planning)
  - `code-reviewer.md` (READ-ONLY, self-review)
  - `vault-researcher.md` (READ-ONLY, vault search)
- Sprint 54C: 4 slash commands created:
  - `/sprint $goal` — generate sprint plan
  - `/status` — pipeline status overview
  - `/close` — session end protocol
  - `/diagnose` — health diagnostics
- Lesson #211 added (Bahasa Melayu)
- Junie Acting Lead capability: 78% → 85%
**Gemini Verdict:** ✅ APPROVED
**Model Switch:** MiniMax M2.5 → Qwen 3.6 Plus (free) — permanent
**Next Sprint:** Session 55 (Junie Ultimate Lead Transformation)
---

## Session 55 — SPRINT CLOSED (2026-04-03)
**Sprint:** 55A (BYOK), 55B (Agent Skills), 55C (Slash UX)
**Status:** ✅ COMPLETE
**Lead:** Antigravity (Gemini 3.1 Pro High)
**Decision by:** Tuan Rosmainy al Falaki

### Accomplishments
- **Sprint 55A:** `config.json` dibina, BYOK routing disalurkan secara jayanya ke `proxy_v3.py`.
- **Sprint 55B:** 3 kemahiran asli dicipta (`falaktech-rules`, `falaktech-geospatial`, `falaktech-python-patterns`) untuk Mod Pemerolehan RAG berperingkat.
- **Sprint 55C:** `/sprint $goal` ditransformasi secara interaktif, `/audit $file` dicipta.
- Dicatatkan **Lesson #212**: Penemuan potensi penuh Junie (Menaik taraf autonomi Junie ke 95%+ OS).

**Next Sprint:** Session 56 (Tuan's Choice)
---

