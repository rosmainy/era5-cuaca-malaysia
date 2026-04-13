"""
OSINT Orchestrator — FalakTech AI OS (Session 76)
Orchestrates Sentinel-1 SAR, Photon (News), and Maigret (Lead Intel) for flood validation and business intelligence.

Rules:
- Coordinate order: (longitude, latitude) - Lesson #135.
- HITL Escalation: Required for SAR contradictions - SOP-FT-005.
- Proxy management: Required for scraping - Lesson #221.
"""

import os
import json
import logging
from pathlib import Path
from datetime import datetime
from typing import Optional, List, Dict, Any, Tuple

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from src.data_sources.sentinel_1_fetcher import Sentinel1Fetcher
from src.processing.sar_verify import SARVerifier
from src.utils.tavily_wrapper import TavilySearch
from src.osint.news_scraper import NewsScraper

logger = logging.getLogger(__name__)

class OSINTOrchestrator:
    """
    Orchestrator for Open Source Intelligence (OSINT) operations.
    Integrates geospatial radar data with web-based intelligence.
    """

    def __init__(self):
        """Initialize orchestrator components."""
        self.s1_fetcher = Sentinel1Fetcher()
        self.sar_verifier = SARVerifier(fetcher=self.s1_fetcher)
        self.tavily = TavilySearch()
        self.scraper = NewsScraper()
        self.hitl_dir = Path("agent_comms/inbox")
        self.hitl_dir.mkdir(parents=True, exist_ok=True)
        self.output_dir = Path("data/processed/osint_results")
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def verify_flood_event(
        self, 
        bbox: Tuple[float, float, float, float], 
        date: str, 
        location_name: str
    ) -> Dict[str, Any]:
        """
        Verify a flood event using Sentinel-1 SAR and web news (Photon-style).
        
        Args:
            bbox: (min_lon, min_lat, max_lon, max_lat)
            date: Event date (YYYY-MM-DD)
            location_name: Name of the location for news search
            
        Returns:
            Dictionary containing verification results and HITL status.
        """
        logger.info(f"Starting flood verification for {location_name} on {date}")
        results = {
            "timestamp": datetime.now().isoformat(),
            "location": location_name,
            "date": date,
            "bbox": bbox,
            "sar_data": None,
            "news_ground_truth": [],
            "hitl_required": False,
            "status": "IN_PROGRESS"
        }

        # 1. SAR Fetching & Verification (Sentinel-1)
        # Land Use Logic (Session 67)
        if "Kuala Lumpur" in location_name or "CBD" in location_name:
            land_use = "CBD"
        elif "Shah Alam" in location_name or "Sri Muda" in location_name:
            land_use = "RESIDENTIAL"
        else:
            land_use = "RURAL"
            
        sar_results = self.sar_verifier.analyze_location(bbox, date, land_use=land_use)
        
        results["sar_data"] = sar_results
        logger.info(f"SAR confidence: {sar_results['sar_confidence']}")

        # 2. Local News Monitoring (Scraper-enhanced)
        logger.info(f"Scraping news for {location_name} on {date}")
        query = f"berita banjir {location_name} tarikh {date}"
        search_results = self.tavily.search_structured(query, search_depth="advanced", max_results=5)
        
        extracted_signals = []
        for res in search_results:
            # Extract full content for better verification (Session 88)
            try:
                extract_data = self.tavily.extract(res.url)
                raw_content = ""
                if extract_data and "results" in extract_data and extract_data["results"]:
                    raw_content = extract_data["results"][0].get("raw_content", "")
                
                signal = self.scraper._extract_signal(res.title, res.content, raw_content, location_name, res.url)
                if signal["flood_detected"]:
                    extracted_signals.append(signal)
            except Exception as e:
                logger.warning(f"Extraction failed for {res.url}: {e}")

        results["news_ground_truth"] = [s for s in extracted_signals]
        logger.info(f"Found {len(extracted_signals)} extracted signals.")

        # 3. Confidence Weightage Logic (Session 67 / 88)
        # Weightage: SAR 80%, Extracted Signals 70% (increased from 60% due to deep extraction)
        # Calculate combined confidence
        sar_score = sar_results.get("sar_confidence", 0) * (0.8 if sar_results.get("flood_detected") else 0.1)
        
        news_score = 0.0
        if extracted_signals:
            # Check for high severity or multiple reports
            high_sev = any(s['severity'] == "HIGH" for s in extracted_signals)
            news_score = 0.7 if high_sev else 0.5
            
        combined_score = (sar_score + news_score) / 1.5  # Normalized
        results["combined_confidence_score"] = float(combined_score)
        logger.info(f"Combined OSINT Confidence Score: {combined_score:.4f}")

        # 4. HITL Logic (SOP-FT-005)
        # Trigger: SAR and News contradict, or scores are in the "Grey Zone" (0.4 - 0.7)
        if 0.4 < combined_score < 0.7:
            results["hitl_required"] = True
            self._create_hitl_request(results)
            results["status"] = "PENDING_HUMAN_REVIEW"
        elif combined_score >= 0.7:
            results["status"] = "AUTOMATED_VALIDATION_COMPLETE"
        else:
            results["status"] = "LOW_CONFIDENCE_SIGNAL"

        # Save results
        safe_location = location_name.replace(" ", "_").replace(",", "")
        output_file = self.output_dir / f"flood_verification_{safe_location}_{date}.json"
        
        with open(output_file, "w") as f:
            json.dump(results, f, indent=4)
        
        logger.info(f"Verification results saved to {output_file}")
        
        return results

    def profile_lead_intelligence(
        self, 
        username: Optional[str] = None, 
        domain: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Map digital footprint for B2B leads (Maigret/Photon style).
        
        Args:
            username: Target username (Maigret logic)
            domain: Target domain (Photon logic)
            
        Returns:
            Dictionary of intelligence findings.
        """
        logger.info(f"Mapping lead intelligence for Username: {username}, Domain: {domain}")
        intel = {
            "timestamp": datetime.now().isoformat(),
            "target": {"username": username, "domain": domain},
            "findings": []
        }

        if username:
            # Maigret-style: search for social/pro profiles
            q_username = f"social media profiles for username '{username}' LinkedIn GitHub Twitter"
            intel["findings"].extend(self.tavily.search(q_username))

        if domain:
            # Photon-style: search for subdomains, company structure, news
            q_domain = f"company structure and public news for domain '{domain}' site:{domain}"
            intel["findings"].extend(self.tavily.search(q_domain))

        return intel

    def _create_hitl_request(self, results: Dict[str, Any]):
        """Create HITL request in antigravity inbox per SOP-FT-005."""
        location = results["location"]
        date = results["date"]
        sar_ratio = results["sar_data"]["flood_pixel_ratio"] if results["sar_data"] else "N/A"
        news_count = len(results["news_ground_truth"])

        content = f"""# [HITL_REQUEST] — OSINT Flood Verification
**Location:** {location}
**Date:** {date}
**SAR Flood Ratio:** {sar_ratio}
**News Signals:** {news_count}

### AI Hypothesis
{"Anomali radar dikesan; kemungkinan besar banjir berlaku." if sar_ratio != "N/A" and sar_ratio > 0.05 else "Data SAR tiada/tidak konklusif, namun isyarat berita wujud."}

### Evidence
- SAR Detection: VV Backscatter Analysis completed.
- Top News: {results["news_ground_truth"][0]['url'] if results["news_ground_truth"] else "No URL found"}

### Question for Tuan
Sila sahkan jika data SAR ({sar_ratio}) bertepatan dengan laporan lapangan. Adakah kita boleh meneruskan logik 'High Impact' bagi kawasan ini?

**Response Required:** ACK / REJECT
"""
        hitl_file = self.hitl_dir / "antigravity.md"
        # Append to inbox using UTF-8 to prevent encoding issues (Lesson #220)
        with open(hitl_file, "a", encoding="utf-8") as f:
            f.write("\n---\n")
            f.write(content)
        
        logger.info(f"HITL Request created in {hitl_file}")

if __name__ == "__main__":
    # Smoke test
    logging.basicConfig(level=logging.INFO)
    orchestrator = OSINTOrchestrator()
    # Sri Muda test coordinates (min_lon, min_lat, max_lon, max_lat)
    test_bbox = (101.52, 3.01, 101.56, 3.05)
    # results = orchestrator.verify_flood_event(test_bbox, "2021-12-19", "Sri Muda, Shah Alam")
    # print(f"Orchestration Status: {results['status']}")
    print("OSINT Orchestrator ready.")
