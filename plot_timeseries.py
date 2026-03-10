# -*- coding: utf-8 -*-
import xarray as xr
import matplotlib.pyplot as plt

print("Loading data...")
ds = xr.open_dataset('data/era5_weather_feb2026_full.nc', engine='netcdf4')

ds_mean = ds.mean(dim=['latitude', 'longitude'])

print("Creating time-series plot...")

fig, axes = plt.subplots(3, 1, figsize=(14, 10))
fig.suptitle('Weather Time-Series - Malaysia Average\n20-22 Feb 2026', 
             fontsize=14, fontweight='bold')

# Temperature
temp_c = ds_mean.t2m - 273.15
temp_c.plot(ax=axes[0], marker='o', color='red')
axes[0].set_title('Temperature')
axes[0].set_ylabel('Celsius')
axes[0].grid(True, alpha=0.3)

# Precipitation
rain_mm = ds_mean.tp * 1000
rain_mm.plot(ax=axes[1], marker='o', color='blue')
axes[1].set_title('Precipitation')
axes[1].set_ylabel('mm')
axes[1].grid(True, alpha=0.3)

# Pressure
pressure = ds_mean.sp / 100
pressure.plot(ax=axes[2], marker='o', color='green')
axes[2].set_title('Surface Pressure')
axes[2].set_ylabel('hPa')
axes[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('figures/timeseries_feb2026.png', dpi=300, bbox_inches='tight')
print("Saved: figures/timeseries_feb2026.png")
plt.show()
