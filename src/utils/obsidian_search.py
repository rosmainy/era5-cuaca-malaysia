import os
import requests
import logging
from typing import List, Dict, Any, Optional
from pathlib import Path

logger = logging.getLogger(__name__)

class ObsidianVaultSearch:
    """Search provider using Obsidian REST API."""

    def __init__(self, api_key: Optional[str] = None, base_url: str = "http://127.0.0.1:27123"):
        """Initialize Obsidian search.
        
        Args:
            api_key: Obsidian API key. If None, tries to read from .env.
            base_url: Base URL for Obsidian REST API.
        """
        if api_key is None:
            # Fallback to manual .env parsing since python-dotenv might be missing
            env_path = Path(".env")
            if env_path.exists():
                with open(env_path, "r") as f:
                    for line in f:
                        if line.strip().startswith("OBSIDIAN_API_KEY="):
                            api_key = line.split("=")[1].strip().strip('"').strip("'")
                            break
        
        self.api_key = api_key
        self.base_url = base_url
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    def search(self, query: str, top_k: int = 10) -> List[Dict[str, Any]]:
        """Perform search using Obsidian REST API's search endpoint.
        
        Args:
            query: Search query string.
            top_k: Number of results to return.
            
        Returns:
            List of result dicts.
        """
        if not self.api_key:
            logger.warning("Obsidian API key not found. Skipping REST search.")
            return []

        try:
            # Local REST API documentation suggests POST /search/ with simple text
            # or POST /search/ with JSON body for complex queries.
            # We'll try the most robust one for the plugin.
            url = f"{self.base_url}/search/"
            
            # Try POST with application/json (standard for recent versions)
            response = requests.post(
                url, 
                headers=self.headers, 
                json={"query": query},
                timeout=5
            )

            # Fallback to POST with text/plain if JSON fails
            if response.status_code != 200:
                response = requests.post(
                    url, 
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "text/plain"
                    }, 
                    data=query,
                    timeout=5
                )
            
            # Last resort: GET query param
            if response.status_code != 200:
                response = requests.get(
                    f"{self.base_url}/search/",
                    params={"query": query},
                    headers={"Authorization": f"Bearer {self.api_key}"},
                    timeout=5
                )

            if response.status_code == 200:
                results = response.json()
                # Local REST API returns a list of results with 'filename' and 'score'
                processed_results = []
                for i, res in enumerate(results[:top_k]):
                    path = res.get("filename", "")
                    # Local path might be relative to vault root
                    processed_results.append({
                        "path": path,
                        "name": os.path.basename(path),
                        "score": res.get("score", 1.0 / (i + 1)),
                        "rank": i,
                        "source": "obsidian_rest"
                    })
                return processed_results
            else:
                logger.error(f"Obsidian search failed with status {response.status_code}: {response.text}")
                return []
                
        except Exception as e:
            logger.error(f"Error during Obsidian REST search: {e}")
            return []

    def is_available(self) -> bool:
        """Check if Obsidian REST API is reachable."""
        if not self.api_key:
            return False
        try:
            response = requests.get(f"{self.base_url}/", headers=self.headers, timeout=2)
            return response.status_code == 200
        except:
            return False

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
