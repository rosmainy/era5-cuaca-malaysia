import xarray as xr
import matplotlib.pyplot as plt
import os

os.makedirs('figures', exist_ok=True)

print("Loading data untuk 22 Feb 2026...")
ds = xr.open_dataset('data/era5_temp_20260222.nc')

print("Converting temperature to Celsius...")
temp_celsius = ds.t2m - 273.15

print("Creating visualization...")

plt.figure(figsize=(12, 8))
temp_celsius.plot(cmap='RdYlBu_r', cbar_kwargs={'label': 'Temperature (C)'})
plt.title('ERA5 Temperature - Malaysia\n22 February 2026, 06:00 UTC', fontsize=16)
plt.xlabel('Longitude (E)')
plt.ylabel('Latitude (N)')
plt.grid(True, alpha=0.3)
plt.savefig('figures/era5_temp_20260222.png', dpi=300, bbox_inches='tight')
print("Figure saved: figures/era5_temp_20260222.png")
plt.show()
