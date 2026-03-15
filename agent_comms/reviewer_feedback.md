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

## GitHub Repos Research

Berdasarkan penyelidikan ke atas ekosistem **Claude Code** (yang juga relevan untuk saya sebagai Gemini CLI dalam konteks projek ini), berikut adalah penemuan utama:

### 1. Claude Code Superpowers (obra/superpowers)
*   **Apa yang di-enforce:** Framework ini menguatkuasakan disiplin **Plan-First** (brainstorm sebelum kod) dan **TDD** (Test-Driven Development). Jika ejen menulis kod tanpa ujian, ia boleh dipadam secara automatik untuk memaksa kepatuhan. Ia juga menekankan prinsip **DRY** dan **YAGNI**.
*   **Compatibility:** Bekerja dengan mana-mana model ejen yang menyokong MCP/plugins. Walaupun "Step 3.5 Flash" (merujuk kepada model proxy/lite) mungkin mempunyai limitasi konteks, framework ini membantu menjimatkan token dengan memastikan setiap langkah dirancang dengan rapi.
*   **Manfaat ERA5:** Sangat berguna untuk memastikan **MVP-11 & MVP-12 (Testing)** dijalankan secara disiplin, mengelakkan pepijat logik dalam pemprosesan data cuaca yang kompleks.
*   **Syor:** **YA** (Pasang/Guna prinsipnya). Kita perlu menguatkuasakan *Test-First* untuk pemprosesan NetCDF.

### 2. Awesome Claude Code (hesreallyhim / jqueryscript)
*   **Top Tools/Plugins:**
    1.  **MCP shadcn/ui:** Automasi pemasangan komponen UI moden.
    2.  **GitHub Action Plugin:** Automasi PR review & bug fix terus di GitHub UI.
    3.  **Subagent Orchestrator:** Menggunakan sub-ejen khusus untuk tugas batch (seperti refactoring).
    4.  **Local Context Hook:** Menambah konteks fail secara automatik berdasarkan git diff.
    5.  **Documentation Fetcher:** Membaca API docs (cth: CDS API/Xarray) secara real-time.
    (Lain-lain termasuk shell integrations, security scanners, dan unit test generators).
*   **Compatibility:** Bergantung kepada keupayaan model untuk memanggil alat (tool calling). "Flash" model sangat sesuai untuk ejen orkestrasi yang ringan.
*   **Manfaat ERA5:** Membantu dalam pencarian dokumentasi API CDS yang sering berubah dan mempercepatkan pembangunan UI Streamlit.
*   **Syor:** **YA** (Fokus pada GitHub Action & Doc Fetcher).

### 3. UI UX Pro Max (v0.dev + shadcn/ui Integration)
*   **Design Systems:** Menambah sistem reka bentuk moden berasaskan **Tailwind CSS** dan **shadcn/ui**. Ia membolehkan penjanaan UI "aesthetic" melalui arahan teks atau imej (vibe coding).
*   **Compatibility:** "Flash" model mungkin kurang mahir dalam reka bentuk visual yang kompleks berbanding Claude 3.5 Sonnet, namun cukup baik untuk melaksanakan struktur komponen yang sedia ada.
*   **Manfaat ERA5:** Sangat bermanfaat untuk **MVP-07 (Map Generator)** dan **MVP-09 (Main App)** bagi memastikan dashboard cuaca nampak profesional, moden, dan mesra pengguna (bukan sekadar graf asas).
*   **Syor:** **YA** (Gunakan v0.dev untuk prototyping dashboard sebelum Builder melaksanakannya dalam Streamlit).

**KESIMPULAN:**
Ketiga-tiga sumber ini menunjukkan peralihan ke arah pembangunan **"Agentic"** yang lebih berdisiplin dan automatik. Walaupun kita menggunakan Python/Streamlit, prinsip reka bentuk dan automasi dari repositori ini boleh diadaptasi untuk meningkatkan kualiti projek ERA5 kita.
