"""
ERA5 Satellite Map - Simplified (No Boundaries Download)
Google Satellite + State Markers Only
"""

import json
import folium
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent.parent
DATA_DIR = BASE_DIR / "data" / "gfs"
OUTPUT_DIR = BASE_DIR / "output"

MALAYSIA_CENTER = [4.2105, 101.9758]

STATES = {
    "Perlis": {"lat": 6.4449, "lon": 100.2048},
    "Kedah": {"lat": 6.1184, "lon": 100.3685},
    "Pulau Pinang": {"lat": 5.4164, "lon": 100.3327},
    "Perak": {"lat": 4.5921, "lon": 101.0901},
    "Selangor": {"lat": 3.0738, "lon": 101.5183},
    "Kuala Lumpur": {"lat": 3.1390, "lon": 101.6869},
    "Negeri Sembilan": {"lat": 2.7258, "lon": 101.9424},
    "Melaka": {"lat": 2.1896, "lon": 102.2501},
    "Johor": {"lat": 1.4854, "lon": 103.7618},
    "Pahang": {"lat": 3.8126, "lon": 103.3256},
    "Terengganu": {"lat": 5.3117, "lon": 103.1324},
    "Kelantan": {"lat": 6.1256, "lon": 102.2381},
    "Sabah": {"lat": 5.9788, "lon": 116.0753},
    "Sarawak": {"lat": 1.5533, "lon": 110.3593},
    "Labuan": {"lat": 5.2831, "lon": 115.2308},
}


def load_forecast_data():
    """Load forecast data"""
    hybrid_file = DATA_DIR / "hybrid_prediction.json"
    data = {}
    if hybrid_file.exists():
        with open(hybrid_file, 'r') as f:
            data['hybrid'] = json.load(f)
    return data


def create_satellite_map():
    """Create Google Satellite map with state markers"""
    print("🛰️ Creating satellite map...")
    
    # Base map
    m = folium.Map(
        location=MALAYSIA_CENTER,
        zoom_start=6,
        tiles=None
    )
    
    # Google Satellite
    folium.TileLayer(
        tiles='https://mt1.google.com/vt/lyrs=s&x={x}&y={y}&z={z}',
        attr='Google Satellite',
        name='🛰️ Satelit',
        overlay=False,
        control=True
    ).add_to(m)
    
    # Google Hybrid (Satellite + Roads)
    folium.TileLayer(
        tiles='https://mt1.google.com/vt/lyrs=y&x={x}&y={y}&z={z}',
        attr='Google Hybrid',
        name='🛰️ Satelit + Jalan',
        overlay=False,
        control=True
    ).add_to(m)
    
    # OpenStreetMap
    folium.TileLayer(
        tiles='OpenStreetMap',
        name='🗺️ Peta Jalan',
        overlay=False,
        control=True
    ).add_to(m)
    
    # Google Terrain
    folium.TileLayer(
        tiles='https://mt1.google.com/vt/lyrs=p&x={x}&y={y}&z={z}',
        attr='Google Terrain',
        name='⛰️ Rupa Bumi',
        overlay=False,
        control=True
    ).add_to(m)
    
    # Load forecast
    forecast_data = load_forecast_data()
    
    if 'hybrid' in forecast_data:
        pred = forecast_data['hybrid']
        rainfall = pred.get('predicted_rainfall_24h', 0)
        temp_avg = pred.get('temp_avg_c', 29)
        forecast_date = pred.get('forecast_date', 'N/A')
        confidence = pred.get('confidence', 0)
    else:
        rainfall = 0
        temp_avg = 29
        forecast_date = 'N/A'
        confidence = 0
    
    # Title
    title_html = f'''
    <div style="position: fixed; 
                top: 10px; left: 50px; width: 450px; 
                background-color: rgba(255,255,255,0.95); 
                border:2px solid #333; z-index:9999; 
                font-size:13px; padding: 15px; 
                box-shadow: 3px 3px 10px rgba(0,0,0,0.5);
                border-radius: 8px;">
    <h3 style="margin:0 0 10px 0; color:#1a237e;">
        🛰️ Ramalan Cuaca Malaysia - Paparan Satelit
    </h3>
    <p style="margin:3px 0;"><b>📅 Tarikh Ramalan:</b> {forecast_date}</p>
    <p style="margin:3px 0;"><b>🌧️ Hujan (24 jam):</b> {rainfall:.1f} mm</p>
    <p style="margin:3px 0;"><b>🌡️ Suhu Purata:</b> {temp_avg:.1f}°C</p>
    <p style="margin:3px 0;"><b>📊 Tahap Keyakinan:</b> {confidence}%</p>
    <hr style="margin:8px 0;">
    <p style="margin:5px 0; font-size:11px; color:#555;">
        💡 Gunakan kawalan lapisan (☰ atas kanan) untuk tukar paparan
    </p>
    <p style="margin:3px 0; font-size:10px; color:#777;">
        <i>Dikemaskini: {datetime.now().strftime("%d %b %Y, %H:%M")} MYT</i>
    </p>
    </div>
    '''
    m.get_root().html.add_child(folium.Element(title_html))
    
    # Add state markers
    for state, coords in STATES.items():
        # Determine icon based on rainfall
        if rainfall < 5:
            icon_color = 'green'
            icon_icon = 'sun'
            status = 'Cerah'
        elif rainfall < 20:
            icon_color = 'blue'
            icon_icon = 'cloud'
            status = 'Mendung'
        else:
            icon_color = 'red'
            icon_icon = 'tint'
            status = 'Hujan'
        
        popup_html = f"""
        <div style="font-family: Arial; width: 240px; padding: 5px;">
            <h4 style="margin:0 0 10px 0; color:#1a237e; border-bottom: 2px solid #1a237e;">
                {state}
            </h4>
            <table style="width:100%; font-size:12px;">
                <tr>
                    <td><b>🌡️ Suhu:</b></td>
                    <td>{temp_avg:.1f}°C</td>
                </tr>
                <tr>
                    <td><b>🌧️ Hujan:</b></td>
                    <td>{rainfall:.1f} mm</td>
                </tr>
                <tr>
                    <td><b>📊 Status:</b></td>
                    <td><b>{status}</b></td>
                </tr>
                <tr>
                    <td><b>📅 Tarikh:</b></td>
                    <td>{forecast_date}</td>
                </tr>
                <tr>
                    <td><b>🎯 Keyakinan:</b></td>
                    <td>{confidence}%</td>
                </tr>
            </table>
            <hr style="margin:8px 0;">
            <p style="margin:5px 0; font-size:10px; color:#666; text-align:center;">
                <i>Ramalan untuk kawasan {state}</i>
            </p>
        </div>
        """
        
        folium.Marker(
            location=[coords['lat'], coords['lon']],
            popup=folium.Popup(popup_html, max_width=260),
            tooltip=f"<b>{state}</b><br>🌧️ {rainfall:.1f}mm",
            icon=folium.Icon(
                color=icon_color, 
                icon=icon_icon, 
                prefix='fa'
            )
        ).add_to(m)
    
    # Legend
    legend_html = f'''
    <div style="position: fixed; 
                bottom: 50px; right: 50px; width: 220px; 
                background-color: rgba(255,255,255,0.95); 
                border:2px solid #333; z-index:9999; 
                font-size:12px; padding: 12px; 
                border-radius: 8px;
                box-shadow: 3px 3px 10px rgba(0,0,0,0.5);">
    <p style="margin:0 0 10px 0; font-weight:bold; text-align:center; color:#1a237e;">
        🌧️ LEGEND RAMALAN HUJAN
    </p>
    
    <div style="margin: 8px 0;">
        <span style="color: green; font-size: 16px;">●</span>
        <span style="margin-left: 5px;">Cerah (< 5mm)</span>
    </div>
    
    <div style="margin: 8px 0;">
        <span style="color: blue; font-size: 16px;">●</span>
        <span style="margin-left: 5px;">Mendung (5-20mm)</span>
    </div>
    
    <div style="margin: 8px 0;">
        <span style="color: red; font-size: 16px;">●</span>
        <span style="margin-left: 5px;">Hujan (> 20mm)</span>
    </div>
    
    <hr style="margin: 10px 0;">
    
    <p style="margin:5px 0; font-size:11px;">
        <b>Ramalan Semasa:</b><br>
        🌧️ {rainfall:.1f} mm dalam 24 jam
    </p>
    
    <p style="margin:8px 0 0 0; font-size:10px; color:#666; text-align:center;">
        <i>Klik penanda untuk maklumat lanjut</i>
    </p>
    </div>
    '''
    m.get_root().html.add_child(folium.Element(legend_html))
    
    # Layer control
    folium.LayerControl(position='topright').add_to(m)
    
    return m


def main():
    print("=" * 70)
    print("🛰️  SATELLITE WEATHER MAP - SIMPLIFIED VERSION")
    print("=" * 70)
    
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    weather_map = create_satellite_map()
    
    output_file = OUTPUT_DIR / "malaysia_weather_satellite.html"
    weather_map.save(str(output_file))
    
    print(f"\n✅ Satellite map created: {output_file}")
    print("\n" + "=" * 70)
    print("🎉 SUCCESS!")
    print("=" * 70)
    print("\n🌐 Open in Chrome:")
    print(f'   & "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe" "{output_file}"')
    print("\n💡 Features:")
    print("   ✅ Google Satellite basemap")
    print("   ✅ 15 negeri dengan markers")
    print("   ✅ 4 jenis paparan (Satelit/Hybrid/Jalan/Rupa Bumi)")
    print("   ✅ Color-coded: Hijau=Cerah, Biru=Mendung, Merah=Hujan")
    print("   ✅ Click markers untuk maklumat penuh")


if __name__ == "__main__":
    main()