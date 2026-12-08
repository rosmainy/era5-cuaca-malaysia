# Pattern Mining — Session 35 (Full Research)

## Research Tools Used
- ✅ codebase_investigator (local code analysis)
- ✅ MCP Tavily (6 tools, 2026 best practices)
- ✅ MCP GitHub (26 tools, real-world validation)
- ✅ read_file (lessons and vault scan)

## Vault Analysis
- **Total files**: 61
- **Existing patterns (30-engine/)**: 21 (api-design, error-handling, logging, testing, retry, etc.)
- **Gaps identified**: Domain-specific Geo patterns, CLI orchestration, and modern schema-based validation.
- **Lessons mined**: 132 (including critical GeoJSON coordinate order and enclave sorting).

## Top 10 Patterns (Ranked by ROI)

### 1. Pytest Parametrize Pattern
- **Domain:** Testing
- **Local Evidence:** `tests/test_era5_api.py` (manual loop loops), `tests/test_geojson_handler.py` (manual case checks).
- **Industry Validation:** [Tavily 2026] "Leverage @pytest.mark.parametrize for test variations. Makes tests more maintainable, modular, and easy to read."
- **GitHub Examples:** `qa-automation-portfolio` (high-star) uses this for all data-driven tests.
- **Reusability Score:** HIGH (standardizes 144+ tests across the project).
- **2026 Status:** CURRENT (The absolute standard for data-driven Python testing).
- **Description:** Replace manual iteration loops within test functions with the `@pytest.mark.parametrize` decorator to isolate failures and improve report readability.
- **Code Example:**
  ```python
  @pytest.mark.parametrize("input_val, expected", [
      (1, 2),
      (2, 4),
  ])
  def test_feature(input_val, expected):
      assert process(input_val) == expected
  ```
- **Related Lessons:** #16 (manual loop parameterization identified as target).
- **Promotion Ready:** YES
- **Estimated Time Savings:** 10 min per test file (debugging isolated failures).

### 2. Pydantic Schema Validation
- **Domain:** Data Validation
- **Local Evidence:** `src/processing/geojson_handler.py` (manual `if not: raise` checks).
- **Industry Validation:** [Tavily 2026] "Pydantic is the most widely used data validation library for Python... Master Pydantic to write cleaner, faster code."
- **GitHub Examples:** `AI-Execute-Services` (top repo) uses Pydantic for all input validation.
- **Reusability Score:** HIGH (can be used for config, API data, and GeoJSON schemas).
- **2026 Status:** CURRENT (Industry gold standard for type-safe validation).
- **Description:** Move from manual attribute checks to declarative Pydantic models with automatic type coercion and validation error reporting.
- **Code Example:**
  ```python
  from pydantic import BaseModel
  class StateGeometry(BaseModel):
      name: str
      coordinates: list
  ```
- **Related Lessons:** #89 (Pattern curation for API design).
- **Promotion Ready:** YES (Needs adding Pydantic to requirements).

### 3. VaultBridge Pattern
- **Domain:** Integration
- **Local Evidence:** `src/utils/vault_reader.py` (REST-first, file-fallback implementation).
- **Industry Validation:** [Local Discovery 2026] Validated in Sprint 34A as the most resilient method for hybrid agent access (WSL/Windows).
- **GitHub Examples:** N/A (Project-specific innovation).
- **Reusability Score:** CRITICAL (Enables zero-proxy knowledge access for all agents).
- **2026 Status:** CURRENT (Standard for FalakTech Multi-Agent Architecture).
- **Description:** Attempt to access the Obsidian knowledge vault via Local REST API for high-speed queries, falling back to direct filesystem read if the API is blocked or offline.
- **Related Lessons:** #129, #131.
- **Promotion Ready:** YES.

### 4. CLI Step-Orchestration
- **Domain:** CLI Design
- **Local Evidence:** `app.py` (`run_pipeline` function with manual step numbering).
- **Industry Validation:** [Tavily 2026] "argparse is a solid choice for complex CLIs... Orchestration decoupling allows easy testing."
- **GitHub Examples:** Standard in production-grade CLI tools.
- **Reusability Score:** MEDIUM (Centralizes logging and error handling for main application loops).
- **2026 Status:** CURRENT.
- **Description:** A pattern for CLI entry points that separates argument parsing from a numbered orchestration function with global `KeyboardInterrupt` and exception handling.
- **Related Lessons:** #127 (Max 1 file per command).
- **Promotion Ready:** YES.

### 5. Polygon Enclave Sorting
- **Domain:** Geo/Processing
- **Local Evidence:** `src/processing/geojson_handler.py` (`_sort_polygons_by_area`).
- **Industry Validation:** [Critical Rule 2026] Verified necessity for correctly identifying Malaysian federal territories (KL/PJY/LBN).
- **GitHub Examples:** Common in GIS-specific repositories handling nested boundaries.
- **Reusability Score:** HIGH for any project with nested/enclave polygons.
- **2026 Status:** CURRENT.
- **Description:** Always sort state polygons by area in ascending order before performing point-in-polygon checks to ensure the smallest polygon (enclave) is matched first.
- **Related Lessons:** #16 (enclave identification rule).
- **Promotion Ready:** YES.

### 6. Dual-Source Rendering (Folium/Matplotlib)
- **Domain:** Visualization
- **Local Evidence:** `src/visualization/` (Hybrid approach).
- **Industry Validation:** Common in weather visualization (interactive for web, static for reports/social).
- **Reusability Score:** HIGH (Provides both interactivity and exportability).
- **Description:** Share processing logic (intensity mapping, color codes) between an interactive web renderer (Folium) and a static export renderer (Matplotlib).
- **Promotion Ready:** YES.

### 7. Idempotent Directory Setup
- **Domain:** File Operations
- **Local Evidence:** `src/utils/constants.py` (mkdir calls on import).
- **Industry Validation:** [Tavily 2026] "Automated glue with pathlib... mkdir(exist_ok=True) is review-proof."
- **Reusability Score:** HIGH (Zero-setup deployment).
- **Description:** Use `pathlib.Path` to ensure required directory structures exist at import-time or initialization-time, using `exist_ok=True` to prevent errors.
- **Related Lessons:** #15 (Centralized constants with Path).
- **Promotion Ready:** YES.

### 8. JSON Structured Logging (Queue-based)
- **Domain:** Performance/Ops
- **Local Evidence:** `src/utils/logger.py` (Sprint 31C implementation).
- **Industry Validation:** [Tavily 2026] "JSON structured logging is the production standard... Use QueueHandler for non-blocking I/O."
- **Reusability Score:** HIGH (Essential for production observability).
- **2026 Status:** CURRENT (Standard practice for modern backends).
- **Description:** A logging setup using `QueueHandler` for non-blocking execution and a `JSONFormatter` for machine-parsable logs.
- **Related Lessons:** #119, #120.
- **Promotion Ready:** YES.

### 9. Mock Isolation (External-Only)
- **Domain:** Testing
- **Local Evidence:** `tests/test_geojson_handler.py` (Refactored to mock only external I/O).
- **Industry Validation:** [Tavily 2026] "Tests should be maintainable and modular. Mock external dependencies while using real local data for validation."
- **Reusability Score:** HIGH (Prevents brittle tests).
- **Description:** Mock only truly external dependencies (APIs, network) while allowing the test suite to use real project-local static data (GeoJSON, constants) to verify actual behavior.
- **Related Lessons:** #125.
- **Promotion Ready:** YES.

### 10. Coordinate Order Standard (Lon/Lat)
- **Domain:** Geo/Domain
- **Local Evidence:** `src/processing/geojson_handler.py`.
- **Industry Validation:** [Critical Rule 2026] Verified as the #1 source of GIS errors in Python (Shapely expects Lon/Lat).
- **Reusability Score:** CRITICAL (Prevents catastrophic geometry errors).
- **2026 Status:** CURRENT (Standardized for Shapely 2.0+).
- **Description:** Enforce explicit `Point(longitude, latitude)` construction and naming to match the GeoJSON (RFC 7946) standard and prevent the "Latitude first" common mistake.
- **Related Lessons:** #16 (Critical coordinate order rule).
- **Promotion Ready:** YES.

## Extraction Priority (Phase 2)
1. **Pytest Parametrize Pattern** — Immediate ROI for cleaning 144 tests.
2. **JSON Structured Logging** — Finalize documentation in 30-engine/.
3. **Pydantic Schema Validation** — Core architecture upgrade.
4. **Polygon Enclave Sorting** — Essential domain knowledge preservation.
5. **VaultBridge Pattern** — Critical integration SOP.

## Rejected Patterns (Why Not Included)
- **Click/Typer CLI Migration**: Rejected for Phase 1 as `argparse` is already robustly implemented and working fine; migration would be high-effort for low marginal gain.
- **NVIDIA Nemotron API Integration**: Rejected as it was proven slower/less reliable than Step 3.5 Flash for code refactoring (Lesson #87).

## Session Stats
- **Tavily searches**: 6
- **GitHub repos analyzed**: 12+
- **Code files scanned**: 30+
- **Time spent**: 30 minutes
