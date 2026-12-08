import os
import requests
import logging
from pathlib import Path
from typing import Optional, Dict, Any, List

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    # Manual fallback for loading .env if python-dotenv is not installed
    if os.path.exists(".env"):
        with open(".env", "r") as f:
            for line in f:
                if "=" in line and not line.startswith("#"):
                    key, value = line.strip().split("=", 1)
                    if key and value:
                        os.environ[key] = value

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

class VaultApiClient:
    """Client to interact with the Obsidian Local REST API for the knowledge vault.

    Attributes:
        base_url: The base URL for the Obsidian Local REST API.
        token: Authorization token for the API.
        vault_path: Local path to the knowledge vault for fallback access.
    """

    def __init__(self, base_url: str = "http://127.0.0.1:27123", vault_path: str = "knowledge"):
        """Initializes the VaultApiClient with base URL and token.

        Args:
            base_url: The base URL for the Obsidian REST API.
            vault_path: Relative path to the local knowledge directory for fallback.
        """
        self.base_url = base_url.rstrip("/")
        self.token = os.getenv("OBSIDIAN_API_KEY", "")
        self.vault_path = Path(vault_path)
        
        if not self.token:
            logger.warning("OBSIDIAN_API_KEY not found in environment variables.")

    def _get_headers(self) -> Dict[str, str]:
        """Returns the headers required for API authentication.

        Returns:
            A dictionary containing the Authorization header.
        """
        return {"Authorization": f"Bearer {self.token}"}

    def get_file_content(self, filepath: str) -> Optional[str]:
        """Retrieves the content of a file from the vault using the API.

        If the API call fails or the token is missing, it falls back to reading
        the file directly from the local filesystem.

        Args:
            filepath: The relative path to the file. Can include 'knowledge/' prefix.

        Returns:
            The content of the file as a string, or None if it cannot be retrieved.
        """
        # Normalize path: Obsidian API expects paths relative to vault root.
        # If path starts with 'knowledge/', remove it for the API call.
        api_filepath = filepath.lstrip("/")
        if api_filepath.startswith("knowledge/"):
            api_filepath = api_filepath[len("knowledge/"):]
        
        url = f"{self.base_url}/vault/{api_filepath}"
        
        try:
            if self.token:
                response = requests.get(url, headers=self._get_headers(), timeout=5)
                if response.status_code == 200:
                    logger.info(f"Successfully retrieved {api_filepath} via API.")
                    return response.text
                else:
                    logger.warning(f"API returned status {response.status_code} for {api_filepath}.")
            else:
                logger.debug("Skipping API call due to missing token.")
        except requests.RequestException as e:
            logger.error(f"API Connection Error for {api_filepath}: {e}")

        # Fallback to local file read (using the normalized path)
        return self._fallback_read(api_filepath)

    def search_vault(self, query: str, top_k: int = 100) -> List[Dict[str, Any]]:
        """Searches the vault using the Obsidian fuzzy search API (simple).

        Args:
            query: The search query string.
            top_k: Number of results to return.

        Returns:
            A list of search results. Returns an empty list on failure.
            Format: [{"path": "...", "score": 12.3, "context": "..."}, ...]
        """
        # Using the discovered simple search endpoint: POST /search/simple/?query=...
        url = f"{self.base_url}/search/simple/"
        params = {"query": query}
        
        try:
            if self.token:
                # Local REST API documentation recommends POST for fuzzy search
                response = requests.post(url, headers=self._get_headers(), params=params, timeout=10)
                if response.status_code == 200:
                    results = response.json()
                    processed = []
                    for i, res in enumerate(results[:top_k]):
                        processed.append({
                            "path": res.get("filename", ""),
                            "name": os.path.basename(res.get("filename", "")),
                            "score": res.get("score", 1.0 / (i + 1)),
                            "rank": i,
                            "context": res.get("context", ""),
                            "source": "obsidian_rest"
                        })
                    return processed
                else:
                    logger.warning(f"Search API returned status {response.status_code}: {response.text}")
        except requests.RequestException as e:
            logger.error(f"Search API Connection Error: {e}")
            
        return []

    def is_available(self) -> bool:
        """Checks if the Obsidian REST API is reachable and authenticated.

        Returns:
            True if the API is available, False otherwise.
        """
        if not self.token:
            logger.error("OBSIDIAN_API_KEY is missing from environment.")
            return False
        try:
            response = requests.get(f"{self.base_url}/", headers=self._get_headers(), timeout=3)
            if response.status_code == 200:
                return True
            elif response.status_code == 401:
                logger.error("Obsidian API Error: 401 Unauthorized (Check your OBSIDIAN_API_KEY).")
            else:
                logger.error(f"Obsidian API Error: {response.status_code} {response.reason}")
            return False
        except requests.RequestException as e:
            logger.error(f"Obsidian API Connection Error: {e}")
            return False

    def search_vault_advanced(self, query_dict: Dict[str, Any], top_k: int = 100) -> List[Dict[str, Any]]:
        """Searches the vault using the advanced JSON search query.

        Args:
            query_dict: The search query as a dictionary (JSON compatible).
            top_k: Number of results to return.

        Returns:
            A list of search results. Returns an empty list on failure.
        """
        url = f"{self.base_url}/search/"
        
        try:
            if self.token:
                response = requests.post(url, headers=self._get_headers(), json={"query": query_dict}, timeout=10)
                if response.status_code == 200:
                    results = response.json()
                    processed = []
                    for i, res in enumerate(results[:top_k]):
                        processed.append({
                            "path": res.get("filename", ""),
                            "name": os.path.basename(res.get("filename", "")),
                            "score": res.get("score", 1.0 / (i + 1)),
                            "rank": i,
                            "context": res.get("context", ""),
                            "source": "obsidian_rest_advanced"
                        })
                    return processed
                else:
                    logger.warning(f"Advanced Search API returned status {response.status_code}: {response.text}")
        except requests.RequestException as e:
            logger.error(f"Advanced Search API Connection Error: {e}")
            
        return []

    def list_files(self, folder: str = "") -> List[str]:
        """Lists files in a specific folder via the REST API.

        Args:
            folder: The folder path relative to the vault root.

        Returns:
            A list of filenames (paths relative to vault root).
        """
        url = f"{self.base_url}/vault/{folder.lstrip('/')}"
        
        try:
            if self.token:
                response = requests.get(url, headers=self._get_headers(), timeout=5)
                if response.status_code == 200:
                    data = response.json()
                    if "files" in data:
                        return data["files"]
        except requests.RequestException as e:
            logger.error(f"API List Files Error: {e}")
            
        return []

    def _fallback_read(self, filepath: str) -> Optional[str]:
        """Reads a file directly from the local filesystem as a fallback.

        Args:
            filepath: The relative path to the file within the vault.

        Returns:
            The content of the file as a string, or None if it fails.
        """
        local_file = self.vault_path / filepath
        try:
            if local_file.exists() and local_file.is_file():
                content = local_file.read_text(encoding="utf-8")
                logger.info(f"Successfully read {filepath} via local fallback.")
                return content
            else:
                logger.error(f"Local file not found: {local_file}")
        except (PermissionError, UnicodeDecodeError, IOError) as e:
            logger.error(f"Error reading local file {local_file}: {e}")
            
        return None
