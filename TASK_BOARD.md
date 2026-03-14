---
# 📋 TASK BOARD — ERA5 Cuaca Malaysia

**Last Updated:** 13 Mac 2026
**Current Phase:** Phase 1 MVP — Radar Hujan Malaysia

---

## 🔥 ACTIVE

(Tasks sedang dikerjakan)

(No active tasks)

---

## 👀 REVIEW

(Tasks siap, tunggu review)

### ✅ MVP-01 — Setup project structure
- **Assigned:** Builder
- **Files:** src/config.py, src/utils/constants.py
- **Status:** DONE
- **Notes:** All fixes completed. State names now match GeoJSON exactly (W.P. Kuala Lumpur, W.P. Putrajaya, W.P. Labuan). Logging fixed (print→logger), COLOR_MAP added, BBOX format documented.

---

## 📥 BACKLOG

(Tasks dalam pipeline)

### Phase 1 MVP — Radar Hujan Malaysia (14 tasks)

#### Setup & Infrastructure
1. **MVP-01:** Setup project structure ✅ REVIEW
   - Create src/ folders
   - Setup config.py
   - Create constants.py
   - **Dependencies:** None
   - **Assigned:** Builder

2. **MVP-02:** Configure ERA5 API credentials
   - Add CDS API key to config
   - Test connection
   - Setup proxy_v3.py integration
   - **Dependencies:** MVP-01
   - **Assigned:** Builder

#### Data Acquisition
3. **MVP-03:** Implement ERA5 data downloader
   - File: src/data_sources/era5_api.py
   - Download total_precipitation variable
   - Handle Malaysia bounding box
   - Use proxy_v3.py
   - **Dependencies:** MVP-02
   - **Assigned:** Builder

4. **MVP-04:** Add MET Malaysia scraper (optional)
   - File: src/data_sources/met_malaysia.py
   - Scrape radar images
   - Fallback if ERA5 fails
   - **Dependencies:** MVP-01
   - **Assigned:** Builder
   - **Priority:** Low

#### Data Processing
5. **MVP-05:** GeoJSON loader
   - File: src/processing/geojson_handler.py
   - Load malaysia_states.geojson
   - Parse boundaries
   - **Dependencies:** MVP-01
   - **Assigned:** Builder

6. **MVP-06:** Radar data processor
   - File: src/processing/radar_processor.py
   - Convert precipitation to radar-like format
   - Filter by Malaysia boundaries
   - Aggregate by state
   - **Dependencies:** MVP-03, MVP-05
   - **Assigned:** Builder

#### Visualization
7. **MVP-07:** Map generator
   - File: src/visualization/map_generator.py
   - Use Folium for interactive map
   - Color scale for intensity
   - State boundaries overlay
   - **Dependencies:** MVP-06
   - **Assigned:** Builder

8. **MVP-08:** Static image export
   - Export map as PNG
   - Save to output/
   - Timestamp filename
   - **Dependencies:** MVP-07
   - **Assigned:** Builder

#### Application
9. **MVP-09:** Main application entry
   - File: app.py
   - CLI interface
   - Orchestrate all modules
   - Error handling
   - **Dependencies:** MVP-03, MVP-06, MVP-07
   - **Assigned:** Builder

10. **MVP-10:** Add logging
    - Setup Python logging
    - Log levels: DEBUG, INFO, ERROR
    - Log to file + console
    - **Dependencies:** MVP-09
    - **Assigned:** Builder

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

14. **MVP-14:** Create requirements.txt
    - List all dependencies
    - Pin versions
    - Test fresh install
    - **Dependencies:** MVP-09
    - **Assigned:** Builder

---

## ✅ DONE

(Completed tasks)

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

---

## 🎯 NEXT PRIORITIES

1. **B5-B7:** Consolidate docs/ (PROJECT.md, SPECS.md, TROUBLESHOOTING.md)
2. **MVP-01 to MVP-03:** Setup + ERA5 integration
3. **MVP-05 to MVP-07:** Processing + Visualization

---

## 📊 METRICS

- **Total Tasks (Phase 1):** 14
- **Completed:** 0
- **In Progress:** 0
- **Backlog:** 13
- **Review:** 2
- **Blocked:** 0

---

## 🔗 QUICK LINKS

- **Builder Output:** `agent_comms/builder_output.md`
- **Reviewer Feedback:** `agent_comms/reviewer_feedback.md`
- **Editor Fixes:** `agent_comms/editor_fixes.md`
- **Lead Directives:** `agent_comms/lead_directives.md`
- **Project Docs:** `docs/PROJECT.md`
- **Tech Specs:** `docs/SPECS.md`

---

**How to use this board:**
1. Builder ambil task dari BACKLOG → move to ACTIVE
2. Siap code → move to REVIEW
3. Reviewer approve → move to DONE
4. Issues found → back to ACTIVE dengan notes

### ✅ MVP-03 — Implement ERA5 data downloader
- **Assigned:** Builder
- **Files:** src/data_sources/era5_api.py
- **Status:** REVIEW
- **Notes:** ERA5Downloader class with retry logic (3 attempts, exponential backoff). Downloads total_precipitation for Malaysia BBOX. Saves to data/raw/era5_precip_YYYYMMDD.nc. Uses logging.

---

## 🔍 EXPLORATION BACKLOG (Agent Discovery)

### EXP-01: Explore ACP Registry
- **Priority:** High
- **Goal:** Check PyCharm's "Install From ACP Registry" for free AI agents
- **Look for:** Vision-capable, multimodal, or specialized agents
- **Status:** BACKLOG

### EXP-02: Explore Codex in PyCharm
- **Priority:** Medium
- **Goal:** Test if OpenAI Codex is available and what it can do
- **Status:** BACKLOG

### EXP-03: Explore Brave in PyCharm
- **Priority:** Medium
- **Goal:** Test Brave AI capabilities in PyCharm
- **Status:** BACKLOG

### EXP-04: Explore Qwen Code in PyCharm
- **Priority:** Medium
- **Goal:** Test Qwen Code capabilities, especially vision
- **Status:** BACKLOG

### EXP-05: Test Grok 4 Access
- **Priority:** Low (needs API key from xAI)
- **Goal:** Multi-agent beta with image support
- **Status:** BLOCKED (no API key)