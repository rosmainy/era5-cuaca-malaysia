"""
Tests for Session 84: Real-time Prediction & Notification Layer.
"""

import pytest
from pathlib import Path
from src.notification.notification_orchestrator import NotificationOrchestrator, NotificationChannel
from src.prediction.prediction_prototype import PredictionPrototype
from src.utils.message_schema import AgentMessage

class MockChannel(NotificationChannel):
    def __init__(self, name):
        super().__init__(name)
        self.sent_messages = []
    
    def send(self, message, subject="FalakTech Alert"):
        self.sent_messages.append({"message": message, "subject": subject})
        return True

def test_notification_orchestrator():
    mock_channel = MockChannel("Mock")
    orchestrator = NotificationOrchestrator(channels=[mock_channel])
    
    # Test dispatch_report
    results = orchestrator.dispatch_report("reports/daily/weather_summary_2021-12-19.md", ["Selangor"])
    
    assert results["Mock"] is True
    assert len(mock_channel.sent_messages) == 1
    assert "HIGH RISK ALERT" in mock_channel.sent_messages[0]["subject"]
    assert "Selangor" in mock_channel.sent_messages[0]["message"]

def test_prediction_prototype():
    predictor = PredictionPrototype()
    
    mock_historical = {
        "date": "2021-12-18",
        "Selangor": {"precip_mm": 60.0, "intensity": "Heavy Rain"}
    }
    
    forecasts = predictor.predict_next_24h(mock_historical)
    
    assert len(forecasts) == 1
    assert forecasts[0].state == "Selangor"
    assert forecasts[0].date == "2021-12-19"
    assert forecasts[0].precip_est_mm > 60.0  # Trend multiplier applied
    assert forecasts[0].risk_level == "HIGH"

def test_radar_processor_fingerprinting():
    # We can't easily run full RadarProcessor without a real NetCDF file here,
    # but we can check if the class has the new structure.
    from src.processing.radar_processor import RadarStateResult
    
    res = RadarStateResult(
        state_name="Selangor",
        precip_mm=10.5,
        intensity="Light",
        color="#FFFFFF",
        metadata={"model_version": "test"}
    )
    
    assert res.state_name == "Selangor"
    assert res.metadata["model_version"] == "test"
