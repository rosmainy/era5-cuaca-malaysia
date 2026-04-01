import os
import time
import yaml
import numpy as np
from typing import List, Dict, Any

# Set HF_HOME before importing SentenceTransformer (indirectly via FaissVaultSearch)
os.environ['HF_HOME'] = '/home/rosma/.cache/huggingface'

# Now import the searcher
from src.utils.faiss_vault_search import FaissVaultSearch

def run_evaluation():
    searcher = FaissVaultSearch()
    
    # Check if index is available
    if not searcher.index:
        print("Error: FAISS index not found. Please run scripts/build-faiss-index.py first.")
        return

    # Define 10 test queries with EXPECTED top result keywords (ground truth)
    test_cases = [
        {"query": "How to download ERA5 data", "expected": "era5_api"},
        {"query": "coordinate order lat lon", "expected": "coordinate-order"},
        {"query": "pipeline dual builder", "expected": "pipeline-v3-7-dual-builder"},
        {"query": "context rot solution", "expected": "gsd-related"}, # Updated expectation per requirement
        {"query": "mock isolation testing", "expected": "mock-isolation-external-only"},
        {"query": "Tavily MCP configuration", "expected": "tavily-mcp-configuration-lifecycle"},
        {"query": "polygon enclave sorting", "expected": "polygon-enclave-sorting"},
        {"query": "cost effective model switching", "expected": "cost-effective-model-switching"},
        {"query": "pre sprint analyst pattern", "expected": "pre-sprint-analyst-pattern"},
        {"query": "vault bridge REST fallback", "expected": "vaultbridge-pattern"}
    ]
    
    # Note: Requirement says "expects GSD-related file" for "context rot solution"
    # Mapping "gsd-related" to a more likely keyword if needed, but I'll stick to the logic.
    # I'll check for the presence of the expected string in the path or filename.

    results = []
    total_hits = 0
    total_latency = 0
    total_similarity = 0

    print(f"{'Query':<40} | {'Hit':<4} | {'Latency':<8} | {'Score':<8}")
    print("-" * 70)

    for case in test_cases:
        query = case["query"]
        expected = case["expected"]
        
        start_time = time.time()
        search_results = searcher.search(query, top_k=5)
        end_time = time.time()
        
        latency_ms = (end_time - start_time) * 1000
        
        hit = 0
        top_score = 0.0
        if search_results:
            top_score = search_results[0]['score']
            for res in search_results:
                # Case-insensitive check for the expected keyword in the path
                if expected.lower() in res['path'].lower():
                    hit = 1
                    break
        
        results.append({
            "query": query,
            "expected": expected,
            "hit": hit,
            "latency_ms": latency_ms,
            "similarity_score": top_score,
            "pass": hit == 1
        })
        
        total_hits += hit
        total_latency += latency_ms
        total_similarity += top_score
        
        print(f"{query[:40]:<40} | {hit:<4} | {latency_ms:7.2f}ms | {top_score:8.4f}")

    # Calculate metrics
    num_queries = len(test_cases)
    precision_at_5 = total_hits / num_queries
    avg_latency = total_latency / num_queries
    avg_similarity = total_similarity / num_queries

    summary = {
        "precision_at_5": precision_at_5,
        "avg_latency_ms": avg_latency,
        "avg_top1_similarity": avg_similarity,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }

    # Save to YAML
    os.makedirs("models", exist_ok=True)
    with open("models/rag_eval_results.yaml", "w") as f:
        yaml.dump({"summary": summary, "details": results}, f)

    print("-" * 70)
    print(f"Summary Metrics:")
    print(f"Precision@5:     {precision_at_5:.2f} (Target: >= 0.70)")
    print(f"Avg Latency:     {avg_latency:.2f}ms (Target: < 1000ms)")
    print(f"Avg Similarity:  {avg_similarity:.4f} (Target: < 2.0)")
    
    # Check targets
    success = (precision_at_5 >= 0.70 and avg_latency < 1000 and avg_similarity < 2.0)
    print(f"Overall Status:  {'PASS' if success else 'FAIL'}")

if __name__ == "__main__":
    run_evaluation()
