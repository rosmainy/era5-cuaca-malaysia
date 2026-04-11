"""
FalakTech Weather - Global Constants
Centralized constants for the ERA5 Cuaca Malaysia project.
"""

from pathlib import Path

# ════════════════════════════════════════════════════════════════════════════════
# PROJECT PATHS
# ════════════════════════════════════════════════════════════════════════════════

PROJECT_ROOT = Path(__file__).parent.parent.parent
DATA_DIR = PROJECT_ROOT / "data"
OUTPUT_DIR = PROJECT_ROOT / "output"
LOGS_DIR = PROJECT_ROOT / "logs"

# Ensure directories exist
DATA_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
LOGS_DIR.mkdir(parents=True, exist_ok=True)

# ════════════════════════════════════════════════════════════════════════════════
# GEOGRAPHIC SETTINGS
# ════════════════════════════════════════════════════════════════════════════════

# Malaysia bounding box (lat, lon format for ERA5)
# Format: north, south, east, west
MALAYSIA_BBOX = {
    'north': 7.5,   # Northernmost point (Perlis)
    'south': 0.5,   # Southernmost point (Johor)
    'east': 119.5,  # Easternmost point (Sabah)
    'west': 99.5    # Westernmost point (Perlis)
}

# CDS API expected format: [north, west, south, east]
MALAYSIA_BBOX_LIST = [
    MALAYSIA_BBOX['north'],
    MALAYSIA_BBOX['west'],
    MALAYSIA_BBOX['south'],
    MALAYSIA_BBOX['east']
]

# Malaysia states and federal territories (16 total)
MALAYSIA_STATES = [
    "Johor", "Kedah", "Kelantan", "Melaka", "Negeri Sembilan",
    "Pahang", "Pulau Pinang", "Perak", "Perlis", "Sabah",
    "Sarawak", "Selangor", "Terengganu", "W.P. Kuala Lumpur",
    "W.P. Labuan", "W.P. Putrajaya"
]

# Mapping for state names to themselves (used for UI selection)
STATE_NAMES = {name: name for name in MALAYSIA_STATES}

# State codes (2-3 letter abbreviations)
STATE_CODES = {
    "Johor": "JHR",
    "Kedah": "KDH",
    "Kelantan": "KTN",
    "Melaka": "MLK",
    "Negeri Sembilan": "NSN",
    "Pahang": "PHG",
    "Pulau Pinang": "PNG",
    "Perak": "PRK",
    "Perlis": "PLS",
    "Sabah": "SBH",
    "Sarawak": "SWK",
    "Selangor": "SGR",
    "Terengganu": "TRG",
    "W.P. Kuala Lumpur": "KUL",
    "W.P. Labuan": "LBN",
    "W.P. Putrajaya": "PJY"
}

# ════════════════════════════════════════════════════════════════════════════════
# ERA5 API SETTINGS
# ════════════════════════════════════════════════════════════════════════════════

CDS_API_URL = "https://cds.climate.copernicus.eu/api/v2"
ERA5_VARIABLES = ["total_precipitation"]
ERA5_TIMEFORMAT = "hourly"

# ════════════════════════════════════════════════════════════════════════════════
# DATA PROCESSING SETTINGS
# ════════════════════════════════════════════════════════════════════════════════

# Precipitation thresholds (mm/hour)
PRECIPITATION_THRESHOLD = 0.1  # Below this = no rain

# Radar intensity categories (mm/hour ranges)
INTENSITY_SCALE_HOURLY = {
    (0, 0.1): "No Rain",
    (0.1, 2.5): "Light",      # 0.1-2.5 mm/hr
    (2.5, 7.5): "Moderate",   # 2.5-7.5 mm/hr
    (7.5, 15): "Heavy",       # 7.5-15 mm/hr
    (15, float('inf')): "Very Heavy"  # >15 mm/hr
}

# Radar intensity categories (mm/day ranges) - Based on JMM/MET Malaysia standards
# Ref: 1-10mm (Light), 11-30mm (Moderate), 31-60mm (Heavy), >60mm (Very Heavy/Extreme)
INTENSITY_SCALE_DAILY = {
    (0, 1.0): "No Rain",
    (1.0, 10.0): "Light",
    (10.0, 30.0): "Moderate",
    (30.0, 60.0): "Heavy",
    (60.0, float('inf')): "Very Heavy"
}

# Legacy support
INTENSITY_SCALE = INTENSITY_SCALE_HOURLY

# ════════════════════════════════════════════════════════════════════════════════
# VISUALIZATION SETTINGS
# ════════════════════════════════════════════════════════════════════════════════

# Map settings (lat, lon format for Folium)
DEFAULT_MAP_CENTER = (4.2105, 108.9758)  # Malaysia center (latitude, longitude)
DEFAULT_MAP_ZOOM = 6
COLOR_SCALE = "YlGnBu"  # Matplotlib colormap for precipitation

# Hex-based color map for Folium/CSS visualization
COLOR_MAP = {
    "No Rain": "#FFFFFF",
    "Light": "#C6DBEF",      # Light blue
    "Moderate": "#6BAED6",   # Blue
    "Heavy": "#2171B5",      # Dark blue
    "Very Heavy": "#08306B"  # Navy blue (Mapped to Extreme previously)
}

# ════════════════════════════════════════════════════════════════════════════════
# FILE PATHS
# ════════════════════════════════════════════════════════════════════════════════

GEOJSON_PATH = DATA_DIR / "geojson" / "malaysia_states.geojson"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

# Ensure subdirectories exist
RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)

# ════════════════════════════════════════════════════════════════════════════════
# API & NETWORK SETTINGS
# ════════════════════════════════════════════════════════════════════════════════

REQUEST_TIMEOUT = 300  # seconds
MAX_RETRIES = 3
RETRY_DELAY = 10  # seconds between retries

# ════════════════════════════════════════════════════════════════════════════════
# LOGGING SETTINGS
# ════════════════════════════════════════════════════════════════════════════════

LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
LOG_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"
LOG_FILE = LOGS_DIR / "era5_cuaca.log"

# Interactive Map Settings (lat, lon format for Folium)
MALAYSIA_CENTER = (4.0, 109.5)  # (latitude, longitude)
DEFAULT_ZOOM = 6