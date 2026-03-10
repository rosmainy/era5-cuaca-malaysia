"""
ERA5 Weather Visualization - Simplified Interactive Maps
Works with actual hybrid_prediction.json structure

Author: Rosmainy @ FalakTech
Date: 28 Feb 2026
"""

import json
import folium
from datetime import datetime, timedelta
from pathlib import Path

# Configuration
BASE_DIR = Path(__file__).parent.parent.parent
DATA_DIR = BASE_DIR / "data" / "gfs"
OUTPUT_DIR = BASE_DIR / "output"

# Malaysia coordinates
MALAYSIA_CENTER = [4.2105, 101.9758]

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


def load_forecast_data():
    """Load latest hybrid prediction and GFS data"""
    hybrid_file = DATA_DIR / "hybrid_prediction.json"
    gfs_file = DATA_DIR / "latest_gfs_forecast.json"
    
    data = {}
    
    if hybrid_file.exists():
        with open(hybrid_file, 'r') as f:
            data['hybrid'] = json.load(f)
            print(f"✅ Loaded: {hybrid_file.name}")
    
    if gfs_file.exists():
        with open(gfs_file, 'r') as f:
            data['gfs'] = json.load(f)
            print(f"✅ Loaded: {gfs_file.name}")
    
    return data


def create_combined_weather_map(forecast_data):
    """Create single map with both temperature and rainfall"""
    print("🗺️ Creating combined weather map...")
    
    # Initialize map
    m = folium.Map(
        location=MALAYSIA_CENTER,
        zoom_start=6,
        tiles='OpenStreetMap',
        max_bounds=True,
        min_zoom=5,
        max_zoom=10
    )
    
    # Get hybrid prediction data
    if 'hybrid' not in forecast_data:
        print("❌ No hybrid prediction data!")
        return None
    
    hybrid = forecast_data['hybrid']
    
    # Extract forecast info
    location = hybrid.get('location', 'Malaysia')
    forecast_date = hybrid.get('forecast_date', 'N/A')
    temp_max = hybrid.get('temp_max_c', 32)
    temp_min = hybrid.get('temp_min_c', 24)
    temp_avg = hybrid.get('temp_avg_c', 28)
    rainfall = hybrid.get('predicted_rainfall_24h', 0)
    rain_prob = hybrid.get('rain_probability', 0)
    confidence = hybrid.get('confidence', 0)
    
    # Add title card
    title_html = f'''
    <div style="position: fixed; 
                top: 10px; left: 50px; width: 420px; 
                background-color: white; border:2px solid grey; z-index:9999; 
                font-size:13px; padding: 15px; box-shadow: 2px 2px 6px rgba(0,0,0,0.3);
                border-radius: 5px;">
    <h3 style="margin:0 0 10px 0; color:#2c3e50;">🌤️ Malaysia Weather Forecast</h3>
    <p style="margin:3px 0;"><b>📍 Base Location:</b> {location}</p>
    <p style="margin:3px 0;"><b>📅 Forecast Date:</b> {forecast_date}</p>
    <p style="margin:3px 0;"><b>🌡️ Temperature:</b> {temp_min:.1f}°C - {temp_max:.1f}°C (avg {temp_avg:.1f}°C)</p>
    <p style="margin:3px 0;"><b>🌧️ Rainfall:</b> {rainfall:.1f} mm ({rain_prob}% probability)</p>
    <p style="margin:3px 0;"><b>📊 Confidence:</b> {confidence}%</p>
    <p style="margin:8px 0 0 0; font-size:11px; color:#7f8c8d;">
        <i>Updated: {datetime.now().strftime("%d %b %Y, %H:%M MYT")}</i>
    </p>
    </div>
    '''
    m.get_root().html.add_child(folium.Element(title_html))
    
    # Temperature Layer
    temp_group = folium.FeatureGroup(name="🌡️ Temperature")
    
    for station, coords in STATIONS.items():
        # Use base prediction temp (can add variation later)
        temp = temp_avg
        
        popup_html = f"""
        <div style="font-family: Arial; width: 220px;">
            <h4 style="margin:0 0 10px 0; color:#2c3e50;">{station}</h4>
            <p style="margin:3px 0;"><b>🌡️ Temperature:</b> {temp:.1f}°C</p>
            <p style="margin:3px 0;"><b>📊 Range:</b> {temp_min:.1f}°C - {temp_max:.1f}°C</p>
            <p style="margin:3px 0;"><b>📅 Date:</b> {forecast_date}</p>
        </div>
        """
        
        folium.CircleMarker(
            location=[coords['lat'], coords['lon']],
            radius=14,
            popup=folium.Popup(popup_html, max_width=250),
            color=get_temp_color(temp),
            fill=True,
            fillColor=get_temp_color(temp),
            fillOpacity=0.7,
            weight=2
        ).add_to(temp_group)
        
        # Temperature label
        folium.Marker(
            location=[coords['lat'], coords['lon']],
            icon=folium.DivIcon(html=f'''
                <div style="font-size: 12px; font-weight: bold; 
                            color: white; background-color: rgba(0,0,0,0.7);
                            padding: 3px 6px; border-radius: 3px; 
                            white-space: nowrap; text-align: center;">
                    {temp:.0f}°C
                </div>
            ''')
        ).add_to(temp_group)
    
    temp_group.add_to(m)
    
    # Rainfall Layer
    rain_group = folium.FeatureGroup(name="🌧️ Rainfall", show=False)
    
    for station, coords in STATIONS.items():
        # Use base prediction rainfall
        rain = rainfall
        
        popup_html = f"""
        <div style="font-family: Arial; width: 220px;">
            <h4 style="margin:0 0 10px 0; color:#2c3e50;">{station}</h4>
            <p style="margin:3px 0;"><b>🌧️ Rainfall:</b> {rain:.1f} mm</p>
            <p style="margin:3px 0;"><b>💧 Probability:</b> {rain_prob}%</p>
            <p style="margin:3px 0;"><b>📅 Date:</b> {forecast_date}</p>
        </div>
        """
        
        folium.CircleMarker(
            location=[coords['lat'], coords['lon']],
            radius=10 + (rain / 3),
            popup=folium.Popup(popup_html, max_width=250),
            color=get_rain_color(rain),
            fill=True,
            fillColor=get_rain_color(rain),
            fillOpacity=0.6,
            weight=2
        ).add_to(rain_group)
        
        if rain > 1:
            folium.Marker(
                location=[coords['lat'], coords['lon']],
                icon=folium.DivIcon(html=f'''
                    <div style="font-size: 11px; font-weight: bold; 
                                color: white; background-color: rgba(0,0,139,0.8);
                                padding: 2px 5px; border-radius: 3px;">
                        {rain:.1f}mm
                    </div>
                ''')
            ).add_to(rain_group)
    
    rain_group.add_to(m)
    
    # Add layer control
    folium.LayerControl(position='topright').add_to(m)
    
    # Combined legend
    legend_html = '''
    <div style="position: fixed; 
                bottom: 50px; right: 50px; width: 180px; 
                background-color: white; border:2px solid grey; z-index:9999; 
                font-size:12px; padding: 12px; border-radius: 5px;">
    <p style="margin:0 0 8px 0; font-weight:bold;">🌡️ Temperature (°C)</p>
    <p style="margin:3px 0;"><span style="color:#3498db; font-size:16px;">●</span> < 24 (Cool)</p>
    <p style="margin:3px 0;"><span style="color:#2ecc71; font-size:16px;">●</span> 24-28 (Comfortable)</p>
    <p style="margin:3px 0;"><span style="color:#f39c12; font-size:16px;">●</span> 28-32 (Warm)</p>
    <p style="margin:3px 0;"><span style="color:#e74c3c; font-size:16px;">●</span> > 32 (Hot)</p>
    
    <hr style="margin: 10px 0;">
    
    <p style="margin:0 0 8px 0; font-weight:bold;">🌧️ Rainfall (mm)</p>
    <p style="margin:3px 0;"><span style="color:#ecf0f1; font-size:16px;">●</span> < 1 (Dry)</p>
    <p style="margin:3px 0;"><span style="color:#3498db; font-size:16px;">●</span> 1-5 (Light)</p>
    <p style="margin:3px 0;"><span style="color:#2980b9; font-size:16px;">●</span> 5-20 (Moderate)</p>
    <p style="margin:3px 0;"><span style="color:#f39c12; font-size:16px;">●</span> 20-50 (Heavy)</p>
    <p style="margin:3px 0;"><span style="color:#e74c3c; font-size:16px;">●</span> > 50 (Very Heavy)</p>
    </div>
    '''
    m.get_root().html.add_child(folium.Element(legend_html))
    
    return m


def main():
    """Generate weather map"""
    print("=" * 70)
    print("🗺️  ERA5 WEATHER MAP GENERATOR (Simplified)")
    print("=" * 70)
    
    # Ensure output directory exists
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    # Load forecast data
    print("\n📊 Loading forecast data...")
    forecast_data = load_forecast_data()
    
    if not forecast_data:
        print("\n❌ No forecast data found!")
        print("   Run these first:")
        print("   1. python scripts/forecast/download_gfs_openmeteo.py")
        print("   2. python scripts/forecast/hybrid_model.py")
        return
    
    # Create map
    weather_map = create_combined_weather_map(forecast_data)
    
    if weather_map:
        output_file = OUTPUT_DIR / "malaysia_weather_map.html"
        weather_map.save(str(output_file))
        print(f"\n✅ Weather map saved: {output_file}")
        
        print("\n" + "=" * 70)
        print("🎉 MAP GENERATED SUCCESSFULLY!")
        print("=" * 70)
        print(f"\n📂 Output: {output_file}")
        print("\n🌐 Open in browser:")
        print(f"   start {output_file.name}")
        print("\n💡 Tips:")
        print("   - Use layer control (top-right) to switch between Temperature/Rainfall")
        print("   - Click markers for detailed information")
        print("   - Zoom in/out with mouse wheel")
    else:
        print("\n❌ Failed to generate map!")


if __name__ == "__main__":
    main()