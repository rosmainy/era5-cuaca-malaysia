"""Test data access from master project"""
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent / 'src'))

import pandas as pd
from config import CLIMATOLOGY_PARQUET, ERA5_HOURLY_PARQUET, LOCATION

print("=" * 70)
print("🧪 TESTING DATA ACCESS FROM MASTER PROJECT")
print("=" * 70)

# Test 1: Climatology
try:
    print("\n1️⃣  Loading climatology (46 years)...")
    df_climate = pd.read_parquet(CLIMATOLOGY_PARQUET)
    print(f"   ✅ Loaded: {len(df_climate)} records")
    print(f"   📊 Columns: {list(df_climate.columns)}")
    
    if 'year' in df_climate.columns:
        print(f"   📅 Period: {df_climate['year'].min()}-{df_climate['year'].max()}")
    if 'rain_mm' in df_climate.columns:
        print(f"   🌧️  Mean: {df_climate['rain_mm'].mean():.2f} mm")
        print(f"   🌧️  Max: {df_climate['rain_mm'].max():.2f} mm")
except Exception as e:
    print(f"   ❌ ERROR: {e}")
    sys.exit(1)

# Test 2: Hourly data
try:
    print("\n2️⃣  Loading ERA5 hourly (2020-2025)...")
    df_hourly = pd.read_parquet(ERA5_HOURLY_PARQUET)
    print(f"   ✅ Loaded: {len(df_hourly):,} records")
    print(f"   📊 Columns: {list(df_hourly.columns)}")
    
    if hasattr(df_hourly, 'index') and isinstance(df_hourly.index, pd.DatetimeIndex):
        print(f"   📅 Period: {df_hourly.index.min()} to {df_hourly.index.max()}")
        latest_date = df_hourly.index.max().date()
        print(f"   📅 Latest: {latest_date}")
except Exception as e:
    print(f"   ❌ ERROR: {e}")
    sys.exit(1)

# Summary
print("\n" + "=" * 70)
print("✅ DATA ACCESS TEST COMPLETE!")
print("=" * 70)
print("📦 Summary:")
print(f"   ✅ Climatology: {len(df_climate)} years")
print(f"   ✅ Hourly data: {len(df_hourly):,} hours")
print(f"   📍 Location: {LOCATION['name']}")
print(f"   🌐 Lat/Lon: {LOCATION['lat']}, {LOCATION['lon']}")
print()
print("🚀 READY FOR GFS INTEGRATION!")
print("=" * 70)