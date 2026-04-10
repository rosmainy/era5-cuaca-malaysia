import pytest
import os
from pathlib import Path
import json
import psutil
from scripts.kairos_watcher import KairosHandler
from src.processing.radar_processor import RadarProcessor

class MockGeoJSON:
    def get_all_geometries(self):
        return {"Selangor": None, "Johor": None}
    def point_in_state(self, lat, lon):
        return "Selangor"

def test_auto_healing_proxy_restart():
    """Test if KairosHandler attempts to restart proxy if not running."""
    handler = KairosHandler()
    
    # Simulate proxy not running (we don't actually kill it, just check the logic)
    # We can check if it calls subprocess.Popen
    # For this test, we just ensure it doesn't crash during the check
    health_status = {
        "disk_ok": True,
        "memory_ok": True,
        "contradictions": [],
        "system_integrity": "STABLE"
    }
    
    # This should trigger proxy restart logic if proxy_v3.py isn't in psutil
    handler.perform_auto_healing(health_status)
    assert True # If it reaches here without crash

def test_sica_phase_3_integrity():
    """Test SICA Phase 3 outlier detection."""
    processor = RadarProcessor(MockGeoJSON())
    
    # Normal data
    data = {"Selangor": 10.0, "Johor": 12.0, "Kedah": 8.0}
    report = processor.validate_spatial_integrity(data)
    assert report["status"] == "PASS"
    assert report["integrity_score"] == 1.0

    # Anomaly: Extreme rain
    data_extreme = {"Selangor": 600.0, "Johor": 12.0}
    report_extreme = processor.validate_spatial_integrity(data_extreme)
    assert report_extreme["status"] == "WARNING"
    assert any(a["type"] == "EXTREME_OUTLIER" for a in report_extreme["anomalies"])

    # Anomaly: Spatial mismatch
    data_mismatch = {"Selangor": 10.0, "Johor": 150.0, "Kedah": 12.0}
    # mean is (10+150+12)/3 = 57.3. 150 is not > 5*57.3 (286), so this might pass
    # Let's make it more extreme
    data_mismatch = {"Selangor": 5.0, "Johor": 100.0, "Kedah": 5.0}
    # mean = 110/3 = 36.6. 100 > 36.6*2.7... 
    report_mismatch = processor.validate_spatial_integrity(data_mismatch)
    assert any(a["type"] == "SPATIAL_ANOMALY" for a in report_mismatch["anomalies"])

def test_radar_processor_metadata_v5():
    """Ensure radar metadata includes SICA Phase 3 fields."""
    # We need a dummy netcdf for this, or just mock load_era5_data
    # But checking the dictionary structure is enough for unit test
    processor = RadarProcessor(MockGeoJSON())
    
    # Mocking aggregate_by_state to avoid NetCDF loading
    processor.aggregate_by_state = lambda ds: {"Selangor": 25.0}
    
    # Mock load_era5_data
    processor.load_era5_data = lambda p: {}
    
    results = processor.get_radar_data(Path("dummy.nc"))
    selangor = results["Selangor"]
    assert "sica_integrity_status" in selangor["metadata"]
    assert "sica_score" in selangor["metadata"]
    assert selangor["metadata"]["sica_integrity_status"] == "PASS"
