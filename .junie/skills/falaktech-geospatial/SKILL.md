---
name: falaktech-geospatial
description: Specialized rules for geospatial data processing in FalakTech. Includes coordinate order, polygon handling, and state naming standards.
---

You are working with Malaysian geospatial data. You MUST strictly adhere to these standards:

## 1. Coordinate Order (CRITICAL)
- **GeoJSON Standard:** Internal representation ALWAYS uses `[Longitude, Latitude]`.
- **Library Boundaries:** Flip to `[Latitude, Longitude]` ONLY at the boundary of libraries that require it (e.g., Folium, Google Maps).
- **Shapely:** `Point(longitude, latitude)` NOT `Point(latitude, longitude)`.
- **Reference:** [[coordinate-order-standard]]

## 2. Polygon Handling & Federal Territories
- **Federal Territories (KL/PJY/LBN):** These are enclaves. ALWAYS sort polygons by area ascending before performing `contains` or `within` checks to ensure points are correctly assigned to the city rather than the surrounding state (Lesson #135).
- **Naming:** ALWAYS use `W.P.` prefix for federal territories: `W.P. Kuala Lumpur`, `W.P. Putrajaya`, `W.P. Labuan`.
- **Validation:** Use `representative_point()` or verify coordinates against actual GeoJSON polygons before writing tests (Lesson #136).

## 3. ERA5 Data Units
- **Precipitation:** ERA5 `total_precipitation` is in **METRES**. ALWAYS multiply by 1000 to convert to millimeters (mm) for standard weather reporting.
- **Bounding Box:** Use `MALAYSIA_BBOX` from `src/utils/constants.py` for all map limits.
