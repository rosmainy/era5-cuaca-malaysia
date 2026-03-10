# -*- coding: utf-8 -*-
import xarray as xr
import geopandas as gpd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap, BoundaryNorm
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

print('Loading data...')

# Load rainfall
ds_rain = xr.open_dataset('data/era5_rainfall_20260222.nc', engine='netcdf4')
rain_mm = ds_rain.tp.sum(dim='valid_time') * 1000

# Load boundaries
print('Loading boundaries...')
gdf = gpd.read_file('data/geospatial/malaysia_states.geojson')
gdf = gdf.to_crs(epsg=4326)

print('Creating map...')

# Figure
fig, ax = plt.subplots(figsize=(16, 12))
fig.patch.set_facecolor('#e6f3ff')

# Rainfall colormap
colors = ['#FFFFFF', '#90EE90', '#32CD32', '#FFFF00', '#FFA500', '#FF4500', '#FF00FF', '#800080']
levels = [0, 0.1, 1, 5, 10, 20, 30, 50, 100]
cmap = LinearSegmentedColormap.from_list('rain', colors, N=256)
norm = BoundaryNorm(levels, cmap.N)

# Plot rainfall
rain_plot = ax.contourf(
    rain_mm.longitude, 
    rain_mm.latitude, 
    rain_mm.values,
    levels=levels,
    cmap=cmap,
    extend='max',
    alpha=0.8
)

# Plot state boundaries
gdf.plot(ax=ax, facecolor='none', edgecolor='black', linewidth=2, zorder=5)

# State labels
states = {
    'PERLIS': (6.5, 100.2),
    'KEDAH': (5.8, 100.5),
    'P.PINANG': (5.4, 100.3),
    'PERAK': (4.5, 101.0),
    'KELANTAN': (5.5, 102.0),
    'TERENGGANU': (5.0, 103.0),
    'PAHANG': (3.8, 102.5),
    'SELANGOR': (3.3, 101.4),
    'KL': (3.1, 101.7),
    'N.SEMBILAN': (2.7, 102.0),
    'MELAKA': (2.2, 102.3),
    'JOHOR': (2.0, 103.5),
    'SABAH': (5.3, 117.0),
    'SARAWAK': (2.5, 113.0),
}

for state, (lat, lon) in states.items():
    try:
        r = float(rain_mm.sel(latitude=lat, longitude=lon, method='nearest').values.item())
        ax.text(lon, lat, f'{state}\n{r:.1f}mm',
                ha='center', va='center', fontsize=9, fontweight='bold',
                color='black',
                bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.85, edgecolor='gray'),
                zorder=10)
    except:
        ax.text(lon, lat, state, ha='center', va='center', fontsize=9, fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.85),
                zorder=10)

# Colorbar with labels
cbar = plt.colorbar(rain_plot, ax=ax, shrink=0.7, pad=0.02)
cbar.set_label('Jumlah Hujan (mm)', fontsize=14, fontweight='bold')
cbar.set_ticks([0, 0.1, 1, 5, 10, 20, 30, 50])
cbar.ax.set_yticklabels(['Cerah\n0', 'Renyai\n0.1', 'Ringan\n1', 'Sederhana\n5', 
                          'Lebat\n10', 'Sangat Lebat\n20', 'Ekstrem\n30', 'Banjir\n50+'])

# Title - UPDATED
ax.set_title('MODEL RAMALAN HUJAN MALAYSIA\n22 Februari 2026', 
             fontsize=22, fontweight='bold', color='#003366', pad=15)

# Subtitle - UPDATED
ax.text(0.5, 1.02, 'Sumber: ERA5 Reanalysis | FalakTech (C) Developed by Rosmainy',
        transform=ax.transAxes, ha='center', fontsize=12, color='#555555')

# Axis
ax.set_xlim(99, 120)
ax.set_ylim(0, 8)
ax.set_xlabel('Longitud (E)', fontsize=12, fontweight='bold')
ax.set_ylabel('Latitud (N)', fontsize=12, fontweight='bold')
ax.grid(True, alpha=0.3, linestyle='--')

# Footer
fig.text(0.5, 0.01, 
         f'Dijana: {datetime.now().strftime("%d/%m/%Y %H:%M")} | Resolusi: 0.25 (~28km)',
         ha='center', fontsize=10, style='italic', color='#555')

plt.tight_layout(rect=[0, 0.02, 1, 0.96])
plt.savefig('figures/peta_hujan_malaysia.png', dpi=300, bbox_inches='tight', facecolor='#e6f3ff')
print('')
print('='*60)
print('PETA DISIMPAN: figures/peta_hujan_malaysia.png')
print('='*60)
plt.close()

# Summary
print('')
print('RINGKASAN:')
print('- Tajuk: MODEL RAMALAN HUJAN MALAYSIA')
print('- Credit: FalakTech (C) Developed by Rosmainy')
print('- Legend: Dalam colorbar (kanan peta)')
print('')
