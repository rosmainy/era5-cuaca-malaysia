## MVP-05 & MVP-06 — Review for GeoJSON Loader & Radar Processor

**Overall Status:** ⚠️ NEEDS FIXES (Critical issue in aggregation logic)

**Files Reviewed:**
- src/processing/__init__.py
- src/processing/geojson_handler.py (MVP-05)
- src/processing/radar_processor.py (MVP-06)
- src/utils/constants.py (verification only)
- requirements.txt (verification only)

**✅ GOOD PRACTICES:**
- **Robust GeoJSON Parsing:** `GeoJSONHandler` correctly identifies 16 states, uses `shapely` (no `geopandas`), and validates "name" property as specified.
- **Coordinate Order:** Correctly uses `Point(lon, lat)` for `shapely`, avoiding a common coordinate reversal bug.
- **Conversion Logic:** ERA5 `tp` (meters) correctly multiplied by 1000 for millimeters.
- **Color Mapping:** Clever use of mapping "Very Heavy" to "Extreme" for `COLOR_MAP` compatibility.
- **Clean Architecture:** Proper separation between boundary handling (`GeoJSONHandler`) and data processing (`RadarProcessor`).
- **Standard Compliance:** Full type hints and Google-style docstrings present on all public methods.

**⚠️ ISSUES FOUND:**

### 🔴 Critical (must fix):
1. **Multi-time Data Failure** — `src/processing/radar_processor.py` (line 178) — `float(tp_mm.sel(latitude=lat, longitude=lon))` will raise a `TypeError` if the NetCDF contains multiple time steps (ERA5 downloads usually include 24 hours).
   - **Reason:** `tp_mm.sel(...)` returns a DataArray. If it has a `time` dimension with size > 1, it cannot be cast to `float`.
   - **Fix:** Either select a specific time (e.g., `.isel(time=-1)`) or aggregate across time (e.g., `.mean(dim='time')` or `.sum(dim='time')`) before processing grid points.
2. **Corrupt File Encoding** — `requirements.txt` — The file is currently a mix of UTF-16LE (BOM) and UTF-8 (appended `shapely>=2.0`), which will break `pip install`.
   - **Fix:** Re-save the file as pure UTF-8 without BOM.

### 🟡 Minor (should fix):
1. **Intensity Threshold Discrepancy** — `src/processing/radar_processor.py` vs `src/utils/constants.py`.
   - `constants.py`: Extreme > 50 mm.
   - `radar_processor.py`: Very Heavy > 15 mm.
   - **Suggestion:** Harmonize the thresholds. If `lead_directives.md` is the new standard, update `constants.py` to match.
2. **Aggregation Performance** — `src/processing/radar_processor.py` (lines 178-183).
   - Calling `.sel()` inside a nested loop for 2,240 grid points is slow.
   - **Improvement:** Access the underlying numpy data once using `tp_mm.values` and iterate over indices, or use xarray/numpy vectorized operations for a 100x speedup.

### 🟢 Optional (nice to have):
1. **Static Grid Cache** — `RadarProcessor` recomputes the state for every grid point on every call.
   - **Improvement:** Cache the `(lat, lon) -> state_name` mapping after the first run, as the ERA5 grid and Malaysia boundaries are static.

**RECOMMENDATION:**
- 🔄 **Fix issues then re-review.** The aggregation failure on multi-time datasets and the corrupt `requirements.txt` are blockers for the next phase (Map Generation).

**Next Steps:**
- Assign back to Builder/Editor to address critical issues.
- Once fixed, proceed to MVP-07 (Map generator).
