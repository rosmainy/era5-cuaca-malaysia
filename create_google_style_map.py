# -*- coding: utf-8 -*-
import xarray as xr
import matplotlib.pyplot as plt
import numpy as np
import contextily as ctx
from matplotlib.patches import Rectangle, Circle
from matplotlib.colors import LinearSegmentedColormap
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

print('Loading data...')

# Load temperature
ds_temp = xr.open_dataset('data/era5_temp_20260222.nc', engine='netcdf4')
temp_c = ds_temp.t2m.isel(valid_time=0) - 273.15

# Load rainfall (if available)
try:
    ds_rain = xr.open_dataset('data/era5_rainfall_20260222.nc', engine='netcdf4')
    rain_mm = ds_rain.tp.sum(dim='valid_time') * 1000  # Total daily rainfall in mm
    has_rain = True
    print('Rainfall data loaded!')
except:
    has_rain = False
    print('No rainfall data yet - using temperature only')

# Create figure with Google Maps style
fig = plt.figure(figsize=(20, 16))
fig.patch.set_facecolor('white')

# Main title
fig.suptitle('RAMALAN CUACA MALAYSIA', fontsize=28, fontweight='bold', 
             y=0.98, color='#1a73e8')
fig.text(0.5, 0.95, '22 Februari 2026 | Sumber: ERA5 Reanalysis (ECMWF)', 
         ha='center', fontsize=14, color='#5f6368')

if has_rain:
    # Two panels: Temperature & Rainfall
    ax1 = fig.add_subplot(121)
    ax2 = fig.add_subplot(122)
else:
    ax1 = fig.add_subplot(111)
    ax2 = None

# ============ TEMPERATURE MAP ============
print('Creating temperature map...')

# Convert coordinates for Web Mercator (for contextily basemap)
from pyproj import Transformer
transformer = Transformer.from_crs('EPSG:4326', 'EPSG:3857', always_xy=True)

# Get lat/lon bounds
lon_min, lon_max = 99, 120
lat_min, lat_max = 0, 8

# Plot temperature
im1 = temp_c.plot(ax=ax1, cmap='RdYlBu_r', vmin=22, vmax=38, 
                  alpha=0.7, add_colorbar=False)

# Add colorbar
cbar1 = plt.colorbar(im1, ax=ax1, shrink=0.6, pad=0.02)
cbar1.set_label('Suhu (°C)', fontsize=12, fontweight='bold')

# State markers with temperature
states = {
    'PERLIS': (6.45, 100.2), 'KEDAH': (6.1, 100.6), 'P.PINANG': (5.35, 100.3),
    'PERAK': (4.5, 101.0), 'KELANTAN': (5.8, 102.2), 'TERENGGANU': (5.0, 103.0),
    'PAHANG': (3.8, 102.5), 'SELANGOR': (3.2, 101.5), 'KL': (3.15, 101.7),
    'N.SEMBILAN': (2.7, 102.0), 'MELAKA': (2.2, 102.25), 'JOHOR': (1.8, 103.5),
    'SABAH': (5.5, 117.0), 'SARAWAK': (2.5, 113.0), 'LABUAN': (5.3, 115.2)
}

for state, (lat, lon) in states.items():
    try:
        t = float(temp_c.sel(latitude=lat, longitude=lon, method='nearest').values.item())
        
        # Color based on temperature
        if t >= 35:
            marker_color = '#d32f2f'
            emoji = '🔥'
        elif t >= 32:
            marker_color = '#f57c00'
            emoji = '☀️'
        elif t >= 28:
            marker_color = '#fbc02d'
            emoji = '⛅'
        else:
            marker_color = '#1976d2'
            emoji = '🌤️'
        
        # Add marker
        ax1.plot(lon, lat, 'o', markersize=20, color=marker_color, 
                markeredgecolor='white', markeredgewidth=2, zorder=10)
        ax1.text(lon, lat, f'{t:.0f}', ha='center', va='center', 
                fontsize=8, fontweight='bold', color='white', zorder=11)
        ax1.text(lon, lat-0.4, state, ha='center', va='top', 
                fontsize=7, fontweight='bold', 
                bbox=dict(boxstyle='round,pad=0.2', facecolor='white', alpha=0.8),
                zorder=11)
    except:
        pass

ax1.set_xlim(99, 120)
ax1.set_ylim(0, 8)
ax1.set_title('🌡️ SUHU (Temperature)', fontsize=16, fontweight='bold', pad=10)
ax1.set_xlabel('Longitud (°E)', fontsize=11)
ax1.set_ylabel('Latitud (°N)', fontsize=11)
ax1.grid(True, alpha=0.3, linestyle='--')

# Temperature legend
temp_legend = [
    Rectangle((0,0),1,1, fc='#d32f2f', label='Sangat Panas (≥35°C)'),
    Rectangle((0,0),1,1, fc='#f57c00', label='Panas (32-35°C)'),
    Rectangle((0,0),1,1, fc='#fbc02d', label='Sederhana (28-32°C)'),
    Rectangle((0,0),1,1, fc='#1976d2', label='Sejuk (<28°C)'),
]
ax1.legend(handles=temp_legend, loc='lower left', fontsize=9, 
          title='Tahap Suhu', title_fontsize=10, framealpha=0.95)

# ============ RAINFALL MAP ============
if has_rain and ax2 is not None:
    print('Creating rainfall map...')
    
    # Custom rainfall colormap
    rain_colors = ['#ffffff', '#a6f28f', '#3cb371', '#1e90ff', '#0000cd', '#8b008b', '#ff0000']
    rain_cmap = LinearSegmentedColormap.from_list('rain', rain_colors, N=256)
    
    # Plot rainfall
    im2 = rain_mm.plot(ax=ax2, cmap=rain_cmap, vmin=0, vmax=50, 
                       alpha=0.8, add_colorbar=False)
    
    # Add colorbar
    cbar2 = plt.colorbar(im2, ax=ax2, shrink=0.6, pad=0.02)
    cbar2.set_label('Hujan (mm)', fontsize=12, fontweight='bold')
    
    # State markers with rainfall
    for state, (lat, lon) in states.items():
        try:
            r = float(rain_mm.sel(latitude=lat, longitude=lon, method='nearest').values.item())
            
            # Color based on rainfall
            if r >= 30:
                marker_color = '#8b008b'
                emoji = '🌧️'
            elif r >= 15:
                marker_color = '#0000cd'
                emoji = '🌧️'
            elif r >= 5:
                marker_color = '#1e90ff'
                emoji = '🌦️'
            elif r >= 1:
                marker_color = '#3cb371'
                emoji = '⛅'
            else:
                marker_color = '#90ee90'
                emoji = '☀️'
            
            # Add marker
            ax2.plot(lon, lat, 'o', markersize=20, color=marker_color,
                    markeredgecolor='white', markeredgewidth=2, zorder=10)
            ax2.text(lon, lat, f'{r:.0f}', ha='center', va='center',
                    fontsize=8, fontweight='bold', color='white', zorder=11)
            ax2.text(lon, lat-0.4, state, ha='center', va='top',
                    fontsize=7, fontweight='bold',
                    bbox=dict(boxstyle='round,pad=0.2', facecolor='white', alpha=0.8),
                    zorder=11)
        except:
            pass
    
    ax2.set_xlim(99, 120)
    ax2.set_ylim(0, 8)
    ax2.set_title('🌧️ HUJAN (Rainfall)', fontsize=16, fontweight='bold', pad=10)
    ax2.set_xlabel('Longitud (°E)', fontsize=11)
    ax2.set_ylabel('Latitud (°N)', fontsize=11)
    ax2.grid(True, alpha=0.3, linestyle='--')
    
    # Rainfall legend
    rain_legend = [
        Rectangle((0,0),1,1, fc='#8b008b', label='Lebat (≥30mm)'),
        Rectangle((0,0),1,1, fc='#0000cd', label='Sederhana Lebat (15-30mm)'),
        Rectangle((0,0),1,1, fc='#1e90ff', label='Sederhana (5-15mm)'),
        Rectangle((0,0),1,1, fc='#3cb371', label='Renyai (1-5mm)'),
        Rectangle((0,0),1,1, fc='#90ee90', label='Tiada Hujan (<1mm)'),
    ]
    ax2.legend(handles=rain_legend, loc='lower left', fontsize=9,
              title='Tahap Hujan', title_fontsize=10, framealpha=0.95)

# Footer
footer = f'Dijana: {datetime.now().strftime("%d/%m/%Y %H:%M")} | Data: ERA5 Reanalysis | Resolusi: 0.25° (~28km)'
fig.text(0.5, 0.02, footer, ha='center', fontsize=10, style='italic', color='#5f6368')

plt.tight_layout(rect=[0, 0.03, 1, 0.94])
plt.savefig('figures/ramalan_cuaca_google_style.png', dpi=300, bbox_inches='tight', facecolor='white')
print('')
print('='*60)
print('SAVED: figures/ramalan_cuaca_google_style.png')
print('='*60)

plt.close()

# Print summary
print('')
print('RINGKASAN RAMALAN CUACA - 22 FEB 2026')
print('='*60)
print('NEGERI              SUHU      HUJAN')
print('-'*60)
for state, (lat, lon) in sorted(states.items()):
    try:
        t = float(temp_c.sel(latitude=lat, longitude=lon, method='nearest').values.item())
        if has_rain:
            r = float(rain_mm.sel(latitude=lat, longitude=lon, method='nearest').values.item())
            r_str = f'{r:.1f}mm'
        else:
            r_str = 'N/A'
        print(f'{state:<18} {t:>5.1f}C    {r_str}')
    except:
        pass
print('='*60)
