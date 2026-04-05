"""Hybrid search combining FAISS (semantic) + BM25 (keyword) via Reciprocal Rank Fusion."""

import os
import pickle
import logging
from typing import List, Dict, Any, Optional

from rank_bm25 import BM25Okapi
from src.utils.faiss_vault_search import FaissVaultSearch

logger = logging.getLogger(__name__)


class HybridVaultSearch:
    """Combines FAISS semantic search with BM25 keyword search using RRF."""

    def __init__(
        self,
        faiss_index_path: str = "models/faiss_vault_index.bin",
        bm25_index_path: str = "models/bm25_vault_index.pkl",
        model_name: str = "all-MiniLM-L6-v2",
    ) -> None:
        """Initialize hybrid search with optional FAISS and BM25 indexes.

        Args:
            faiss_index_path: Path to FAISS index file.
            bm25_path: Path to BM25 pickle file.
            model_name: SentenceTransformer model for FAISS embeddings.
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

    def search(
        self, query: str, top_k: int = 5, method: str = "hybrid", weights: Optional[Dict[str, float]] = None
    ) -> List[Dict[str, Any]]:
        """Search using specified method.

        Args:
            query: Search query string.
            top_k: Number of results to return.
            method: Search method - 'faiss', 'bm25', or 'hybrid'.
            weights: Optional weights for hybrid method.

        Returns:
            List of result dicts with keys: path, name, score, rank.
        """
        if method == "faiss":
            return self._faiss_search(query, top_k)
        if method == "bm25":
            return self._bm25_search(query, top_k)

        # Hybrid: combine both via RRF
        faiss_results = self._faiss_search(query, top_k * 2) if self._faiss else []
        bm25_results = self._bm25_search(query, top_k * 2) if self._bm25 else []
        return self._rrf_fusion(faiss_results, bm25_results, k=60, weights=weights)[:top_k]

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