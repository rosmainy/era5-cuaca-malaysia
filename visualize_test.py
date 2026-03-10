import xarray as xr
import matplotlib.pyplot as plt
import os

# Create figures folder
os.makedirs('figures', exist_ok=True)

print("📂 Loading data...")
ds = xr.open_dataset('data/era5_temp_test.nc')

print("🌡️  Converting temperature to Celsius...")
temp_celsius = ds.t2m - 273.15

print("📊 Creating visualization...")

# Simple plot (without cartopy for now)
plt.figure(figsize=(12, 8))

temp_celsius.plot(
    cmap='RdYlBu_r',
    cbar_kwargs={'label': 'Temperature (°C)'}
)

plt.title('ERA5 Temperature - Malaysia\n2024-01-01 00:00 UTC', fontsize=14)
plt.xlabel('Longitude (°E)')
plt.ylabel('Latitude (°N)')
plt.grid(True, alpha=0.3)

# Save
output_file = 'figures/era5_temp_test.png'
plt.savefig(output_file, dpi=300, bbox_inches='tight')
print(f"✅ Figure saved: {output_file}")

# Show
plt.show()

print("\n📊 Visualization complete!")