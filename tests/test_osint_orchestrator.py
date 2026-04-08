import pytest
from unittest.mock import MagicMock, patch
from src.processing.osint_orchestrator import OSINTOrchestrator
from pathlib import Path

@pytest.fixture
def mock_orchestrator():
    with patch('src.processing.osint_orchestrator.Sentinel1Fetcher') as mock_s1, \
         patch('src.processing.osint_orchestrator.TavilySearch') as mock_tavily:
        orchestrator = OSINTOrchestrator()
        orchestrator.s1_fetcher = mock_s1.return_value
        orchestrator.tavily = mock_tavily.return_value
        return orchestrator

def test_verify_flood_event_hitl_trigger(mock_orchestrator):
    # Setup mock data
    mock_orchestrator.s1_fetcher.fetch_flood_data.return_value = None # Simulate fetch failure
    mock_orchestrator.tavily.search.return_value = [{"url": "http://test.com", "content": "Banjir di Sri Muda"}]
    
    bbox = (101.52, 3.01, 101.56, 3.05)
    location = "Sri_Muda_Test"
    date = "2021-12-19"
    results = mock_orchestrator.verify_flood_event(bbox, date, location)
    
    assert results["hitl_required"] is True
    assert results["status"] == "PENDING_HUMAN_REVIEW"
    assert len(results["news_ground_truth"]) == 1
    
    # Check if HITL request was written
    hitl_file = Path("agent_comms/inbox/antigravity.md")
    assert hitl_file.exists()
    
    # Check if JSON file was saved
    output_file = Path(f"data/processed/osint_results/flood_verification_{location}_{date}.json")
    assert output_file.exists()
    
    # Cleanup
    if output_file.exists():
        output_file.unlink()

def test_profile_lead_intelligence(mock_orchestrator):
    mock_orchestrator.tavily.search.return_value = [{"url": "http://profile.com"}]
    
    results = mock_orchestrator.profile_lead_intelligence(username="testuser", domain="test.com")
    
    assert len(results["findings"]) > 0
    assert results["target"]["username"] == "testuser"
    assert results["target"]["domain"] == "test.com"
