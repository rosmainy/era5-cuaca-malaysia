---
tags: [rules, testing, pytest]
date: 2026-04-03
status: production
---

### Domain Rules: Testing

Rules for editing files in the `tests/` directory.

#### Mocking and Dependencies
- **#125: Mock Isolation.** Mocks should only be used for EXTERNAL dependencies (APIs, network). 
- **Real Static Data.** Use real static files (e.g., GeoJSON, constants) to verify actual functionality.

#### Test Data Management
- **Representative Points.** Use `representative_point()` to generate valid coordinates for test polygons.
- **Coordinate Verification.** Verify coordinates against the actual GeoJSON before writing tests.

#### Test Execution and Patterns
- **Parametrize.** Use `pytest.mark.parametrize` for running multiple test cases within a single test function.
- **Edge Cases.** Always write tests for negative cases and boundary conditions.
- **Imports.** Ensure all necessary modules are correctly imported and paths are resolved.
- **Flaky Tests.** If a test is flaky, skip it with a clear reason explaining the instability.
- **Reproducer Scripts.** When fixing bugs, always write a reproduction script or test first.

#### Vision-based Pytest Diagnostics
- **#207: Vision Diagnostics.** Ejen mesti bersedia untuk membaca fail imej ralat ujian (cth: `*.png`, `*.jpg`) di dalam direktori `tests/screenshots/` berpandukan SOP di `knowledge/30-engine/pytest-vision-autofix.md`.
- **Proactive Auto-Fix.** Gunakan keupayaan Vision untuk mengekstrak maklumat ralat dari imej dan lakukan pembetulan kod secara automatik tanpa meminta salinan teks Tuan.
- **Cleanup.** Padam fail imej setelah ujian berjaya diperbaiki.
