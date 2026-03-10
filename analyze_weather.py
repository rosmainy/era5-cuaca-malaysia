# -*- coding: utf-8 -*-
import xarray as xr
import numpy as np

print("Loading weather data...")
ds = xr.open_dataset('data/era5_weather_feb2026_full.nc', engine='netcdf4')

print("\n" + "="*60)
print("MALAYSIA WEATHER ANALYSIS - Feb 2026")
print("="*60)

# Temperature Analysis
temp_c = ds.t2m - 273.15
print("\nTEMPERATURE:")
print(f"   Average: {float(temp_c.mean()):.1f} C")
print(f"   Min: {float(temp_c.min()):.1f} C")
print(f"   Max: {float(temp_c.max()):.1f} C")

# Rainfall Analysis
rain_mm = ds.tp * 1000
print("\nRAINFALL:")
print(f"   Total: {float(rain_mm.sum()):.1f} mm")
print(f"   Max: {float(rain_mm.max()):.1f} mm")

# Wind Analysis
wind_speed = np.sqrt(ds.u10**2 + ds.v10**2)
print("\nWIND:")
print(f"   Average Speed: {float(wind_speed.mean()):.1f} m/s")
print(f"   Max Speed: {float(wind_speed.max()):.1f} m/s")

# Pressure Analysis
pressure_hpa = ds.sp / 100
print("\nPRESSURE:")
print(f"   Average: {float(pressure_hpa.mean()):.1f} hPa")
print(f"   Range: {float(pressure_hpa.min()):.1f} - {float(pressure_hpa.max()):.1f} hPa")

print("\n" + "="*60)
print("Dataset Info:")
print(ds)
