import pytest
import xarray as xr
import numpy as np
import json
from pathlib import Path
from src.processing.radar_processor import RadarProcessor
from src.processing.geojson_handler import GeoJSONHandler

def test_ensemble_mean_then_time_sum():
    """
    SICA Level 3: Ensemble-First Logic.
    Verify that 'number' (ensemble) is averaged BEFORE 'time' is summed.
    """
    handler = GeoJSONHandler()
    processor = RadarProcessor(handler)

    # Dimensions: number (2), time (3), lat (1), lon (1)
    # Ensemble 0: [1, 1, 1] meters -> sum = 3m
    # Ensemble 1: [3, 3, 3] meters -> sum = 9m
    # If mean first: mean([1, 3]) = 2m. Then sum(2, 2, 2) = 6m = 6000mm.
    # If sum first: sum([3, 9]) = 12m = 12000mm (WRONG).
    
    tp_data = np.array([
        [[[1.0]], [[1.0]], [[1.0]]],
        [[[3.0]], [[3.0]], [[3.0]]]
    ]) # Shape: (number, time, lat, lon)
    
    ds = xr.Dataset(
        data_vars={"tp": (("number", "time", "latitude", "longitude"), tp_data)},
        coords={"number": [0, 1], "time": [0, 1, 2], "latitude": [3.1], "longitude": [101.6]}
    )
    
    result = processor.aggregate_by_state(ds)
    # Expected: 6000.0 mm
    assert result["Selangor"] == 6000.0
    assert "ensemble:mean -> time:sum" in processor.aggregation_strategy

def test_dynamic_dispatch_via_cell_methods():
    """
    Verify that _detect_aggregation_method reads cell_methods from NetCDF.
    """
    handler = GeoJSONHandler()
    processor = RadarProcessor(handler)
    
    # Create DataArray with custom cell_methods
    data = np.random.rand(5)
    da = xr.DataArray(data, dims="time", name="tp", attrs={"cell_methods": "time: mean"})
    
    method = processor._detect_aggregation_method(da, "time")
    assert method == "mean"
    
    # Change to sum
    da.attrs["cell_methods"] = "time: sum"
    method_sum = processor._detect_aggregation_method(da, "time")
    assert method_sum == "sum"

def test_export_audit_payload_creation(tmp_path):
    """
    Verify that export_audit_payload creates a valid JSON file.
    """
    handler = GeoJSONHandler()
    processor = RadarProcessor(handler)
    processor.aggregation_strategy = "test_strategy"
    
    state_data = {
        "Selangor": {"precip_mm": 50.0, "intensity": "Heavy", "color": "#FF0000"}
    }
    
    audit_file = tmp_path / "audit.json"
    processor.export_audit_payload(state_data, output_path=audit_file)
    
    assert audit_file.exists()
    with open(audit_file, 'r') as f:
        data = json.load(f)
        
    assert data["summary"]["max"] == 50.0
    assert data["aggregation_strategy"] == "test_strategy"
    assert "Selangor" in data["state_data"]

def test_sica_traceability_in_metadata():
    """
    Verify that aggregation_strategy is included in the final result metadata.
    """
    handler = GeoJSONHandler()
    processor = RadarProcessor(handler)
    
    # Simple 2D data (no reduction)
    tp_data = np.array([[0.001]])
    ds = xr.Dataset(
        data_vars={"tp": (("latitude", "longitude"), tp_data)},
        coords={"latitude": [3.1], "longitude": [101.6]}
    )
    
    # We need to mock a file path for get_radar_data
    with patch('src.processing.radar_processor.RadarProcessor.load_era5_data', return_value=ds):
        result = processor.get_radar_data(Path("test.nc"))
        
    metadata = result["Selangor"]["metadata"]
    assert "aggregation_strategy" in metadata
    assert metadata["aggregation_strategy"] == "direct"

from unittest.mock import patch
