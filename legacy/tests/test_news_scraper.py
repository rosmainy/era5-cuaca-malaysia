import pytest
import json
from unittest.mock import MagicMock, patch
from src.osint.news_scraper import NewsScraper

@pytest.fixture
def mock_tavily():
    with patch('src.osint.news_scraper.TavilySearch') as mock:
        yield mock.return_value

def test_extract_signal():
    scraper = NewsScraper()
    title = "Banjir Kilat di Taman Sri Muda"
    snippet = "Penduduk terkandas selepas hujan lebat berterusan."
    content = "Air meningkat parah mencecah bumbung rumah di Seksyen 25."
    location = "Taman Sri Muda"
    url = "http://test.com"
    
    signal = scraper._extract_signal(title, snippet, content, location, url)
    
    assert signal["flood_detected"] is True
    assert signal["severity"] == "HIGH"
    assert "Seksyen 25" in signal["detected_location"]
    assert signal["target_location"] == location

def test_detect_specific_location():
    scraper = NewsScraper()
    text = "Kejadian berlaku di Jalan Ipoh pagi tadi."
    loc = scraper._detect_specific_location(text)
    assert loc == "Jalan Ipoh"
    
    text2 = "Banjir di Seksyen 25 Shah Alam."
    loc2 = scraper._detect_specific_location(text2)
    assert "Seksyen 25" in loc2

@patch('src.osint.news_scraper.TavilySearch')
def test_scrape_current_floods(mock_tavily_class, tmp_path):
    mock_tavily = mock_tavily_class.return_value
    # Mock search results
    mock_res = MagicMock()
    mock_res.title = "Banjir Shah Alam"
    mock_res.url = "http://flood.my"
    mock_res.content = "Hujan lebat"
    mock_tavily.search_structured.return_value = [mock_res]
    
    # Mock extract
    mock_tavily.extract.return_value = {
        "results": [{"raw_content": "Kawasan parah di Taman Sri Muda"}]
    }
    
    output_dir = tmp_path / "signals"
    scraper = NewsScraper(output_dir=output_dir)
    scraper.ENCLAVES = ["Shah Alam"]
    
    signals = scraper.scrape_current_floods()
    
    assert len(signals) > 0
    assert signals[0]["flood_detected"] is True
    assert (output_dir).exists()
    assert len(list(output_dir.glob("signals_*.json"))) == 1
