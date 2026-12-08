---
title: Coordinate Order Standard
tags: [engine, geospatial, coordinates, standards, critical]
status: active
created: 2026-03-28
source: pattern-mining-session-35
severity: critical
links: [[dual-rendering-pattern]], [[geojson-handler]]
---

# Coordinate Order Standard

## Context
GeoJSON, mapping libraries, and mathematical conventions use DIFFERENT coordinate orders.

## The Problem (Critical!)

**Different standards exist:**

| System | Order | Example | Why |
|--------|-------|---------|-----|
| **GeoJSON** | [Lon, Lat] | [101.5, 3.2] | RFC 7946 spec |
| **Google Maps** | [Lat, Lon] | [3.2, 101.5] | Human-readable |
| **Folium** | [Lat, Lon] | [3.2, 101.5] | Follows Leaflet.js |
| **Matplotlib** | [X, Y] = [Lon, Lat] | [101.5, 3.2] | Cartesian convention |
| **Shapely** | [Lon, Lat] | [101.5, 3.2] | GeoJSON standard |

**Mixing these = map in wrong location!**

### Real Bug Example:
```python
# GeoJSON has [lon, lat]
point = geojson['coordinates']  # [101.5, 3.2]

# Folium expects [lat, lon]
folium.Marker(location=point)  # ❌ WRONG! Map shows point in ocean

# Should be:
folium.Marker(location=[point[1], point[0]])  # ✅ Flip order
```

## FalakTech Standard (Official Rule)

### PRIMARY RULE: Follow GeoJSON Everywhere

**✅ Internal representation: ALWAYS [Lon, Lat]**

```python
# All internal data structures use GeoJSON order
coordinates = [longitude, latitude]  # [101.5, 3.2]
bbox = [west, south, east, north]    # [99.5, 0.5, 119.5, 7.5]
```

**✅ Convert at library boundaries ONLY**

```python
# Folium expects [lat, lon] → convert at call site
folium.Map(location=[lat, lon])  # Not [lon, lat]
folium.Marker(location=[coords[1], coords[0]])  # Explicit flip

# Matplotlib expects [lon, lat] → no conversion needed
ax.plot([lon], [lat])  # Natural order
```

## Implementation Pattern

### Storage (GeoJSON Order):
```python
# src/utils/constants.py
MALAYSIA_BBOX = {
    'west': 99.5,   # Longitude (X-axis)
    'south': 0.5,   # Latitude (Y-axis)
    'east': 119.5,  # Longitude
    'north': 7.5    # Latitude
}

# All GeoJSON files use [lon, lat]
{
  "type": "Point",
  "coordinates": [101.6958, 3.1390]  # [Lon, Lat] - Kuala Lumpur
}
```

### Processing (No Conversion):
```python
# src/processing/geojson_handler.py
def point_in_state(self, lat: float, lon: float) -> Optional[str]:
    """
    Args:
        lat: Latitude in decimal degrees
        lon: Longitude in decimal degrees

    Note:
        Shapely Point expects (lon, lat) NOT (lat, lon).
    """
    point = sg.Point(lon, lat)  # CRITICAL: (lon, lat) order
```

### Rendering (Convert at Boundary):
```python
# src/visualization/map_generator.py
def generate_map(center_coords: tuple[float, float]):
    """
    Args:
        center_coords: (lon, lat) following GeoJSON
    """
    lon, lat = center_coords

    # Folium needs [lat, lon] - convert HERE
    m = folium.Map(
        location=[lat, lon],  # ✅ Explicit flip
        zoom_start=6
    )
    return m

# src/visualization/static_exporter.py
def plot_point(coords: tuple[float, float], ax):
    """
    Args:
        coords: (lon, lat) following GeoJSON
    """
    lon, lat = coords

    # Matplotlib expects (lon, lat) - no flip needed
    ax.plot(lon, lat, 'ro')  # ✅ Natural order
```

## Type Hints (Enforcement)

```python
from typing import NewType

# Define semantic types
Longitude = NewType('Longitude', float)
Latitude = NewType('Latitude', float)
GeoJSONCoord = tuple[Longitude, Latitude]

def process_location(coords: GeoJSONCoord) -> None:
    """Type hint documents expected order."""
    lon, lat = coords  # Unpacking enforces awareness
```

## Testing Pattern

```python
# tests/test_coordinates.py

# Known location: Kuala Lumpur
KL_LON = 101.6958
KL_LAT = 3.1390
KL_GEOJSON = [KL_LON, KL_LAT]  # [lon, lat]

def test_geojson_order():
    """Verify GeoJSON uses [lon, lat]."""
    point = load_geojson_point("kuala_lumpur.json")
    assert point['coordinates'][0] == pytest.approx(KL_LON, abs=0.01)
    assert point['coordinates'][1] == pytest.approx(KL_LAT, abs=0.01)

def test_folium_conversion():
    """Verify Folium gets [lat, lon]."""
    marker = create_folium_marker(KL_GEOJSON)
    # Folium's internal _location should be [lat, lon]
    assert marker.location[0] == pytest.approx(KL_LAT, abs=0.01)
    assert marker.location[1] == pytest.approx(KL_LON, abs=0.01)

def test_bbox_order():
    """Verify bbox follows GeoJSON: [west, south, east, north]."""
    bbox = MALAYSIA_BBOX
    assert bbox['west'] < bbox['east']   # Lon increases eastward
    assert bbox['south'] < bbox['north'] # Lat increases northward
```

## Documentation Pattern

```python
def download_data(bbox: dict[str, float]):
    """
    Download data for bounding box.

    Args:
        bbox: Bounding box in GeoJSON order:
            - 'west': Western longitude (X-min)
            - 'south': Southern latitude (Y-min)
            - 'east': Eastern longitude (X-max)
            - 'north': Northern latitude (Y-max)

    Example:
        bbox = {'west': 99.5, 'south': 0.5, 'east': 119.5, 'north': 7.5}
    """
```

## Common Mistakes

### ❌ Mistake 1: Assuming All Libraries Use Same Order
```python
# Folium uses [lat, lon]
folium.Map(location=[lon, lat])  # ❌ Map in wrong place!
```

### ❌ Mistake 2: Implicit Conversions
```python
coords = geojson['coordinates']
# Which order is this? Unclear!
map.add_marker(coords)
```

### ❌ Mistake 3: Inconsistent Variable Names
```python
point = [3.2, 101.5]  # Is this [lat, lon] or [lon, lat]?
x, y = point          # Still unclear!
```

## Best Practices

**✅ Use explicit variable names:**
```python
lon, lat = coords  # Clear!
longitude, latitude = coords  # Even clearer!
```

**✅ Document in docstrings:**
```python
def process(coords: tuple[float, float]):
    """
    Args:
        coords: (lon, lat) tuple in GeoJSON order
    """
```

**✅ Comment conversions:**
```python
# Folium expects [lat, lon], so flip GeoJSON order
folium.Map(location=[coords[1], coords[0]])
```

**✅ Test with known locations:**
```python
# Use real places, not abstract values
KL = (101.6958, 3.1390)  # (lon, lat) - Kuala Lumpur
```

## Why This Matters

**Impact of wrong coordinate order:**
- ❌ Map centered on wrong country/ocean
- ❌ Data plotted in impossible locations
- ❌ API calls fail (out of bounds)
- ❌ Silent failures (no error, just wrong output)

**Detection difficulty:**
- Values look plausible (3.2 vs 101.5 both valid coords)
- Error only visible when map renders
- Hard to spot in tests (need visual check)

## Related Patterns

- [[dual-rendering-pattern]] — Coordinate handling in Folium vs Matplotlib
- [[geojson-handler]] — Point-in-polygon uses GeoJSON order

## Reference Implementations

**Correct usage in codebase:**
- `src/utils/constants.py` — MALAYSIA_BBOX definition
- `src/processing/geojson_handler.py` — `Point(lon, lat)` at line 147
- `src/visualization/map_generator.py` — Folium `[lat, lon]` conversion
- `src/visualization/static_exporter.py` — Matplotlib `[lon, lat]` natural order

## Quick Reference Card

```
STORAGE:    [Lon, Lat] (GeoJSON standard)
            [101.5, 3.2]

PROCESSING: [Lon, Lat] (no conversion)
            lon, lat = coords

FOLIUM:     [Lat, Lon] (CONVERT!)
            folium.Map(location=[lat, lon])

MATPLOTLIB: [Lon, Lat] (no conversion)
            ax.plot(lon, lat)

BBOX:       {west, south, east, north}
            {Lon, Lat, Lon, Lat}
```

**Remember:** When in doubt, follow GeoJSON. Convert only at library boundaries.

## References

- RFC 7946 (GeoJSON spec): https://tools.ietf.org/html/rfc7946#section-3.1.1
- Lesson #16 (Critical coordinate order rule)