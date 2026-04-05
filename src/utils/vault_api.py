import os
import requests
import logging
from pathlib import Path
from typing import Optional, Dict, Any, List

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
        self.token = os.getenv("OBSIDIAN_REST_TOKEN", "")
        self.vault_path = Path(vault_path)
        
        if not self.token:
            logger.warning("OBSIDIAN_REST_TOKEN not found in environment variables.")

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
            filepath: The relative path to the file within the vault.

        Returns:
            The content of the file as a string, or None if it cannot be retrieved.
        """
        # Ensure filepath doesn't start with / for API
        api_filepath = filepath.lstrip("/")
        url = f"{self.base_url}/vault/{api_filepath}"
        
        try:
            if self.token:
                response = requests.get(url, headers=self._get_headers(), timeout=5)
                if response.status_code == 200:
                    logger.info(f"Successfully retrieved {filepath} via API.")
                    return response.text
                else:
                    logger.warning(f"API returned status {response.status_code} for {filepath}.")
            else:
                logger.debug("Skipping API call due to missing token.")
        except requests.RequestException as e:
            logger.error(f"API Connection Error for {filepath}: {e}")

        # Fallback to local file read
        return self._fallback_read(filepath)

    def search_vault(self, query: str) -> List[Dict[str, Any]]:
        """Searches the vault using the Obsidian search API.

        Args:
            query: The search query string.

        Returns:
            A list of search results. Returns an empty list on failure.
        """
        url = f"{self.base_url}/search/"
        params = {"query": query}
        
        try:
            if self.token:
                response = requests.get(url, headers=self._get_headers(), params=params, timeout=10)
                if response.status_code == 200:
                    return response.json()
                else:
                    logger.warning(f"Search API returned status {response.status_code}.")
        except requests.RequestException as e:
            logger.error(f"Search API Connection Error: {e}")
            
        logger.info("Search API unavailable. No local fallback implemented for complex search.")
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
