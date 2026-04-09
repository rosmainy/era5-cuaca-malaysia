"""
B2B Marketing Intelligence Engine — FalakTech AI OS (Session 81)
Generates enriched business leads using TavilySearch and OSINT patterns.
"""

import os
import json
import logging
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Any, Optional

from src.utils.tavily_wrapper import TavilySearch
from src.processing.osint_orchestrator import OSINTOrchestrator
from src.utils.hybrid_search import HybridVaultSearch

logger = logging.getLogger(__name__)

class LeadGenerator:
    """
    Generates and enriches business leads for marketing campaigns.
    """

    def __init__(self):
        """Initialize components."""
        self.tavily = TavilySearch()
        self.osint = OSINTOrchestrator()
        self.vault = HybridVaultSearch()
        self.output_dir = Path("marketing/leads")
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def generate_leads(self, location: str, sector: str) -> List[Dict[str, Any]]:
        """
        Search for initial leads in a specific location and sector.
        """
        logger.info(f"Searching for leads in {location} ({sector})")
        query = f"senarai syarikat {sector} di {location} Malaysia 2024 2025"

        search_response = self.tavily.search(query, search_depth="advanced")

        leads = []
        if search_response and "results" in search_response:
            for res in search_response["results"]:
                leads.append({
                    "company_name": res.get("title"),
                    "source_url": res.get("url"),
                    "snippet": res.get("content"),
                    "sector": sector,
                    "location": location,
                    "intelligence": None
                })

        return leads

    def enrich_lead(self, lead: Dict[str, Any]) -> Dict[str, Any]:
        """
        Enrich a lead with digital footprint and key personnel profiles.
        """
        company_name = lead["company_name"]
        logger.info(f"Enriching lead: {company_name}")

        # 1. Find Domain
        domain_query = f"official website domain for {company_name} Malaysia"
        domain_res = self.tavily.search(domain_query, max_results=1)
        domain = None
        if domain_res and "results" in domain_res and domain_res["results"]:
            domain_url = domain_res["results"][0].get("url", "")
            # Basic domain extraction
            if "http" in domain_url:
                try:
                    domain = domain_url.split("//")[-1].split("/")[0]
                except Exception:
                    domain = None

        # 2. Get Lead Intelligence (Maigret/Photon pattern via Orchestrator)
        intel = self.osint.profile_lead_intelligence(domain=domain)

        # 3. Find Key Personnel (LinkedIn)
        person_query = f"CEO or Manager of {company_name} Malaysia LinkedIn profile"
        person_res = self.tavily.search(person_query, max_results=2)

        lead["intelligence"] = {
            "domain": domain,
            "digital_footprint": intel.get("findings", []) if intel else [],
            "key_personnel": person_res.get("results", []) if person_res and isinstance(person_res, dict) else [],
            "last_enriched": datetime.now().isoformat()
        }

        return lead

    def get_marketing_strategy(self, sector: str) -> str:
        """
        Retrieve marketing strategy from Vault using Hybrid RAG.
        """
        query = f"marketing strategy for {sector} sector flood risk"
        results = self.vault.search(query, top_k=1)

        if results:
            path = results[0].get("path")
            if path and os.path.exists(path):
                with open(path, 'r', encoding='utf-8') as f:
                    return f.read()

        return "Gunakan pendekatan empati dan tawarkan solusi perlindungan aset berasaskan data ERA5."

    def run_sri_muda_campaign(self, enrich: bool = True):
        """Run lead generation and enrichment for Sri Muda/Shah Alam."""
        sectors = ["logistik", "insurans"]
        locations = ["Shah Alam", "Taman Sri Muda"]

        all_leads = []
        for loc in locations:
            for sec in sectors:
                leads = self.generate_leads(loc, sec)
                # Limit enrichment to top 3 per category to avoid long execution
                if enrich:
                    enriched_leads = []
                    for lead in leads[:1]: # Even more limited for session speed
                        enriched_leads.append(self.enrich_lead(lead))
                    all_leads.extend(enriched_leads)
                else:
                    all_leads.extend(leads)

        # Add strategy context from Vault
        strategy_context = self.get_marketing_strategy("logistics")

        report = {
            "campaign_name": "Sri Muda Recovery B2B",
            "timestamp": datetime.now().isoformat(),
            "target_sectors": sectors,
            "leads": all_leads,
            "marketing_guidelines": strategy_context
        }

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = self.output_dir / f"enriched_leads_sri_muda_{timestamp}.json"

        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=4, ensure_ascii=False)

        logger.info(f"Saved {len(all_leads)} enriched leads to {output_file}")
        return output_file

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    generator = LeadGenerator()
    res = generator.run_sri_muda_campaign(enrich=True)
    print(f"Enriched Lead generation complete: {res}")
