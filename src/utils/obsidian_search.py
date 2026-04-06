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
                        if line.startswith("OBSIDIAN_API_KEY="):
                            api_key = line.split("=")[1].strip()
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
            # Endpoint for searching
            url = f"{self.base_url}/search/"
            # Obsidian REST API search endpoint usually expects a query param
            # or a JSON body depending on the version/plugin.
            # Standard 'Local REST API' plugin uses POST /search/ with query in body
            # Try simple GET request first for compatibility - ensure headers are basic
            response = requests.get(
                f"{self.base_url}/search/?query={query}", 
                headers={
                    "Authorization": f"Bearer {self.api_key}"
                },
                timeout=5
            )
            
            # If GET fails, try POST with text/plain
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
            
            # If still fails, try POST with application/json
            if response.status_code != 200:
                 response = requests.post(
                     url, 
                     headers=self.headers, 
                     json={"query": query},
                     timeout=5
                 )

            if response.status_code == 200:
                results = response.json()
                # Process results into common format: {path, name, score, rank}
                processed_results = []
                for i, res in enumerate(results[:top_k]):
                    path = res.get("filename", "")
                    processed_results.append({
                        "path": path,
                        "name": os.path.basename(path),
                        "score": res.get("score", 1.0 / (i + 1)), # Use rank-based score if not provided
                        "rank": i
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
