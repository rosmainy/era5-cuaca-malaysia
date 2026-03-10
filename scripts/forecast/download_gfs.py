"""
FalakTech Weather - GFS Forecast Downloader
Download NOAA GFS forecast data for Ampang, Selangor
Author: Rosmainy @ FalakTech
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent.parent / 'src'))

import xarray as xr
import numpy as np
from datetime import datetime, timedelta
from config import LOCATION, GFS_CACHE_DIR

print("=" * 70)
print("📡 GFS FORECAST DOWNLOADER - FalakTech Weather")
print("=" * 70)

class GFSDownloader:
    """Download GFS forecast from NOAA NOMADS"""
    
    def __init__(self):
        self.lat = LOCATION['lat']
        self.lon = LOCATION['lon']
        self.location_name = LOCATION['name']
        self.cache_dir = GFS_CACHE_DIR
        
        print(f"\n📍 Target: {self.location_name}")
        print(f"   Lat/Lon: {self.lat}°N, {self.lon}°E")
    
    def get_latest_run(self):
        """Get latest GFS run time"""
        now = datetime.utcnow()
        run_hour = (now.hour // 6) * 6
        run_time = now.replace(hour=run_hour, minute=0, second=0, microsecond=0)
        
        # GFS delay: use previous run if < 4 hours
        if (now - run_time).total_seconds() < 14400:
            run_time -= timedelta(hours=6)
        
        return run_time
    
    def download_forecast(self, forecast_hours=[24, 48, 72]):
        """Download GFS forecast"""
        
        run_time = self.get_latest_run()
        date_str = run_time.strftime('%Y%m%d')
        run_str = run_time.strftime('%H')
        
        print(f"\n🌐 GFS Run: {date_str} {run_str}Z UTC")
        print(f"   ({(run_time + timedelta(hours=8)).strftime('%d/%m/%Y %H:%M')} MYT)")
        print(f"\n⏳ Downloading: {forecast_hours}")
        print("-" * 70)
        
        forecasts = {}
        
        for fhour in forecast_hours:
            try:
                print(f"\n📥 +{fhour}h...", end=' ', flush=True)
                
                # GFS OpenDAP URL
                base_url = f"https://nomads.ncep.noaa.gov/dods/gfs_0p25/gfs{date_str}/gfs_0p25_{run_str}z"
                
                # Open dataset
                ds = xr.open_dataset(base_url, engine='netcdf4')
                
                # Select region (Ampang ±0.5°)
                ds_subset = ds.sel(
                    lat=slice(self.lat + 0.5, self.lat - 0.5),
                    lon=slice(self.lon - 0.5, self.lon + 0.5),
                    time=fhour
                )
                
                # Extract variables
                variables = {}
                
                # Temperature
                if 'tmpsfc' in ds_subset:
                    temp_k = ds_subset['tmpsfc'].values
                    variables['temp_c'] = float(np.nanmean(temp_k) - 273.15)
                
                # Precipitation
                if 'apcpsfc' in ds_subset:
                    precip = ds_subset['apcpsfc'].values
                    variables['precip_mm'] = float(np.nanmean(precip) * 1000)
                
                # Wind
                if 'ugrd10m' in ds_subset and 'vgrd10m' in ds_subset:
                    u = ds_subset['ugrd10m'].values
                    v = ds_subset['vgrd10m'].values
                    wind = np.sqrt(u**2 + v**2)
                    variables['wind_kmh'] = float(np.nanmean(wind) * 3.6)
                
                # Pressure
                if 'pressfc' in ds_subset:
                    variables['pressure_hpa'] = float(np.nanmean(ds_subset['pressfc'].values) / 100)
                
                # Humidity
                if 'rh2m' in ds_subset:
                    variables['humidity_pct'] = float(np.nanmean(ds_subset['rh2m'].values))
                
                # Metadata
                valid_time = run_time + timedelta(hours=fhour)
                variables['valid_time_myt'] = (valid_time + timedelta(hours=8)).strftime('%d/%m/%Y %H:%M')
                variables['forecast_hour'] = fhour
                
                forecasts[f'f{fhour:03d}'] = variables
                
                print(f"✅")
                print(f"   Valid: {variables['valid_time_myt']}")
                print(f"   Rain: {variables.get('precip_mm', 0):.1f}mm, Temp: {variables.get('temp_c', 0):.1f}°C")
                
                ds.close()
                
            except Exception as e:
                print(f"❌")
                print(f"   Error: {str(e)[:50]}")
                forecasts[f'f{fhour:03d}'] = {'error': str(e)}
        
        print("\n" + "-" * 70)
        successful = sum(1 for v in forecasts.values() if 'error' not in v)
        print(f"✅ Success: {successful}/{len(forecast_hours)}")
        
        return forecasts, run_time

def main():
    """Main execution"""
    downloader = GFSDownloader()
    forecasts, run_time = downloader.download_forecast([24, 48, 72])
    
    # Display 24h forecast
    print("\n" + "=" * 70)
    print("🎯 24-HOUR FORECAST (Ampang)")
    print("=" * 70)
    
    if 'f024' in forecasts and 'error' not in forecasts['f024']:
        f = forecasts['f024']
        print(f"Valid: {f.get('valid_time_myt', 'N/A')}")
        print(f"🌧️  Rain: {f.get('precip_mm', 0):.1f} mm")
        print(f"🌡️  Temp: {f.get('temp_c', 0):.1f}°C")
        print(f"💨 Wind: {f.get('wind_kmh', 0):.1f} km/h")
    else:
        print("⚠️  Data not available")
    
    print("=" * 70)
    print("\n✅ DOWNLOAD COMPLETE!")
    print("🚀 Next: Visualization script")
    print("=" * 70)
    
    return forecasts

if __name__ == "__main__":
    forecasts = main()