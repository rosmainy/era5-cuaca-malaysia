---
title: Technical Specifications
tags: [specs, technical, era5]
created: 2026-03-19
session: 20
type: documentation
---
# 🔧 TECHNICAL SPECIFICATIONS — ERA5 Cuaca Malaysia

**Project:** ERA5 Cuaca Malaysia / FalakTech Weather
**Phase:** Phase 1 MVP — Radar Hujan Malaysia
**Last Updated:** 13 Mac 2026

---

## 📡 DATA SOURCES

### ERA5 Climate Reanalysis

**Provider:** Copernicus Climate Data Store (CDS)
**API:** CDS API (cdsapi Python package)
**Endpoint:** https://cds.climate.copernicus.eu/api/v2

**Variables Used:**
- `total_precipitation` — Total precipitation (m)
- Time resolution: Hourly
- Spatial resolution: 0.25° × 0.25° (~28 km)

**Geographic Coverage:**
```python
# Malaysia bounding box
BOUNDING_BOX = {
    'north': 7.5,    # Perlis
    'south': 0.5,    # Johor
    'east': 119.5,   # Sabah
    'west': 99.5     # Perlis
}
```

**Data Format:**
- **Download:** NetCDF (.nc)
- **Processing:** xarray DataArray
- **Storage:** Local cache in `data/raw/`

**Rate Limits:**
- Max 2 concurrent requests
- 1 request per 10 seconds recommended
- Use `proxy_v3.py` for reliability

### MET Malaysia (Fallback)

**Source:** http://www.met.gov.my/
**Data Type:** Radar images (PNG/JPG)
**Update Frequency:** Every 10 minutes
**Coverage:** Peninsular Malaysia, Sabah, Sarawak

**Usage:**
- Fallback if ERA5 unavailable
- Real-time updates (ERA5 has 5-day delay)
- Image scraping via BeautifulSoup

### GeoJSON Boundaries

**File:** `data/geojson/malaysia_states.geojson`
**Format:** GeoJSON FeatureCollection
**CRS:** WGS84 (EPSG:4326)

**Structure:**
```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "properties": {
        "name": "Johor",
        "code": "JHR"
      },
      "geometry": {
        "type": "Polygon",
        "coordinates": [...]
      }
    },
    // ... 13 states + 3 federal territories
  ]
}
```

---

## 🏗️ MODULE SPECIFICATIONS

### 1. Configuration Module

**File:** `src/config.py`

**Purpose:** Centralized configuration and credentials

**Contents:**
```python
# API Credentials
CDS_API_KEY = "your-api-key-here"
CDS_API_URL = "https://cds.climate.copernicus.eu/api/v2"

# Geographic Settings
MALAYSIA_BBOX = {
    'north': 7.5,
    'south': 0.5,
    'east': 119.5,
    'west': 99.5
}

# State List
MALAYSIA_STATES = [
    "Johor", "Kedah", "Kelantan", "Melaka", "Negeri Sembilan",
    "Pahang", "Penang", "Perak", "Perlis", "Sabah", "Sarawak",
    "Selangor", "Terengganu", "Kuala Lumpur", "Labuan", "Putrajaya"
]

# File Paths
DATA_DIR = "data/"
OUTPUT_DIR = "output/"
GEOJSON_PATH = "data/geojson/malaysia_states.geojson"

# Processing Settings
PRECIPITATION_THRESHOLD = 0.1  # mm (below this = no rain)
COLOR_SCALE = "YlGnBu"  # Matplotlib colormap
MAP_ZOOM = 6  # Folium zoom level
```

---

### 2. ERA5 API Client

**File:** `src/data_sources/era5_api.py`

**Class:** `ERA5Client`

**Methods:**
```python
def __init__(self, api_key: str, use_proxy: bool = True):
    """Initialize CDS API client"""

def download_precipitation(
    self,
    start_date: str,  # Format: "2026-03-13"
    end_date: str,
    bbox: dict,
    output_path: str
) -> str:
    """
    Download precipitation data for date range

    Returns:
        str: Path to downloaded NetCDF file
    """

def get_latest_data(self, hours: int = 24) -> str:
    """Get data for last N hours"""

def verify_download(self, file_path: str) -> bool:
    """Check if NetCDF file is valid"""
```

**Dependencies:**
- `cdsapi`
- `proxy_v3.py` (for downloads)
- `xarray` (for validation)

**Error Handling:**
- Retry logic (3 attempts)
- Timeout: 300 seconds
- Log all API calls

---

### 3. Radar Data Processor

**File:** `src/processing/radar_processor.py`

**Class:** `RadarProcessor`

**Methods:**
```python
def __init__(self, geojson_path: str):
    """Load state boundaries"""

def load_netcdf(self, file_path: str) -> xr.DataArray:
    """Load and validate NetCDF file"""

def filter_by_bbox(
    self,
    data: xr.DataArray,
    bbox: dict
) -> xr.DataArray:
    """Extract Malaysia region"""

def aggregate_by_state(
    self,
    data: xr.DataArray
) -> dict:
    """
    Calculate average precipitation per state

    Returns:
        dict: {"Johor": 12.5, "Selangor": 8.3, ...}
    """

def convert_to_radar_intensity(
    self,
    precipitation: float
) -> str:
    """
    Convert mm/hour to radar category

    Returns:
        str: "No Rain" | "Light" | "Moderate" | "Heavy" | "Extreme"
    """
```

**Intensity Scale:**
```python
INTENSITY_SCALE = {
    (0, 0.1): "No Rain",
    (0.1, 2.5): "Light",      # 0.1-2.5 mm/hr
    (2.5, 10): "Moderate",    # 2.5-10 mm/hr
    (10, 50): "Heavy",        # 10-50 mm/hr
    (50, float('inf')): "Extreme"  # >50 mm/hr
}
```

---

### 4. GeoJSON Handler

**File:** `src/processing/geojson_handler.py`

**Class:** `GeoJSONHandler`

**Methods:**
```python
def __init__(self, file_path: str):
    """Load GeoJSON file"""

def get_state_boundaries(self) -> dict:
    """
    Returns:
        dict: {
            "Johor": Polygon(...),
            "Selangor": Polygon(...),
            ...
        }
    """

def point_in_state(self, lat: float, lon: float) -> str:
    """
    Find which state contains a coordinate

    Returns:
        str: State name or None
    """

def validate_geojson(self) -> bool:
    """Check GeoJSON integrity"""
```

**Dependencies:**
- `shapely`
- `json`

---

### 5. Map Generator

**File:** `src/visualization/map_generator.py`

**Class:** `MapGenerator`

**Methods:**
```python
def __init__(self, geojson_path: str):
    """Initialize with state boundaries"""

def create_base_map(
    self,
    center: tuple = (4.2105, 108.9758),  # Malaysia center
    zoom: int = 6
) -> folium.Map:
    """Create base Folium map"""

def add_precipitation_layer(
    self,
    map_obj: folium.Map,
    state_data: dict  # {"Johor": 12.5, ...}
) -> folium.Map:
    """Add colored state polygons"""

def add_legend(self, map_obj: folium.Map) -> folium.Map:
    """Add intensity legend"""

def save_to_html(self, map_obj: folium.Map, path: str):
    """Save interactive map"""

def save_to_png(
    self,
    map_obj: folium.Map,
    path: str,
    width: int = 1200,
    height: int = 800
):
    """Export static image"""
```

**Color Palette:**
```python
COLOR_MAP = {
    "No Rain": "#FFFFFF",
    "Light": "#C6DBEF",      # Light blue
    "Moderate": "#6BAED6",   # Blue
    "Heavy": "#2171B5",      # Dark blue
    "Extreme": "#08306B"     # Navy blue
}
```

---

## 🔌 API ENDPOINTS (Planned - Phase 2)

### GET /api/v1/current
**Description:** Get current precipitation data

**Response:**
```json
{
  "timestamp": "2026-03-13T14:00:00Z",
  "data": {
    "Johor": {
      "precipitation_mm": 12.5,
      "intensity": "Moderate",
      "bbox": [1.2, 103.3, 2.8, 104.5]
    },
    // ... other states
  }
}
```

### GET /api/v1/state/:name
**Description:** Get data for specific state

**Parameters:**
- `name` (string): State name (e.g., "Johor")
- `hours` (int, optional): Historical hours (default: 24)

**Response:**
```json
{
  "state": "Johor",
  "current": {
    "precipitation_mm": 12.5,
    "intensity": "Moderate",
    "timestamp": "2026-03-13T14:00:00Z"
  },
  "history": [
    {"hour": "13:00", "precipitation_mm": 10.2},
    {"hour": "12:00", "precipitation_mm": 8.7},
    // ...
  ]
}
```

### GET /api/v1/map
**Description:** Get map HTML

**Parameters:**
- `format` (string): "html" | "png"

**Response:**
- **HTML:** Interactive Folium map
- **PNG:** Static image (Base64 encoded)

---

## 📐 DATA MODELS

### Precipitation Data Point
```python
from dataclasses import dataclass
from datetime import datetime

@dataclass
class PrecipitationPoint:
    latitude: float
    longitude: float
    precipitation_mm: float
    timestamp: datetime
    state: str | None = None
    intensity: str | None = None
```

### State Summary
```python
@dataclass
class StateSummary:
    name: str
    code: str  # e.g., "JHR"
    avg_precipitation: float
    max_precipitation: float
    intensity: str
    timestamp: datetime
```

---

## 🧪 TESTING REQUIREMENTS

### Unit Tests
- **Coverage Target:** 80%+
- **Framework:** pytest
- **Mock:** ERA5 API responses

**Test Files:**
```
tests/
├── test_era5_api.py          ← API client tests
├── test_radar_processor.py   ← Processing logic
├── test_geojson_handler.py   ← GeoJSON parsing
├── test_map_generator.py     ← Visualization
└── fixtures/
    ├── sample_data.nc        ← Test NetCDF
    └── sample_states.geojson ← Test GeoJSON
```

### Integration Tests
- Full pipeline: Download → Process → Visualize
- Verify output files created
- Check map renders correctly

---

## ⚡ PERFORMANCE TARGETS

| Metric | Target | Current |
|--------|--------|---------|
| ERA5 Download Time | <60s | TBD |
| Processing Time | <5s | TBD |
| Map Generation | <10s | TBD |
| Total Pipeline | <90s | TBD |
| Memory Usage | <512 MB | TBD |

---

## 🔒 SECURITY CONSIDERATIONS

### API Keys:
- ❌ Never commit to Git
- ✅ Use environment variables
- ✅ Store in `src/config.py` (gitignored)

### Input Validation:
- Validate date ranges
- Sanitize file paths
- Check bounding box values

### Error Handling:
- Don't expose API keys in errors
- Log sanitized messages
- Graceful degradation

---

## 📦 DEPENDENCIES

### Core:
```
cdsapi==0.6.1
xarray==2023.1.0
netCDF4==1.6.2
numpy==1.24.0
pandas==2.0.0
```

### Visualization:
```
folium==0.14.0
matplotlib==3.7.0
```

### Geo Processing:
```
shapely==2.0.1
geopandas==0.12.2
```

### Web (Phase 2):
```
flask==2.3.0
flask-cors==4.0.0
```

### Testing:
```
pytest==7.2.0
pytest-cov==4.0.0
```

---

## 🚀 DEPLOYMENT SPECS (Planned)

### Backend:
- **Platform:** Railway / Heroku
- **Container:** Docker
- **Python:** 3.11+
- **Memory:** 512 MB minimum
- **Storage:** 2 GB (for cached data)

### Frontend:
- **Platform:** Vercel
- **Framework:** HTML + JavaScript (simple)
- **CDN:** Cloudflare

---

Last Updated: 13 Mac 2026
Version: 1.0 (Consolidated from HANDOVER.md + SKILLS.md)