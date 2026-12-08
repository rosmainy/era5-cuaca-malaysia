---
title: Weather Visualization Patterns
tags: [visualization, research, patterns]
created: 2026-03-20
session: 23
status: core
---

Core architectural patterns for weather visualization in Python, promoted from research notes. This note outlines industry standards and best practices for meteorological data display.

## Core Architectural Patterns

### A. Data Handling (The "NetCDF/Xarray" Pattern)
- **Lazy Loading:** Use `xarray` with `dask` to handle large ERA5 datasets without overwhelming RAM.
- **Coordinate Normalization:** Standardize `(lat, lon)` early to prevent projection errors.
- **Unit Conversion:** Convert raw ERA5 units (e.g., meters of water) to standard meteorological units (e.g., millimeters) using explicit factors.

### B. Spatial Analysis (The "Boundary" Pattern)
- **GeoJSON Enclave Handling:** Sort polygons by area ascending to ensure smaller enclaves are processed before their containing regions.
- **Representative Points:** Use `shapely.representative_point()` instead of `centroid` for label placement within irregular polygons.

### C. Visualization (The "Dual-Output" Pattern)
- **Interactive (Folium/Leaflet):** Used for "Explore" mode, layering Choropleth or GeoJson over base maps.
- **Static (Matplotlib/Agg):** Used for "Report" mode, employing the `Agg` backend for headless PNG generation.

Connected to [[weather-visualization]], [[folium-choropleth]], and [[matplotlib-static]].

## Implementation Checklist
- [ ] Implement `dask` for multi-year analysis scalability.
- [ ] Adopt `representative_point()` for label placement in `static_exporter.py`.
- [ ] Ensure `plt.close('all')` is called in all exporters to prevent memory leaks.
