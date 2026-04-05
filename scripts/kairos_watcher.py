#!/usr/bin/env python3
"""
FalakTech KAIROS Watcher v1.0
Proactive filesystem monitor that triggers linting and testing.
Inspired by Claude Code's KAIROS architecture.
"""

import os
import sys
import time
import subprocess
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# Configuration
WATCH_DIRS = ["src", "tests"]
TIMEOUT = 15  # seconds
EXTENSIONS = [".py"]

class KairosHandler(FileSystemEventHandler):
    """Handles filesystem events by running ruff and pytest."""

    def __init__(self):
        self.last_run = 0
        self.cooldown = 2  # seconds to prevent double triggers

    def on_modified(self, event):
        if event.is_directory:
            return
        
        path = Path(event.src_path)
        if path.suffix not in EXTENSIONS:
            return

        current_time = time.time()
        if current_time - self.last_run < self.cooldown:
            return
        
        self.last_run = current_time
        self.process_file(path)

    def process_file(self, path: Path):
        """Runs ruff and pytest on the affected file/module."""
        print(f"\n[KAIROS] Change detected: {path}")
        
        # 1. Run Ruff Check
        print(f"[KAIROS] Running ruff check on {path}...")
        try:
            subprocess.run(
                ["ruff", "check", str(path)],
                timeout=TIMEOUT,
                check=False
            )
        except subprocess.TimeoutExpired:
            print(f"[KAIROS] Ruff check timed out (> {TIMEOUT}s)")
        except Exception as e:
            print(f"[KAIROS] Ruff error: {e}")

        # 2. Run Pytest
        # If it's a test file, run it. If it's a src file, try to find matching test.
        test_path = None
        if path.parts[0] == "tests":
            test_path = path
        else:
            # Simple mapping: src/module/file.py -> tests/module/test_file.py
            # or tests/test_file.py
            potential_test = Path("tests") / path.relative_to("src").parent / f"test_{path.name}"
            if potential_test.exists():
                test_path = potential_test
            else:
                # Try flat tests directory
                potential_test = Path("tests") / f"test_{path.name}"
                if potential_test.exists():
                    test_path = potential_test

        if test_path:
            print(f"[KAIROS] Running pytest on {test_path}...")
            try:
                subprocess.run(
                    ["pytest", str(test_path), "-v"],
                    timeout=TIMEOUT,
                    check=False
                )
            except subprocess.TimeoutExpired:
                print(f"[KAIROS] Pytest timed out (> {TIMEOUT}s)")
            except Exception as e:
                print(f"[KAIROS] Pytest error: {e}")
        else:
            print(f"[KAIROS] No matching test found for {path}")

def main():
    """Main entry point for KAIROS watcher."""
    path = Path(".").resolve()
    handler = KairosHandler()
    observer = Observer()
    
    for d in WATCH_DIRS:
        dir_path = path / d
        if dir_path.exists():
            observer.schedule(handler, str(dir_path), recursive=True)
            print(f"[KAIROS] Monitoring: {d}/")
    
    observer.start()
    print("[KAIROS] Watcher active. Press Ctrl+C to stop.")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("\n[KAIROS] Watcher stopped.")
    
    observer.join()

if __name__ == "__main__":
    main()
