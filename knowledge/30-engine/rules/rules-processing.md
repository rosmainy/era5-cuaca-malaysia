---
tags: [rules, processing, climate]
date: 2026-04-03
status: production
---

### Domain Rules: Data Processing

Rules for editing files in `src/processing/`.

#### Climate Variable Conversions
- **ERA5 Precipitation.** `total_precipitation` is in METERS. Multiply by 1000 for mm.
- **Intensity Scales.** Use thresholds and color scales from `src/utils/constants.py`.

#### Geometry Operations
- **Coordinate Order.** `shapely.Point` takes (lon, lat). ALWAYS use `Point(longitude, latitude)`.
- **Enclave States.** Sort polygons by area ascending (smallest first) before point-in-polygon checks.
- **Dependencies.** Use `shapely` and `json` only. Avoid adding a `geopandas` dependency.

#### Radar Processing
- **Thresholds.** Use intensity thresholds from constants for radar data classification.
- **Harmonization.** Thresholds should be consistent across constants, processors, and visualizers.
