# -*- coding: utf-8 -*-
import xarray as xr
import matplotlib.pyplot as plt
import numpy as np
import os

os.makedirs('figures', exist_ok=True)

print("Loading temperature data...")
ds = xr.open_dataset('data/era5_temp_20260222.nc', engine='netcdf4')

print("\n" + "="*60)
print("MALAYSIA TEMPERATURE ANALYSIS")
print("Date: 22 Feb 2026, 06:00 UTC")
print("="*60)

temp_c = ds.t2m - 273.15

print(f"\nTemperature Statistics:")
print(f"  Average: {float(temp_c.mean()):.1f} C")
print(f"  Minimum: {float(temp_c.min()):.1f} C")
print(f"  Maximum: {float(temp_c.max()):.1f} C")
print(f"  Std Dev: {float(temp_c.std()):.1f} C")

# Create visualization
plt.figure(figsize=(12, 8))
im = temp_c.plot(cmap='RdYlBu_r', cbar_kwargs={'label': 'Temperature (C)'})
plt.title('Malaysia Temperature Map\n22 February 2026, 06:00 UTC', fontsize=14, fontweight='bold')
plt.xlabel('Longitude (E)')
plt.ylabel('Latitude (N)')
plt.grid(True, alpha=0.3, linestyle='--')

# Add text box with stats
stats_text = f'Min: {float(temp_c.min()):.1f}C\nMax: {float(temp_c.max()):.1f}C\nAvg: {float(temp_c.mean()):.1f}C'
plt.text(0.02, 0.98, stats_text,
         transform=plt.gca().transAxes,
         bbox=dict(boxstyle='round', facecolor='white', alpha=0.8),
         verticalalignment='top',
         fontsize=10)

plt.savefig('figures/malaysia_temp_analysis.png', dpi=300, bbox_inches='tight')
print(f"\nVisualization saved: figures/malaysia_temp_analysis.png")

plt.show()

print("\n" + "="*60)
print("Analysis Complete!")
print("="*60)
