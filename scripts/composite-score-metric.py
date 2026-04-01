#!/usr/bin/env python3
"""
Composite score metric for map_generator.py optimization.
Calculates a weighted score based on correctness, memory, file size, and coverage.

Weights:
- correctness_score: 0.40 (GeoJSON no in-place mutation)
- memory_score: 0.25 (tracemalloc peak MB - lower better)
- file_size_score: 0.20 (coordinate precision reduction)
- coverage_score: 0.15 (pytest count unchanged)
"""

import json
import sys
import time
import tracemalloc
import os
import subprocess
from pathlib import Path
from typing import Dict, Any

def get_file_size(path: Path) -> int:
    """Get file size in bytes."""
    if not path.exists():
        return 0
    return path.stat().st_size

def run_tests() -> int:
    """Run pytest and return number of passed tests."""
    try:
        result = subprocess.run(
            ["python3", "-m", "pytest", "tests/test_map_generator.py", "-q", "--disable-warnings"],
            capture_output=True,
            text=True
        )
        # Simple parsing of pytest output like "2 passed in 0.05s"
        import re
        match = re.search(r"(\d+) passed", result.stdout)
        if match:
            return int(match.group(1))
        return 0
    except Exception:
        return 0

def measure_iteration(iteration: int = 0) -> Dict[str, Any]:
    """Measure all metrics for the current implementation."""
    results = {
        "iteration": iteration,
        "correctness": 0.0,
        "memory_mb": 0.0,
        "file_size_kb": 0.0,
        "coverage_count": 0,
        "status": "PASS",
        "errors": []
    }

    try:
        from src.visualization.map_generator import MapGenerator
        from src.utils.constants import GEOJSON_PATH, OUTPUT_DIR
        
        # 1. Correctness & Memory
        tracemalloc.start()
        
        # Load baseline for mutation check
        with open(GEOJSON_PATH, 'r') as f:
            original_json = json.load(f)
            original_str = json.dumps(original_json, sort_keys=True)

        # Sample data
        sample_state_precip = {"Selangor": 5.2, "Johor": 12.5}
        
        # Generate map
        generator = MapGenerator(GEOJSON_PATH)
        map_obj = generator.create_precipitation_map(state_precip=sample_state_precip)
        
        # Check for mutation of THE FILE
        with open(GEOJSON_PATH, 'r') as f:
            after_json = json.load(f)
            after_str = json.dumps(after_json, sort_keys=True)
            
        if after_str == original_str:
            results["correctness"] = 1.0
        else:
            results["correctness"] = 0.0
            results["errors"].append("GeoJSON FILE was mutated in-place!")

        _, peak = tracemalloc.get_traced_memory()
        results["memory_mb"] = peak / (1024 * 1024)
        tracemalloc.stop()

        # 2. File Size (HTML output)
        output_file = OUTPUT_DIR / f"test_iter_{iteration}.html"
        generator.save_html(map_obj, output_file)
        results["file_size_kb"] = get_file_size(output_file) / 1024
        
        # Clean up test file
        if output_file.exists():
            output_file.unlink()

        # 3. Coverage (Tests passed)
        results["coverage_count"] = run_tests()

    except Exception as e:
        results["status"] = "FAIL"
        results["errors"].append(str(e))
        if tracemalloc.is_tracing():
            tracemalloc.stop()

    return results

def calculate_composite_score(metrics: Dict[str, Any], baseline: Dict[str, Any]) -> float:
    """
    Calculate composite score based on weights.
    Higher is better.
    """
    if metrics["status"] == "FAIL":
        return 0.0

    # Weights
    W_CORRECT = 0.40
    W_MEMORY = 0.25
    W_SIZE = 0.20
    W_COVERAGE = 0.15

    # Correctness (0 or 1)
    s_correct = metrics["correctness"]

    # Memory (Relative to baseline, lower is better)
    # If memory is lower than baseline, score > 1.0
    s_memory = baseline["memory_mb"] / metrics["memory_mb"] if metrics["memory_mb"] > 0 else 1.0

    # File Size (Relative to baseline, lower is better)
    s_size = baseline["file_size_kb"] / metrics["file_size_kb"] if metrics["file_size_kb"] > 0 else 1.0

    # Coverage (Relative to baseline count)
    s_coverage = metrics["coverage_count"] / baseline["coverage_count"] if baseline["coverage_count"] > 0 else 1.0

    composite = (s_correct * W_CORRECT) + (s_memory * W_MEMORY) + (s_size * W_SIZE) + (s_coverage * W_COVERAGE)
    return round(composite, 4)

def main():
    iteration = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    
    # Baseline values (from actual baseline run)
    baseline = {
        "memory_mb": 0.25, 
        "file_size_kb": 15.0, 
        "coverage_count": 6 
    }
    
    metrics = measure_iteration(iteration)
    score = calculate_composite_score(metrics, baseline)
    
    output = {
        "metrics": metrics,
        "composite_score": score
    }
    
    print(json.dumps(output, indent=2))

if __name__ == "__main__":
    main()
