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

    def _normalize_path(self, path: str) -> str:
        """Normalize path to ensure consistency across search providers."""
        # Standardize separators to forward slashes (Unix-style)
        path = str(path).replace('\\', '/')
        
        if path.startswith("./"):
            path = path[2:]
        if not path.startswith("knowledge/"):
            # Check if it's already a relative path from vault root
            return f"knowledge/{path}"
        return path

    def _rrf_fusion(
        self,
        results_with_weights: List[tuple[List[Dict[str, Any]], float]],
        k: int = 60,
    ) -> List[Dict[str, Any]]:
        """Perform Reciprocal Rank Fusion on multiple result sets.

        Args:
            results_with_weights: List of (results_list, weight) tuples.
            k: RRF smoothing constant.

        Returns:
            Fused results sorted by score.
        """
        combined_scores: Dict[str, float] = {}
        path_to_result: Dict[str, Dict[str, Any]] = {}

        for results, weight in results_with_weights:
            for r in results:
                raw_path = r.get("path", "")
                norm_path = self._normalize_path(raw_path)
                
                # Calculate RRF score contribution
                rank = r.get("rank", 0)
                score = weight * (1.0 / (k + rank))
                
                # [BOOST] AAAK (Atomic-Associative-Archive-Knowledge) Memory Distillation
                # Distilled memory is usually more precise ground truth
                if "aaak" in norm_path.lower():
                    score *= 1.2
                
                # [BOOST] Lessons and Rules
                if "lessons.md" in norm_path.lower() or "rules/" in norm_path.lower() or "sop-" in norm_path.lower():
                    score *= 1.1

                combined_scores[norm_path] = combined_scores.get(norm_path, 0.0) + score
                
                if norm_path not in path_to_result:
                    # Keep the first result metadata we find, but update path to normalized
                    path_to_result[norm_path] = r.copy()
                    path_to_result[norm_path]["path"] = norm_path
                    # Ensure name is updated if it was just a filename
                    if "name" not in path_to_result[norm_path] or not path_to_result[norm_path]["name"]:
                         path_to_result[norm_path]["name"] = os.path.basename(norm_path)

        # Sort by score descending
        sorted_paths = sorted(combined_scores.keys(), key=lambda x: combined_scores[x], reverse=True)
        
        return [
            {**path_to_result[p], "score": combined_scores[p], "rank": i}
            for i, p in enumerate(sorted_paths)
        ]

    def search(
        self, query: str, top_k: int = 5, method: str = "hybrid", weights: Optional[Dict[str, float]] = None
    ) -> List[Dict[str, Any]]:
        """Search using specified method.

        Args:
            query: Search query string.
            top_k: Number of results to return.
            method: Search method - 'faiss', 'bm25', 'obsidian' or 'hybrid'.
            weights: Optional weights for hybrid method.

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
        sources = []
        
        # 1. FAISS
        if self._faiss:
            w = weights.get("faiss", 0.4) if weights else 0.4
            sources.append((self._faiss_search(query, top_k * 2), w))
            
        # 2. BM25
        if self._bm25:
            w = weights.get("bm25", 0.3) if weights else 0.3
            sources.append((self._bm25_search(query, top_k * 2), w))
            
        # 3. Obsidian REST
        try:
            if self._obsidian.is_available():
                w = weights.get("obsidian", 0.3) if weights else 0.3
                sources.append((self._obsidian.search(query, top_k * 2), w))
            else:
                logger.info("Obsidian REST API offline. Skipping REST results in hybrid.")
        except Exception as e:
            logger.error(f"Failed to fetch Obsidian REST results: {e}")

        if not sources:
            return []
            
        return self._rrf_fusion(sources, k=60)[:top_k]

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
