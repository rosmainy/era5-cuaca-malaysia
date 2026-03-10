"""
FalakTech Weather - Configuration
Data paths for master data (D:/ProjekFalak/) and new forecasts
"""

import os
from pathlib import Path

print("🔧 Loading FalakTech Weather Configuration...")

# ═══════════════════════════════════════════════════════════
# PROJECT PATHS
# ═══════════════════════════════════════════════════════════

PROJECT_ROOT = Path(__file__).parent.parent
DATA_DIR = PROJECT_ROOT / "data"
OUTPUT_DIR = PROJECT_ROOT / "output"
FIGURES_DIR = PROJECT_ROOT / "figures"
SCRIPTS_DIR = PROJECT_ROOT / "scripts"

print(f"   📂 Project Root: {PROJECT_ROOT}")

# ═══════════════════════════════════════════════════════════
# MASTER DATA PATHS (Original Jupyter Project - D: Drive)
# ═══════════════════════════════════════════════════════════

MASTER_DATA = Path("D:/ProjekFalak")

# Check if D: drive accessible
if not MASTER_DATA.exists():
    print("   ⚠️  WARNING: D: drive not found!")
    print("   💡 Options:")
    print("      1. Connect external drive D:")
    print("      2. Update MASTER_DATA path below if different")
    print("      3. Copy data to local (fallback)")
    
    # Fallback to local copy (if exists)
    MASTER_DATA = DATA_DIR / "reference"
    print(f"   🔄 Using fallback: {MASTER_DATA}")

# Climatology data (46 years, 1979-2025)
CLIMATOLOGY_PARQUET = MASTER_DATA / "data" / "historical_falak_weather.parquet"

# ERA5 hourly data (2020-2025)
ERA5_HOURLY_PARQUET = MASTER_DATA / "data" / "era5_ampang_openmeteo_hourly_2020_2025.parquet"

# API cache from Jupyter project
API_CACHE_SQLITE = MASTER_DATA / "data" / "weather_kotak_ajaib.sqlite"

# ═══════════════════════════════════════════════════════════
# REFERENCE DATA (IBTrACS, Climate Indices)
# ═══════════════════════════════════════════════════════════

# IBTrACS Typhoon database
IBTRACS_DIR = MASTER_DATA / "Data_Mentah" / "IBTrACS"
IBTRACS_WP_CSV = IBTRACS_DIR / "ibtracs.WP.list.v04r01.csv"

# Climate indices
CLIMATE_INDICES_DIR = MASTER_DATA / "Data_Mentah" / "Indeks_lklim"
MJO_HISTORICAL_CSV = CLIMATE_INDICES_DIR / "mjo_historical.csv"
ONI_HISTORICAL_CSV = CLIMATE_INDICES_DIR / "oni_historical.csv"

# ERA5 NetCDF (local Malaysia data)
ERA5_NC_DIR = MASTER_DATA / "Data_Mentah" / "ERA5"
ERA5_MALAYSIA_NC = ERA5_NC_DIR / "test_data_malaysia.nc"

# ═══════════════════════════════════════════════════════════
# NEW DATA (This Project - Real-time Forecasts)
# ═══════════════════════════════════════════════════════════

# GFS forecasts (auto-downloaded)
GFS_CACHE_DIR = DATA_DIR / "gfs"
GFS_CACHE_DIR.mkdir(parents=True, exist_ok=True)

# Processed outputs
FORECAST_OUTPUT_DIR = OUTPUT_DIR / "forecast"
FORECAST_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

VALIDATION_OUTPUT_DIR = OUTPUT_DIR / "validation"
VALIDATION_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ═══════════════════════════════════════════════════════════
# LOCATION SETTINGS (Ampang Focus)
# ═══════════════════════════════════════════════════════════

LOCATION = {
    'name': 'Ampang, Selangor',
    'name_short': 'Ampang',
    'lat': 3.1500,
    'lon': 101.7600,
    'elevation': 50,  # meters
    'timezone': 'Asia/Kuala_Lumpur',
    'utc_offset': 8,  # MYT = UTC+8
}

print(f"   📍 Location: {LOCATION['name']}")
print(f"   🌐 Coordinates: {LOCATION['lat']}°N, {LOCATION['lon']}°E")

# ═══════════════════════════════════════════════════════════
# API SETTINGS
# ═══════════════════════════════════════════════════════════

# Open-Meteo API
OPENMETEO_BASE = "https://api.open-meteo.com/v1"
OPENMETEO_ARCHIVE = "https://archive-api.open-meteo.com/v1/archive"

# GFS via NOMADS (NOAA)
GFS_NOMADS_BASE = "https://nomads.ncep.noaa.gov/dods/gfs_0p25"

# MET Malaysia API
MET_API_BASE = "https://api.data.gov.my/weather"

# BOM MJO (web scraping)
BOM_MJO_URL = "https://www.bom.gov.au/climate/mjo/"

# ═══════════════════════════════════════════════════════════
# VALIDATION FUNCTION
# ═══════════════════════════════════════════════════════════

def validate_paths(verbose=True):
    """
    Check if all master data paths exist
    Returns: (bool, dict) - (all_ok, status_dict)
    """
    
    paths_to_check = {
        "D: Drive": MASTER_DATA,
        "Climatology (46yr)": CLIMATOLOGY_PARQUET,
        "ERA5 Hourly (2020-25)": ERA5_HOURLY_PARQUET,
        "API Cache": API_CACHE_SQLITE,
        "IBTrACS Typhoons": IBTRACS_WP_CSV,
        "MJO Historical": MJO_HISTORICAL_CSV,
        "ONI Historical": ONI_HISTORICAL_CSV,
        "ERA5 Malaysia NC": ERA5_MALAYSIA_NC,
    }
    
    if verbose:
        print("\n" + "=" * 70)
        print("🔍 VALIDATING DATA PATHS")
        print("=" * 70)
    
    all_ok = True
    status = {}
    
    for name, path in paths_to_check.items():
        exists = path.exists()
        status[name] = {
            'path': str(path),
            'exists': exists,
            'size_mb': None
        }
        
        if verbose:
            icon = "✅" if exists else "❌"
            print(f"{icon} {name}")
            print(f"   Path: {path}")
            
            if exists and path.is_file():
                size_mb = path.stat().st_size / (1024 * 1024)
                status[name]['size_mb'] = round(size_mb, 2)
                print(f"   Size: {size_mb:.2f} MB")
            elif exists and path.is_dir():
                try:
                    file_count = len(list(path.iterdir()))
                    print(f"   Files: {file_count}")
                except:
                    print(f"   Type: Directory")
        
        if not exists:
            all_ok = False
            if verbose:
                print(f"   ⚠️  NOT FOUND!")
        
        if verbose:
            print()
    
    if verbose:
        print("=" * 70)
        if all_ok:
            print("✅ ALL PATHS OK - Master data fully accessible!")
            print("🚀 Ready to proceed with GFS integration!")
        else:
            print("⚠️  SOME PATHS MISSING")
            print("💡 Solutions:")
            print("   1. Connect D: drive (if external)")
            print("   2. Check path: D:/ProjekFalak/")
            print("   3. Copy essential data to local (alternative)")
        print("=" * 70)
    
    return all_ok, status

# ═══════════════════════════════════════════════════════════
# AUTO-RUN VALIDATION ON IMPORT
# ═══════════════════════════════════════════════════════════

if __name__ == "__main__":
    # Run validation when executed directly
    validate_paths(verbose=True)
else:
    # Quick check on import (no output)
    all_ok, _ = validate_paths(verbose=False)
    if all_ok:
        print("   ✅ Config loaded - All data paths OK!")
    else:
        print("   ⚠️  Config loaded - Some paths missing (run validation)")

print("=" * 70)