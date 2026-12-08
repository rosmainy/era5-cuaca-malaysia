---
title: Dual-Source Rendering Pattern
tags: [engine, visualization, rendering, folium, matplotlib, separation]
status: active
created: 2026-03-28
source: pattern-mining-session-35
reference: map_generator.py, static_exporter.py
links: [[coordinate-order-standard]], [[cli-orchestration-pattern]]
---

# Dual-Source Rendering Pattern

## Context
Support multiple output formats (interactive + static) from single data pipeline.

## Problem
Visualization often tightly coupled to rendering library:
- One codebase for HTML maps (Folium)
- Separate codebase for PNG exports (Matplotlib)
- Data processing duplicated
- Inconsistent coloring/styling between formats
- Hard to maintain feature parity

## Solution
**Dual-Source Rendering Pattern:**
```
Single Data Pipeline
↓
[Processed Data]
↓
┌───┴───┐
↓       ↓
Renderer A Renderer B
(Folium) (Matplotlib)
↓       ↓
.html   .png
```

**Key principle:** Data processing happens ONCE, rendering happens in parallel branches.

## Example (ERA5 Weather Maps)

### Shared Color Map (Critical!)
```python
# src/utils/constants.py
COLOR_MAP = {
    "No Rain": "#FFFFFF",
    "Light": "#C6DBEF",      # Light blue
    "Moderate": "#6BAED6",   # Blue
    "Heavy": "#2171B5",      # Dark blue
    "Very Heavy": "#08306B"  # Navy blue
}
```

Both renderers use `RadarProcessor.get_color()` — single source of truth.

### Data Pipeline (Shared):
```python
# src/processing/radar_processor.py
class RadarProcessor:
    @staticmethod
    def get_color(precip_mm: float) -> str:
        """Get color for precipitation level."""
        if precip_mm < 0.1:
            return COLOR_MAP["No Rain"]
        elif precip_mm <= 2.5:
            return COLOR_MAP["Light"]
        elif precip_mm <= 7.5:
            return COLOR_MAP["Moderate"]
        elif precip_mm <= 15.0:
            return COLOR_MAP["Heavy"]
        else:
            return COLOR_MAP["Very Heavy"]

    def process(self, netcdf_path: Path) -> Dict[str, float]:
        """Process once, use in both renderers."""
        # Extract and average precipitation per state
        state_precip = {}
        for state_name, geometry in geojson.items():
            values = self.extract_values(nc_data, geometry)
            state_precip[state_name] = float(np.mean(values))
        return state_precip
```

### Renderer A: Interactive (Folium)
```python
# src/visualization/map_generator.py
def create_precipitation_map(state_precip: dict) -> folium.Map:
    """Render interactive HTML map."""
    m = folium.Map(location=MALAYSIA_CENTER, zoom_start=DEFAULT_ZOOM)

    def style_function(feature):
        state_name = feature['properties'].get('name')
        precip = state_precip.get(state_name, 0.0)
        return {
            'fillColor': RadarProcessor.get_color(precip),
            'color': 'black',
            'weight': 1,
            'fillOpacity': 0.7
        }

    folium.GeoJson(self.geojson_data, style_function=style_function).add_to(m)
    return m
```

### Renderer B: Static (Matplotlib)
```python
# src/visualization/static_exporter.py
def export_png(state_data: dict, timestamp: datetime, title: str) -> Path:
    """Render static PNG/PDF map."""
    fig, ax = plt.subplots(figsize=(12, 10))

    # Plot states using SAME color logic
    for state_name in MALAYSIA_STATES:
        precip = state_data.get(state_name, 0.0)
        color = RadarProcessor.get_color(precip)  # ← SAME FUNCTION!

        polygon = Polygon(poly_coords, closed=True)
        polygon.set_facecolor(color)
        ax.add_patch(polygon)

    plt.savefig(output_path, dpi=300, bbox_inches='tight')

    # Close figure to prevent memory leak (CRITICAL!)
    plt.close(fig)

    return output_path
```

## Benefits

| Aspect | Tight Coupling | Dual-Source Pattern |
|--------|----------------|---------------------|
| Data processing | Duplicated | Single pipeline |
| Color consistency | Manual sync | Shared constants |
| Feature parity | Drift over time | Guaranteed |
| Testing | Test both paths | Test data + renderers separately |
| Maintenance | 2× effort | ~1.3× effort |

## Key Principles

### 1. Single Data Contract
```python
# Both renderers consume this format
state_precip: Dict[str, float]  # {state_name: precipitation_mm}
```

### 2. Shared Color Map
```python
# ✅ GOOD: One source of truth
from src.utils.constants import COLOR_MAP
from src.processing.radar_processor import RadarProcessor

color = RadarProcessor.get_color(precip)

# ❌ BAD: Each renderer has own constants
color = '#90EE90'  # Different in each renderer!
```

### 3. Memory Management (Matplotlib!)
```python
# Critical for static rendering
def generate_static_map(data, output_path):
    fig, ax = plt.subplots()
    # ... render ...
    plt.savefig(output_path)
    plt.close(fig)  # ✅ MUST close to prevent memory leak

# Generating 100 maps WITHOUT plt.close():
# → RAM usage grows to 2GB+
```

### 4. Coordinate Order
```python
# Folium uses [lat, lon]
folium.Map(location=[4.0, 109.0])

# Matplotlib uses [lon, lat]
ax.plot([109.0, 4.0])

# Map appears in wrong location if confused!
# See: [[coordinate-order-standard]]
```

## Architecture

```
app.py (CLI entry point)
    ↓
radar_processor.py
    ↓ process()
    ↓
state_precip: dict
    ↓
    ┌─────────────┴────────────┐
    ↓                          ↓
map_generator.py        static_exporter.py
create_precipitation()  export_png()
    ↓                          ↓
   map.html                  map.png
```

Both import:
- `constants.py` (COLOR_MAP, MALAYSIA_BBOX)
- `radar_processor.py` (RadarProcessor.get_color)

## Testing Strategy

```python
# Test data pipeline once
def test_radar_processor():
    data = processor.process(sample_nc, geojson)
    assert 'Selangor' in data
    assert 0 <= data['Selangor'] <= 500

# Test renderers with SAME fixture
@pytest.fixture
def sample_state_data():
    return {'Selangor': 25.5, 'KL': 0.0}

def test_folium_renderer(sample_state_data):
    m = create_precipitation_map(sample_state_data)
    assert isinstance(m, folium.Map)

def test_matplotlib_renderer(sample_state_data, tmp_path):
    output = tmp_path / 'test.png'
    export_png(sample_state_data, datetime.now(), "Test", output_path=output)
    assert output.exists()
    # No memory leak if we got here without OOM!
```

## Common Pitfalls

### ❌ Color Drift
```python
# map_generator.py
color = '#6BAED6'  # Moderate blue

# static_exporter.py
color = '#6BAED7'  # Slightly different!

# Users notice: "Why do formats look different?"
```

**Fix:** Use shared `RadarProcessor.get_color()`.

### ❌ Coordinate Order
```python
# Folium: [lat, lon]
folium.Map(location=[4.0, 109.0])

# Matplotlib: [lon, lat] → NEEDS CARE!
ax.set_xlim(west, east)  # Longitude
ax.set_ylim(south, north)  # Latitude
```

**Fix:** See [[coordinate-order-standard]] pattern.

### ❌ Memory Leaks
```python
# Generate 100 maps
for i in range(100):
    generate_static_map(data, f'map_{i}.png')
    # Forgot plt.close() → RAM grows to 2GB+
```

**Fix:** Always `plt.close(fig)` in static renderer.

## Real-World Evidence

ERA5 Project:
- Data pipeline: 225 lines (shared)
- Folium renderer: 187 lines (map_generator.py)
- Matplotlib renderer: 292 lines (static_exporter.py)
- Shared constants: 50 lines
- Color consistency: 100% (uses RadarProcessor.get_color)
- Tests: 45/45 passing

## When to Use

**Use Dual-Source Rendering when:**
- Users need both interactive + print/PDF outputs
- Same data, different presentation contexts
- Consistency between formats is critical
- Multiple export formats planned

**Don't use when:**
- Only one output format needed
- Formats require fundamentally different data
- Renderers are too different to share logic

## Related Patterns

- [[coordinate-order-standard]] — Lon/Lat consistency
- [[cli-orchestration-pattern]] — How app.py selects renderer
- [[logging-patterns]] — Step boundary logging

## Reference Implementations

- `map_generator.py` — Folium renderer (187 lines)
- `static_exporter.py` — Matplotlib renderer (292 lines)
- `radar_processor.py` — Shared processing logic (225 lines)