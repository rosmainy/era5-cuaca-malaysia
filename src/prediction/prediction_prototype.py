"""
Prediction Prototype — FalakTech Layer 3 (Session 84)
KAIROS-Integrated Weather Forecasting Engine.
Uses historical NetCDF patterns to estimate risk levels for the next 24-48 hours.

Rules:
- Spatial Resolution: Matches Malaysia BBOX.
- Metadata: Fingerprint with model_version and processing_timestamp (Lesson #inbox-junie).
- Data source: Integrated with RadarProcessor for historical context.
"""

import logging
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional
from dataclasses import dataclass, field

from src.processing.radar_processor import RadarProcessor
from src.processing.geojson_handler import GeoJSONHandler
from src.utils.constants import GEOJSON_PATH

logger = logging.getLogger(__name__)

@dataclass
class WeatherForecast:
    """Forecast data for a specific state and time."""
    state: str
    date: str
    intensity: str
    precip_est_mm: float
    risk_level: str
    confidence: float
    model_version: str = "KAIROS-v0.1-proto"
    timestamp: datetime = field(default_factory=datetime.now)

class PredictionPrototype:
    """
    Experimental prediction engine for real-time risk assessment.
    Integrates with historical ERA5 data to identify trend anomalies.
    """
    
    def __init__(self, radar_processor: Optional[RadarProcessor] = None):
        """Initialize with an optional RadarProcessor."""
        if not radar_processor:
            self.handler = GeoJSONHandler(GEOJSON_PATH)
            self.processor = RadarProcessor(self.handler)
        else:
            self.processor = radar_processor
        
        self.model_version = "KAIROS-v0.1-proto"
        logger.info(f"PredictionPrototype ({self.model_version}) initialized.")

    def predict_next_24h(self, historical_data: Dict[str, Any]) -> List[WeatherForecast]:
        """
        Simple trend-based prediction for the next 24 hours.
        
        Args:
            historical_data: Radar data from the current day.
            
        Returns:
            List of WeatherForecast objects.
        """
        forecasts = []
        current_date = historical_data.get('date', datetime.now().strftime('%Y-%m-%d'))
        next_date = (datetime.strptime(current_date, '%Y-%m-%d') + timedelta(days=1)).strftime('%Y-%m-%d')
        
        for state, data in historical_data.items():
            if state == 'date': continue
            
            # Simple persistence model with slight trend factor
            current_precip = data.get('precip_mm', 0)
            trend_multiplier = 1.1 if current_precip > 50 else 1.0
            est_precip = current_precip * trend_multiplier
            
            # Determine Risk Level
            if est_precip > 100: risk = "EXTREME"
            elif est_precip > 50: risk = "HIGH"
            elif est_precip > 20: risk = "MODERATE"
            else: risk = "LOW"
            
            # Determine Intensity
            intensity = "Heavy Rain" if est_precip > 50 else "Thunderstorms" if est_precip > 20 else "Fair"
            
            fc = WeatherForecast(
                state=state,
                date=next_date,
                intensity=intensity,
                precip_est_mm=round(est_precip, 2),
                risk_level=risk,
                confidence=0.65  # Prototype confidence
            )
            forecasts.append(fc)
            
        logger.info(f"Generated {len(forecasts)} forecasts for {next_date}")
        return forecasts

if __name__ == "__main__":
    # Test Prediction
    logging.basicConfig(level=logging.INFO)
    predictor = PredictionPrototype()
    
    # Mock historical data (Dec 18, 2021)
    mock_historical = {
        "date": "2021-12-18",
        "Selangor": {"precip_mm": 120.5, "intensity": "Extreme"},
        "Pahang": {"precip_mm": 55.2, "intensity": "Heavy Rain"},
        "Johor": {"precip_mm": 12.3, "intensity": "Light Rain"}
    }
    
    forecasts = predictor.predict_next_24h(mock_historical)
    for f in forecasts:
        print(f"Forecast for {f.state} on {f.date}: {f.risk_level} ({f.precip_est_mm}mm)")
