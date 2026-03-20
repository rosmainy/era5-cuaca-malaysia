---
title: Project Overview
tags: [project, era5]
created: 2026-03-19
session: 20
type: documentation
---
# 📘 PROJECT OVERVIEW — ERA5 Cuaca Malaysia

**Project Name:** ERA5 Cuaca Malaysia / FalakTech Weather
**Lead:** Tuan Rosmainy al Falaki
**Started:** Mac 2026
**Current Phase:** Phase 1 MVP — Radar Hujan Malaysia
**Status:** 🔨 Active Development

---

## 🎯 PROJECT GOALS

### Primary Objective
Develop a weather visualization system for Malaysia using ERA5 climate reanalysis data, with focus on:
- Real-time precipitation radar
- State-by-state weather breakdown
- Interactive web maps
- Public API for developers

### Target Users
1. **General Public:** Visual weather updates
2. **Developers:** API access to weather data
3. **Researchers:** Historical climate data analysis
4. **FalakTech:** Showcase for portfolio

---

## 🏗️ TECH STACK

### Backend
- **Language:** Python 3.11+
- **Framework:** Flask (planned for API)
- **Data Processing:** NumPy, Pandas, xarray
- **Visualization:** Folium, Matplotlib

### Data Sources
- **Primary:** ERA5 Climate Reanalysis (Copernicus CDS)
- **Fallback:** MET Malaysia radar images
- **Boundaries:** GeoJSON (malaysia_states.geojson)

### Infrastructure
- **Proxy:** Custom proxy_v3.py for ERA5 downloads
- **Storage:** Local files (NetCDF, GeoJSON, PNG)
- **Deployment:** TBD (Vercel/Railway planned)

### Development Tools
- **Version Control:** Git + GitHub
- **Agents:** Claude Code (Builder), Gemini CLI (Reviewer), Junie (Editor)
- **Task Board:** TASK_BOARD.md
- **Communication:** agent_comms/ folder

---

## 📦 PROJECT STRUCTURE
era5-cuaca-malaysia/
│
├── src/ ← Source code
│   ├── config.py ← Configuration & API keys
│   ├── utils/
│   │   └── constants.py ← Global constants
│   ├── data_sources/
│   │   ├── era5_api.py ← ERA5 API client
│   │   └── met_malaysia.py ← MET scraper (fallback)
│   ├── processing/
│   │   ├── radar_processor.py ← Data processing
│   │   └── geojson_handler.py ← GeoJSON utilities
│   └── visualization/
│       └── map_generator.py ← Map rendering
│
├── data/ ← Data files
│   ├── geojson/
│   │   └── malaysia_states.geojson
│   └── raw/ ← Downloaded ERA5 data
│
├── output/ ← Generated maps/images
│
├── agent_comms/ ← Inter-agent communication
│   ├── builder_output.md
│   ├── reviewer_feedback.md
│   ├── editor_fixes.md
│   └── lead_directives.md
│
├── docs/ ← Documentation
│   ├── PROJECT.md ← This file
│   ├── SPECS.md ← Technical specifications
│   └── TROUBLESHOOTING.md ← Common issues
│
├── app.py ← Main entry point
├── proxy_v3.py ← ERA5 download proxy
├── requirements.txt ← Python dependencies
├── TASK_BOARD.md ← Live task tracker
├── CLAUDE.md ← Builder agent guidelines
├── GEMINI.md ← Reviewer agent guidelines
└── .junie/guidelines.md ← Editor agent guidelines

---

## 🔑 ACCOUNTS & CREDENTIALS

### ERA5 Copernicus CDS
- **Portal:** https://cds.climate.copernicus.eu
- **Account:** rosmainyalfalaki@gmail.com
- **API Key:** Stored in `src/config.py`
- **Usage:** Download precipitation data (NetCDF format)

### GitHub Repository
- **Repo:** (To be created)
- **Account:** rosmainyalfalaki (planned)
- **Access:** Private during development

### Deployment Accounts (Planned)
- **Vercel:** For web frontend
- **Railway:** For backend API
- **Status:** Not yet created

---

## 📜 PROJECT HISTORY

### Phase 0: Planning (Early Mac 2026)
- ✅ Research ERA5 API capabilities
- ✅ Test proxy for CDS downloads
- ✅ Obtain malaysia_states.geojson
- ✅ Setup multi-agent workflow

### Phase 1: MVP Development (Current)
**Goal:** Radar Hujan Malaysia (precipitation only)

**Completed:**
- ✅ Agent documentation consolidation (B1-B4)
- ✅ Project structure setup
- ✅ Task board creation

**In Progress:**
- 🔨 ERA5 API integration (MVP-03)
- 🔨 Data processing pipeline (MVP-06)
- 🔨 Map visualization (MVP-07)

**Upcoming:**
- ⏳ Main application (MVP-09)
- ⏳ Testing suite (MVP-11, MVP-12)
- ⏳ Documentation (MVP-13, MVP-14)

### Phase 2: Enhancements (Planned)
- Temperature maps
- Wind speed/direction
- 7-day forecast
- Historical data comparison

### Phase 3: Public Launch (Planned)
- Web interface
- Public API
- Mobile responsive
- SEO optimization

---

## 🚀 SETUP INSTRUCTIONS

### Prerequisites
```bash
# Python 3.11+
python --version

# Git
git --version
```

### Installation
```bash
# Clone repository
git clone [REPO_URL]
cd era5-cuaca-malaysia

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure API keys
# Edit src/config.py and add your CDS API key
```

### First Run
```bash
# Test ERA5 connection
python proxy_v3.py

# Run main application
python app.py
```

---

## 🔄 DEVELOPMENT WORKFLOW

### For Agents:

**Builder (Claude Code):**
1. Read TASK_BOARD.md
2. Pick task from BACKLOG → ACTIVE
3. Code implementation
4. Write to agent_comms/builder_output.md
5. Move task to REVIEW

**Reviewer (Gemini CLI):**
1. Read agent_comms/builder_output.md
2. Review code against checklist
3. Write feedback to agent_comms/reviewer_feedback.md
4. Approve → DONE or Reject → ACTIVE

**Editor (Junie):**
1. Read agent_comms/reviewer_feedback.md
2. Fix minor issues
3. Write to agent_comms/editor_fixes.md
4. Update TASK_BOARD.md

### For Lead (Tuan Rosmainy):
1. Review TASK_BOARD.md daily
2. Add directives to agent_comms/lead_directives.md
3. Make architectural decisions
4. Approve phase transitions

---

## 📊 CURRENT METRICS

### Phase 1 MVP Progress:
- **Total Tasks:** 14
- **Completed:** 0
- **In Progress:** 0
- **Backlog:** 14
- **Blocked:** 0

### Documentation Status:
- **Tier 1 (Agent Guidelines):** ✅ Complete
- **Tier 2 (Task Board):** ✅ Complete
- **Tier 3 (Reference Docs):** 🔨 In Progress (B5-B7)

---

## 🎯 NEXT MILESTONES

| Milestone | Target | Status |
|-----------|--------|--------|
| Documentation Complete (B5-B7) | 14 Mac 2026 | 🔨 In Progress |
| ERA5 Integration (MVP-01 to MVP-03) | 16 Mac 2026 | ⏳ Pending |
| MVP Demo Ready | 20 Mac 2026 | ⏳ Pending |
| Phase 1 Complete | 25 Mac 2026 | ⏳ Pending |

---

## 📞 CONTACT

**Project Lead:** Tuan Rosmainy al Falaki
**Email:** rosmainyalfalaki@gmail.com
**Organization:** FalakTech

---

Last Updated: 13 Mac 2026
Version: 1.0 (Consolidated from HANDOVER.md + CONTEXT_FOR_NEW_CHAT.md + MULTI_AGENT_GUIDE.md)