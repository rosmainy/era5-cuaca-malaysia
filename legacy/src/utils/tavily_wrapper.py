"""Tavily API wrapper for FalakTech agent research.

This module provides a lightweight client for the Tavily Search API using
only Python standard libraries (no external dependencies like requests).

Features:
- Search: Web search with structured results.
- Extract: Content extraction from URLs.
- Context-aware: API key from param, environment, or .env file.
"""

import json
import os
import urllib.request
import urllib.error
from typing import Optional, Dict, Any, List
from dataclasses import dataclass, asdict


@dataclass
class SearchResult:
    """Structured search result from Tavily."""
    title: str
    url: str
    content: str
    score: float
    raw_content: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)


class TavilySearch:
    """Lightweight Tavily search client using stdlib only."""

    BASE_URL = "https://api.tavily.com"

    def __init__(self, api_key: Optional[str] = None):
        """Initialize with API key from param, env var, or .env file.

        Args:
            api_key: Optional API key. If not provided, looks in environment
                     variable TAVILY_API_KEY, then attempts to read from .env.

        Raises:
            ValueError: If no API key is found.
        """
        self.api_key = api_key or os.environ.get("TAVILY_API_KEY")

        if not self.api_key:
            # Attempt to read from .env if in project root
            try:
                env_path = os.path.join(os.getcwd(), ".env")
                if os.path.exists(env_path):
                    with open(env_path, "r") as f:
                        for line in f:
                            if line.startswith("TAVILY_API_KEY="):
                                self.api_key = line.strip().split("=", 1)[1]
                                break
            except Exception:
                pass

        if not self.api_key:
            raise ValueError(
                "Tavily API key not found. Set TAVILY_API_KEY environment variable "
                "or provide it to the constructor."
            )

    def search(self, query: str, max_results: int = 5, search_depth: str = "basic") -> Dict[str, Any]:
        """Search the web via Tavily API.

        Args:
            query: The search query.
            max_results: Maximum number of results to return.
            search_depth: "basic" or "advanced".

        Returns:
            dict with keys: query, results (list of {title, url, content, score})
        """
        payload = {
            "api_key": self.api_key,
            "query": query,
            "max_results": max_results,
            "search_depth": search_depth
        }
        return self._request("/search", payload)

    def search_structured(self, query: str, **kwargs) -> List[SearchResult]:
        """Perform search and return list of SearchResult objects.
        
        Args:
            query: The search query.
            **kwargs: Additional arguments for search() (max_results, search_depth).
            
        Returns:
            List of SearchResult objects.
        """
        response = self.search(query, **kwargs)
        return self._parse_results(response.get("results", []))

    def _parse_results(self, results: List[Dict[str, Any]]) -> List[SearchResult]:
        """Parse raw API results into SearchResult objects.
        
        Args:
            results: List of raw result dictionaries from API.
            
        Returns:
            List of SearchResult objects.
        """
        parsed = []
        for res in results:
            try:
                parsed.append(SearchResult(
                    title=res.get("title", "Untitled"),
                    url=res.get("url", ""),
                    content=res.get("content", ""),
                    score=float(res.get("score", 0.0)),
                    raw_content=res.get("raw_content")
                ))
            except (TypeError, ValueError):
                # Handle malformed results gracefully
                continue
        return parsed

    def extract(self, url: str) -> Dict[str, Any]:
        """Extract content from a URL via Tavily.

        Args:
            url: The URL to extract content from.

        Returns:
            dict with keys: results (list of {url, raw_content})
        """
        payload = {
            "api_key": self.api_key,
            "urls": [url] if isinstance(url, str) else url
        }
        return self._request("/extract", payload)

    def research(self, query: str) -> Dict[str, Any]:
        """Perform deep research on a query (advanced search).

        Args:
            query: The search query.

        Returns:
            Comprehensive research results.
        """
        return self.search(query, search_depth="advanced", max_results=10)

    def _request(self, endpoint: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Make HTTP POST request to Tavily API.

        Args:
            endpoint: API endpoint (e.g., "/search")
            payload: JSON payload for the request.

        Returns:
            Parsed JSON response.

        Raises:
            RuntimeError: If request fails.
        """
        url = f"{self.BASE_URL.rstrip('/')}/{endpoint.lstrip('/')}"
        data = json.dumps(payload).encode("utf-8")
        
        req = urllib.request.Request(
            url,
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        try:
            with urllib.request.urlopen(req, timeout=30) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            error_body = e.read().decode("utf-8")
            try:
                error_json = json.loads(error_body)
                error_msg = error_json.get("detail", error_body)
            except Exception:
                error_msg = error_body
            raise RuntimeError(f"Tavily API error ({e.code}): {error_msg}")
        except urllib.error.URLError as e:
            raise RuntimeError(f"Tavily Network error: {e.reason}")
        except Exception as e:
            raise RuntimeError(f"Tavily Unexpected error: {str(e)}")


if __name__ == "__main__":
    # Quick sanity check
    try:
        client = TavilySearch()
        print(f"Client initialized successfully with key: {client.api_key[:8]}...")
    except ValueError as e:
        print(f"Initialization failed: {e}")
