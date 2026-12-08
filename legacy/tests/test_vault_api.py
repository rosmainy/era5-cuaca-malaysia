import unittest
from unittest.mock import patch, MagicMock
import os
import requests
from src.utils.vault_api import VaultApiClient
from pathlib import Path

class TestVaultApiClient(unittest.TestCase):
    """Tests for the VaultApiClient class."""

    def setUp(self):
        """Sets up the environment for testing."""
        self.base_url = "http://127.0.0.1:27123"
        self.vault_path = "tests/test_knowledge"
        # Ensure the test knowledge dir exists for fallback tests
        Path(self.vault_path).mkdir(parents=True, exist_ok=True)
        self.test_file = Path(self.vault_path) / "test_note.md"
        self.test_file.write_text("Local content", encoding="utf-8")
        
        # Mock environment variable
        self.env_patcher = patch.dict(os.environ, {"OBSIDIAN_API_KEY": "test-token"})
        self.env_patcher.start()
        
        self.client = VaultApiClient(base_url=self.base_url, vault_path=self.vault_path)

    def tearDown(self):
        """Cleans up after tests."""
        self.env_patcher.stop()
        if self.test_file.exists():
            self.test_file.unlink()
        if Path(self.vault_path).exists():
            Path(self.vault_path).rmdir()

    @patch('requests.get')
    def test_get_file_content_success(self, mock_get):
        """Tests successful retrieval of file content via API."""
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.text = "API content"
        mock_get.return_value = mock_response

        content = self.client.get_file_content("test_note.md")
        
        self.assertEqual(content, "API content")
        mock_get.assert_called_once()
        # Verify URL and headers
        args, kwargs = mock_get.call_args
        self.assertIn(f"{self.base_url}/vault/test_note.md", args[0])
        self.assertEqual(kwargs['headers']['Authorization'], "Bearer test-token")

    @patch('requests.get')
    def test_get_file_content_fallback(self, mock_get):
        """Tests fallback to local file when API fails (status 404)."""
        mock_response = MagicMock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response

        content = self.client.get_file_content("test_note.md")
        
        self.assertEqual(content, "Local content")
        mock_get.assert_called_once()

    @patch('requests.get')
    def test_get_file_content_connection_error_fallback(self, mock_get):
        """Tests fallback to local file when API raises a ConnectionError."""
        mock_get.side_effect = requests.ConnectionError("Connection refused")

        content = self.client.get_file_content("test_note.md")
        
        self.assertEqual(content, "Local content")
        mock_get.assert_called_once()

    @patch('requests.post')
    def test_search_vault_success(self, mock_post):
        """Tests successful vault search via API."""
        mock_response = MagicMock()
        mock_response.status_code = 200
        # The simple search API returns 'filename' instead of 'path'
        mock_response.json.return_value = [{"filename": "note.md", "score": 1.0}]
        mock_post.return_value = mock_response

        results = self.client.search_vault("query")
        
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["path"], "note.md")
        mock_post.assert_called_once()
        # Verify search endpoint and params
        args, kwargs = mock_post.call_args
        self.assertIn(f"{self.base_url}/search/simple/", args[0])
        self.assertEqual(kwargs['params']['query'], "query")

    @patch('requests.post')
    def test_search_vault_failure(self, mock_post):
        """Tests search failure (returns empty list)."""
        mock_post.side_effect = requests.ConnectionError("Connection refused")

        results = self.client.search_vault("query")
        
        self.assertEqual(results, [])

if __name__ == '__main__':
    unittest.main()
