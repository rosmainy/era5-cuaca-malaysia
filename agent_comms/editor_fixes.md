
## MVP-01 — Editor Fixes (2026-03-14)

**Status:** ✅ Siap

**Issues Fixed:**
1. **Logging vs Print** → Replaced `print()` with `logger.info`/`logger.warning` → `src/config.py`
2. **Missing Color Map** → Added `COLOR_MAP` dictionary from `docs/SPECS.md` → `src/utils/constants.py`
3. **BBOX Format Comment** → Added `MALAYSIA_BBOX_LIST` helper with format comment → `src/utils/constants.py`

**Issues Escalated to Builder:**
- 🔴 **CRITICAL: State Names Mismatch** → `src/utils/constants.py` — State names in `MALAYSIA_STATES` and `STATE_CODES` do not match the `name` property in `data/geojson/malaysia_states.geojson`. GeoJSON uses prefixes like "W.P." which are missing in constants. This requires syncing with the actual GeoJSON file to prevent visualization breakage.

**Files Modified:**
- `src/config.py` (lines 26-80)
- `src/utils/constants.py` (lines 33-111)

**Next Steps:**
- Assigned back to Builder to fix Critical state name mismatch.
- Ready for final review of minor fixes.
