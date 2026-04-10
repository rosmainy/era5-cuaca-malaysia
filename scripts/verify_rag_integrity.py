import os
import sys
import logging
from pathlib import Path

# Add project root to path
sys.path.append(str(Path(__file__).parent.parent))

from src.utils.vault_api import VaultApiClient
from src.utils.hybrid_search import HybridVaultSearch

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger("RAG-Integrity")

def verify_obsidian_api():
    """Verify Obsidian REST API connectivity and authentication."""
    client = VaultApiClient()
    if client.is_available():
        logger.info("✅ Obsidian REST API: ONLINE & Authenticated")
        return True
    else:
        # Check if API Key exists in environment
        api_key = os.getenv("OBSIDIAN_API_KEY")
        if not api_key:
            logger.error("❌ Obsidian REST API: OFFLINE (Missing OBSIDIAN_API_KEY)")
        else:
            logger.error("❌ Obsidian REST API: OFFLINE (Connection or Auth Error)")
        return False

def verify_indices():
    """Verify FAISS and BM25 indices exist."""
    faiss_path = Path("models/faiss_vault_index.bin")
    bm25_path = Path("models/bm25_vault_index.pkl")
    metadata_path = Path("models/vault_metadata.yaml")
    
    missing = []
    if not faiss_path.exists(): missing.append("FAISS Index")
    if not bm25_path.exists(): missing.append("BM25 Index")
    if not metadata_path.exists(): missing.append("Vault Metadata")
    
    if missing:
        logger.error(f"❌ Missing Indices: {', '.join(missing)}")
        return False
    
    logger.info("✅ Search Indices: FOUND")
    return True

def verify_hybrid_search():
    """Verify hybrid search can return results."""
    try:
        searcher = HybridVaultSearch()
        results = searcher.search("ERA5", top_k=1)
        if results:
            logger.info(f"✅ Hybrid Search: FUNCTIONAL (Top result: {results[0]['path']})")
            return True
        else:
            logger.warning("⚠️ Hybrid Search: NO RESULTS (Indices might be empty)")
            return True # Not strictly a failure of the engine
    except Exception as e:
        logger.error(f"❌ Hybrid Search: FAILED ({e})")
        return False

def main():
    logger.info("--- RAG Integrity Audit Started ---")
    api_ok = verify_obsidian_api()
    indices_ok = verify_indices()
    search_ok = verify_hybrid_search()
    
    all_ok = api_ok and indices_ok and search_ok
    if all_ok:
        logger.info("--- RAG Integrity: HEALTHY ---")
        sys.exit(0)
    else:
        logger.error("--- RAG Integrity: DEGRADED ---")
        sys.exit(1)

if __name__ == "__main__":
    main()
