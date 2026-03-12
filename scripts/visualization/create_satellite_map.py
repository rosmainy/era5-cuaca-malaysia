"""
ERA5 Weather Map - Google Satellite with State Boundaries
Enhanced version with:
- Google Satellite basemap
- Malaysia state boundaries (choropleth)
- Rainfall overlay by state
- Temperature markers
"""

import json
import folium
from folium import plugins
from datetime import datetime
from pathlib import Path
import requests

# Configuration
BASE_DIR = Path(__file__).parent.parent.parent
DATA_DIR = BASE_DIR / "data" / "gfs"
OUTPUT_DIR = BASE_DIR / "output"
GEO_DIR = BASE_DIR / "data" / "geospatial"

MALAYSIA_CENTER = [4.2105, 101.9758]

# Malaysia states (for rainfall coloring)
STATES = {
    "Perlis": {"lat": 6.4449, "lon": 100.2048},
    "Kedah": {"lat": 6.1184, "lon": 100.3685},
    "Pulau Pinang": {"lat": 5.4164, "lon": 100.3327},
    "Perak": {"lat": 4.5921, "lon": 101.0901},
    "Selangor": {"lat": 3.0738, "lon": 101.5183},
    "Kuala Lumpur": {"lat": 3.1390, "lon": 101.6869},
    "Putrajaya": {"lat": 2.9264, "lon": 101.6964},
    "Negeri Sembilan": {"lat": 2.7258, "lon": 101.9424},
    "Melaka": {"lat": 2.1896, "lon": 102.2501},
    "Johor": {"lat": 1.4854, "lon": 103.7618},
    "Pahang": {"lat": 3.8126, "lon": 103.3256},
    "Terengganu": {"lat": 5.3117, "lon": 103.1324},
    "Kelantan": {"lat": 6.1256, "lon": 102.2381},
    "Sabah": {"lat": 5.9788, "lon": 116.0753},
    "Sarawak": {"lat": 1.5533, "lon": 110.3593},
}


def load_forecast_data():
    """Load latest forecast data"""
    hybrid_file = DATA_DIR / "hybrid_prediction.json"
    gfs_file = DATA_DIR / "latest_gfs_forecast.json"
    
    data = {}
    if hybrid_file.exists():
        with open(hybrid_file, 'r') as f:
            data['hybrid'] = json.load(f)
    if gfs_file.exists():
        with open(gfs_file, 'r') as f:
            data['gfs'] = json.load(f)
    return data


def get_malaysia_geojson():
    """
    Get Malaysia state boundaries GeoJSON
    Downloads if not exists
    """
    geojson_file = GEO_DIR / "malaysia_states.geojson"
    
    # Create directory
    GEO_DIR.mkdir(parents=True, exist_ok=True)
    
    if not geojson_file.exists():
        print("📥 Downloading Malaysia state boundaries...")
        # Use public GeoJSON source
        url = "https://raw.githubusercontent.com/datasets/geo-boundaries-world-110m/master/countries/MYS/MYS.geojson"
        
        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            
            with open(geojson_file, 'w', encoding='utf-8') as f:
                f.write(response.text)
            
            print("✅ Boundaries downloaded")
        except Exception as e:
            print(f"⚠️  Could not download boundaries: {e}")
            # Create simple boundary as fallback
            create_simple_boundaries(geojson_file)
    
    # Load GeoJSON
    with open(geojson_file, 'r', encoding='utf-8') as f:
        return json.load(f)


def create_simple_boundaries(filepath):
    """Create simple state boundaries if download fails"""
    # Simple polygon approximations for major states
    simple_geojson = {
        "type": "FeatureCollection",
        "features": [
            {
                "type": "Feature",
                "properties": {"name": "Selangor"},
                "geometry": {
                    "type": "Polygon",
                    "coordinates": [[
                        [101.0, 2.5], [101.8, 2.5], [101.8, 3.8], 
                        [101.0, 3.8], [101.0, 2.5]
                    ]]
                }
            },
            # Add more states as needed
        ]
    }
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(simple_geojson, f)


def get_rainfall_color(rain_mm):
    """Get color for rainfall intensity"""
    if rain_mm < 1:
        return '#FFFFFF'  # White (no rain)
    elif rain_mm < 5:
        return '#E3F2FD'  # Very light blue
    elif rain_mm < 10:
        return '#64B5F6'  # Light blue
    elif rain_mm < 20:
        return '#2196F3'  # Blue
    elif rain_mm < 50:
        return '#FFA726'  # Orange
    else:
        return '#EF5350'  # Red (heavy)


def create_satellite_map_with_states(forecast_data):
    """Create enhanced map with Google Satellite and state boundaries"""
    print("🗺️ Creating satellite map with state boundaries...")
    
    # Create base map
    m = folium.Map(
        location=MALAYSIA_CENTER,
        zoom_start=6,
        tiles=None,  # Start with no tiles
        max_bounds=True,
        min_zoom=5,
        max_zoom=12
    )
    
    # Add Google Satellite layer
    folium.TileLayer(
        tiles='https://mt1.google.com/vt/lyrs=s&x={x}&y={y}&z={z}',
        attr='Google Satellite',
        name='Satellite',
        overlay=False,
        control=True
    ).add_to(m)
    
    # Add OpenStreetMap as alternative
    folium.TileLayer(
        tiles='OpenStreetMap',
        name='Street Map',
        overlay=False,
        control=True
    ).add_to(m)
    
    # Add terrain option
    folium.TileLayer(
        tiles='https://mt1.google.com/vt/lyrs=p&x={x}&y={y}&z={z}',
        attr='Google Terrain',
        name='Terrain',
        overlay=False,
        control=True
    ).add_to(m)
    
    # Get forecast info
    if 'hybrid' in forecast_data:
        prediction = forecast_data['hybrid']
        rainfall = prediction.get('predicted_rainfall_24h', 0)
        temp_avg = prediction.get('temp_avg_c', 29)
        forecast_date = prediction.get('forecast_date', 'N/A')
        confidence = prediction.get('confidence', 0)
    else:
        rainfall = 0
        temp_avg = 29
        forecast_date = 'N/A'
        confidence = 0
    
    # Title card
    title_html = f'''
    <div style="position: fixed; 
                top: 10px; left: 50px; width: 450px; 
                background-color: white; border:2px solid grey; z-index:9999; 
                font-size:13px; padding: 15px; box-shadow: 2px 2px 6px rgba(0,0,0,0.3);
                border-radius: 5px;">
    <h3 style="margin:0 0 10px 0; color:#2c3e50;">🛰️ Ramalan Cuaca Malaysia (Satelit)</h3>
    <p style="margin:3px 0;"><b>📅 Tarikh Ramalan:</b> {forecast_date}</p>
    <p style="margin:3px 0;"><b>🌧️ Hujan 24h:</b> {rainfall:.1f} mm</p>
    <p style="margin:3px 0;"><b>🌡️ Suhu Purata:</b> {temp_avg:.1f}°C</p>
    <p style="margin:3px 0;"><b>📊 Keyakinan:</b> {confidence}%</p>
    <p style="margin:8px 0 0 0; font-size:11px; color:#7f8c8d;">
        <i>Dikemaskini: {datetime.now().strftime("%d %b %Y, %H:%M")} MYT</i>
    </p>
    <p style="margin:5px 0 0 0; font-size:10px; color:#95a5a6;">
        💡 Gunakan kawalan lapisan (atas kanan) untuk tukar peta
    </p>
    </div>
    '''
    m.get_root().html.add_child(folium.Element(title_html))
    
    # Add state boundaries with rainfall overlay
    try:
        geojson_data = get_malaysia_geojson()
        
        # Create choropleth layer
        # Note: Rainfall data same for all states (can be enhanced later)
        folium.GeoJson(
            geojson_data,
            name='Sempadan Negeri',
            style_function=lambda feature: {
                'fillColor': get_rainfall_color(rainfall),
                'fillOpacity': 0.3,
                'color': '#FFFFFF',  # White border
                'weight': 2,
                'dashArray': '5, 5'
            },
            highlight_function=lambda feature: {
                'fillOpacity': 0.5,
                'weight': 3
            },
            tooltip=folium.GeoJsonTooltip(
                fields=['name'],
                aliases=['Negeri:'],
                localize=True
            )
        ).add_to(m)
        
        print("✅ State boundaries added")
        
    except Exception as e:
        print(f"⚠️  Could not add boundaries: {e}")
    
    # Add state markers (temperature/rainfall info)
    for state, coords in STATES.items():
        # Popup with forecast info
        popup_html = f"""
        <div style="font-family: Arial; width: 220px;">
            <h4 style="margin:0 0 10px 0; color:#2c3e50;">{state}</h4>
            <p style="margin:3px 0;"><b>🌡️ Suhu:</b> {temp_avg:.1f}°C</p>
            <p style="margin:3px 0;"><b>🌧️ Hujan:</b> {rainfall:.1f} mm</p>
            <p style="margin:3px 0;"><b>📅 Tarikh:</b> {forecast_date}</p>
            <hr style="margin:8px 0;">
            <p style="margin:3px 0; font-size:11px; color:#7f8c8d;">
                <i>Ramalan untuk kawasan {state}</i>
            </p>
        </div>
        """
        
        # Marker color based on rainfall
        if rainfall < 5:
            icon_color = 'green'
            icon_icon = 'sun'
        elif rainfall < 20:
            icon_color = 'blue'
            icon_icon = 'cloud'
        else:
            icon_color = 'red'
            icon_icon = 'tint'
        
        folium.Marker(
            location=[coords['lat'], coords['lon']],
            popup=folium.Popup(popup_html, max_width=250),
            tooltip=f"{state}: {rainfall:.1f}mm",
            icon=folium.Icon(color=icon_color, icon=icon_icon, prefix='fa')
        ).add_to(m)
    
    # Add legend
    legend_html = f'''
    <div style="position: fixed; 
                bottom: 50px; right: 50px; width: 200px; 
                background-color: white; border:2px solid grey; z-index:9999; 
                font-size:12px; padding: 12px; border-radius: 5px;">
    <p style="margin:0 0 8px 0; font-weight:bold; text-align:center;">
        🌧️ Intensiti Hujan (mm)
    </p>
    <div style="background: linear-gradient(to right, 
                #FFFFFF, #E3F2FD, #64B5F6, #2196F3, #FFA726, #EF5350); 
                height: 20px; margin: 5px 0; border: 1px solid #ccc;">
    </div>
    <div style="display: flex; justify-content: space-between; font-size: 9px;">
        <span>0</span><span>5</span><span>10</span><span>20</span><span>50+</span>
    </div>
    <hr style="margin: 10px 0;">
    <p style="margin:5px 0; font-size:11px;">
        <b>Ramalan Semasa:</b><br>
        {rainfall:.1f} mm / 24 jam
    </p>
    <p style="margin:5px 0; font-size:10px; color:#7f8c8d;">
        <i>Negeri berwarna = kawasan hujan dijangka</i>
    </p>
    </div>
    '''
    m.get_root().html.add_child(folium.Element(legend_html))
    
    # Add layer control
    folium.LayerControl(position='topright').add_to(m)
    
    # Add fullscreen option
    plugins.Fullscreen(
        position='topleft',
        title='Skrin Penuh',
        title_cancel='Keluar Skrin Penuh',
        force_separate_button=True
    ).add_to(m)
    
    # Add mouse position
    plugins.MousePosition(
        position='bottomleft',
        separator=' | ',
        empty_string='N/A',
        lng_first=False,
        num_digits=4,
        prefix='Koordinat:'
    ).add_to(m)
    
    return m


def main():
    """Generate satellite weather map"""
    print("=" * 70)
    print("🛰️  SATELLITE WEATHER MAP GENERATOR")
    print("=" * 70)
    
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    print("\n📊 Loading forecast data...")
    forecast_data = load_forecast_data()
    
    if not forecast_data:
        print("❌ No forecast data found!")
        return
    
    print("✅ Forecast data loaded")
    
    # Create map
    weather_map = create_satellite_map_with_states(forecast_data)
    
    if weather_map:
        output_file = OUTPUT_DIR / "malaysia_weather_satellite.html"
        weather_map.save(str(output_file))
        
        print(f"\n✅ Satellite map saved: {output_file}")
        print("\n" + "=" * 70)
        print("🎉 MAP GENERATED SUCCESSFULLY!")
        print("=" * 70)
        print(f"\n🌐 Open in Chrome:")
        print(f'   & "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe" "{output_file}"')
        print("\n💡 Features:")
        print("   - Google Satellite basemap")
        print("   - Sempadan negeri (putus-putus putih)")
        print("   - Warna mengikut intensiti hujan")
        print("   - Kawalan lapisan (Satelit/Jalan/Rupa Bumi)")
        print("   - Skrin penuh (butang atas kiri)")
    else:
        print("\n❌ Failed to generate map!")


if __name__ == "__main__":
    main()