# -*- coding: utf-8 -*-
import xarray as xr
import matplotlib.pyplot as plt
import numpy as np
import os

os.makedirs('figures', exist_ok=True)

print("Loading data...")
ds = xr.open_dataset('data/era5_weather_feb2026_full.nc', engine='netcdf4')

ds_snapshot = ds.isel(valid_time=0)

print("Creating multi-panel visualization...")

fig, axes = plt.subplots(2, 3, figsize=(18, 12))
fig.suptitle('ERA5 Weather Analysis - Malaysia\n20 Feb 2026, 00:00 UTC', 
             fontsize=16, fontweight='bold')

# Temperature
temp_c = ds_snapshot.t2m - 273.15
temp_c.plot(ax=axes[0,0], cmap='RdYlBu_r', cbar_kwargs={'label': 'Celsius'})
axes[0,0].set_title('Temperature (2m)')
axes[0,0].grid(True, alpha=0.3)

# Rainfall
rain_mm = ds_snapshot.tp * 1000
rain_mm.plot(ax=axes[0,1], cmap='Blues', cbar_kwargs={'label': 'mm'})
axes[0,1].set_title('Precipitation')
axes[0,1].grid(True, alpha=0.3)

# Wind Speed
wind_speed = np.sqrt(ds_snapshot.u10**2 + ds_snapshot.v10**2)
wind_speed.plot(ax=axes[0,2], cmap='Greens', cbar_kwargs={'label': 'm/s'})
axes[0,2].set_title('Wind Speed (10m)')
axes[0,2].grid(True, alpha=0.3)

# Surface Pressure
pressure = ds_snapshot.sp / 100
pressure.plot(ax=axes[1,0], cmap='viridis', cbar_kwargs={'label': 'hPa'})
axes[1,0].set_title('Surface Pressure')
axes[1,0].grid(True, alpha=0.3)

# Mean Sea Level Pressure
msl = ds_snapshot.msl / 100
msl.plot(ax=axes[1,1], cmap='plasma', cbar_kwargs={'label': 'hPa'})
axes[1,1].set_title('MSL Pressure')
axes[1,1].grid(True, alpha=0.3)

# Dewpoint Temperature
dewpoint = ds_snapshot.d2m - 273.15
dewpoint.plot(ax=axes[1,2], cmap='coolwarm', cbar_kwargs={'label': 'Celsius'})
axes[1,2].set_title('Dewpoint Temperature')
axes[1,2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('figures/weather_analysis_full.png', dpi=300, bbox_inches='tight')
print("Saved: figures/weather_analysis_full.png")
plt.show()
