import cdsapi
import os

os.makedirs('data', exist_ok=True)

c = cdsapi.Client()

print("=" * 60)
print("ERA5 Download - Malaysia Region")
print("=" * 60)
print("Date: 22 February 2026 (Latest Available)")
print("Area: Malaysia")
print("=" * 60)

c.retrieve(
    'reanalysis-era5-single-levels',
    {
        'product_type': 'reanalysis',
        'variable': '2m_temperature',
        'year': '2026',
        'month': '02',
        'day': '22',
        'time': '06:00',
        'area': [7, 99, 1, 120],
        'format': 'netcdf',
    },
    'data/era5_temp_20260222.nc'
)

print("")
print("Download COMPLETE!")
print("File: data/era5_temp_20260222.nc")
