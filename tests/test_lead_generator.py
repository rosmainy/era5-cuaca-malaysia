import pytest
from src.marketing.lead_generator import LeadGenerator

def test_lead_generator_init():
    generator = LeadGenerator()
    assert generator.tavily is not None
    assert generator.osint is not None
    assert generator.vault is not None

def test_lead_enrichment_structure():
    generator = LeadGenerator()
    lead = {
        "company_name": "Test Company",
        "sector": "logistics",
        "location": "Shah Alam"
    }
    # Test enrichment logic without real search (mocking or small run)
    enriched = generator.enrich_lead(lead)
    assert "intelligence" in enriched
    assert "last_enriched" in enriched["intelligence"]
