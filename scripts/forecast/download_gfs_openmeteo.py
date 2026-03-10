"""
FalakTech Weather - GFS Forecast via Open-Meteo
Alternative to NOAA NOMADS (OpenDAP retired in 2025)
Author: Rosmainy @ FalakTech
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent.parent / 'src'))

import requests
import json
from datetime import datetime, timedelta
from config import LOCATION, GFS_CACHE_DIR

print("=" * 70)
print("📡 GFS FORECAST DOWNLOADER - Open-Meteo API")
print("=" * 70)

class GFSDownloader:
    """Download GFS forecast from Open-Meteo"""
    
    def __init__(self):
        self.lat = LOCATION['lat']
        self.lon = LOCATION['lon']
        self.location_name = LOCATION['name']
        self.cache_dir = GFS_CACHE_DIR
        
        # Open-Meteo API endpoint
        self.api_url = "https://api.open-meteo.com/v1/forecast"
        
        print(f"\n📍 Target: {self.location_name}")
        print(f"   Lat/Lon: {self.lat}°N, {self.lon}°E")
        print(f"🌐 API: Open-Meteo (GFS Model)")
    
    def download_forecast(self, days=7):
        """
        Download GFS forecast from Open-Meteo
        
        Args:
            days: Number of forecast days (max 16)
        
        Returns:
            dict: Forecast data
        """
        
        print(f"\n⏳ Downloading {days}-day GFS forecast...")
        print("-" * 70)
        
        # API parameters
        params = {
            'latitude': self.lat,
            'longitude': self.lon,
            'hourly': [
                'temperature_2m',
                'precipitation',
                'relative_humidity_2m',
                'wind_speed_10m',
                'surface_pressure',
                'cloud_cover'
            ],
            'daily': [
                'temperature_2m_max',
                'temperature_2m_min',
                'precipitation_sum',
                'precipitation_probability_max',
                'wind_speed_10m_max'
            ],
            'timezone': 'Asia/Singapore',
            'forecast_days': days
        }
        
        try:
            # Make API request
            print(f"📥 Requesting data from Open-Meteo...", end=' ', flush=True)
            
            response = requests.get(self.api_url, params=params, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            
            print("✅")
            
            # Parse data
            forecasts = self._parse_forecast(data)
            
            # Save to cache
            cache_file = self.cache_dir / 'latest_gfs_forecast.json'
            with open(cache_file, 'w') as f:
                json.dump(forecasts, f, indent=2)
            
            print(f"\n💾 Saved to: {cache_file}")
            
            return forecasts
            
        except requests.exceptions.RequestException as e:
            print(f"❌ ERROR: {e}")
            return None
        except Exception as e:
            print(f"❌ ERROR: {e}")
            return None
    
    def _parse_forecast(self, data):
        """Parse Open-Meteo response"""
        
        forecasts = {
            'location': self.location_name,
            'latitude': self.lat,
            'longitude': self.lon,
            'generated_at': datetime.now().isoformat(),
            'hourly': [],
            'daily': []
        }
        
        # Hourly data
        if 'hourly' in data:
            hourly = data['hourly']
            times = hourly.get('time', [])
            
            for i, time_str in enumerate(times):
                forecasts['hourly'].append({
                    'time': time_str,
                    'temp_c': hourly.get('temperature_2m', [None])[i],
                    'rain_mm': hourly.get('precipitation', [None])[i],
                    'humidity_pct': hourly.get('relative_humidity_2m', [None])[i],
                    'wind_kmh': hourly.get('wind_speed_10m', [None])[i],
                    'pressure_hpa': hourly.get('surface_pressure', [None])[i],
                    'cloud_pct': hourly.get('cloud_cover', [None])[i]
                })
        
        # Daily summary
        if 'daily' in data:
            daily = data['daily']
            times = daily.get('time', [])
            
            for i, date_str in enumerate(times):
                forecasts['daily'].append({
                    'date': date_str,
                    'temp_max_c': daily.get('temperature_2m_max', [None])[i],
                    'temp_min_c': daily.get('temperature_2m_min', [None])[i],
                    'rain_sum_mm': daily.get('precipitation_sum', [None])[i],
                    'rain_prob_pct': daily.get('precipitation_probability_max', [None])[i],
                    'wind_max_kmh': daily.get('wind_speed_10m_max', [None])[i]
                })
        
        return forecasts

def main():
    """Main execution"""
    downloader = GFSDownloader()
    forecasts = downloader.download_forecast(days=7)
    
    if not forecasts:
        print("\n❌ DOWNLOAD FAILED!")
        return None
    
    # Display summary
    print("\n" + "=" * 70)
    print("📊 FORECAST SUMMARY")
    print("=" * 70)
    
    # Today's forecast
    if forecasts['daily']:
        today = forecasts['daily'][0]
        print(f"\n📅 TODAY ({today['date']}):")
        print(f"   🌡️  Temp: {today['temp_min_c']:.1f}°C - {today['temp_max_c']:.1f}°C")
        print(f"   🌧️  Rain: {today['rain_sum_mm']:.1f} mm ({today['rain_prob_pct']:.0f}% prob)")
        print(f"   💨 Wind: {today['wind_max_kmh']:.1f} km/h")
    
    # 7-day outlook
    print(f"\n📅 7-DAY OUTLOOK:")
    print("-" * 70)
    print(f"{'Date':<12} {'Temp (°C)':<12} {'Rain (mm)':<12} {'Prob %':<10}")
    print("-" * 70)
    
    for day in forecasts['daily'][:7]:
        date = datetime.fromisoformat(day['date']).strftime('%a %d/%m')
        temp_range = f"{day['temp_min_c']:.0f}-{day['temp_max_c']:.0f}"
        rain = f"{day['rain_sum_mm']:.1f}"
        prob = f"{day['rain_prob_pct']:.0f}"
        
        print(f"{date:<12} {temp_range:<12} {rain:<12} {prob:<10}")
    
    print("=" * 70)
    
    # Hourly stats (next 24h)
    if forecasts['hourly']:
        next_24h = forecasts['hourly'][:24]
        total_rain = sum(h['rain_mm'] or 0 for h in next_24h)
        avg_temp = sum(h['temp_c'] or 0 for h in next_24h) / len(next_24h)
        
        print(f"\n🎯 NEXT 24 HOURS:")
        print(f"   🌧️  Total rain: {total_rain:.1f} mm")
        print(f"   🌡️  Avg temp: {avg_temp:.1f}°C")
        print(f"   📊 Data points: {len(next_24h)} hours")
    
    print("\n" + "=" * 70)
    print("✅ GFS FORECAST DOWNLOAD COMPLETE!")
    print("🚀 Next: Create visualization script")
    print("=" * 70)
    
    return forecasts

if __name__ == "__main__":
    forecasts = main()