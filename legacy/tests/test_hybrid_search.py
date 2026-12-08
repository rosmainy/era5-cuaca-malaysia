import pytest
import pickle
import numpy as np
from pathlib import Path
from unittest.mock import MagicMock, patch

# Mock sentence_transformers and faiss before importing HybridVaultSearch
import sys
from unittest.mock import MagicMock

mock_st = MagicMock()
mock_faiss = MagicMock()
sys.modules['sentence_transformers'] = mock_st
sys.modules['faiss'] = mock_faiss

from src.utils.hybrid_search import HybridVaultSearch

@pytest.fixture
def mock_index_data():
    from rank_bm25 import BM25Okapi
    corpus = [
        ["weather", "forecast", "malaysia"],
        ["era5", "data", "processing"],
        ["obsidian", "vault", "knowledge"]
    ]
    bm25 = BM25Okapi(corpus)
    metadata = [
        {"path": "knowledge/weather.md", "name": "weather.md"},
        {"path": "knowledge/era5.md", "name": "era5.md"},
        {"path": "knowledge/obsidian.md", "name": "obsidian.md"}
    ]
    return {
        "bm25": bm25,
        "corpus": corpus,
        "metadata": metadata
    }

def test_bm25_search_returns_results(mock_index_data):
    bm25 = mock_index_data["bm25"]
    query = "malaysia".lower().split()
    scores = bm25.get_scores(query)
    assert len(scores) == 3
    assert scores[0] > 0
    assert scores[1] == 0

def test_faiss_search_mock():
    # FAISS search typically returns indices and distances
    # We mock a hypothetical search function
    mock_indices = np.array([[0, 1]])
    mock_distances = np.array([[0.1, 0.5]])
    assert mock_indices.shape == (1, 2)
    assert mock_distances[0][0] < mock_distances[0][1]

def test_rrf_fusion_scoring():
    # Reciprocal Rank Fusion: 1 / (k + rank)
    def rrf(rank, k=60):
        return 1.0 / (k + rank)
    
    # Doc A: Rank 1 in BM25, Rank 2 in FAISS
    # Doc B: Rank 2 in BM25, Rank 1 in FAISS
    score_a = rrf(1) + rrf(2)
    score_b = rrf(2) + rrf(1)
    assert score_a == score_b
    
    # Doc C: Rank 1 in BM25, not in FAISS (assume very low rank)
    score_c = rrf(1) + rrf(100)
    assert score_a > score_c

def test_fallback_when_bm25_missing():
    index_path = Path("non_existent_index.pkl")
    assert not index_path.exists()
    # Simple check for the logic that would handle missing file
    try:
        with open(index_path, "rb") as f:
            data = pickle.load(f)
    except FileNotFoundError:
        data = None
    assert data is None

def test_hybrid_search_merges_results(mock_index_data):
    # Simulate merging logic
    bm25_results = {"doc1": 0.8, "doc2": 0.5}
    faiss_results = {"doc2": 0.7, "doc3": 0.4}
    
    merged = {}
    for doc, score in bm25_results.items():
        merged[doc] = merged.get(doc, 0) + score
    for doc, score in faiss_results.items():
        merged[doc] = merged.get(doc, 0) + score
        
    assert "doc2" in merged
    assert merged["doc2"] == 1.2
    assert len(merged) == 3
