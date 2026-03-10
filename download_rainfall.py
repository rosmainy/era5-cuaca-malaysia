import cdsapi
import os

os.makedirs('data', exist_ok=True)
c = cdsapi.Client()

print('='*60)
print('Downloading RAINFALL data for Malaysia...')
print('='*60)

c.retrieve(
    'reanalysis-era5-single-levels',
    {
        'product_type': 'reanalysis',
        'variable': 'total_precipitation',
        'year': '2026',
        'month': '02',
        'day': '22',
        'time': ['00:00', '06:00', '12:00', '18:00'],
        'area': [8, 99, 0, 120],
        'format': 'netcdf',
    },
    'data/era5_rainfall_20260222.nc'
)

print('Download complete!')
print('File: data/era5_rainfall_20260222.nc')
