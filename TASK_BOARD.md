---
# 📋 TASK BOARD — ERA5 Cuaca Malaysia

**Last Updated:** 15 Mac 2026
**Current Phase:** Phase 1 MVP — Radar Hujan Malaysia

---

## 🔥 ACTIVE

(Tasks sedang dikerjakan)

(No active tasks)

---

## 👀 REVIEW

(Tasks siap, tunggu review)

(No tasks in review)

---

## 📥 BACKLOG

(Tasks dalam pipeline)

### Phase 1 MVP — Radar Hujan Malaysia (14 tasks)

#### Data Acquisition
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

### Setup & Infrastructure
- **MVP-01:** Setup project structure ✅
- **MVP-02:** Configure ERA5 API credentials ✅

### Data Acquisition
- **MVP-03:** Implement ERA5 data downloader ✅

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
| 15 Mac 2026 | Use Direct CDS API for ERA5 | Proxy is only for AI API calls | Architecture simplified |

---

## 🎯 NEXT PRIORITIES

1. **MVP-05 & MVP-06:** GeoJSON loader & Radar data processor
2. **MVP-07:** Folium Map generator
3. **MVP-11:** Unit tests for ERA5 integration

---

## 📊 METRICS

- **Total Tasks (Phase 1):** 14
- **Completed:** 3
- **In Progress:** 0
- **Backlog:** 11
- **Review:** 0
- **Blocked:** 0

---

## 🔗 QUICK LINKS

- **Builder Output:** `agent_comms/builder_output.md`
- **Reviewer Feedback:** `agent_comms/reviewer_feedback.md`
- **Editor Fixes:** `agent_comms/editor_fixes.md`
- **Lead Directives:** `agent_comms/lead_directives.md`
- **Project Docs:** `docs/PROJECT.md`
- **Tech Specs:** `docs/SPECS.md`
