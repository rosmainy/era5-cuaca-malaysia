import logging
from typing import List, Dict, Any, Optional
from src.utils.vault_api import VaultApiClient

logger = logging.getLogger(__name__)

class ObsidianVaultSearch:
    """Search provider using Obsidian REST API (Wrapper around VaultApiClient)."""

    def __init__(self, api_key: Optional[str] = None, base_url: str = "http://127.0.0.1:27123"):
        """Initialize Obsidian search using VaultApiClient.
        
        Args:
            api_key: Obsidian API key. If None, VaultApiClient handles it.
            base_url: Base URL for Obsidian REST API.
        """
        self.client = VaultApiClient(base_url=base_url)

    def search(self, query: str, top_k: int = 10) -> List[Dict[str, Any]]:
        """Perform search using VaultApiClient's search_vault.
        
        Args:
            query: Search query string.
            top_k: Number of results to return.
            
        Returns:
            List of result dicts.
        """
        return self.client.search_vault(query, top_k)

    def is_available(self) -> bool:
        """Check if Obsidian REST API is reachable via VaultApiClient."""
        return self.client.is_available()

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    searcher = ObsidianVaultSearch()
    if searcher.is_available():
        print("Obsidian API is ONLINE.")
        results = searcher.search("ERA5")
        for r in results:
            print(f"Found: {r['path']} (Rank: {r['rank']})")
    else:
        print("Obsidian API is OFFLINE or key is invalid.")
