---
# 📋 TASK BOARD — ERA5 Cuaca Malaysia

**Last Updated:** 19 Mac 2026
**Current Phase:** Phase 1 MVP — Radar Hujan Malaysia (Sprint 5)
**Status:** 🎯 Sprint 5 COMPLETE
**Completed:** 9
**Progress:** 64%

---

## 🔥 ACTIVE

(Tasks sedang dikerjakan)

(Kosong — tiada task aktif)

---

## 👀 REVIEW

(Tasks siap, tunggu review)

(Kosong — all reviewed items moved to DONE)

---

## 📥 DONE

(Tasks yang sudah siap dan di-review)

1. **MVP-01:** Project structure and constants
   - File: src/utils/constants.py
   - Define MALAYSIA_BBOX, STATE_NAMES, paths
   - **Status:** ✅ DONE

2. **MVP-02:** Configure ERA5 API credentials
   - File: src/config.py
   - Handle .cdsapirc and environment variables
   - **Status:** ✅ DONE

3. **MVP-03:** Implement ERA5 data downloader
   - File: src/data_sources/era5_api.py
   - Download NetCDF from CDS API
   - **Status:** ✅ DONE

4. **MVP-05:** GeoJSON Loader ✅
   - **Completed:** 2026-03-16
   - **Files:** src/processing/__init__.py, src/processing/geojson_handler.py (187 lines)
   - **Notes:** 16 states loaded, shapely point-in-polygon, sorted by area ascending for enclave states (KL/PJY/LBN)

5. **MVP-06:** Radar Data Processor ✅
   - **Completed:** 2026-03-16
   - **Files:** src/processing/radar_processor.py (225 lines)
   - **Notes:** ERA5 NetCDF to radar format, metres to mm, 5-level intensity classification, @staticmethod for pure functions

6. **MVP-07:** Map generator ✅
   - **Completed:** 2026-03-16 (Refined 2026-03-17)
   - **Files:** src/visualization/map_generator.py, src/utils/constants.py, tests/test_map_generator.py
   - **Notes:** Interactive Folium map with GeoJSON overlay, precipitation coloring, and legend. 100% test pass. Reviewed & Approved.

8. **MVP-08:** Static PNG exporter ✅
   - **Completed:** 2026-03-19 (Session 19)
   - **Files:** src/visualization/static_exporter.py (292 lines), tests/test_static_exporter.py (10 tests)
   - **Notes:** Matplotlib-based export with MultiPolygon support, state labels, colorbar, memory leak prevention (plt.close). Built by Claude Code.

9. **MVP-09:** Main application entry (app.py) ✅
   - **Completed:** 2026-03-19 (Session 19)
   - **Files:** app.py (root), tests/test_app.py (12 tests)
   - **Notes:** CLI orchestrator with argparse. Flags: --date, --output-dir, --format, --states, --verbose. Full pipeline integration. Built by Junie (backup builder, Claude Code stalled).

10. **MVP-10:** Python logging system ✅
    - **Completed:** 2026-03-19 (Session 19)
    - **Files:** src/utils/logger.py, tests/test_logger.py (5 tests)
    - **Notes:** Console + rotating file handlers (5MB, 3 backups). Duplicate handler prevention. DEBUG/INFO levels. Built by Junie (backup builder).

8. **MVP-14:** Create requirements.txt ✅
   - **Completed:** 2026-03-16
   - **Files:** requirements.txt
   - **Notes:** All dependencies pinned. UTF-8 without BOM.

11. **EXP-09:** Junie MCP GitHub Integration ✅
    - **Completed:** 2026-03-19 (Session 19 extended)
    - **Setup:** Remote mode via GitHub Copilot MCP endpoint
    - **Scope:** Project-only (era5-cuaca-malaysia)
    - **Tests Performed:**
      - ✅ get_repo() — Retrieved full file tree structure
      - ✅ list_commits() — Got 5 recent commits (all Session 19)
      - ✅ list_issues() — Confirmed 0 open issues
    - **Capabilities Unlocked:** Full GitHub API access (repos, commits, issues, PRs, workflows, search)
    - **Token:** 90-day expiry (renew at https://github.com/settings/tokens)
    - **Config:** Stored in PyCharm project settings (.idea/)

---

## 📥 BACKLOG

(Tasks dalam pipeline)

### Phase 1 MVP — Radar Hujan Malaysia (12 tasks)

6. **MVP-04:** Add MET Malaysia scraper (optional)
   - File: src/data_sources/met_malaysia.py
   - Scrape radar images
   - Fallback if ERA5 fails
   - **Dependencies:** MVP-01
   - **Assigned:** Builder
   - **Priority:** Low

#### Application
(Kosong - moved to DONE)

#### Testing
11. **MVP-11:** Unit tests for data sources
    - Test ERA5 API connection
    - Test proxy functionality
    - Mock API responses
    - **Dependencies:** MVP-03
    - **Assigned:** Builder

12. **MVP-12:** Unit tests for processing
    - Test GeoJSON parsing
    - Test radar processor
    - Verify state boundaries
    - **Dependencies:** MVP-06
    - **Assigned:** Builder

#### Documentation
13. **MVP-13:** Update README.md
    - Installation steps
    - Usage examples
    - Configuration guide
    - **Dependencies:** MVP-09
    - **Assigned:** Builder

---

## ✅ DONE (EXPLORATIONS & BASELINE)

(Completed exploration tasks)

### MVP-01 — Setup project structure ✅
- **Completed:** 2026-03-14
- **Files:** src/config.py, src/utils/constants.py
- **Notes:** State names match GeoJSON (W.P. prefix), logging fixed (print→logger), COLOR_MAP added, BBOX format documented

### MVP-02 — Configure ERA5 API credentials ✅
- **Completed:** 2026-03-15
- **Files:** src/config.py (get_cds_client function added)
- **Notes:** Reads from ~/.cdsapirc or CDS_API_KEY env var. cdsapi v0.7.7 in requirements.txt. Direct CDS connection (no proxy)

### MVP-03 — ERA5 data downloader ✅
- **Completed:** 2026-03-15
- **Files:** src/data_sources/__init__.py, src/data_sources/era5_api.py (222 lines)
- **Notes:** ERA5Downloader class, 3-retry exponential backoff (2s, 4s, 8s), cleanup partial downloads, direct cdsapi (no proxy), logging throughout

### EXP-01 — Explore ACP Registry ✅
- **Completed:** 2026-03-15
- **Location:** PyCharm → Settings → Tools → AI Assistant → Agents
- **Result:** 24 agents found. Installed: Qwen Code (free, auth done), Cline, Kilo, OpenCode. Updated: Gemini CLI v0.33.1

### Documentation Consolidation
- **B1:** CLAUDE.md expanded ✅
- **B2:** GEMINI.md expanded ✅
- **B3:** .junie/guidelines.md created ✅
- **B4:** TASK_BOARD.md populated ✅
- **B5:** docs/PROJECT.md created ✅
- **B6:** docs/SPECS.md created ✅
- **B7:** docs/TROUBLESHOOTING.md created ✅
- **B8:** Project Cleanup (Archived old docs, deleted redundant scripts) ✅

---

## 📝 DECISIONS LOG

| Date | Decision | Rationale | Impact |
|------|----------|-----------|--------|
| 13 Mac 2026 | Consolidate 6 docs → 3-tier system | Reduce overlap 70-90% → 0% | Agent efficiency ⬆️ |
| 13 Mac 2026 | Use agent_comms/ for inter-agent communication | Clear handoff protocol | Reduced confusion |
| 13 Mac 2026 | Phase 1 MVP: Radar only (no forecast) | Scope control, faster delivery | Ship sooner |
| 15 Mac 2026 | proxy_v3.py is AI proxy only | Builder discovered it routes Claude Code through StepFun, not ERA5 | Fixed all blueprints |
| 15 Mac 2026 | ERA5 uses direct cdsapi | No proxy needed for weather data downloads | Simplified architecture |
| 15 Mac 2026 | ACP Registry = Agents page | Found in PyCharm Settings → Tools → AI Assistant → Agents | 24 agents available |
| 15 Mac 2026 | Qwen Code = free backup agent | Self-contained with free tier, unlike Cline/Kilo/OpenCode | Team expanded to 5 |
| 15 Mac 2026 | Junie = Gemini 3 Flash (1M tokens) | Full power agent, not just editor | Pipeline upgrade: Junie can write tests + run them |
| 15 Mac 2026 | Brave search in Junie | ctrl+b enables Brave search engine | Dual search: web_search + Brave |
| 18 Mac 2026 | Universal learning protocol | All agents read tasks/lessons.md | Consistent knowledge |
| 18 Mac 2026 | Junie = backup builder | Claude Code 429, Junie built MVP-07 | Pipeline resilience |
| 18 Mac 2026 | .venv Python 3.11.9 | NumPy 2.4 incompatible with 3.10 | Stable environment |
| 18 Mac 2026 | python -m pip always | pip launcher hardcoded wrong path | Reliable installs |
| 15 Mac 2026 | Pipeline v2.0: AI + IDE combined | PyCharm inspections catch what AI cannot | Tuan = final inspector, not just dispatcher |
| 15 Mac 2026 | PyCharm has unexplored potential | Only using agent hosting + terminal | Scientific Mode, HTTP Client, Inspections to explore |
| 15 Mac 2026 | Pipeline v2.1: Remove PowerShell step | Claude Code + Junie can do git/test/install | Pipeline 6 steps → 4 steps |
| 16 Mac 2026 | Sort polygons by area ascending | Federal territories are enclaves inside larger states | Correct KL/PJY/LBN identification |
| 16 Mac 2026 | shapely + json only, no geopandas | Lighter dependency, sufficient for needs | Faster install, smaller footprint |
| 16 Mac 2026 | @staticmethod for pure methods | PyCharm inspection cleanup | Cleaner code, explicit intent |
| 16 Mac 2026 | .idea/ removed from git tracking | IDE config should not be in repo | Cleaner repository |
| 16 Mac 2026 | Claude Code = Step 3.5 Flash (FREE) | proxy_v3.py routes to stepfun/step-3.5-flash:free on OpenRouter | No cost restriction, maximize usage |
| 16 Mac 2026 | All agents FREE | Claude Web (arena), Code (OpenRouter free), Gemini (daily cap), Junie (PyCharm) | Zero budget concern |
| 16 Mac 2026 | Pipeline v2.3 → v2.4 | Claude Code FREE means no need to restrict | Claude Code = main workhorse |
| 16 Mac 2026 | Junie WSL no internet | ping google.com 100% loss, DNS fails | Claude Code = sole push agent |
| 16 Mac 2026 | Junie WSL venv created | .venv-wsl with Python 3.12, all deps installed | pytest reliable in WSL |
| 17 Mac 2026 | Core features = Nemotron VL | Chat only for images, coding via terminal agents | Image reading FREE in IDE |
| 17 Mac 2026 | Codex = SKIP | Needs paid OpenAI API key | Not viable for $0 pipeline |
| 17 Mac 2026 | Qwen Code = backup chat only | CLI broken, chat works | Viable for simple tasks |
| 19 Mac 2026 | Junie backup builder used twice (MVP-07, MVP-09+10) | Claude Code stalled on multi-file test loops | Pipeline v2.6 resilience confirmed |
| 19 Mac 2026 | PyCharm inspection shows false positives | 45/45 tests pass but 7 "unresolved reference" errors | Tests are source of truth, not IDE inference |

---

## 🎯 NEXT PRIORITIES

1. Sprint 6: MVP-11 (Unit tests — data sources) + MVP-12 (Unit tests — processing)
2. Sprint 7: MVP-13 (README.md) + MVP-14 (requirements.txt final)
3. Phase 1 MVP COMPLETE by Session 20-21 🏁

---

## 📊 METRICS

- **Total Tasks:** 14
- **Completed:** 9 (MVP-01,02,03,05,06,07,08,09,10)
- **In Progress:** 0
- **Backlog:** 5 (MVP-04,11,12,13,14)
- **Review:** 0
- **Blocked:** 0
- **Progress:** 64%

---

## 🔗 QUICK LINKS

- **Builder Output:** `agent_comms/builder_output.md`
- **Reviewer Feedback:** `agent_comms/reviewer_feedback.md`
- **Editor Fixes:** `agent_comms/editor_fixes.md`
- **Lead Directives:** `agent_comms/lead_directives.md`
- **Project Docs:** `docs/PROJECT.md`
- **Tech Specs:** `docs/SPECS.md`

---

## 🔍 EXPLORATION BACKLOG

### EXP-01: Explore ACP Registry ✅ DONE
- **Completed:** 2026-03-15
- **Location:** PyCharm → Settings → Tools → AI Assistant → Agents
- **Result:** 24 agents total. Installed: Qwen Code (free tier, auth done), Cline, Kilo, OpenCode. Updated: Gemini CLI v0.33.1
- **Key finding:** Cline/Kilo/OpenCode are agent FRAMEWORKS (need LLM API keys). Qwen Code is self-contained (free tier).
- **Skip list:** GitHub Copilot (subscription), Corust (Rust-only), DimCode/Autohand/pi ACP (too early)

### EXP-02: Explore Codex in PyCharm ✅ DONE
- **Completed:** 2026-03-17
- **Result:** Codex requires OpenAI API key (paid). Not viable for FREE pipeline. SKIP.

### EXP-03: Explore Brave in PyCharm ✅ DONE
- **Completed:** 2026-03-17
- **Result:** No standalone Brave plugin exists. Brave search only inside Junie (ctrl+b). DONE.

### EXP-04: Explore Qwen Code in PyCharm ✅ DONE
- **Completed:** 2026-03-17
- **Tests:** Test 1 READ PASS (accurate code analysis). CLI broken (tiktoken_bg.wasm bug).
- **Result:** VIABLE as backup builder via PyCharm AI chat only.

### EXP-05: Test Grok 4 Access
- **Priority:** Low (needs API key from xAI)
- **Goal:** Multi-agent beta with image support
- **Status:** BLOCKED (no API key)

### EXP-06: Explore Junie Full Capabilities ✅
- **Completed:** 2026-03-15
- **Result:** MAJOR DISCOVERY — Junie is Gemini 3 Flash Preview with 1M token context
- **Capabilities confirmed:** bash terminal, web_search, Brave search (ctrl+b), image reading, pytest, file CRUD, enable_mcp (GitHub/Chrome DevTools)
- **Environment:** Linux (WSL) at /mnt/c/Users/rosma/era5-cuaca-malaysia
- **Brave:** ctrl+b toggle confirmed working (ON)

### EXP-07: Explore PyCharm IDE Features for Project Optimization ✅ DONE
- **Completed:** 18 Mac 2026
- **Goal:** Test PyCharm features beyond agent hosting
- **Results:**
  - Test 1 Run Config: PASS — Shift+F10, 12/12 green, 6x faster (2.38s vs 14.60s terminal)
  - Test 2 Scientific Mode: SKIP — PyCharm Professional only. Our edition is Community.
  - Test 3 AI Actions: PASS — Right-click → AI Actions → Nemotron VL explains code FREE.
- **Environment:** .venv recreated with Python 3.11.9 (fixed NumPy mismatch). Path: .venv\Scripts\python.exe.

### EXP-08: PyCharm AI Model Discovery ✅ DONE
- **Completed:** 2026-03-17
- **Result:** OpenRouter powers PyCharm AI. 10+ FREE models found including vision.
- **Image reading:** Confirmed working via AI Chat attachment "Image..." button
- **Setup:** Core features = nvidia/nemotron-nano-12b-v2-vl:free (permanent)
- **Impact:** Pipeline v2.5 — image reading in IDE at $0

### EXP-09: Junie MCP GitHub Integration ✅ DONE
- **Completed:** 2026-03-19 (Session 19 extended)
- **Setup:** Remote mode via GitHub Copilot MCP endpoint
- **Scope:** Project-only (era5-cuaca-malaysia)
- **Tests Performed:** get_repo(), list_commits(), list_issues() (All PASS)
- **Result:** Full GitHub API unlocked. Production ready.

---
