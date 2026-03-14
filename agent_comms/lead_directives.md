# LEAD DIRECTIVES — Sprint Active

## Meta
- **Sprint:** Sprint 2: ERA5 Pipeline Foundation
- **Generated:** 2026-03-15
- **Status:** ACTIVE

## Sprint Goal
Build the ERA5 data acquisition pipeline:
1. MVP-02: Configure and verify ERA5 API credentials
2. MVP-03: Implement ERA5 data downloader module

Success criteria: python -c "from src.data_sources.era5_api import ERA5Downloader; print('OK')" works.

## Task Sequence

### Task 1: MVP-02 — Configure ERA5 API credentials
**Priority:** CRITICAL (blocks MVP-03)
**Files to create/modify:**
- src/config.py (add CDS API configuration)

**Steps:**
1. Add CDS API URL and key configuration to src/config.py
2. CDS API key location: ~/.cdsapirc file OR environment variable CDSAPI_KEY
3. Create helper function get_cds_client() that returns configured cdsapi.Client
4. Test: verify connection to CDS API
5. Add cdsapi to project dependencies

### Task 2: MVP-03 — Implement ERA5 data downloader
**Priority:** HIGH
**Files to create:**
- src/data_sources/__init__.py
- src/data_sources/era5_api.py

**Steps:**
1. Create ERA5Downloader class
2. Download variable: total_precipitation (ERA5 single levels)
3. Dataset: reanalysis-era5-single-levels
4. Output format: NetCDF (.nc)
5. Bounding box: use MALAYSIA_BBOX from src/utils/constants.py
6. Save to data/raw/ with naming: era5_precip_YYYYMMDD.nc
7. Handle errors: network timeout, API rate limits, invalid dates
8. Use logging (not print)
9. Use cdsapi library directly — NO proxy

## Architecture Decisions
- Use CDS API (cdsapi library) — direct connection to Copernicus CDS servers
- DO NOT use proxy_v3.py for ERA5 downloads (proxy is for AI API calls only)
- Store raw NetCDF in data/raw/ (create dir if not exists)
- File naming: era5_precip_YYYYMMDD.nc (UTC date)
- API key: read from ~/.cdsapirc first, fallback to env var CDSAPI_KEY
- BBOX format: [north, west, south, east] = [7.5, 99.5, 0.5, 119.5] per CDS API spec
- Retry logic: 3 retries with exponential backoff (2s, 4s, 8s)

## Blueprints

### MVP-03 — era5_api.py:
Class ERA5Downloader:
    DATASET = "reanalysis-era5-single-levels"
    VARIABLE = "total_precipitation"

    __init__(self, output_dir: Path | None = None)
        - Use RAW_DATA_DIR from constants if not specified
        - Create dir if not exists
        - Get CDS client from config

    download(self, date: datetime) -> Path
        - Build output filename: era5_precip_YYYYMMDD.nc
        - Check if already exists (skip if so)
        - Build CDS API request dict
        - Call _execute_download()
        - Return path

    _build_request(self, date: datetime) -> dict
        - Use MALAYSIA_BBOX from constants
        - All 24 hours, NetCDF format

    _execute_download(self, request: dict, output_path: Path) -> None
        - 3 retries, exponential backoff
        - Direct connection via cdsapi.Client()

    download_range(self, start: datetime, end: datetime) -> list[Path]
        - Loop through dates, return list of paths

## Constraints
- DO NOT modify proxy_v3.py (it's for AI API proxy, not ERA5)
- DO NOT commit API keys to git
- DO NOT hardcode paths — use constants.py
- DO NOT skip error handling
- NO circular imports

## References
- Read docs/SPECS.md for ERA5 API specifications
- Read src/utils/constants.py for MALAYSIA_BBOX, RAW_DATA_DIR
- Read proxy_v3.py header comments for proxy usage pattern