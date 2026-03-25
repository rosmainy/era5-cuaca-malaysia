---
title: Legacy Projects Audit
type: reference
status: active
tags: [docs, legacy, projects]
created: 2026-03-19
updated: 2026-03-27
---

# 📜 LEGACY PROJECT AUDIT — FalakTech

**Date:** 19 Mac 2026
**Auditor:** Gemini CLI (Reviewer Agent)
**Status:** COMPLETE

---

## 1. Overview
FalakTech has a rich history of weather and climate analysis projects. This audit identifies existing codebases, data assets, and tools that can be upgraded using the new Multi-Agent Product Factory.

---

## 2. Legacy Project List

### 🔴 ERA5-GEMPA (Seismic-Climate Correlation)
- **Status:** Legacy (Pre-March 2026) — Succeeded by ERA5 Cuaca Malaysia.
- **Goal:** Correlate 46 years (1979-2025) of ERA5 reanalysis data with weather patterns and potentially seismic events.
- **Tech Stack:** Python 3.9+, xarray, NetCDF4, GFS forecasts, Parquet datasets.
- **Artifacts:** Fragmented scripts in `scripts/forecast/`, `scripts/validation/`, and `scripts/visualization/`.
- **Upgrade Path:** Refactor remaining historical analysis scripts into the new `src/` architecture.

### 🟡 FalakTech Weather Dashboard v1.0
- **Status:** Replaced by MVP-07/08.
- **Goal:** Interactive satellite maps for Malaysian states.
- **Tech Stack:** Folium, Google Satellite API, OpenWeatherMap.
- **Artifacts:** `output/malaysia_weather_satellite.html`.
- **Upgrade Path:** Already partially integrated into the new `MapGenerator`.

### 🟢 IBTrACS Typhoon Analysis
- **Status:** Data-only (Legacy).
- **Goal:** Western Pacific typhoon track impact analysis for Malaysia.
- **Data Source:** `Data_Mentah/IBTrACS/` (Typhoon database).
- **Tech Stack:** CSV/Pandas analysis.
- **Upgrade Path:** Create a new "Typhoon Tracker" product using MCP GitHub to find best-in-class tracking algorithms.

### 🔵 Climate Indices Monitor (MJO/ENSO)
- **Status:** Data-only (Legacy).
- **Goal:** Monitoring Madden-Julian Oscillation and El Niño Southern Oscillation for long-range forecasting.
- **Data Source:** `Data_Mentah/Indeks_lklim/`.
- **Tech Stack:** SQLite ("Kotak Ajaib" API cache), Matplotlib.
- **Upgrade Path:** Automate index fetching and correlation with ERA5 precipitation data.

### 🟣 "Kotak Ajaib" (The Magic Box)
- **Status:** Internal Tool.
- **Goal:** Centralized SQLite cache for all weather API calls to minimize latency and cost.
- **Tech Stack:** SQLite, Python.
- **Upgrade Path:** Standardize as a shared utility across all FalakTech products.

---

## 3. Priority Ranking for Upgrade

| Rank | Project | Value | Effort | Priority |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **Climate Indices** | High (Long-range forecast) | Medium | **URGENT** |
| 2 | **Typhoon Tracker** | High (Safety/Alerts) | High | **HIGH** |
| 3 | **ERA5-GEMPA Refactor** | Medium (Clean codebase) | Low | **MEDIUM** |
| 4 | **Kotak Ajaib Standard** | Medium (Efficiency) | Low | **LOW** |

---

## 4. Effort Estimation (With vs. Without Agent Upgrade)

| Task | Manual Effort (Est.) | Upgraded Agent Effort (Est.) | Speedup |
| :--- | :--- | :--- | :--- |
| Refactor Legacy Scripts | 40 hours | 4 hours | 10x |
| Build Typhoon Tracker | 120 hours | 12 hours | 10x |
| Automate Climate Indices | 60 hours | 6 hours | 10x |

---

## 5. Next Steps
1. **EXP-11 (Claude Code):** Apply logging patterns to standard utilities.
2. **Phase 2 (Session 23+):** Begin "Climate Indices" product development.
3. **Continuous:** Add all findings to the Pattern Library.

---
