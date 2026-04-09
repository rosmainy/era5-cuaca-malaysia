"""Hybrid search combining FAISS (semantic) + BM25 (keyword) via Reciprocal Rank Fusion."""

import os
import pickle
import logging
from typing import List, Dict, Any, Optional

from rank_bm25 import BM25Okapi
from src.utils.faiss_vault_search import FaissVaultSearch
from src.utils.obsidian_search import ObsidianVaultSearch
from src.utils.vault_api import VaultApiClient

logger = logging.getLogger(__name__)


class HybridVaultSearch:
    """Combines FAISS semantic search with BM25 keyword search and Obsidian REST search using RRF."""

    def __init__(
        self,
        faiss_index_path: str = "models/faiss_vault_index.bin",
        bm25_index_path: str = "models/bm25_vault_index.pkl",
        model_name: str = "all-MiniLM-L6-v2",
        obsidian_base_url: str = "http://127.0.0.1:27123",
    ) -> None:
        """Initialize hybrid search with FAISS, BM25, and Obsidian providers.

        Args:
            faiss_index_path: Path to FAISS index file.
            bm25_index_path: Path to BM25 pickle file.
            model_name: SentenceTransformer model for FAISS embeddings.
            obsidian_base_url: Base URL for Obsidian REST API.
        """
        self.faiss_index_path = faiss_index_path
        self.bm25_index_path = bm25_index_path

        # FAISS search via composition
        self._faiss: Optional[FaissVaultSearch] = None
        if os.path.exists(faiss_index_path):
            try:
                self._faiss = FaissVaultSearch(
                    model_name=model_name,
                    index_path=faiss_index_path,
                    metadata_path="models/vault_metadata.yaml",
                )
                logger.info("FAISS index loaded successfully")
            except Exception as e:
                logger.warning(f"Failed to load FAISS index: {e}")

        # BM25 index
        self._bm25: Optional[BM25Okapi] = None
        self._bm25_metadata: List[Dict[str, str]] = []
        if os.path.exists(bm25_index_path):
            try:
                with open(bm25_index_path, "rb") as f:
                    data = pickle.load(f)
                    self._bm25 = data["bm25"]
                    self._bm25_metadata = data["metadata"]
                logger.info("BM25 index loaded successfully")
            except Exception as e:
                logger.warning(f"Failed to load BM25 index: {e}")

        # Obsidian REST search & Client
        self._vault_client = VaultApiClient(base_url=obsidian_base_url)
        self._obsidian = ObsidianVaultSearch(base_url=obsidian_base_url)
        
        if self._vault_client.is_available():
            logger.info("Obsidian REST API connected successfully (Precision Boost ACTIVE)")
        else:
            logger.info("Obsidian REST API is currently offline (fallback to FAISS+BM25)")

    def get_content(self, path: str) -> Optional[str]:
        """Fetch content for a result, preferring live Obsidian API for precision."""
        return self._vault_client.get_file_content(path)

    def search(
        self, query: str, top_k: int = 5, method: str = "hybrid", weights: Optional[Dict[str, float]] = None
    ) -> List[Dict[str, Any]]:
        """Search using specified method.

        Args:
            query: Search query string.
            top_k: Number of results to return.
            method: Search method - 'faiss', 'bm25', 'obsidian' or 'hybrid'.
            weights: Optional weights for hybrid method, e.g., {'faiss': 0.5, 'bm25': 0.3, 'obsidian': 0.2}.

        Returns:
            List of result dicts with keys: path, name, score, rank.
        """
        if method == "faiss":
            return self._faiss_search(query, top_k)
        if method == "bm25":
            return self._bm25_search(query, top_k)
        if method == "obsidian":
            return self._obsidian.search(query, top_k)

        # Hybrid: combine all available via RRF
        faiss_results = self._faiss_search(query, top_k * 2) if self._faiss else []
        bm25_results = self._bm25_search(query, top_k * 2) if self._bm25 else []
        
        # Obsidian results (REST API)
        obsidian_results = []
        try:
            if self._obsidian.is_available():
                obsidian_results = self._obsidian.search(query, top_k * 2)
            else:
                logger.info("Obsidian REST API offline. Skipping REST results in hybrid.")
        except Exception as e:
            logger.error(f"Failed to fetch Obsidian REST results: {e}")
        
        # Triple-Hybrid Fusion
        return self._rrf_fusion_tri(faiss_results, bm25_results, obsidian_results, k=60, weights=weights)[:top_k]

    def _rrf_fusion_tri(
        self, 
        faiss_results: List[Dict], 
        bm25_results: List[Dict], 
        obsidian_results: List[Dict],
        k: int = 60, 
        weights: Optional[Dict[str, float]] = None
    ) -> List[Dict[str, Any]]:
        """Combine results from three sources using Weighted RRF."""
        w_faiss = weights.get('faiss', 0.4) if weights else 0.4
        w_bm25 = weights.get('bm25', 0.3) if weights else 0.3
        w_obsidian = weights.get('obsidian', 0.3) if weights else 0.3
        
        combined_scores: Dict[str, float] = {}
        path_to_result: Dict[str, Dict] = {}
        
        # Sources and their respective weights
        sources = [
            (faiss_results, w_faiss),
            (bm25_results, w_bm25),
            (obsidian_results, w_obsidian)
        ]
        
        for results, weight in sources:
            for r in results:
                # Key normalization: obsidian might return relative paths from vault root
                # whereas FAISS/BM25 might use knowledge/ prefix. 
                # We normalize to ensure matches.
                key = r["path"]
                if not key.startswith("knowledge/") and not key.startswith("./knowledge/"):
                     # Check if it should have knowledge/ prefix
                     # (Simple heuristic for this project)
                     if os.path.exists(os.path.join("knowledge", key)):
                         key = os.path.join("knowledge", key)

                combined_scores[key] = combined_scores.get(key, 0.0) + weight * (1.0 / (k + r["rank"]))
                if key not in path_to_result:
                    path_to_result[key] = r.copy()
                    path_to_result[key]["path"] = key # Use normalized path
        
        sorted_keys = sorted(combined_scores.keys(), key=lambda x: combined_scores[x], reverse=True)
        return [{**path_to_result[path], "score": combined_scores[path], "rank": i}
                for i, path in enumerate(sorted_keys)]

    def _rrf_fusion(
        self, faiss_results: List[Dict], bm25_results: List[Dict], k: int = 60, weights: Optional[Dict[str, float]] = None
    ) -> List[Dict[str, Any]]:
        """Combine results using Reciprocal Rank Fusion or Weighted Scoring.
        
        Args:
            faiss_results: Results from FAISS search.
            bm25_results: Results from BM25 search.
            k: Smoothing constant for RRF.
            weights: Optional weights for each method, e.g., {'faiss': 0.7, 'bm25': 0.3}.
        """
        if weights:
            # Weighted Scoring implementation
            combined_scores: Dict[str, float] = {}
            path_to_result: Dict[str, Dict] = {}
            
            # Normalize FAISS scores (distances usually) - higher is better for this logic
            # Note: FAISS distances in FaissVaultSearch are L2 by default, so lower is better.
            # We need to invert them or use ranks if we want a generic weighted approach.
            # For simplicity, we'll use weighted RRF if weights are provided.
            w_faiss = weights.get('faiss', 0.5)
            w_bm25 = weights.get('bm25', 0.5)
            
            for r in faiss_results:
                key = r["path"]
                combined_scores[key] = combined_scores.get(key, 0.0) + w_faiss * (1.0 / (k + r["rank"]))
                path_to_result[key] = r
                
            for r in bm25_results:
                key = r["path"]
                combined_scores[key] = combined_scores.get(key, 0.0) + w_bm25 * (1.0 / (k + r["rank"]))
                if key not in path_to_result:
                    path_to_result[key] = r
            
            sorted_keys = sorted(combined_scores.keys(), key=lambda x: combined_scores[x], reverse=True)
            return [{**path_to_result[path], "score": combined_scores[path], "rank": i}
                    for i, path in enumerate(sorted_keys)]

        # Default RRF Fusion
        rrf_scores: Dict[str, float] = {}
        path_to_result: Dict[str, Dict] = {r["path"]: r for r in faiss_results}

        for r in faiss_results + bm25_results:
            key = r["path"]
            rrf_scores[key] = rrf_scores.get(key, 0.0) + 1.0 / (k + r["rank"])
            if key not in path_to_result:
                path_to_result[key] = r

        sorted_keys = sorted(rrf_scores.keys(), key=lambda x: rrf_scores[x], reverse=True)
        return [{**path_to_result[path], "score": rrf_scores[path], "rank": i}
                for i, path in enumerate(sorted_keys)]

    def _faiss_search(self, query: str, top_k: int) -> List[Dict[str, Any]]:
        """Perform FAISS semantic search."""
        if not self._faiss:
            logger.warning("FAISS index not available")
            return []

        try:
            results = self._faiss.search(query, top_k)
            return [
                {
                    "path": r.get("path", ""),
                    "name": r.get("name", ""),
                    "score": r.get("score", 0.0),
                    "rank": i,
                }
                for i, r in enumerate(results)
            ]
        except Exception as e:
            logger.error(f"FAISS search failed: {e}")
            return []

    def _bm25_search(self, query: str, top_k: int) -> List[Dict[str, Any]]:
        """Perform BM25 keyword search."""
        if not self._bm25:
            logger.warning("BM25 index not available")
            return []

        try:
            tokens = query.lower().split()
            scores = self._bm25.get_scores(tokens)
            top_indices = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[
                :top_k
            ]
            return [
                {
                    "path": self._bm25_metadata[i]["path"],
                    "name": self._bm25_metadata[i]["name"],
                    "score": float(scores[i]),
                    "rank": rank,
                }
                for rank, i in enumerate(top_indices)
            ]
        except Exception as e:
            logger.error(f"BM25 search failed: {e}")
            return []

    def _rrf_fusion(
        self, faiss_results: List[Dict], bm25_results: List[Dict], k: int = 60, weights: Optional[Dict[str, float]] = None
    ) -> List[Dict[str, Any]]:
        """Combine results using Reciprocal Rank Fusion or Weighted Scoring.
        
        Args:
            faiss_results: Results from FAISS search.
            bm25_results: Results from BM25 search.
            k: Smoothing constant for RRF.
            weights: Optional weights for each method, e.g., {'faiss': 0.7, 'bm25': 0.3}.
        """
        if weights:
            # Weighted Scoring implementation
            combined_scores: Dict[str, float] = {}
            path_to_result: Dict[str, Dict] = {}
            
            # Normalize FAISS scores (distances usually) - higher is better for this logic
            # Note: FAISS distances in FaissVaultSearch are L2 by default, so lower is better.
            # We need to invert them or use ranks if we want a generic weighted approach.
            # For simplicity, we'll use weighted RRF if weights are provided.
            w_faiss = weights.get('faiss', 0.5)
            w_bm25 = weights.get('bm25', 0.5)
            
            for r in faiss_results:
                key = r["path"]
                combined_scores[key] = combined_scores.get(key, 0.0) + w_faiss * (1.0 / (k + r["rank"]))
                path_to_result[key] = r
                
            for r in bm25_results:
                key = r["path"]
                combined_scores[key] = combined_scores.get(key, 0.0) + w_bm25 * (1.0 / (k + r["rank"]))
                if key not in path_to_result:
                    path_to_result[key] = r
            
            sorted_keys = sorted(combined_scores.keys(), key=lambda x: combined_scores[x], reverse=True)
            return [{**path_to_result[path], "score": combined_scores[path], "rank": i}
                    for i, path in enumerate(sorted_keys)]

        # Default RRF Fusion
        rrf_scores: Dict[str, float] = {}
        path_to_result: Dict[str, Dict] = {r["path"]: r for r in faiss_results}

        for r in faiss_results + bm25_results:
            key = r["path"]
            rrf_scores[key] = rrf_scores.get(key, 0.0) + 1.0 / (k + r["rank"])
            if key not in path_to_result:
                path_to_result[key] = r

        sorted_keys = sorted(rrf_scores.keys(), key=lambda x: rrf_scores[x], reverse=True)
        return [{**path_to_result[path], "score": rrf_scores[path], "rank": i}
                for i, path in enumerate(sorted_keys)]