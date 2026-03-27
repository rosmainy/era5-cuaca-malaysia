"""Tests for TavilySearch wrapper."""

import unittest
from unittest.mock import patch, MagicMock
import os
import json
import urllib.error
from src.utils.tavily_wrapper import TavilySearch


class TestTavilySearch(unittest.TestCase):
    """Unit tests for TavilySearch class."""

    def setUp(self):
        self.api_key = "test-api-key"

    @patch.dict(os.environ, {"TAVILY_API_KEY": "env-key"})
    def test_init_with_env_key(self):
        """Test initialization with environment variable."""
        client = TavilySearch()
        self.assertEqual(client.api_key, "env-key")

    def test_init_with_param(self):
        """Test initialization with constructor parameter."""
        client = TavilySearch(api_key="param-key")
        self.assertEqual(client.api_key, "param-key")

    @patch.dict(os.environ, {}, clear=True)
    @patch("os.path.exists", return_value=False)
    def test_init_missing_key_raises_error(self, mock_exists):
        """Test initialization raises ValueError when no key is found."""
        with self.assertRaises(ValueError) as cm:
            TavilySearch()
        self.assertIn("Tavily API key not found", str(cm.exception))

    @patch("urllib.request.urlopen")
    def test_search_returns_dict(self, mock_urlopen):
        """Test search method returns expected dictionary structure."""
        # Mock response
        mock_response = MagicMock()
        mock_response.read.return_value = json.dumps({
            "query": "test query",
            "results": [{"title": "Test Result", "url": "http://example.com", "content": "test content", "score": 0.9}]
        }).encode("utf-8")
        mock_response.__enter__.return_value = mock_response
        mock_urlopen.return_value = mock_response

        client = TavilySearch(api_key=self.api_key)
        result = client.search("test query")

        self.assertIsInstance(result, dict)
        self.assertEqual(result["query"], "test query")
        self.assertEqual(len(result["results"]), 1)
        self.assertEqual(result["results"][0]["title"], "Test Result")

    @patch("urllib.request.urlopen")
    def test_extract_returns_dict(self, mock_urlopen):
        """Test extract method returns expected dictionary structure."""
        # Mock response
        mock_response = MagicMock()
        mock_response.read.return_value = json.dumps({
            "results": [{"url": "http://example.com", "raw_content": "Extracted Content"}]
        }).encode("utf-8")
        mock_response.__enter__.return_value = mock_response
        mock_urlopen.return_value = mock_response

        client = TavilySearch(api_key=self.api_key)
        result = client.extract("http://example.com")

        self.assertIsInstance(result, dict)
        self.assertEqual(result["results"][0]["raw_content"], "Extracted Content")

    @patch("urllib.request.urlopen")
    def test_request_handles_http_error(self, mock_urlopen):
        """Test handling of HTTP errors from the API."""
        # Mock HTTP Error
        mock_err = MagicMock()
        mock_err.read.return_value = b'{"detail": "Invalid API key"}'
        mock_err.code = 401
        
        # We need a proper HTTPError which is also a stream
        exception = urllib.error.HTTPError("http://api.tavily.com/search", 401, "Unauthorized", {}, mock_err)
        mock_urlopen.side_effect = exception

        client = TavilySearch(api_key=self.api_key)
        with self.assertRaises(RuntimeError) as cm:
            client.search("test")
        self.assertIn("Tavily API error (401): Invalid API key", str(cm.exception))

    @patch("urllib.request.urlopen")
    def test_request_handles_network_error(self, mock_urlopen):
        """Test handling of network/URL errors."""
        mock_urlopen.side_effect = urllib.error.URLError("Connection refused")

        client = TavilySearch(api_key=self.api_key)
        with self.assertRaises(RuntimeError) as cm:
            client.search("test")
        self.assertIn("Tavily Network error: Connection refused", str(cm.exception))


if __name__ == "__main__":
    unittest.main()
