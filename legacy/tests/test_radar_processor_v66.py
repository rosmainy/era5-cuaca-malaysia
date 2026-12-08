import pytest
import xarray as xr
import numpy as np
from pathlib import Path
from src.processing.radar_processor import RadarProcessor
from src.processing.geojson_handler import GeoJSONHandler

def test_dynamic_dispatcher_ensemble_and_time_sum():
    """Test ensemble (mean) and time (sum) aggregation."""
    handler = GeoJSONHandler()
    processor = RadarProcessor(handler)

    # Dimensions: number (ensemble), time, latitude, longitude
    # Shape: 2 members, 3 hours, 2x2 grid
    # Each value = 0.001m (1mm)
    data = np.ones((2, 3, 2, 2)) * 0.001
    
    ds = xr.Dataset(
        data_vars={"tp": (("number", "time", "latitude", "longitude"), data)},
        coords={
            "number": [0, 1],
            "time": [0, 1, 2],
            "latitude": [3.1, 3.2],
            "longitude": [101.6, 101.7]
        }
    )
    # tp attributes: cell_methods = "time: sum"
    ds.tp.attrs['cell_methods'] = "time: sum"

    # Execution
    # 1. Ensemble mean: (1mm + 1mm) / 2 = 1mm
    # 2. Time sum: 1mm + 1mm + 1mm = 3mm
    result = processor.aggregate_by_state(ds)
    
    for state, val in result.items():
        assert val == 3.0, f"Expected 3.0mm for {state}, got {val}"

def test_dynamic_dispatcher_time_mean():
    """Test time aggregation using mean if cell_methods specifies it."""
    handler = GeoJSONHandler()
    processor = RadarProcessor(handler)

    # Dimensions: time, latitude, longitude
    # Shape: 3 hours, 2x2 grid
    # Each value = 0.001m (1mm)
    data = np.ones((3, 2, 2)) * 0.001
    
    ds = xr.Dataset(
        data_vars={"tp": (("time", "latitude", "longitude"), data)},
        coords={
            "time": [0, 1, 2],
            "latitude": [3.1, 3.2],
            "longitude": [101.6, 101.7]
        }
    )
    # tp attributes: cell_methods = "time: mean"
    ds.tp.attrs['cell_methods'] = "time: mean"

    # Execution
    # 1. Time mean: (1mm + 1mm + 1mm) / 3 = 1mm
    result = processor.aggregate_by_state(ds)
    
    for state, val in result.items():
        # Current implementation hardcodes sum for non-ensemble dims.
        # This test should FAIL until refactored.
        assert val == 1.0, f"Expected 1.0mm (mean) for {state}, got {val}"

def test_metadata_traceability():
    """Test that metadata includes aggregation_strategy and audit_payload is generated."""
    handler = GeoJSONHandler()
    processor = RadarProcessor(handler)
    
    # Correct shape: (time, lat, lon) -> (1, 2, 2)
    data = np.ones((1, 2, 2)) * 0.001
    ds = xr.Dataset(
        data_vars={"tp": (("time", "latitude", "longitude"), data)},
        coords={"time": [0], "latitude": [3.1, 3.2], "longitude": [101.6, 101.7]}
    )
    ds.tp.attrs['cell_methods'] = "time: sum"
    
    # Ensure reports directory exists
    Path("reports").mkdir(parents=True, exist_ok=True)
    audit_file = Path("reports/audit_payload.json")
    if audit_file.exists():
        audit_file.unlink()

    # We need a real file path for get_radar_data, but we can mock load_era5_data
    import unittest.mock as mock
    with mock.patch.object(RadarProcessor, 'load_era5_data', return_value=ds):
        result = processor.get_radar_data(Path("mock.nc"))
        
        for state, info in result.items():
            metadata = info.get("metadata", {})
            assert "aggregation_strategy" in metadata
            assert "time:sum" in metadata["aggregation_strategy"]
            
        # Verify audit payload file creation
        assert audit_file.exists(), "audit_payload.json was not created"

if __name__ == "__main__":
    # Manually run tests if needed
    try:
        test_dynamic_dispatcher_ensemble_and_time_sum()
        print("Test Sum: PASSED")
    except Exception as e:
        print(f"Test Sum: FAILED - {e}")

    try:
        test_dynamic_dispatcher_time_mean()
        print("Test Mean: PASSED")
    except Exception as e:
        print(f"Test Mean: FAILED - {e}")
