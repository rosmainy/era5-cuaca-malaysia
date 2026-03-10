"""
FalakTech Weather - Hybrid Prediction Model
Combines GFS forecast + Climatology + ERA5 + Climate indices
Author: Rosmainy @ FalakTech
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent.parent / 'src'))

import json
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from config import (
    LOCATION,
    CLIMATOLOGY_PARQUET,
    ERA5_HOURLY_PARQUET,
    GFS_CACHE_DIR
)

print("=" * 70)
print("🔮 HYBRID PREDICTION MODEL - FalakTech Weather")
print("=" * 70)

class HybridPredictor:
    """Bayesian hybrid weather prediction"""
    
    def __init__(self):
        self.location = LOCATION['name']
        self.lat = LOCATION['lat']
        self.lon = LOCATION['lon']
        
        print(f"\n📍 Location: {self.location}")
        print(f"   Coordinates: {self.lat}°N, {self.lon}°E")
        
        # Load data sources
        self._load_data()
    
    def _load_data(self):
        """Load all data sources"""
        print("\n📊 Loading data sources...")
        print("-" * 70)
        
        # 1. GFS Forecast
        gfs_file = GFS_CACHE_DIR / 'latest_gfs_forecast.json'
        if gfs_file.exists():
            with open(gfs_file, 'r') as f:
                self.gfs_data = json.load(f)
            print("✅ GFS Forecast loaded")
        else:
            print("❌ GFS Forecast missing - run download script first!")
            self.gfs_data = None
        
        # 2. Climatology (47 years)
        try:
            self.climatology = pd.read_parquet(CLIMATOLOGY_PARQUET)
            print(f"✅ Climatology loaded ({len(self.climatology)} years)")
        except Exception as e:
            print(f"⚠️  Climatology error: {e}")
            self.climatology = None
        
        # 3. ERA5 Recent (last 30 days)
        try:
            df_era5 = pd.read_parquet(ERA5_HOURLY_PARQUET)
            cutoff = datetime.now() - timedelta(days=30)
            self.era5_recent = df_era5[df_era5.index >= cutoff]
            print(f"✅ ERA5 Recent loaded ({len(self.era5_recent)} hours)")
        except Exception as e:
            print(f"⚠️  ERA5 error: {e}")
            self.era5_recent = None
        
        print("-" * 70)
    
    def predict_24h(self):
        """Generate 24-hour hybrid prediction"""
        
        print("\n🔮 Generating 24h prediction...")
        print("-" * 70)
        
        components = {}
        
        # Component 1: GFS Forecast (30% weight)
        if self.gfs_data and self.gfs_data.get('daily'):
            gfs_24h = self.gfs_data['daily'][0]
            gfs_rain = gfs_24h.get('rain_sum_mm', 0)
            gfs_temp_max = gfs_24h.get('temp_max_c', 32)
            gfs_temp_min = gfs_24h.get('temp_min_c', 24)
            gfs_temp = (gfs_temp_max + gfs_temp_min) / 2
            gfs_prob = gfs_24h.get('rain_prob_pct', 50)
            
            components['gfs'] = {
                'rain_mm': gfs_rain,
                'temp_c': gfs_temp,
                'temp_max_c': gfs_temp_max,
                'temp_min_c': gfs_temp_min,
                'rain_prob_pct': gfs_prob,
                'weight': 0.30
            }
            print(f"✅ GFS: {gfs_rain:.1f}mm, {gfs_temp:.1f}°C, {gfs_prob}% prob (30%)")
        else:
            print("⚠️  GFS data unavailable")
        
        # Component 2: Climatology (35% weight)
        if self.climatology is not None and len(self.climatology) > 0:
            # Calculate climatological mean
            clim_mean = self.climatology['rain_mm'].mean()
            clim_std = self.climatology['rain_mm'].std()
            clim_median = self.climatology['rain_mm'].median()
            
            components['climatology'] = {
                'rain_mm': clim_mean,
                'median': clim_median,
                'std': clim_std,
                'weight': 0.35
            }
            print(f"✅ Climatology: {clim_mean:.1f}mm (mean), {clim_median:.1f}mm (median) (35%)")
        else:
            print("⚠️  Climatology unavailable")
        
        # Component 3: ERA5 Recent Trend (25% weight)
        if self.era5_recent is not None and len(self.era5_recent) > 0:
            # Daily sum for last 30 days
            recent_daily = self.era5_recent.resample('D')['rain_mm'].sum()
            era5_mean = recent_daily.mean()
            era5_trend = recent_daily[-7:].mean()  # Last week average
            
            components['era5_recent'] = {
                'rain_mm': era5_mean,
                'last_week_mean': era5_trend,
                'weight': 0.25
            }
            print(f"✅ ERA5 Recent: {era5_mean:.1f}mm (30-day avg), {era5_trend:.1f}mm (7-day) (25%)")
        else:
            print("⚠️  ERA5 recent unavailable")
        
        # Component 4: MJO Factor (climate oscillation)
        # For now, use neutral (can integrate BOM scraping later)
        current_month = datetime.now().month
        
        # Simple MJO proxy based on month (to be replaced with real-time data)
        # Phases 4-5 typically wet for Malaysia (November-March peak)
        if current_month in [11, 12, 1, 2, 3]:
            mjo_boost = 1.15  # Likely active phase
            mjo_status = "Likely Active (NE Monsoon)"
        elif current_month in [6, 7, 8]:
            mjo_boost = 0.90  # Likely inactive
            mjo_status = "Likely Inactive (SW Monsoon dry)"
        else:
            mjo_boost = 1.00  # Neutral
            mjo_status = "Neutral (Inter-monsoon)"
        
        components['mjo'] = {
            'boost': mjo_boost,
            'status': mjo_status
        }
        print(f"✅ MJO Proxy: {mjo_status}, Boost {mjo_boost:.2f}x")
        
        # Component 5: Monsoon Factor (seasonal)
        if current_month in [11, 12, 1, 2]:  # NE Monsoon
            monsoon_factor = 1.25
            season = "NE Monsoon (Peak wet)"
        elif current_month in [3, 4]:  # Inter-monsoon 1
            monsoon_factor = 1.10
            season = "Inter-monsoon 1"
        elif current_month in [5, 6, 7, 8, 9]:  # SW Monsoon
            monsoon_factor = 0.95
            season = "SW Monsoon (Drier)"
        else:  # Inter-monsoon 2
            monsoon_factor = 1.15
            season = "Inter-monsoon 2"
        
        components['monsoon'] = {
            'factor': monsoon_factor,
            'season': season
        }
        print(f"✅ Monsoon: {season}, Factor {monsoon_factor:.2f}x")
        
        # Component 6: Location Factor (Ampang-specific)
        # Ampang is hilly, east-facing (more orographic rain)
        location_factor = 1.05  # 5% boost for topography
        components['location'] = {
            'factor': location_factor,
            'reason': 'Orographic enhancement (hilly terrain)'
        }
        print(f"✅ Location: {location_factor:.2f}x (orographic)")
        
        print("-" * 70)
        
        # ═══════════════════════════════════════════════════════════
        # HYBRID CALCULATION
        # ═══════════════════════════════════════════════════════════
        
        weighted_rain = 0
        total_weight = 0
        
        # Weighted average of model sources
        for key in ['gfs', 'climatology', 'era5_recent']:
            if key in components and 'rain_mm' in components[key]:
                weighted_rain += components[key]['rain_mm'] * components[key]['weight']
                total_weight += components[key]['weight']
        
        # Base prediction
        if total_weight > 0:
            base_rain = weighted_rain / total_weight
        else:
            base_rain = 5.0  # Fallback if no data
        
        # Apply climate modifiers
        final_rain = base_rain * mjo_boost * monsoon_factor * location_factor
        
        # Cap at physical limits
        final_rain = max(0, min(final_rain, 150.0))  # 0-150mm range
        
        # Round to 1 decimal
        final_rain = round(final_rain, 1)
        
        # ═══════════════════════════════════════════════════════════
        # CONFIDENCE CALCULATION
        # ═══════════════════════════════════════════════════════════
        
        # Calculate confidence based on agreement between sources
        confidence = 60  # Base confidence
        
        if 'gfs' in components and 'climatology' in components:
            gfs_rain = components['gfs']['rain_mm']
            clim_rain = components['climatology']['rain_mm']
            
            # Check agreement (within 50%)
            if clim_rain > 0:
                agreement = 1 - abs(gfs_rain - clim_rain) / max(clim_rain, gfs_rain, 1)
                confidence = int(50 + (agreement * 45))  # 50-95% range
            
            # Boost confidence if ERA5 also agrees
            if 'era5_recent' in components:
                era5_rain = components['era5_recent']['rain_mm']
                era5_agreement = 1 - abs(final_rain - era5_rain) / max(final_rain, era5_rain, 1)
                confidence = int(confidence + (era5_agreement * 10))
        
        confidence = max(50, min(95, confidence))  # Cap 50-95%
        
        # ═══════════════════════════════════════════════════════════
        # BUILD PREDICTION OBJECT
        # ═══════════════════════════════════════════════════════════
        
        prediction = {
            'location': self.location,
            'latitude': self.lat,
            'longitude': self.lon,
            'generated_at': datetime.now().isoformat(),
            'forecast_date': (datetime.now() + timedelta(days=1)).date().isoformat(),
            
            # MAIN PREDICTION
            'predicted_rainfall_24h': final_rain,
            'confidence': confidence,
            'rain_probability': components.get('gfs', {}).get('rain_prob_pct', 50),
            
            # TEMPERATURE
            'temp_max_c': components.get('gfs', {}).get('temp_max_c', 33),
            'temp_min_c': components.get('gfs', {}).get('temp_min_c', 24),
            'temp_avg_c': components.get('gfs', {}).get('temp_c', 28),
            
            # BREAKDOWN
            'components': {
                'gfs_rain_mm': components.get('gfs', {}).get('rain_mm', 0),
                'gfs_weight': components.get('gfs', {}).get('weight', 0),
                
                'climatology_mean_mm': components.get('climatology', {}).get('rain_mm', 0),
                'climatology_weight': components.get('climatology', {}).get('weight', 0),
                
                'era5_recent_mean_mm': components.get('era5_recent', {}).get('rain_mm', 0),
                'era5_weight': components.get('era5_recent', {}).get('weight', 0),
                
                'base_rain_mm': round(base_rain, 1),
                
                'mjo_boost': mjo_boost,
                'mjo_status': mjo_status,
                
                'monsoon_factor': monsoon_factor,
                'monsoon_season': season,
                
                'location_factor': location_factor,
                'location_reason': components['location']['reason']
            },
            
            # METADATA
            'method': 'Bayesian Hybrid (Multi-source weighted ensemble)',
            'data_sources': list(components.keys()),
            'version': '1.0',
            'developer': 'Rosmainy @ FalakTech'
        }
        
        return prediction

def main():
    """Main execution"""
    
    predictor = HybridPredictor()
    prediction = predictor.predict_24h()
    
    # Display results
    print("\n" + "=" * 70)
    print("🎯 24-HOUR HYBRID PREDICTION SUMMARY")
    print("=" * 70)
    
    print(f"\n📍 Location: {prediction['location']}")
    print(f"📅 Forecast for: {prediction['forecast_date']}")
    print(f"⏰ Generated: {datetime.fromisoformat(prediction['generated_at']).strftime('%d/%m/%Y %H:%M MYT')}")
    
    print(f"\n{'='*70}")
    print(f"🌧️  RAINFALL PREDICTION: {prediction['predicted_rainfall_24h']:.1f} mm")
    print(f"📊 Confidence Level: {prediction['confidence']:.0f}%")
    print(f"🎲 Rain Probability: {prediction['rain_probability']:.0f}%")
    print(f"{'='*70}")
    
    print(f"\n🌡️  TEMPERATURE FORECAST:")
    print(f"   Maximum: {prediction['temp_max_c']:.1f}°C")
    print(f"   Minimum: {prediction['temp_min_c']:.1f}°C")
    print(f"   Average: {prediction['temp_avg_c']:.1f}°C")
    
    print(f"\n📊 PREDICTION BREAKDOWN:")
    comp = prediction['components']
    print(f"   Base calculation:")
    print(f"   • GFS Model:      {comp['gfs_rain_mm']:.1f} mm × {comp['gfs_weight']:.0%} = {comp['gfs_rain_mm']*comp['gfs_weight']:.1f} mm")
    print(f"   • Climatology:    {comp['climatology_mean_mm']:.1f} mm × {comp['climatology_weight']:.0%} = {comp['climatology_mean_mm']*comp['climatology_weight']:.1f} mm")
    print(f"   • ERA5 Recent:    {comp['era5_recent_mean_mm']:.1f} mm × {comp['era5_weight']:.0%} = {comp['era5_recent_mean_mm']*comp['era5_weight']:.1f} mm")
    print(f"   → Base Rainfall:  {comp['base_rain_mm']:.1f} mm")
    
    print(f"\n   Climate adjustments:")
    print(f"   • MJO Factor:     ×{comp['mjo_boost']:.2f} ({comp['mjo_status']})")
    print(f"   • Monsoon:        ×{comp['monsoon_factor']:.2f} ({comp['monsoon_season']})")
    print(f"   • Location:       ×{comp['location_factor']:.2f} ({comp['location_reason']})")
    
    total_factor = comp['mjo_boost'] * comp['monsoon_factor'] * comp['location_factor']
    print(f"   → Combined Factor: ×{total_factor:.2f}")
    print(f"\n   🎯 FINAL: {comp['base_rain_mm']:.1f} mm × {total_factor:.2f} = {prediction['predicted_rainfall_24h']:.1f} mm")
    
    print(f"\n🔬 METHOD: {prediction['method']}")
    print(f"📦 Data Sources: {', '.join(prediction['data_sources'])}")
    print(f"👨‍💻 Developer: {prediction['developer']}")
    
    print("\n" + "=" * 70)
    
    # Interpretation
    rain = prediction['predicted_rainfall_24h']
    if rain < 1:
        category = "CERAH (Mostly dry)"
        icon = "☀️"
    elif rain < 5:
        category = "RENYAI (Light drizzle)"
        icon = "🌦️"
    elif rain < 20:
        category = "SEDERHANA (Moderate rain)"
        icon = "🌧️"
    elif rain < 50:
        category = "LEBAT (Heavy rain)"
        icon = "⛈️"
    else:
        category = "SANGAT LEBAT (Very heavy rain)"
        icon = "🌩️"
    
    print(f"{icon} CATEGORY: {category}")
    print("=" * 70)
    
    print("\n✅ HYBRID PREDICTION COMPLETE!")
    
    # Save to file
    output_file = GFS_CACHE_DIR / 'hybrid_prediction.json'
    with open(output_file, 'w') as f:
        json.dump(prediction, f, indent=2)
    
    print(f"\n💾 Saved to: {output_file}")
    print("\n🚀 Next: Create visualization (Plotly charts + Folium map)")
    print("=" * 70)
    
    return prediction

if __name__ == "__main__":
    prediction = main()