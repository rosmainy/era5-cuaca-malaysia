#!/usr/bin/env python3
"""
Benchmark script to compare Abstract CLI (Rust) vs Node.js execution.
FalakTech Session 70 Integrity Check.
"""

import subprocess
import time
import json
from pathlib import Path

def run_benchmark():
    # 1. Abstract CLI (Rust)
    start_rust = time.perf_counter()
    # Running 'abstract --version' as a simple execution test
    # Or 'abstract memory show' if available
    subprocess.run(["abstract", "--version"], capture_output=True)
    end_rust = time.perf_counter()
    rust_time = (end_rust - start_rust) * 1000 # ms
    
    # 2. Node.js
    start_node = time.perf_counter()
    # Running 'node --version' as a simple execution test
    subprocess.run(["node", "--version"], capture_output=True)
    end_node = time.perf_counter()
    node_time = (end_node - start_node) * 1000 # ms
    
    # 3. Ratio
    ratio = node_time / rust_time if rust_time > 0 else 0
    
    results = {
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "abstract_rust_ms": round(rust_time, 2),
        "node_js_ms": round(node_time, 2),
        "speedup_factor": round(ratio, 2)
    }
    
    # Archive result
    output_path = Path("output/benchmark_abstract_v3.txt")
    output_path.parent.mkdir(exist_ok=True)
    with open(output_path, "w") as f:
        f.write(json.dumps(results, indent=4))
    
    print(f"Benchmark Complete.")
    print(f"Abstract (Rust): {rust_time:.2f}ms")
    print(f"Node.js: {node_time:.2f}ms")
    print(f"Speedup: {ratio:.2f}x")

if __name__ == "__main__":
    run_benchmark()
