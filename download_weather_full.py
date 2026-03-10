import cdsapi
import os

os.makedirs('data', exist_ok=True)
c = cdsapi.Client()

print("="*70)
print("   ERA5 WEATHER DATA DOWNLOAD - MALAYSIA")
print("="*70)
print("📍 Region: Malaysia (7N-1N, 99E-120E)")
print("📅 Period: February 2026 (20-22)")
print("🌡️  Variables:")
print("   - Temperature (2m)")
print("   - Rainfall (Total precipitation)")
print("   - Wind (U & V components)")
print("   - Pressure (Surface & MSL)")
print("   - Humidity (Dewpoint)")
print("="*70)

c.retrieve(
    'reanalysis-era5-single-levels',
    {
        'product_type': 'reanalysis',
        'variable': [
            '2m_temperature',
            'total_precipitation',
            '10m_u_component_of_wind',
            '10m_v_component_of_wind',
            'surface_pressure',
            'mean_sea_level_pressure',
            '2m_dewpoint_temperature',
        ],
        'year': '2026',
        'month': '02',
        'day': ['20', '21', '22'],
        'time': ['00:00', '06:00', '12:00', '18:00'],
        'area': [7, 99, 1, 120],
        'format': 'netcdf',
    },
    'data/era5_weather_feb2026_full.nc'
)

print("\n✅ DOWNLOAD COMPLETE!")
print("📁 File: data/era5_weather_feb2026_full.nc")
print("\nℹ️  File contains 7 variables x 3 days x 4 times = 84 timesteps")
