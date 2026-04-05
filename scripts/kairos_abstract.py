#!/usr/bin/env python3
"""
FalakTech KAIROS v2.0 Abstract Integration
Enhanced watcher with Abstract CLI graph memory and YOLO risk check.
(Lesson #204, #205, #206, #210)
"""

import sys
import subprocess
import time
import shutil
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# Local imports
sys.path.append(str(Path(__file__).parent.parent))
from src.utils.yolo_risk import YOLORisk

# Configuration
WATCH_DIRS = ["src", "tests", "agent_comms", "knowledge"]
TIMEOUT = 15  # Budget per check (Lesson #204)
EXTENSIONS = [".py", ".md"]

class AbstractMemory:
    """Interface to Abstract CLI graph memory (Lesson #210)."""
    
    def __init__(self):
        """Detect if abstract binary is available."""
        self.available = shutil.which("abstract") is not None
        self.binary = "abstract"
    
    def add_event(self, message: str) -> bool:
        """Log event to Abstract CLI memory graph."""
        if not self.available:
            return False
        try:
            result = subprocess.run(
                [self.binary, "memory", "add", message],
                timeout=15, capture_output=True, text=True, check=False
            )
            return result.returncode == 0
        except (subprocess.TimeoutExpired, Exception):
            return False
    
    def show_history(self) -> str:
        """Show memory history from Abstract CLI."""
        if not self.available:
            return "Abstract CLI unavailable — using Python fallback."
        try:
            result = subprocess.run(
                [self.binary, "memory", "show"],
                timeout=15, capture_output=True, text=True, check=False
            )
            return result.stdout if result.returncode == 0 else "No memory entries."
        except (subprocess.TimeoutExpired, Exception):
            return "Memory query timed out."

class KairosAbstract(FileSystemEventHandler):
    """Enhanced watcher with memory and risk assessment."""

    def __init__(self):
        self.last_run = 0
        self.cooldown = 3 # Slightly longer for v2.0
        self.abstract_cli = "abstract" # Assuming binary name
        self.memory = AbstractMemory()

    def on_modified(self, event):
        if event.is_directory:
            return
            
        path = Path(event.src_path).resolve()
        if path.suffix not in EXTENSIONS:
            return

        current_time = time.time()
        if current_time - self.last_run < self.cooldown:
            return
        
        self.last_run = current_time
        self.analyze(path)

    def analyze(self, path: Path):
        """Perform multi-stage analysis: Risk -> Memory -> Quality."""
        print(f"\n[KAIROS-v2] Analyzing: {path.name}")
        
        # 1. YOLO Risk Check (Lesson #205)
        risk = YOLORisk.check_file(path)
        print(f"[KAIROS-v2] Risk Assessment: {risk}")
        if risk == "HIGH":
            print("[KAIROS-v2] WARNING: High risk pattern detected in file!")

        # 2. Abstract CLI Memory Update (Optional Fallback)
        self.update_memory(path)

        # 3. Quality Gates (Code Only)
        if path.suffix == ".py":
            self.run_quality_checks(path)

    def update_memory(self, path: Path):
        """Sync file change to Abstract CLI Knowledge Graph."""
        print(f"[KAIROS-v2] Syncing to Abstract memory graph...")
        self.memory.add_event(f"{path.name}: checked at {time.strftime('%H:%M:%S')}")
        try:
            # abstract memory sync [path]
            # Use shell=False for security, check=False to handle missing binary
            result = subprocess.run(
                [self.abstract_cli, "memory", "sync", str(path)],
                timeout=TIMEOUT,
                capture_output=True,
                text=True,
                check=False
            )
            if result.returncode == 0:
                print("[KAIROS-v2] Memory sync successful ✅")
            else:
                print("[KAIROS-v2] Abstract CLI unavailable. Falling back to Python v1 mode.")
        except subprocess.TimeoutExpired:
            print("[KAIROS-v2] Memory sync timed out.")
        except Exception:
            # Expected if abstract binary not found
            pass

    def run_quality_checks(self, path: Path):
        """Linting and Testing (KAIROS v1 Core)."""
        # Ruff
        try:
            subprocess.run(["ruff", "check", str(path)], timeout=TIMEOUT, check=False)
        except Exception as e:
            print(f"[KAIROS-v2] Ruff error: {e}")

        # Pytest (Logic from v1)
        test_path = self.find_test(path)
        if test_path and test_path.exists():
            print(f"[KAIROS-v2] Testing: {test_path.name}")
            try:
                subprocess.run(["pytest", str(test_path), "-v"], timeout=TIMEOUT, check=False)
            except Exception as e:
                print(f"[KAIROS-v2] Pytest error: {e}")

    def find_test(self, path: Path) -> Path:
        """Find matching test file."""
        if "tests" in path.parts:
            return path
        
        # Try mapped path
        try:
            rel = path.relative_to(Path.cwd() / "src")
            pot = Path.cwd() / "tests" / rel.parent / f"test_{path.name}"
            if pot.exists(): return pot
        except ValueError:
            pass
            
        # Try flat tests/test_*.py
        pot = Path.cwd() / "tests" / f"test_{path.name}"
        return pot if pot.exists() else None

def main():
    """Start the KAIROS v2.0 engine."""
    if "--report" in sys.argv:
        print(AbstractMemory().show_history())
        sys.exit(0)
        
    handler = KairosAbstract()
    observer = Observer()
    
    for d in WATCH_DIRS:
        dir_path = Path.cwd() / d
        if dir_path.exists():
            observer.schedule(handler, str(dir_path), recursive=True)
            print(f"[KAIROS-v2] Watching: {d}/")
    
    observer.start()
    print("[KAIROS-v2] Engine online (Budget: 15s/cycle).")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("\n[KAIROS-v2] Engine offline.")
    
    observer.join()

if __name__ == "__main__":
    main()
