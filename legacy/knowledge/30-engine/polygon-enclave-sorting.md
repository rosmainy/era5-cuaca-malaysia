---
tags: [sop, pattern, production, 30-engine]
created: 2026-03-28
status: active
lesson: [#135]
---

# Polygon Enclave Sorting

## Context
When performing spatial point-in-polygon queries on GeoJSON data that contains enclaves (one region entirely within another, such as W.P. Kuala Lumpur inside Selangor).

## Problem
A point in Kuala Lumpur is also inside the Selangor boundary. If a point-in-polygon check iterates over the polygons in the wrong order, it may return the larger region (Selangor) instead of the correct enclave (Kuala Lumpur).

## Solution
Always sort polygons by their area in ascending order before performing point-in-polygon checks. This ensures that the smaller enclave (e.g., Kuala Lumpur) is checked first and the query returns the most specific region correctly.

```python
from shapely.geometry import shape, Point

# Load GeoJSON features
features = [
    {"properties": {"name": "Selangor"}, "geometry": {...}},
    {"properties": {"name": "W.P. Kuala Lumpur"}, "geometry": {...}},
]

# 1. Convert to shapes and calculate area
shapes_with_area = []
for f in features:
    poly = shape(f["geometry"])
    shapes_with_area.append((poly, f["properties"]["name"], poly.area))

# 2. SORT by area ASCENDING
shapes_with_area.sort(key=lambda x: x[2])

# 3. Perform point-in-polygon check
p = Point(101.686, 3.139) # (lon, lat)
for poly, name, area in shapes_with_area:
    if poly.contains(p):
        print(f"Correct state found: {name}")
        break
```

## Benefits
- **Accuracy**: Correctly identifies enclaves (KL/Putrajaya/Labuan) without complex spatial logic.
- **Simplicity**: No need for complex "exclude hole" logic or expensive GIS operations.
- **Predictability**: Consistent results regardless of the original order in the GeoJSON file.

## Anti-patterns
- **Iterating in file order**: Returning the first matching polygon from an unsorted GeoJSON list.
- **Assuming no overlap**: Ignoring the fact that administrative boundaries often overlap or nest.

## References
- Lesson #135 (point_in_state() returned Selangor for KL)
- [[knowledge/30-engine/coordinate-order-standard.md]]
- [[src/processing/map_generator.py]]
