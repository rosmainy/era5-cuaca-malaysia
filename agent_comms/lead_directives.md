# LEAD DIRECTIVES — Sprint 3 Active

## Meta
- **Sprint:** Sprint 3: GeoJSON Loader + Radar Processor
- **Generated:** 2026-03-16
- **Status:** COMPLETE

## Sprint Goal
Build GeoJSON state boundary loader and ERA5 precipitation-to-radar processor. End state: given a NetCDF file path, system returns {state_name: {"precip_mm": float, "intensity": str, "color": str}} for all 16 Malaysian states.

## Task Sequence

1. **MVP-05: GeoJSON Loader**
   - File: src/processing/geojson_handler.py
   - Also create: src/processing/__init__.py
   - Load data/geojson/malaysia_states.geojson
   - Parse all 16 state boundaries into shapely geometries
   - Provide point_in_state(lat, lon) lookup
   - Cross-validate state names with constants.STATE_NAMES

2. **MVP-06: Radar Data Processor**
   - File: src/processing/radar_processor.py
   - Load ERA5 NetCDF, extract precipitation grid
   - Convert metres to mm (x1000)
   - Aggregate by state using GeoJSONHandler
   - Classify intensity + assign color

## Architecture Decisions
- Use shapely>=2.0 for point-in-polygon (add to requirements.txt)
- DO NOT use geopandas — use shapely + json only
- GeoJSON property key: INSPECT actual data/geojson/malaysia_states.geojson to find correct key
- State name validation: cross-check against STATE_NAMES from src/utils/constants.py
- Handle both Polygon AND MultiPolygon (Sabah, Sarawak, islands)
- shapely Point takes (lon, lat) NOT (lat, lon)
- ERA5 total_precipitation variable is tp, unit is metres — multiply x1000 for mm
- Use COLOR_MAP from src/utils/constants.py for color assignment
- Grid points in sea (no state match) skip silently

## Blueprints

### MVP-05 — src/processing/geojson_handler.py

class GeoJSONHandler:
    __init__(geojson_path: Path = None) -> default to constants.GEOJSON_PATH, load+validate on init
    load() -> dict: json.load, validate FeatureCollection with 16 features
    get_state_boundaries() -> dict[str, shapely.Geometry]: parse Feature to shapely.geometry.shape()
    get_state_names() -> list[str]: cross-validate with constants.STATE_NAMES
    point_in_state(lat: float, lon: float) -> str | None: Point(lon,lat), test .contains()
    get_all_geometries() -> dict[str, shapely.Geometry]: cached for reuse

### MVP-06 — src/processing/radar_processor.py

INTENSITY_THRESHOLDS = No Rain(0-0.1), Light(0.1-2.5), Moderate(2.5-7.5), Heavy(7.5-15), Very Heavy(15+)

class RadarProcessor:
    __init__(geojson_handler: GeoJSONHandler): store handler, cache geometries
    load_era5_data(netcdf_path: Path) -> xr.Dataset: open_dataset, validate tp, convert m to mm
    aggregate_by_state(dataset: xr.Dataset) -> dict[str, float]: grid point lookup, average per state
    classify_intensity(precip_mm: float) -> str: match thresholds
    get_radar_data(netcdf_path: Path) -> dict[str, dict]: MAIN METHOD, returns {state: {precip_mm, intensity, color}}

## Constraints
- DO NOT modify proxy_v3.py
- DO NOT use geopandas
- DO NOT hardcode paths — use constants.py
- DO NOT use print() — use logging
- DO NOT assume GeoJSON property key — inspect actual file
- DO add shapely>=2.0 to requirements.txt
- DO add type hints + docstrings on all public methods
- DO handle sea points (return None, skip)

## Check-in Protocol
1. Builder: Update builder_output.md (files, line counts, decisions, test results)
2. Reviewer: Update reviewer_feedback.md (Critical/Minor/Optional)
3. Editor: Update editor_fixes.md (fixes, tests, git push confirmation)
4. ALL: Update TASK_BOARD.md