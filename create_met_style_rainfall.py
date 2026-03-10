# -*- coding: utf-8 -*-
import xarray as xr
import geopandas as gpd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap, BoundaryNorm
from matplotlib.patches import Patch
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

print('Loading rainfall data...')
ds_rain = xr.open_dataset('data/era5_rainfall_20260222.nc', engine='netcdf4')
rain_mm = ds_rain.tp.sum(dim='valid_time') * 1000

print('Loading boundaries...')
try:
    gdf = gpd.read_file('data/geospatial/malaysia_districts.geojson')
except:
    gdf = gpd.read_file('data/geospatial/malaysia_states.geojson')

gdf = gdf.to_crs(epsg=4326)

print('Calculating rainfall...')

def get_rainfall_for_polygon(polygon, rain_data):
    try:
        centroid = polygon.centroid
        lat, lon = centroid.y, centroid.x
        rain_val = float(rain_data.sel(latitude=lat, longitude=lon, method='nearest').values.item())
        return rain_val
    except:
        return 0.0

gdf['rainfall'] = gdf.geometry.apply(lambda x: get_rainfall_for_polygon(x, rain_mm))

def classify_rain(value):
    if value >= 50: return 7
    elif value >= 30: return 6
    elif value >= 20: return 5
    elif value >= 10: return 4
    elif value >= 5: return 3
    elif value >= 1: return 2
    elif value >= 0.1: return 1
    else: return 0

gdf['rain_class'] = gdf['rainfall'].apply(classify_rain)

# Analyze rainfall by state
state_coords = {
    'Perlis': (6.5, 100.2), 'Kedah': (5.8, 100.5), 'Pulau Pinang': (5.4, 100.3),
    'Perak': (4.5, 101.0), 'Kelantan': (5.5, 102.0), 'Terengganu': (5.0, 103.0),
    'Pahang': (3.8, 102.5), 'Selangor': (3.3, 101.4), 'W.P. Kuala Lumpur': (3.1, 101.7),
    'Negeri Sembilan': (2.7, 102.0), 'Melaka': (2.2, 102.3), 'Johor': (2.0, 103.5),
    'Sabah': (5.3, 117.0), 'Sarawak': (2.5, 113.0), 'W.P. Labuan': (5.3, 115.2),
}

hujan_lebat, hujan_sederhana, hujan_ringan, cerah = [], [], [], []

for state, (lat, lon) in state_coords.items():
    try:
        r = float(rain_mm.sel(latitude=lat, longitude=lon, method='nearest').values.item())
        if r >= 10: hujan_lebat.append(state)
        elif r >= 5: hujan_sederhana.append(state)
        elif r >= 0.1: hujan_ringan.append(state)
        else: cerah.append(state)
    except:
        pass

print('Creating map...')

# Figure
fig, ax = plt.subplots(figsize=(18, 13))

# Colors
met_colors = ['#E8E8E8', '#A8D5A2', '#4CAF50', '#FFEB3B', '#FF9800', '#F44336', '#9C27B0', '#4A148C']
cmap = ListedColormap(met_colors)
bounds = [-0.5, 0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5, 7.5]
norm = BoundaryNorm(bounds, cmap.N)

# Plot
gdf.plot(column='rain_class', ax=ax, cmap=cmap, norm=norm, edgecolor='black', linewidth=0.5, legend=False)

# State boundaries
try:
    states_gdf = gpd.read_file('data/geospatial/malaysia_states.geojson')
    states_gdf = states_gdf.to_crs(epsg=4326)
    states_gdf.boundary.plot(ax=ax, color='black', linewidth=2.5, zorder=5)
except:
    pass

# State labels
label_coords = {
    'PERLIS': (6.5, 100.2), 'KEDAH': (5.8, 100.5), 'P. PINANG': (5.4, 100.3),
    'PERAK': (4.5, 101.0), 'KELANTAN': (5.5, 102.0), 'TERENGGANU': (5.0, 103.0),
    'PAHANG': (3.8, 102.5), 'SELANGOR': (3.3, 101.4), 'W.P. KL': (3.1, 101.7),
    'N. SEMBILAN': (2.7, 102.0), 'MELAKA': (2.2, 102.3), 'JOHOR': (2.0, 103.5),
    'SABAH': (5.3, 117.0), 'SARAWAK': (2.5, 113.0), 'LABUAN': (5.3, 115.2),
}

for state, (lat, lon) in label_coords.items():
    ax.text(lon, lat, state, ha='center', va='center', fontsize=10, fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.9, edgecolor='none'), zorder=10)

# Legend
legend_elements = [
    Patch(facecolor='#E8E8E8', edgecolor='black', label='Cerah (0 mm)'),
    Patch(facecolor='#A8D5A2', edgecolor='black', label='Renyai (0.1 - 1 mm)'),
    Patch(facecolor='#4CAF50', edgecolor='black', label='Ringan (1 - 5 mm)'),
    Patch(facecolor='#FFEB3B', edgecolor='black', label='Sederhana (5 - 10 mm)'),
    Patch(facecolor='#FF9800', edgecolor='black', label='Lebat (10 - 20 mm)'),
    Patch(facecolor='#F44336', edgecolor='black', label='Sangat Lebat (20 - 30 mm)'),
    Patch(facecolor='#9C27B0', edgecolor='black', label='Ekstrem (30 - 50 mm)'),
    Patch(facecolor='#4A148C', edgecolor='black', label='Banjir (> 50 mm)'),
]
ax.legend(handles=legend_elements, loc='lower right', fontsize=10, title='INTENSITI HUJAN',
          title_fontsize=12, framealpha=0.95, fancybox=True, shadow=True)

# Title & Subtitle
ax.set_title('MODEL RAMALAN HUJAN MALAYSIA\n22 Februari 2026', fontsize=24, fontweight='bold', color='#003366', pad=15)
ax.text(0.5, 1.02, 'Sumber: ERA5 Reanalysis | FalakTech (C) Developed by Rosmainy',
        transform=ax.transAxes, ha='center', fontsize=12, color='#555555')

# Axis
ax.set_xlim(99, 120)
ax.set_ylim(0, 8)
ax.set_xlabel('Longitud (E)', fontsize=12, fontweight='bold')
ax.set_ylabel('Latitud (N)', fontsize=12, fontweight='bold')
ax.grid(True, alpha=0.3, linestyle='--', zorder=0)
ax.set_facecolor('#b3d9ff')

# Build nota text
nota_parts = []
if hujan_lebat: nota_parts.append('Hujan Lebat / Ribut Petir: ' + ', '.join(hujan_lebat))
if hujan_sederhana: nota_parts.append('Hujan Sederhana: ' + ', '.join(hujan_sederhana))
if hujan_ringan: nota_parts.append('Hujan Ringan / Renyai: ' + ', '.join(hujan_ringan))
if cerah and not hujan_lebat and not hujan_sederhana: nota_parts.append('Cuaca Cerah: ' + ', '.join(cerah))
if not nota_parts: nota_parts.append('Cuaca Cerah / Tiada Hujan Signifikan di semua negeri.')

nota_text = ' | '.join(nota_parts) if len(' | '.join(nota_parts)) < 120 else '\n'.join(nota_parts)

# NOTA - directly below xlabel using axes coordinates
ax.text(0.5, -0.08, nota_text, ha='center', va='top', fontsize=11, transform=ax.transAxes,
        bbox=dict(boxstyle='round,pad=0.5', facecolor='#fffde7', edgecolor='#ffc107', linewidth=2))

# Validity - below nota
ax.text(0.5, -0.14, 'Sah sehingga 6:00 petang, 22 Februari 2026 (Model ERA5)',
        ha='center', va='top', fontsize=11, fontweight='bold', color='#d32f2f', transform=ax.transAxes)

# Footer - below validity
ax.text(0.5, -0.18, f'Dijana: {datetime.now().strftime("%d/%m/%Y %H:%M")} | Data: ERA5 Reanalysis (ECMWF) | Resolusi: ~28km',
        ha='center', va='top', fontsize=9, style='italic', color='#777', transform=ax.transAxes)

plt.tight_layout()
plt.savefig('figures/peta_hujan_met_style.png', dpi=300, bbox_inches='tight', facecolor='white')

print('')
print('='*70)
print('PETA DISIMPAN: figures/peta_hujan_met_style.png')
print('='*70)
plt.close()

print('')
print('NOTA:')
for p in nota_parts: print(' -', p)
print('')
