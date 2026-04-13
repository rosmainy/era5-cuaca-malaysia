import json
import logging
import time
import os
from typing import List, Dict, Any

from src.utils.hybrid_search import HybridVaultSearch

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class RAGEvaluator:
    """Evaluator for RAG (Retrieval-Augmented Generation) precision."""

    def __init__(self, search_engine: HybridVaultSearch):
        self.search_engine = search_engine

    def evaluate(self, test_cases: List[Dict[str, Any]], top_k: int = 5, method: str = "hybrid") -> Dict[str, Any]:
        """Evaluate the search engine against a set of test cases.

        Args:
            test_cases: List of dicts with 'query' and 'expected_path'.
            top_k: Number of results to consider for metrics.
            method: Search method to use.

        Returns:
            Dict containing evaluation metrics.
        """
        hits_at_1 = 0
        hits_at_5 = 0
        reciprocal_ranks = []
        total_cases = len(test_cases)
        
        start_time = time.time()
        
        results_log = []

        for case in test_cases:
            query = case['query']
            expected_path = case['expected_path']
            
            # Perform search
            search_results = self.search_engine.search(query, top_k=top_k, method=method)
            
            found_at_rank = -1
            for i, result in enumerate(search_results):
                # Normalize paths for comparison
                result_path = self.search_engine._normalize_path(result['path'])
                norm_expected = self.search_engine._normalize_path(expected_path)
                
                if result_path == norm_expected:
                    found_at_rank = i + 1
                    break
            
            if found_at_rank == 1:
                hits_at_1 += 1
            
            if 1 <= found_at_rank <= 5:
                hits_at_5 += 1
            
            rr = 1.0 / found_at_rank if found_at_rank > 0 else 0.0
            reciprocal_ranks.append(rr)
            
            results_log.append({
                "query": query,
                "expected": expected_path,
                "found_at_rank": found_at_rank,
                "top_result": search_results[0]['path'] if search_results else "NONE"
            })

        end_time = time.time()
        
        metrics = {
            "total_cases": total_cases,
            "hit_rate_at_1": hits_at_1 / total_cases if total_cases > 0 else 0,
            "hit_rate_at_5": hits_at_5 / total_cases if total_cases > 0 else 0,
            "mrr": sum(reciprocal_ranks) / total_cases if total_cases > 0 else 0,
            "avg_latency": (end_time - start_time) / total_cases if total_cases > 0 else 0,
            "details": results_log
        }
        
        return metrics

def run_benchmark():
    """Run a standard benchmark for FalakTech Vault."""
    search_engine = HybridVaultSearch()
    evaluator = RAGEvaluator(search_engine)
    
    # Define standard test cases based on known vault content
    test_cases = [
        {"query": "bagaimana proses agregasi data ERA5 ensemble?", "expected_path": "knowledge/30-engine/SOP-ERA5.md"},
        {"query": "standard pemprosesan data geospatial", "expected_path": "knowledge/30-engine/SOP-GIS.md"},
        {"query": "apa itu AAAK memory pattern?", "expected_path": "knowledge/30-engine/aaak-memory-pattern.md"},
        {"query": "cara set up WSL2 Mirrored Networking", "expected_path": "knowledge/30-engine/wsl-performance-optimization.md"},
        {"query": "pelajaran tentang Sentinel-1 SAR flood", "expected_path": "knowledge/30-engine/SOP-GIS.md"},
        {"query": "utility score pipeline doctor", "expected_path": "knowledge/30-engine/rules/rules-testing.md"}, # Placeholder
        {"query": "Zero Trust Agent Communication", "expected_path": "knowledge/30-engine/pydantic-validation-pattern.md"},
        {"query": "Context Rot solution GSD", "expected_path": "knowledge/30-engine/gsd-context-management.md"},
        {"query": "Dynamic Dispatcher cell_methods", "expected_path": "knowledge/30-engine/SOP-ERA5.md"},
        {"query": "Urban SAR Dynamic Penalty", "expected_path": "knowledge/30-engine/SOP-GIS.md"}
    ]
    
    methods = ["hybrid", "faiss", "bm25", "obsidian"]
    all_metrics = {}
    
    print("\n" + "="*60)
    print("🚀 FALAKTECH RAG EVALUATION BENCHMARK")
    print("="*60)
    print(f"{'Method':<10} | {'Hit@1':<8} | {'Hit@5':<8} | {'MRR':<8} | {'Latency':<8}")
    print("-" * 60)
    
    for method in methods:
        try:
            metrics = evaluator.evaluate(test_cases, method=method)
            all_metrics[method] = {
                "hit_rate_at_1": metrics["hit_rate_at_1"],
                "hit_rate_at_5": metrics["hit_rate_at_5"],
                "mrr": metrics["mrr"],
                "avg_latency": metrics["avg_latency"]
            }
            print(f"{method:<10} | {metrics['hit_rate_at_1']:>7.1%} | {metrics['hit_rate_at_5']:>7.1%} | {metrics['mrr']:>7.4f} | {metrics['avg_latency']:>7.4f}s")
        except Exception as e:
            print(f"{method:<10} | FAILED: {str(e)[:40]}")

    print("="*60)
    
    # Save results to JSON
    os.makedirs("reports", exist_ok=True)
    report_path = "reports/rag_eval_results.json"
    with open(report_path, "w") as f:
        json.dump(all_metrics, f, indent=4)
    print(f"\nReport saved to: {report_path}")

    # Display detailed hybrid results for debugging
    hybrid_metrics = evaluator.evaluate(test_cases, method="hybrid")
    print("\nDetailed Hybrid Analysis:")
    for detail in hybrid_metrics['details']:
        status = "✅" if detail['found_at_rank'] > 0 else "❌"
        rank_str = f"Rank: {detail['found_at_rank']}" if detail['found_at_rank'] > 0 else "NOT FOUND"
        print(f"{status} {detail['query'][:50]:<50} -> {rank_str}")

if __name__ == "__main__":
    run_benchmark()
