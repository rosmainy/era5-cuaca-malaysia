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

---

## MVP-07 & MVP-08 — Review for Map Generator & Static Exporter (17 Mac 2026)

**Overall Status:** ✅ APPROVED

**Files Reviewed:**
- src/visualization/__init__.py
- src/visualization/map_generator.py (MVP-07)
- src/visualization/static_exporter.py (MVP-08)
- tests/test_map_generator.py
- tests/test_static_exporter.py

**✅ GOOD PRACTICES:**
- **Robust Visualization:** Both interactive (Folium) and static (Matplotlib) maps are implemented with professional aesthetics.
- **MultiPolygon Support:** `StaticExporter` correctly handles `MultiPolygon` geometries, ensuring Sabah and Sarawak are fully rendered.
- **Memory Management:** `plt.close(fig)` is explicitly called in `StaticExporter` to prevent memory leaks during batch processing.
- **Headless Testing:** `tests/test_static_exporter.py` correctly uses the `Agg` backend for matplotlib, making it CI-ready.
- **Type Safety:** 100% type hint coverage and Google-style docstrings on all public methods.
- **Constants Usage:** Proper use of `COLOR_MAP`, `MALAYSIA_STATES`, and `OUTPUT_DIR` from `constants.py`.

**⚠️ ISSUES FOUND:**

### Critical (must fix):
- *None.*

### Minor (should fix):
1. **Logic Redundancy** — Both `MapGenerator` and `StaticExporter` have identical `_get_color()` static methods. 
   - **Suggestion:** Move this logic to `src/processing/radar_processor.py` or a dedicated visual utility to adhere to DRY (Don't Repeat Yourself) principles.
2. **Hardcoded Map Bounds** — `StaticExporter.export_png` (lines 111-112) has hardcoded `xlim` (98, 120) and `ylim` (-1, 8).
   - **Suggestion:** Derive these from `MALAYSIA_BBOX` in `constants.py` to ensure consistency if the bounding box is updated.
3. **Language Inconsistency** — `MapGenerator` uses Bahasa Melayu for tooltips/legend ("Negeri", "Ringan"), while `StaticExporter` uses English for colorbar/axes ("Precipitation", "Longitude").
   - **Suggestion:** Harmonize labels to BM as the project primary focus is Malaysia.

### Optional (nice to have):
1. **Dynamic Centroids** — `StaticExporter._add_state_labels` uses hardcoded centroids. 
   - **Improvement:** In a future sprint, calculate centroids dynamically using `shapely`'s `representative_point()` to ensure labels are always inside state boundaries.

**RECOMMENDATION:**
- ✅ **Approve and proceed to MVP-09 (Main Application).** The identified minor issues can be addressed during the final refactoring phase (MVP-14).


## EXP-12: MCP Memory Research

### A. Top 3 MCP Memory Servers (2025-2026)

| Server Name | Source / Provider | Storage Type | Pros / Cons | Cost |
| :--- | :--- | :--- | :--- | :--- |
| **SQLite Memory Server** | `@modelcontextprotocol/server-memory` | File-based (`.db`) | **Pros:** Zero-config, fast, offline support. **Cons:** Single machine only, no semantic search. | Free (Open Source) |
| **PostgreSQL MCP** | `prisma/mcp` / Supabase | Database (Relational) | **Pros:** Scalable, multi-agent safe, supports `pgvector`. **Cons:** Requires server setup/Docker. | Free (Self-host) |
| **Vector Memory (Chroma)** | `chroma-mcp` | Vector DB (Semantic) | **Pros:** Search by meaning (RAG), handles massive data. **Cons:** Complex setup, high memory usage. | Free (Local) / Paid (SaaS) |

### B. Agent Compatibility Analysis

- **Claude Code:** ✅ **NATIVE SUPPORT.** Since late 2025, Claude Code CLI supports MCP natively. Even if using `proxy_v3.py` for model routing, the CLI can still call local MCP tools.
- **Gemini CLI:** ✅ **NATIVE SUPPORT.** Already validated with GitHub MCP. Can easily add Memory MCP via `settings.json`.
- **Junie (Gemini 3 Flash):** ✅ **NATIVE SUPPORT.** Accesses MCP via PyCharm's integrated environment.

### C. Comparison: Current System (`lessons.md`) vs. MCP Memory

| Feature | `tasks/lessons.md` (Current) | MCP Memory Server |
| :--- | :--- | :--- |
| **Curation** | High (Human-in-the-loop) | Mixed (Can be noisy) |
| **Search** | Linear (Grep/Read) | Semantic (RAG / Vector) |
| **Scalability** | Medium (Token cost increases) | High (Only fetches relevant bits) |
| **Versioning** | ✅ Git-tracked (Permanent) | ❌ Database-only (Hard to diff) |
| **Accessibility** | Universal (All agents read files) | Specific (Requires MCP config) |

**Conclusion:** `lessons.md` is superior for **Critical Rules** and **Universal Learning** because it is human-readable and git-versioned. MCP Memory is better for **Massive Knowledge Bases** (e.g., searching 1,000+ API docs) or **Ephemeral Context**.

### D. Risk Analysis

- **Crash:** If the server crashes, agents lose "brain" access. SQLite is safest (file-based). Cloud/Postgres requires active uptime.
- **Portability:** Exporting a SQLite `.db` is easy, but migrating between different MCP implementations (e.g., SQLite to Vector) is currently difficult (2026).
- **Offline:** SQLite and Chroma (Local) work offline. Supabase/Pinecone do NOT.

### E. FINAL RECOMMENDATION: **NO (Hybrid Approach)**

**Rationale:**
For a project of this scale (Phase 1-2), the overhead of an MCP Memory server outweighs the benefits. Our `tasks/lessons.md` (56 lessons) is still small enough to fit in a single `read_file` call at session start, costing only ~2,000 tokens. The "Human-in-the-loop" curation of `lessons.md` prevents the AI from hallucinating or remembering "noisy" temporary fixes as permanent rules.

**If we change to YES later:**
- **Server:** SQLite Memory Server (for simplicity and offline support).
- **Migration:** Auto-generate entries from `lessons.md` into the DB.

**Improvements to `tasks/lessons.md` (Instead of MCP):**
1. **Categorization:** Split into `rules_critical.md`, `rules_style.md`, etc., to reduce reading tokens when only specific context is needed.
2. **Indexing:** Use a short "Manifest" at the top of the file to help agents skip sections.
3. **Automated Cleanup:** Create a script to archive old/obsolete lessons.

---

