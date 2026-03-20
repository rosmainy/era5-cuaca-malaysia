---
title: Weather Visualization Patterns
tags: [visualization, pattern, research, python]
created: 2026-03-20
session: 23
status: production
---

Core architectural patterns for weather visualization, promoted from research findings in `references/research/weather-viz-patterns.md`.

## Core Patterns

### 1. Data Handling (The "NetCDF/Xarray" Pattern)
- **Lazy Loading:** Use `xarray` with `dask` for large ERA5 datasets to avoid memory issues.
- **Coordinate Normalization:** Standardize `(lat, lon)` early to prevent projection errors.
- **Unit Conversion:** Convert ERA5 raw "meters of water" to "millimeters" for standard radar visualization.

### 2. Spatial Analysis (The "Boundary" Pattern)
- **Enclave Handling:** Sort polygons by area ascending for correct point-in-polygon checks (e.g., Kuala Lumpur inside Selangor).
- **Representative Points:** Use `shapely.representative_point()` instead of `centroid` for accurate label placement.

### 3. Visualization (The "Dual-Output" Pattern)
- **Interactive (Folium/Leaflet):** For exploration; uses GeoJson layers and popups.
- **Static (Matplotlib/Agg):** For reports; uses `Agg` backend for headless server-side generation.

## Implementation in ERA5 Project
- [[weather-visualization]] — Main MOC for visualization logic.
- [[folium-choropleth]] — Implementation of interactive maps.
- [[matplotlib-static]] — Implementation of static reports.

## TODO
- Implement `dask` for multi-year analysis.
- Update `static_exporter.py` to use `representative_point()`.
