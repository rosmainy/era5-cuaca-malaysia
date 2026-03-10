"""
ERA5 Weather Visualization - Interactive Maps
Creates Folium-based interactive weather maps for Malaysia

Author: Rosmainy @ FalakTech
Date: 28 Feb 2026
"""

import json
import folium
from folium import plugins
from datetime import datetime
from pathlib import Path

# Configuration
BASE_DIR = Path(__file__).parent.parent.parent
DATA_DIR = BASE_DIR / "data" / "gfs"
OUTPUT_DIR = BASE_DIR / "output"

# Malaysia coordinates
MALAYSIA_CENTER = [4.2105, 101.9758]
MALAYSIA_BOUNDS = [[0.8, 99.0], [7.5, 119.5]]

# Weather stations (major cities)
STATIONS = {
    "Kuala Lumpur": {"lat": 3.1390, "lon": 101.6869},
    "Penang": {"lat": 5.4164, "lon": 100.3327},
    "Johor Bahru": {"lat": 1.4927, "lon": 103.7414},
    "Kota Kinabalu": {"lat": 5.9804, "lon": 116.0735},
    "Kuching": {"lat": 1.5535, "lon": 110.3593},
    "Ipoh": {"lat": 4.5975, "lon": 101.0901},
    "Melaka": {"lat": 2.1896, "lon": 102.2501},
    "Kota Bharu": {"lat": 6.1256, "lon": 102.2381},
    "Kuantan": {"lat": 3.8077, "lon": 103.3260},
    "Alor Setar": {"lat": 6.1248, "lon": 100.3678},
}


def load_forecast_data():
    """Load latest hybrid prediction data"""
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


def get_temp_color(temp):
    """Get color based on temperature"""
    if temp < 24:
        return '#3498db'  # Blue (cool)
    elif temp < 28:
        return '#2ecc71'  # Green (comfortable)
    elif temp < 32:
        return '#f39c12'  # Orange (warm)
    else:
        return '#e74c3c'  # Red (hot)


def get_rain_color(rain):
    """Get color based on rainfall amount"""
    if rain < 1:
        return '#ecf0f1'  # Very light gray (no rain)
    elif rain < 5:
        return '#3498db'  # Light blue
    elif rain < 20:
        return '#2980b9'  # Blue
    elif rain < 50:
        return '#f39c12'  # Orange
    else:
        return '#e74c3c'  # Red (heavy rain)


def create_temperature_map(forecast_data):
    """Create temperature overlay map"""
    print("🌡️ Creating temperature map...")
    
    # Initialize map
    m = folium.Map(
        location=MALAYSIA_CENTER,
        zoom_start=6,
        tiles='OpenStreetMap',
        max_bounds=True,
        min_zoom=5,
        max_zoom=10
    )
    
    # Get hybrid forecast if available, otherwise use GFS
    if 'hybrid' in forecast_data:
        forecast = forecast_data['hybrid']['forecast']
        data_source = "Hybrid Model (GFS + Climatology)"
    elif 'gfs' in forecast_data:
        forecast = forecast_data['gfs']['forecast']
        data_source = "GFS Model"
    else:
        print("❌ No forecast data available!")
        return None
    
    # Add title
    title_html = f'''
    <div style="position: fixed; 
                top: 10px; left: 50px; width: 400px; height: 90px; 
                background-color: white; border:2px solid grey; z-index:9999; 
                font-size:14px; padding: 10px; box-shadow: 2px 2px 6px rgba(0,0,0,0.3);">
    <h4 style="margin:0;">🌡️ Malaysia Temperature Forecast</h4>
    <p style="margin:5px 0;"><b>Source:</b> {data_source}</p>
    <p style="margin:5px 0;"><b>Updated:</b> {datetime.now().strftime("%d %b %Y, %H:%M MYT")}</p>
    </div>
    '''
    m.get_root().html.add_child(folium.Element(title_html))
    
    # Add station markers with temperatures
    for day in range(min(3, len(forecast))):  # First 3 days
        day_data = forecast[day]
        feature_group = folium.FeatureGroup(name=f"Day {day+1}: {day_data['date']}")
        
        for station, coords in STATIONS.items():
            # Get temperature (use avg from GFS or climatology)
            temp = day_data.get('temperature_2m', 28)  # Default 28°C
            
            # Create popup content
            popup_html = f"""
            <div style="font-family: Arial; width: 200px;">
                <h4 style="margin:0 0 10px 0;">{station}</h4>
                <p><b>🌡️ Temperature:</b> {temp:.1f}°C</p>
                <p><b>📅 Date:</b> {day_data['date']}</p>
            </div>
            """
            
            # Add marker
            folium.CircleMarker(
                location=[coords['lat'], coords['lon']],
                radius=12,
                popup=folium.Popup(popup_html, max_width=250),
                color=get_temp_color(temp),
                fill=True,
                fillColor=get_temp_color(temp),
                fillOpacity=0.7,
                weight=2
            ).add_to(feature_group)
            
            # Add temperature label
            folium.Marker(
                location=[coords['lat'], coords['lon']],
                icon=folium.DivIcon(html=f'''
                    <div style="font-size: 11px; font-weight: bold; 
                                color: white; background-color: rgba(0,0,0,0.6);
                                padding: 2px 5px; border-radius: 3px; 
                                white-space: nowrap;">
                        {temp:.0f}°C
                    </div>
                ''')
            ).add_to(feature_group)
        
        feature_group.add_to(m)
    
    # Add layer control
    folium.LayerControl().add_to(m)
    
    # Add legend
    legend_html = '''
    <div style="position: fixed; 
                bottom: 50px; right: 50px; width: 150px; 
                background-color: white; border:2px solid grey; z-index:9999; 
                font-size:12px; padding: 10px;">
    <p style="margin:0;"><b>Temperature (°C)</b></p>
    <p style="margin:5px 0;"><span style="color:#3498db;">●</span> < 24 (Cool)</p>
    <p style="margin:5px 0;"><span style="color:#2ecc71;">●</span> 24-28 (Comfortable)</p>
    <p style="margin:5px 0;"><span style="color:#f39c12;">●</span> 28-32 (Warm)</p>
    <p style="margin:5px 0;"><span style="color:#e74c3c;">●</span> > 32 (Hot)</p>
    </div>
    '''
    m.get_root().html.add_child(folium.Element(legend_html))
    
    return m


def create_rainfall_map(forecast_data):
    """Create rainfall distribution map"""
    print("🌧️ Creating rainfall map...")
    
    # Initialize map
    m = folium.Map(
        location=MALAYSIA_CENTER,
        zoom_start=6,
        tiles='OpenStreetMap',
        max_bounds=True,
        min_zoom=5,
        max_zoom=10
    )
    
    # Get forecast data
    if 'hybrid' in forecast_data:
        forecast = forecast_data['hybrid']['forecast']
        data_source = "Hybrid Model"
    elif 'gfs' in forecast_data:
        forecast = forecast_data['gfs']['forecast']
        data_source = "GFS Model"
    else:
        return None
    
    # Add title
    title_html = f'''
    <div style="position: fixed; 
                top: 10px; left: 50px; width: 400px; height: 90px; 
                background-color: white; border:2px solid grey; z-index:9999; 
                font-size:14px; padding: 10px; box-shadow: 2px 2px 6px rgba(0,0,0,0.3);">
    <h4 style="margin:0;">🌧️ Malaysia Rainfall Forecast</h4>
    <p style="margin:5px 0;"><b>Source:</b> {data_source}</p>
    <p style="margin:5px 0;"><b>Updated:</b> {datetime.now().strftime("%d %b %Y, %H:%M MYT")}</p>
    </div>
    '''
    m.get_root().html.add_child(folium.Element(title_html))
    
    # Add station markers with rainfall
    for day in range(min(3, len(forecast))):
        day_data = forecast[day]
        feature_group = folium.FeatureGroup(name=f"Day {day+1}: {day_data['date']}")
        
        for station, coords in STATIONS.items():
            # Get rainfall (use precipitation from forecast)
            rain = day_data.get('precipitation', 0)
            
            popup_html = f"""
            <div style="font-family: Arial; width: 200px;">
                <h4 style="margin:0 0 10px 0;">{station}</h4>
                <p><b>🌧️ Rainfall:</b> {rain:.1f} mm</p>
                <p><b>📅 Date:</b> {day_data['date']}</p>
            </div>
            """
            
            folium.CircleMarker(
                location=[coords['lat'], coords['lon']],
                radius=8 + (rain / 5),  # Size based on rainfall
                popup=folium.Popup(popup_html, max_width=250),
                color=get_rain_color(rain),
                fill=True,
                fillColor=get_rain_color(rain),
                fillOpacity=0.6,
                weight=2
            ).add_to(feature_group)
            
            # Add rainfall label if significant
            if rain > 1:
                folium.Marker(
                    location=[coords['lat'], coords['lon']],
                    icon=folium.DivIcon(html=f'''
                        <div style="font-size: 11px; font-weight: bold; 
                                    color: white; background-color: rgba(0,0,139,0.7);
                                    padding: 2px 5px; border-radius: 3px;">
                            {rain:.0f}mm
                        </div>
                    ''')
                ).add_to(feature_group)
        
        feature_group.add_to(m)
    
    folium.LayerControl().add_to(m)
    
    # Add legend
    legend_html = '''
    <div style="position: fixed; 
                bottom: 50px; right: 50px; width: 150px; 
                background-color: white; border:2px solid grey; z-index:9999; 
                font-size:12px; padding: 10px;">
    <p style="margin:0;"><b>Rainfall (mm)</b></p>
    <p style="margin:5px 0;"><span style="color:#ecf0f1;">●</span> < 1 (Dry)</p>
    <p style="margin:5px 0;"><span style="color:#3498db;">●</span> 1-5 (Light)</p>
    <p style="margin:5px 0;"><span style="color:#2980b9;">●</span> 5-20 (Moderate)</p>
    <p style="margin:5px 0;"><span style="color:#f39c12;">●</span> 20-50 (Heavy)</p>
    <p style="margin:5px 0;"><span style="color:#e74c3c;">●</span> > 50 (Very Heavy)</p>
    </div>
    '''
    m.get_root().html.add_child(folium.Element(legend_html))
    
    return m


def main():
    """Generate all weather maps"""
    print("=" * 60)
    print("🗺️  ERA5 WEATHER MAPS GENERATOR")
    print("=" * 60)
    
    # Ensure output directory exists
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    # Load forecast data
    print("\n📊 Loading forecast data...")
    forecast_data = load_forecast_data()
    
    if not forecast_data:
        print("❌ No forecast data found!")
        print("   Run these first:")
        print("   1. python scripts/forecast/download_gfs_openmeteo.py")
        print("   2. python scripts/forecast/hybrid_model.py")
        return
    
    # Create temperature map
    temp_map = create_temperature_map(forecast_data)
    if temp_map:
        temp_file = OUTPUT_DIR / "weather_map_temperature.html"
        temp_map.save(str(temp_file))
        print(f"✅ Temperature map saved: {temp_file}")
    
    # Create rainfall map
    rain_map = create_rainfall_map(forecast_data)
    if rain_map:
        rain_file = OUTPUT_DIR / "weather_map_rainfall.html"
        rain_map.save(str(rain_file))
        print(f"✅ Rainfall map saved: {rain_file}")
    
    print("\n" + "=" * 60)
    print("🎉 MAPS GENERATED SUCCESSFULLY!")
    print("=" * 60)
    print(f"\n📂 Output folder: {OUTPUT_DIR}")
    print("\n🌐 Open in browser:")
    print(f"   - Temperature: {temp_file.name}")
    print(f"   - Rainfall: {rain_file.name}")
    print("\n💡 Tip: Use layer control to switch between forecast days!")
    

if __name__ == "__main__":
    main()