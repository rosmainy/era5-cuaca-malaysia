---
title: "map_generator.py Optimization Research — Session 43A"
tags: [autoresearch, research, optimization, patterns]
status: inbox
session: 43
date: 2026-03-30
---

# Optimization Research: Map Generator Performance

## Finding 1: Coordinate Precision Reduction
**Source:** Open Innovations / ONS Geoportal Best Practices
**URL:** https://open-innovations.org/blog/2023-07-25-tips-for-optimising-geojson-files
**Language/Context:** GeoJSON / Web Mapping

**Technique Description:**
Reducing the decimal precision of coordinates (Latitude/Longitude). Standard GeoJSON often contains 15+ decimal places (nanometer precision), but for web maps, 5-6 decimal places are sufficient (1 meter precision). This drastically reduces the string size of the GeoJSON embedded in the HTML.

**Performance Improvement:**
- Reported: 25-40% reduction in file size.
- Conditions: Applies to all GeoJSON data.
- Trade-offs: Minor loss in theoretical precision (not visible at standard zoom levels).

**Code example:**
```python
# Before
# Coordinates: [101.68685432109876, 3.1390123456789]

# After
def truncate_coords(obj, precision=5):
    if isinstance(obj, float):
        return round(obj, precision)
    if isinstance(obj, dict):
        return {k: truncate_coords(v, precision) for k, v in obj.items()}
    if isinstance(obj, list):
        return [truncate_coords(x, precision) for x in obj]
    return obj

geojson_data = truncate_coords(original_geojson, 5)
```
**Applicable to our case:** Yes
**Implementation effort:** 1 hour
**Risk level:** Low
**Reason:** We already handle GeoJSON in `src/processing/geojson_handler.py`. This is a simple post-processing step.

## Finding 2: Geometry Simplification (Douglas-Peucker)
**Source:** Shapely Documentation / StackOverflow
**URL:** https://shapely.readthedocs.io/en/stable/manual.html#object.simplify
**Language/Context:** Python / Shapely

**Technique Description:**
Using the Douglas-Peucker algorithm to remove redundant vertices that don't significantly change the shape. This is critical for complex coastal boundaries in Malaysia.

**Performance Improvement:**
- Reported: Up to 90% reduction in vertex count.
- Conditions: High-resolution source data (like our Malaysia states GeoJSON).
- Trade-offs: Visual "blockiness" if tolerance is too high.

**Code example:**
```python
# Before
polygon = shape(feature['geometry'])

# After
polygon = shape(feature['geometry'])
simplified = polygon.simplify(tolerance=0.001, preserve_topology=True)
feature['geometry'] = mapping(simplified)
```
**Applicable to our case:** Yes
**Implementation effort:** 2-4 hours (need to find optimal tolerance)
**Risk level:** Medium
**Reason:** Could create gaps between state boundaries if `preserve_topology` isn't enough or if tolerance is too high.

## Finding 3: TopoJSON Conversion
**Source:** Pessini (Medium) / TopoJSON Project
**URL:** https://pessini.medium.com/spatial-data-reducing-folium-map-file-size-with-python-8c5a3de4cffe
**Language/Context:** Python / Folium / TopoJSON

**Technique Description:**
Converting GeoJSON to TopoJSON. TopoJSON encodes topology rather than discrete geometries, eliminating redundant shared boundaries between states. Folium has built-in (though less documented) support for TopoJSON.

**Performance Improvement:**
- Reported: 80%+ reduction in file size for complex administrative boundaries.
- Conditions: Best for maps with many shared borders (like 16 Malaysian states).
- Trade-offs: Requires `topojson` library or manual topology extraction.

**Code example:**
```python
# Before
folium.GeoJson(geojson_data).add_to(m)

# After
import topojson as tp
topo = tp.Topology(geojson_data)
# Note: Folium usage varies by version, usually requires specialized handling
```
**Applicable to our case:** Partially
**Implementation effort:** Full refactor (requires new dependency)
**Risk level:** High
**Reason:** Adding `topojson` as a dependency might break our $0/minimalist environment if not carefully managed.

## Finding 4: Marker Clustering & Lazy Loading
**Source:** Folium Documentation / Pythonology
**URL:** https://www.youtube.com/watch?v=jhAEy70XNi0
**Language/Context:** Javascript / Folium

**Technique Description:**
For point data (like individual rain gauges), using `MarkerCluster` to prevent the browser from rendering thousands of individual DOM elements simultaneously.

**Performance Improvement:**
- Reported: Exponential improvement in pan/zoom smoothness.
- Conditions: High density of point features.
- Trade-offs: Points are hidden behind clusters at high zoom levels.

**Code example:**
```python
# Before
for lat, lon in coords:
    folium.Marker([lat, lon]).add_to(m)

# After
from folium.plugins import MarkerCluster
marker_cluster = MarkerCluster().add_to(m)
for lat, lon in coords:
    folium.Marker([lat, lon]).add_to(marker_cluster)
```
**Applicable to our case:** Partially
**Implementation effort:** 1 hour
**Risk level:** Low
**Reason:** Our current map uses Choropleth/Polygons mainly, but future rainfall point data will need this.

---

# Synthesis: Top 3 Recommended

1. **Coordinate Precision Reduction:** (Finding 1) - **Why this first**: Lowest risk, immediate "free" size reduction without changing the visual shape.
2. **Geometry Simplification:** (Finding 2) - **Why this next**: Massive performance gain for the browser rendering engine by reducing the number of paths to draw.
3. **Marker Clustering:** (Finding 4) - **Why this third**: Essential if we scale to 100+ rainfall observation points across Malaysia.

### Combined Improvement Estimate
If all 3 applied together: **~60-80% improvement** in map load time and interactive responsiveness.
Feasible in one session: **Yes** (Finding 1 & 2 are very complementary).

---

# Session 43B Application Plan
- **Iteration 1-7:** Implement Finding 1 (Precision) in `geojson_handler.py`.
- **Iteration 8-14:** Implement Finding 2 (Simplification) with a 0.0001 tolerance baseline.
- **Iteration 15-20:** Benchmark and tune tolerance using a sample ERA5 NetCDF.

**Keep best:** Autoresearch script will track vertex count vs file size vs visual quality.
**Success criteria:** Map size < 500KB (currently ~1.2MB estimate), smooth 60fps pan/zoom.
