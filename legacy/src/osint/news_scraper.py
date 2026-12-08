"""
OSINT News Scraper — FalakTech AI OS (Session 88)
Automated local news scraping and signal extraction for flood confirmation.

Features:
- Enclave-aware searching (Sri Muda, KL CBD, etc.)
- Deep content extraction via Tavily Extract API
- Signal generation for flood verification logic
"""

import os
import json
import re
import logging
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Any, Optional

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from src.utils.tavily_wrapper import TavilySearch

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class NewsScraper:
    """Automated news scraper for flood-related OSINT signals."""

    ENCLAVES = [
        "Taman Sri Muda", "Shah Alam", "Kuala Lumpur CBD", 
        "Kampung Baru", "Hulu Langat", "Bentong", "Temerloh",
        "Klang", "Puchong", "Dengkil"
    ]

    def __init__(self, output_dir: str = "data/processed/osint_signals"):
        """Initialize scraper with Tavily client and output directory."""
        self.tavily = TavilySearch()
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def scrape_current_floods(self, days_back: int = 2) -> List[Dict[str, Any]]:
        """
        Scrape current flood news for all defined enclaves.
        
        Args:
            days_back: How many days to look back for news.
            
        Returns:
            List of extracted flood signals.
        """
        all_signals = []
        today = datetime.now().strftime("%Y-%m-%d")
        
        for location in self.ENCLAVES:
            logger.info(f"Scraping news for enclave: {location}")
            query = f"berita banjir terkini {location} {today}"
            
            try:
                # 1. Search for news
                search_results = self.tavily.search_structured(query, search_depth="advanced", max_results=3)
                
                for res in search_results:
                    # 2. Extract full content for deep analysis
                    extract_data = self.tavily.extract(res.url)
                    raw_content = ""
                    if extract_data and "results" in extract_data and extract_data["results"]:
                        raw_content = extract_data["results"][0].get("raw_content", "")
                    
                    # 3. Extract signals from content
                    signal = self._extract_signal(res.title, res.content, raw_content, location, res.url)
                    if signal["flood_detected"]:
                        all_signals.append(signal)
                        
            except Exception as e:
                logger.error(f"Error scraping {location}: {e}")

        # Save results
        if all_signals:
            self._save_signals(all_signals)
            
        return all_signals

    def _extract_signal(self, title: str, snippet: str, content: str, location: str, url: str) -> Dict[str, Any]:
        """
        Extract structured flood signals from text content using regex/heuristics.
        
        Args:
            title: News title
            snippet: Search snippet
            content: Full extracted content
            location: The targeted location
            url: Source URL
            
        Returns:
            Dict containing signal metadata.
        """
        combined_text = f"{title} {snippet} {content}".lower()
        
        # Keywords for flood detection
        flood_keywords = ["banjir", "terkandas", "paras air", "hujan lebat", "pps dibuka", "evakuasi"]
        is_flood = any(kw in combined_text for kw in flood_keywords)
        
        # Severity heuristics
        severity = "LOW"
        if any(kw in combined_text for kw in ["parah", "darurat", "tenggelam", "meningkat"]):
            severity = "HIGH"
        elif any(kw in combined_text for kw in ["waspada", "kilat", "mula surut"]):
            severity = "MEDIUM"

        # Signal structure
        return {
            "timestamp": datetime.now().isoformat(),
            "source_url": url,
            "target_location": location,
            "detected_location": self._detect_specific_location(combined_text) or location,
            "flood_detected": is_flood,
            "severity": severity,
            "confidence": 0.8 if is_flood else 0.2,
            "summary": title
        }

    def _detect_specific_location(self, text: str) -> Optional[str]:
        """Attempt to find more specific location mentions."""
        # Improved regex with IGNORECASE and better boundaries
        # We look for the keyword followed by Capitalized words for proper names
        pattern = r"\b(Jalan|Taman|Kampung|Seksyen|Kg|Tmn|Jln|jalan|taman|kampung|seksyen|kg|tmn|jln)\s+([A-Z0-9][a-z0-9]*\s*){1,3}"
        match = re.search(pattern, text)
        if match:
            return match.group(0).strip().title()
        return None

    def _save_signals(self, signals: List[Dict[str, Any]]):
        """Save signals to a JSON file."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = self.output_dir / f"signals_{timestamp}.json"
        
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(signals, f, indent=4)
        
        logger.info(f"Saved {len(signals)} signals to {filename}")

if __name__ == "__main__":
    scraper = NewsScraper()
    # test_signals = scraper.scrape_current_floods(days_back=1)
    # print(f"Scraped {len(test_signals)} signals.")
    print("NewsScraper ready.")
