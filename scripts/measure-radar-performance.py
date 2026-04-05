#!/usr/bin/env python3
"""
Autonomous measurement script for radar_processor.py optimization.
Used by autoresearch loop to measure iteration quality.

Usage: python scripts/measure-radar-performance.py [iteration_number]
Output: JSON with performance metrics
"""

import json
import sys
import time
import numpy as np
import xarray as xr
from pathlib import Path

def generate_mock_era5_dataset() -> xr.Dataset:
    """Generate a mock xarray dataset simulating an ERA5 NetCDF over Malaysia."""
    # Approximate bounds for Malaysia: Lat 0 to 8 N, Lon 99 to 120 E
    # 0.25 degree resolution
    lats = np.arange(0, 8.25, 0.25)
    lons = np.arange(99, 120.25, 0.25)
    
    # Random precipitation data
    np.random.seed(42) # Consistent for tests
    data = np.random.rand(len(lats), len(lons)) * 0.05 # Meters
    
    ds = xr.Dataset(
        data_vars=dict(
            tp=(["latitude", "longitude"], data)
        ),
        coords=dict(
            longitude=(["longitude"], lons),
            latitude=(["latitude"], lats)
        )
    )
    return ds

def measure_radar_aggregation(iteration: int = 0) -> dict:
    """
    Measure radar aggregation performance by state.
    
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
        from src.processing.radar_processor import RadarProcessor
        from src.processing.geojson_handler import GeoJSONHandler
        from src.utils.constants import GEOJSON_PATH
        
        # Load Handler
        handler = GeoJSONHandler(GEOJSON_PATH)
        processor = RadarProcessor(handler)
        
        # Generate Grid Data
        dataset = generate_mock_era5_dataset()
        
        # Start timing (exclude setup times)
        start = time.perf_counter()
        
        # Aggregate
        state_averages = processor.aggregate_by_state(dataset)
        
        # Validation
        if len(state_averages) < 13:
            raise ValueError(f"Too few states detected: {len(state_averages)}")
            
        # Stop timing
        elapsed = time.perf_counter() - start
        
        return {
            "iteration": iteration,
            "elapsed_seconds": round(elapsed, 4),
            "status": "PASS",
            "message": f"Radar aggregated in {elapsed:.4f}s"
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
    result = measure_radar_aggregation(iteration)
    print(json.dumps(result))

if __name__ == "__main__":
    main()
