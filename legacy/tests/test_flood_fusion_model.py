import pytest
from src.models.flood_fusion_model import FloodFusionModel

def test_flood_fusion_low_risk():
    """Test low risk scenario with minimal rain and no evidence."""
    model = FloodFusionModel()
    era5 = {"state_name": "Perlis", "precip_mm": 5.0}
    
    result = model.analyze_risk(era5)
    assert result.risk_level == "LOW"
    assert result.confidence_score == 0.5

def test_flood_fusion_moderate_risk_rain_only():
    """Test moderate risk with extreme rain but no other evidence."""
    model = FloodFusionModel()
    era5 = {"state_name": "Selangor", "precip_mm": 120.0}
    
    result = model.analyze_risk(era5)
    assert result.risk_level == "MODERATE"
    assert "Extreme Rainfall Detected" in result.evidence[0]

def test_flood_fusion_critical_risk_rain_and_sar():
    """Test critical risk with both rain and SAR detection."""
    model = FloodFusionModel()
    era5 = {"state_name": "Pahang", "precip_mm": 150.0}
    sar = {"flood_ratio": 0.15}
    
    result = model.analyze_risk(era5, sar_data=sar)
    assert result.risk_level == "CRITICAL"
    assert any("SAR Flood Detection Confirmed" in e for e in result.evidence)
    assert result.confidence_score == 0.9

def test_flood_fusion_osint_override_urban():
    """Test OSINT override for urban areas where SAR might be missing (Lesson #256)."""
    model = FloodFusionModel()
    # Scenario: High rain in Selangor, but SAR failed (0.02)
    era5 = {"state_name": "Selangor", "precip_mm": 110.0}
    sar = {"flood_ratio": 0.02}
    osint = {"signal": 1, "confidence": 0.95}
    
    result = model.analyze_risk(era5, sar_data=sar, osint_data=osint)
    # Risk should be elevated to HIGH because of OSINT override
    assert result.risk_level == "HIGH"
    assert any("OSINT Override" in e for e in result.evidence)
    assert result.confidence_score == 0.95

def test_flood_fusion_full_confirmation():
    """Test critical risk when all three sensors confirm the event."""
    model = FloodFusionModel()
    era5 = {"state_name": "Kelantan", "precip_mm": 250.0}
    sar = {"flood_ratio": 0.25}
    osint = {"signal": 1, "confidence": 0.9}
    
    result = model.analyze_risk(era5, sar, osint)
    assert result.risk_level == "CRITICAL"
    assert result.confidence_score == 0.98
    assert len(result.evidence) >= 3

def test_batch_processing():
    """Test batch processing for multiple states."""
    model = FloodFusionModel()
    radar_results = {
        "Selangor": {"state_name": "Selangor", "precip_mm": 150.0},
        "Johor": {"state_name": "Johor", "precip_mm": 10.0}
    }
    sar_batch = {"Selangor": {"flood_ratio": 0.2}}
    osint_batch = {"Johor": {"signal": 0}}
    
    results = model.batch_process(radar_results, sar_batch, osint_batch)
    assert results["Selangor"]["risk_level"] == "CRITICAL"
    assert results["Johor"]["risk_level"] == "LOW"
