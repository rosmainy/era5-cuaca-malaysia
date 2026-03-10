import cdsapi
import os

# Create data folder
os.makedirs('data', exist_ok=True)

c = cdsapi.Client()

print("=" * 50)
print("🌍 ERA5 Download Test - Malaysia Region")
print("=" * 50)
print("📅 Date: 2024-01-01, 00:00 UTC")
print("📍 Area: Malaysia (7°N, 99°E, 1°N, 120°E)")
print("🌡️  Variable: 2m Temperature")
print("=" * 50)

c.retrieve(
    'reanalysis-era5-single-levels',
    {
        'product_type': 'reanalysis',
        'variable': '2m_temperature',
        'year': '2024',
        'month': '01',
        'day': '01',
        'time': '00:00',
        'area': [7, 99, 1, 120],  # North, West, South, East
        'format': 'netcdf',
    },
    'data/era5_temp_test.nc'
)

print("\n✅ Download COMPLETE!")
print("📁 File: data/era5_temp_test.nc")

# Verify and display info
import xarray as xr
ds = xr.open_dataset('data/era5_temp_test.nc')
print("\n📊 Dataset Information:")
print(ds)
print("\n🌡️  Temperature Range:")
print(f"   Min: {float(ds.t2m.min()):.2f} K")
print(f"   Max: {float(ds.t2m.max()):.2f} K")