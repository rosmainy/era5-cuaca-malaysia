# -*- coding: utf-8 -*-
import xarray as xr
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle
from datetime import datetime

# Load ERA5 temperature data
print('Loading weather data...')
ds = xr.open_dataset('data/era5_temp_20260222.nc', engine='netcdf4')
temp_c = ds.t2m.isel(valid_time=0) - 273.15  # Select first timestep

# Define Malaysia states with approximate coordinates
states_data = {
    'Perlis': {'lat': 6.4, 'lon': 100.2},
    'Kedah': {'lat': 6.1, 'lon': 100.5},
    'Pulau Pinang': {'lat': 5.4, 'lon': 100.3},
    'Perak': {'lat': 4.6, 'lon': 101.0},
    'Kelantan': {'lat': 6.1, 'lon': 102.3},
    'Terengganu': {'lat': 5.3, 'lon': 103.0},
    'Pahang': {'lat': 3.8, 'lon': 102.3},
    'Selangor': {'lat': 3.0, 'lon': 101.5},
    'Kuala Lumpur': {'lat': 3.15, 'lon': 101.7},
    'Putrajaya': {'lat': 2.9, 'lon': 101.7},
    'Negeri Sembilan': {'lat': 2.7, 'lon': 101.9},
    'Melaka': {'lat': 2.2, 'lon': 102.2},
    'Johor': {'lat': 1.5, 'lon': 103.6},
    'Sabah': {'lat': 5.5, 'lon': 116.5},
    'Sarawak': {'lat': 2.5, 'lon': 113.0},
}

# Calculate temperature and classify warning level
for state, info in states_data.items():
    lat, lon = info['lat'], info['lon']
    state_temp = temp_c.sel(latitude=lat, longitude=lon, method='nearest')
    temp_val = float(state_temp.values.item())  # Use .item() to get scalar
    
    if temp_val > 35:
        level = 'Amaran Panas'
        color = '#cc0000'
    elif temp_val > 32:
        level = 'Awas Panas'
        color = '#ff6600'
    elif temp_val > 28:
        level = 'Normal Panas'
        color = '#ffcc00'
    else:
        level = 'Sejuk'
        color = '#99ccff'
    
    states_data[state]['temp'] = temp_val
    states_data[state]['color'] = color
    states_data[state]['level'] = level

print('Temperature data processed for all states!')

# Create MET-style visualization
fig, ax = plt.subplots(figsize=(16, 12))
fig.patch.set_facecolor('#e8f4f8')

# Title
fig.suptitle('RAMALAN CUACA MALAYSIA', fontsize=24, fontweight='bold', y=0.98)

# Subtitle
ax.text(0.5, 0.95, '22 Februari 2026, 06:00 UTC (2:00 PTG)',
        transform=fig.transFigure, ha='center', fontsize=14)

# Plot temperature map
temp_c.plot(ax=ax, cmap='RdYlBu_r', vmin=22, vmax=36,
            cbar_kwargs={'label': 'Suhu (C)', 'shrink': 0.6})

# Add state labels
for state, info in states_data.items():
    lat, lon = info['lat'], info['lon']
    temp = info['temp']
    color = info['color']
    
    bbox_props = dict(boxstyle='round,pad=0.5', facecolor=color,
                     edgecolor='black', linewidth=2, alpha=0.9)
    
    text_color = 'white' if temp > 33 else 'black'
    label_text = state + '\n' + str(round(temp, 1)) + 'C'
    ax.text(lon, lat, label_text,
            bbox=bbox_props, fontsize=9, fontweight='bold',
            ha='center', va='center', color=text_color)

# Legend
legend_elements = [
    Rectangle((0,0),1,1, fc='#cc0000', label='Amaran Panas (>35C)'),
    Rectangle((0,0),1,1, fc='#ff6600', label='Awas Panas (32-35C)'),
    Rectangle((0,0),1,1, fc='#ffcc00', label='Normal Panas (28-32C)'),
    Rectangle((0,0),1,1, fc='#99ccff', label='Sejuk (<28C)'),
]

ax.legend(handles=legend_elements, loc='lower left', fontsize=11,
         title='TAHAP AMARAN', title_fontsize=12, framealpha=0.95)

# Labels
ax.set_xlabel('Longitud (E)', fontsize=12, fontweight='bold')
ax.set_ylabel('Latitud (N)', fontsize=12, fontweight='bold')
ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)

# Footer
footer_text = 'Sumber: ERA5 Reanalysis | Dihasilkan: ' + datetime.now().strftime('%d/%m/%Y %H:%M')
fig.text(0.5, 0.02, footer_text, ha='center', fontsize=10, style='italic')

# Logo placeholder
fig.text(0.02, 0.96, 'MET Malaysia Style',
         fontsize=12, fontweight='bold',
         bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))

plt.tight_layout(rect=[0, 0.03, 1, 0.96])
plt.savefig('figures/ramalan_cuaca_malaysia.png', dpi=300, bbox_inches='tight', facecolor='#e8f4f8')
print('Saved: figures/ramalan_cuaca_malaysia.png')

plt.show()

# Print summary table
print('')
print('=' * 70)
print('RINGKASAN RAMALAN CUACA MENGIKUT NEGERI')
print('=' * 70)
print('Negeri               Suhu       Tahap Amaran')
print('-' * 70)
for state, info in sorted(states_data.items()):
    print(state.ljust(20) + str(round(info['temp'], 1)).rjust(6) + 'C   ' + info['level'])
print('=' * 70)
