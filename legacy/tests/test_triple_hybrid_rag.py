import logging
import sys
import os
from src.utils.hybrid_search import HybridVaultSearch

# Setup logging to see what's happening
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

def test_triple_hybrid_search():
    print("\n--- Testing Triple-Hybrid RAG (FAISS + BM25 + Obsidian REST) ---\n")
    
    # Initialize searcher
    # By default, it will look for Obsidian at 127.0.0.1:27123
    searcher = HybridVaultSearch()
    
    query = "ERA5 data processing"
    print(f"Query: '{query}'\n")
    
    # Test Individual Methods first
    print("1. Testing FAISS search...")
    faiss_res = searcher.search(query, top_k=3, method="faiss")
    for r in faiss_res:
        print(f"   [{r['score']:.4f}] {r['path']}")
    
    print("\n2. Testing BM25 search...")
    bm25_res = searcher.search(query, top_k=3, method="bm25")
    for r in bm25_res:
        print(f"   [{r['score']:.4f}] {r['path']}")

    print("\n3. Testing Obsidian REST search...")
    if searcher._obsidian.is_available():
        obs_res = searcher.search(query, top_k=3, method="obsidian")
        for r in obs_res:
            print(f"   [{r['score']:.4f}] {r['path']}")
    else:
        print("   SKIPPED: Obsidian REST API is offline.")

    print("\n4. Testing TRIPLE-HYBRID fusion...")
    hybrid_res = searcher.search(query, top_k=5, method="hybrid")
    for r in hybrid_res:
        print(f"   [{r['score']:.4f}] {r['path']} (Method: Hybrid)")

    if hybrid_res:
        print("\n✅ Triple-Hybrid RAG test COMPLETED.")
    else:
        print("\n❌ Triple-Hybrid RAG test FAILED (No results).")

if __name__ == "__main__":
    test_triple_hybrid_search()
