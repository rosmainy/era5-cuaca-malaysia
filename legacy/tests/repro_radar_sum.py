import xarray as xr
import numpy as np
import logging
from src.processing.radar_processor import RadarProcessor
from src.processing.geojson_handler import GeoJSONHandler

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_repro_radar_ensemble_bug():
    """
    BUG REPRODUCER: RadarProcessor should handle ensemble dimension correctly.
    Scenario: 
    - 24 hourly steps
    - 10 ensemble members
    - Each member has 2mm rain per hour
    
    EXPECTED BEHAVIOR:
    - Mean of ensemble members = 2mm/hour
    - Sum of 24 hours = 48mm
    
    BUGGY BEHAVIOR (current):
    - Sum of ALL (24 hours * 10 members) = 480mm (10x error!)
    """
    handler = GeoJSONHandler()
    processor = RadarProcessor(handler)

    # 1. Create a dummy dataset with ensemble (number) and time dimensions
    lats = [3.1, 3.2]
    lons = [101.6, 101.7]
    times = np.arange(24)
    members = np.arange(10) # 10 ensemble members
    
    # 2mm of rain per hour (0.002 meters in ERA5 'tp')
    # Shape: (number=10, time=24, latitude=2, longitude=2)
    tp_data = np.full((10, 24, 2, 2), 0.002)

    ds = xr.Dataset(
        data_vars={"tp": (("number", "time", "latitude", "longitude"), tp_data)},
        coords={"number": members, "time": times, "latitude": lats, "longitude": lons}
    )

    print("\n--- Testing RadarProcessor Ensemble Aggregation ---")
    print(f"Input: 10 members, 24 steps each, 2mm rain each.")
    
    # Process data
    result = processor.aggregate_by_state(ds)
    
    # Check any state result
    if not result:
        print("RESULT: FAIL - No state results found (check geojson/coords).")
        return False
        
    sample_state = list(result.keys())[0]
    precip_val = result[sample_state]
    
    print(f"Sample State: {sample_state}")
    print(f"Reported Precipitation: {precip_val:.2f} mm")
    
    expected_val = 2.0 * 24 # 48.0 mm
    buggy_val = 2.0 * 24 * 10 # 480.0 mm
    
    if abs(precip_val - buggy_val) < 1.0:
        print(f"RESULT: BUG DETECTED! Logic summed ensemble members. Got {precip_val}mm, expected ~{expected_val}mm.")
        return False
    elif abs(precip_val - expected_val) < 1.0:
        print("RESULT: SUCCESS! Logic handled ensemble members correctly.")
        return True
    else:
        print(f"RESULT: UNEXPECTED VALUE {precip_val}mm (Expected ~{expected_val}mm)")
        return False

if __name__ == "__main__":
    success = test_repro_radar_ensemble_bug()
    # Exit with code 1 if bug detected (so we can see it fails)
    import sys
    sys.exit(0 if success else 1)
