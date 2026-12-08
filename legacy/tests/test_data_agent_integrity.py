import pytest
import asyncio
from pathlib import Path
from unittest.mock import MagicMock, patch
from src.processing.data_agent_orchestrator import DataAgentOrchestrator

@pytest.fixture
def mock_vault_search():
    mock = MagicMock()
    mock.search.return_value = [
        {"path": "knowledge/standards.md", "score": 0.8, "rank": 0}
    ]
    return mock

@pytest.fixture
def orchestrator(mock_vault_search):
    # We need to mock RadarProcessor and GeoJSONHandler inside __init__ 
    # or patch the whole class
    with patch("src.processing.data_agent_orchestrator.GeoJSONHandler"), \
         patch("src.processing.data_agent_orchestrator.RadarProcessor"):
        return DataAgentOrchestrator(vault_search=mock_vault_search)

@pytest.mark.asyncio
async def test_process_single_file_success(orchestrator):
    test_file = Path("data/test_era5.nc")
    
    with patch.object(orchestrator.processor, "load_era5_data") as mock_load:
        mock_load.return_value = MagicMock() # Mock xarray Dataset
        
        result = await orchestrator.process_single_file(test_file)
        
        assert result["file"] == str(test_file)
        assert result["status"] == "success"
        assert "rag_verification" in result
        assert result["rag_verification"]["verified"] is True
        assert result["model_version"] == "1.0.0-v6.0"

@pytest.mark.asyncio
async def test_process_batch(orchestrator):
    test_files = [Path("file1.nc"), Path("file2.nc")]
    
    with patch.object(orchestrator, "process_single_file") as mock_single:
        mock_single.side_effect = [
            {"file": "file1.nc", "status": "success"},
            {"file": "file2.nc", "status": "success"}
        ]
        
        summary = await orchestrator.process_batch(test_files)
        
        assert summary["total_files"] == 2
        assert summary["successful"] == 2
        assert len(summary["results"]) == 2

@pytest.mark.asyncio
async def test_cross_validation(orchestrator, mock_vault_search):
    test_file = Path("unknown.nc")
    
    # Mock empty search results
    mock_vault_search.search.return_value = []
    
    validation = await orchestrator.cross_validate_with_vault(test_file)
    
    assert validation["verified"] is False
    assert validation["confidence_score"] == 0
