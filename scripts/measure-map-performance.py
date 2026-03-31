#!/usr/bin/env python3
"""
Autonomous measurement script for map_generator.py optimization.
Used by autoresearch loop to measure iteration quality.

Usage: python scripts/measure-map-performance.py [iteration_number]
Output: JSON with performance metrics
"""

import json
import sys
import time
from pathlib import Path

def measure_map_generation(iteration: int = 0) -> dict:
    """
    Measure map generation performance.
    
    Args:
        iteration: Iteration number for tracking
        
    Returns:
        dict with keys:
        - iteration: iteration number
        - elapsed_seconds: time in seconds (float)
        - status: "PASS" or "FAIL"
        - message: human-readable message
    """
    try:
        # Import here to measure actual code time, not import time
        from src.visualization.map_generator import MapGenerator
        from src.utils.constants import GEOJSON_PATH
        
        # Sample data for Malaysia states
        sample_state_precip = {
            "Selangor": 5.2,
            "Johor": 12.5,
            "Kedah": 0.0,
            "Kelantan": 3.1,
            "Melaka": 1.5,
            "Negeri Sembilan": 2.2,
            "Pahang": 8.4,
            "Perak": 4.6,
            "Perlis": 0.0,
            "Pulau Pinang": 2.0,
            "Sabah": 15.2,
            "Sarawak": 20.5,
            "Terengganu": 5.5,
            "Wilayah Persekutuan Kuala Lumpur": 7.8,
            "Wilayah Persekutuan Labuan": 0.5,
            "Wilayah Persekutuan Putrajaya": 6.2
        }
        
        # Start timing (exclude imports)
        start = time.perf_counter()
        
        # Generate map
        generator = MapGenerator(GEOJSON_PATH)
        map_obj = generator.create_precipitation_map(
            state_precip=sample_state_precip
        )
        
        # Stop timing
        elapsed = time.perf_counter() - start
        
        return {
            "iteration": iteration,
            "elapsed_seconds": round(elapsed, 4),
            "status": "PASS",
            "message": f"Map generated in {elapsed:.4f}s"
        }
        
    except Exception as e:
        return {
            "iteration": iteration,
            "elapsed_seconds": None,
            "status": "FAIL",
            "message": f"Error: {str(e)}"
        }

def main():
    """CLI entry point."""
    iteration = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    result = measure_map_generation(iteration)
    print(json.dumps(result))

if __name__ == "__main__":
    main()
