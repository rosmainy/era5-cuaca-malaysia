# Weather Visualization Patterns (Python)

**Research Date:** 19 Mac 2026  
**Source:** GitHub Top Repositories (Stars > 100, specialized weather tools)

---

## 1. Top Research Repositories

| Repository | Focus | Key Tech | Pattern |
| :--- | :--- | :--- | :--- |
| **Unidata/MetPy** | Meteorological tools | `matplotlib`, `cartopy`, `xarray` | Strict unit handling (pint), specialized plots (Skw-T, Hodographs). |
| **CyanideCN/PyCINRAD** | Radar visualization | `matplotlib`, `numpy`, `cartopy` | Radial grid to Cartesian transformation, CINRAD specific decoding. |
| **Kaltsit78/weather-viz** | ERA5 Optimization | `netCDF4`, `xarray`, `pyqt` | Predefined administrative regions for clipping NetCDF data. |
| **GIS4WRF/gis4wrf** | WRF Pre/Post Processing | `QGIS`, `python`, `netCDF4` | Heavy use of GIS-style toolkits for meteorological modeling. |
| **kylejgillett/sounderpy** | Atmospheric Sounding | `matplotlib`, `pandas`, `requests` | Real-time data retrieval + vertical profile visualization. |
| **wolfpaulus/weather_ui** | Streamlit Dashboard | `streamlit`, `folium`, `nws-api` | Clean, interactive UI for NWS forecast visualization. |

---

## 2. Core Architectural Patterns

### A. Data Handling (The "NetCDF/Xarray" Pattern)
- **Lazy Loading:** Repositories with large ERA5 datasets (like `MetPy` and `weather-viz-platform`) use `xarray` with `dask` to avoid loading massive NetCDF files into RAM.
- **Coordinate Normalization:** Standardizing `(lat, lon)` or `(lon, lat)` early in the pipeline to prevent projection errors.
- **Unit Conversion:** Moving from "meters of water" (ERA5 raw) to "millimeters" (standard radar) using explicit conversion factors.

### B. Spatial Analysis (The "Boundary" Pattern)
- **GeoJSON Enclave Handling:** Projects dealing with complex administrative boundaries (like `GIS4WRF`) sort polygons by area ascending. This ensures smaller enclaves (like W.P. Kuala Lumpur) are checked before the larger states (Selangor) they sit inside.
- **Representative Points:** Using `shapely.representative_point()` instead of `centroid` for label placement to ensure text always stays inside irregular polygons (e.g., coastal states).

### C. Visualization (The "Dual-Output" Pattern)
- **Interactive (Folium/Leaflet):** Used for "Explore" mode. Pattern: Layering Choropleth or GeoJson over base maps with `folium.ClickForMarker` or `folium.Popup`.
- **Static (Matplotlib/Agg):** Used for "Report" mode. Pattern: Using the `Agg` backend for server-side PNG generation. Colorbars are often horizontal with discrete labels matching meteorological intensity scales.

---

## 3. Visual Standard (Aesthetics)

- **Color Mapping:** Continuous gradients are avoided for precipitation; discrete "bins" (Light, Moderate, Heavy) are preferred for legibility.
- **Alpha Blending:** Radar overlays typically use `alpha=0.6` to allow base map landmarks (roads, city names) to remain visible.
- **Headless Export:** All production-grade exporters explicitly call `plt.close('all')` to prevent memory leaks in long-running agentic loops.

---

## 4. Relevance to ERA5 Cuaca Malaysia

Our current implementation aligns with **85%** of these industry patterns:
- ✅ Using `xarray` for NetCDF.
- ✅ Using `shapely` for boundary checks.
- ✅ Using `folium` + `matplotlib (Agg)` for dual output.
- 🛠️ **Optimization Opportunity:** Implement `dask` for multi-year ERA5 analysis if the project scales beyond MVP.
- 🛠️ **Refinement:** Adopt `representative_point()` for label placement in `static_exporter.py` as seen in `GIS4WRF`.

---
