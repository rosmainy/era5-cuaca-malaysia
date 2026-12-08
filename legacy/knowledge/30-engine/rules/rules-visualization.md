---
tags: [rules, visualization, mapping]
date: 2026-04-03
status: production
---

### Domain Rules: Visualization

Rules for editing files in `src/visualization/`.

#### GeoJSON and Coordinate Precision
- **#176: NEVER Mutate GeoJSON in-place.** Use `copy.deepcopy()` to modify GeoJSON properties in loops.
- **#187: Coordinate Precision.** Max 4 decimal places for all coordinates (e.g., `round(coord, 4)`).

#### Geometry and Boundaries
- **Constants.** ALWAYS use `MALAYSIA_BBOX` from `src/utils/constants.py` for map limits.
- **MultiPolygon.** Ensure support for `MultiPolygon` geometries (e.g., for island states).
- **Coordinate Order.** `shapely.Point` takes (lon, lat). Explicitly use `Point(longitude, latitude)`.

#### Rendering and Performance
- **Dual Rendering.** Support both Folium (interactive) and Matplotlib (static) rendering paths.
- **Memory Management.** Use `plt.close()` after rendering plots to prevent memory leaks.
- **Color Mapping.** Extract shared visual logic to processing or constants to maintain consistency.
