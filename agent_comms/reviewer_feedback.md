## MVP-01 — Review for Setup project structure

**Overall Status:** ⚠️ NEEDS FIXES

**Files Reviewed:**
- src/config.py
- src/utils/constants.py

**✅ GOOD PRACTICES:**
- Excellent use of `pathlib.Path` for cross-platform path management.
- Well-organized constants categorized by logic (Geo, API, Processing, etc.).
- Automated directory creation (`mkdir`) ensures the project is "ready to run" on first launch.
- Robust `setup_logging` with both console and file handlers.

**⚠️ ISSUES FOUND:**

### Critical (must fix):
1. **State Names Mismatch** — `src/utils/constants.py` — State names in `MALAYSIA_STATES` and `STATE_CODES` do not match the `name` property in `data/geojson/malaysia_states.geojson`. 
   - GeoJSON uses: `W.P. Kuala Lumpur`, `W.P. Putrajaya`, `W.P. Labuan`.
   - Constants uses: `Kuala Lumpur`, `Putrajaya`, `Labuan`.
   - **Why it matters:** This will break state-based data aggregation and map visualization (Choropleth won't find the matching polygon).

### Minor (should fix):
1. **Logging vs Print** — `src/config.py` — Using `print()` for status updates during import.
   - **Suggestion:** Use the configured `logger` (e.g., `logger.info`, `logger.warning`) instead of `print`. This keeps logs consistent and controllable via log levels.
2. **Missing Color Map** — `src/utils/constants.py` — The hex-based `COLOR_MAP` specified in `docs/SPECS.md` (for Folium/CSS) is missing.
   - **Suggestion:** Add `COLOR_MAP` dictionary as per SPECS.md to centralize visualization styling.

### Optional (nice to have):
1. **BBOX Format Comment** — `src/utils/constants.py` — `MALAYSIA_BBOX` dictionary is good, but a comment explicitly stating the CDS API expected list format `[north, west, south, east]` would be helpful for future development in `era5_api.py`.

**RECOMMENDATION:**
- 🔄 Fix issues then re-review. Specifically, align state names with GeoJSON and switch `print` to `logger` in `config.py`.

**Next Steps:**
- Assign back to Builder to sync constants with GeoJSON and fix logging.
- Update TASK_BOARD.md status to include review notes.
