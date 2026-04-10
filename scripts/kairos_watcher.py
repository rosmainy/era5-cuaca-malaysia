#!/usr/bin/env python3
"""
FalakTech KAIROS Watcher v3.0
AI OS Kernel Health Watchdog & Proactive Monitor.
"""

import os
import sys
import time
import subprocess
import logging
import psutil
import json
from datetime import datetime
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# Setup logging
logger = logging.getLogger("KAIROS")
logger.setLevel(logging.INFO)

# Create file handler for kairos.log in the root
log_path = Path("kairos.log")
file_handler = logging.FileHandler(log_path)
formatter = logging.Formatter("%(asctime)s - [KAIROS-V3] - %(levelname)s - %(message)s")
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)

# Add stream handler for console visibility
stream_handler = logging.StreamHandler()
stream_handler.setFormatter(formatter)
logger.addHandler(stream_handler)

# Configuration
WATCH_DIRS = ["src", "tests"]
TIMEOUT = 15  # seconds
EXTENSIONS = [".py"]

class KairosHandler(FileSystemEventHandler):
    """Handles filesystem events by running ruff and pytest.
    
    Integrated with KAIROS v3.0 Health Watchdog.
    """

    def __init__(self):
        self.last_run = 0
        self.cooldown = 2  # seconds to prevent double triggers
        self.root_path = Path(".").resolve()
        self.agent_comms_path = self.root_path / "agent_comms"
        self.task_board_path = self.root_path / "TASK_BOARD.md"

    def perform_auto_healing(self, health_status: dict):
        """Executes auto-healing logic based on health status (Layer 5)."""
        logger.info("[KAIROS-HEAL] Checking for auto-healing opportunities...")
        
        # 1. Disk Cleanup (Old logs/temp)
        if not health_status.get("disk_ok", True):
            logger.warning("[KAIROS-HEAL] Low disk space detected. Cleaning up logs...")
            # Cleanup logs older than 7 days if possible, or just truncate large ones
            log_files = list(Path("logs").glob("*.log")) + [Path("kairos.log")]
            for log in log_files:
                if log.exists() and log.stat().st_size > 10 * 1024 * 1024: # 10MB
                    logger.info(f"[KAIROS-HEAL] Truncating large log file: {log}")
                    log.write_text("", encoding="utf-8")

        # 2. Proxy Check (Self-healing proxy_v3.py if not responding)
        # Check if proxy_v3.py is running (standard port 8000 usually, but let's check process)
        proxy_running = False
        for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
            if proc.info['cmdline'] and "proxy_v3.py" in " ".join(proc.info['cmdline']):
                proxy_running = True
                break
        
        if not proxy_running:
            logger.warning("[KAIROS-HEAL] proxy_v3.py NOT RUNNING. Attempting restart...")
            try:
                # Use subprocess.Popen to start it in background
                subprocess.Popen([sys.executable, "proxy_v3.py"], 
                                 stdout=subprocess.DEVNULL, 
                                 stderr=subprocess.DEVNULL,
                                 start_new_session=True)
                logger.info("[KAIROS-HEAL] proxy_v3.py restart command issued.")
            except Exception as e:
                logger.error(f"[KAIROS-HEAL] Failed to restart proxy: {e}")

        # 3. Lesson/Guideline Sync (Ensure intelligence integrity)
        if health_status.get("contradictions"):
            logger.info("[KAIROS-HEAL] Contradictions found. Syncing guidelines to restore integrity.")
            try:
                subprocess.run([sys.executable, "scripts/sync_junie_guidelines.py"], check=False)
            except Exception as e:
                logger.error(f"[KAIROS-HEAL] Sync failure: {e}")

    def check_health(self):
        """Execute a health check cycle."""
        logger.info("--- KAIROS Health Check Cycle Started ---")
        
        # Disk Check
        usage = psutil.disk_usage("/")
        disk_ok = usage.percent < 90.0
        if not disk_ok:
            logger.warning(f"CRITICAL DISK USAGE: {usage.percent}%!")
        else:
            logger.info(f"Disk Health: {usage.percent}% used.")

        # Memory Check
        memory = psutil.virtual_memory()
        mem_ok = memory.percent < 85.0
        if not mem_ok:
            logger.warning(f"HIGH MEMORY USAGE: {memory.percent}%!")
        else:
            logger.info(f"Memory Health: {memory.percent}% used.")

        # Contradiction Detection
        contradictions = []
        try:
            if not self.task_board_path.exists():
                contradictions.append("MISSING_TASK_BOARD")
            else:
                with open(self.task_board_path, "r", encoding="utf-8") as f:
                    board_content = f.read()
                
                directives_path = self.agent_comms_path / "lead_directives.md"
                if directives_path.exists():
                    with open(directives_path, "r", encoding="utf-8") as f:
                        directives_content = f.read()
                    
                    if "DONE" in board_content.upper() and "URGENT" in directives_content.upper():
                        logger.warning("POTENTIAL CONTRADICTION: TASK_BOARD says DONE, but Directives say URGENT.")
                        contradictions.append("SEMANTIC_MISMATCH_URGENT")

                # Timeline Integrity Check (Session Desync Detection)
                today_str = datetime.now().strftime("%Y-%m-%d")
                if today_str not in board_content:
                    logger.warning(f"TIMELINE DESYNC: TASK_BOARD.md does not reflect today's date ({today_str}).")
                    contradictions.append("TIMELINE_DESYNC")
        except Exception as e:
            logger.error(f"Contradiction Audit Failure: {e}")
            contradictions.append("AUDIT_FAILURE")

        # RAG Integrity Check
        rag_ok = True
        try:
            rag_result = subprocess.run(
                [sys.executable, "scripts/verify_rag_integrity.py"],
                capture_output=True,
                text=True,
                timeout=10
            )
            rag_ok = rag_result.returncode == 0
            if not rag_ok:
                logger.error("RAG INTEGRITY DEGRADED! Check scripts/verify_rag_integrity.py")
                # Auto-healing: Try to reload .env if it was a 401 issue
                if "401" in rag_result.stderr or "Missing" in rag_result.stderr:
                    logger.info("Attempting Auto-healing: Reloading environment...")
                    # In a real scenario, we might trigger a more complex fix here
            else:
                logger.info("RAG Integrity: HEALTHY.")
        except Exception as e:
            logger.error(f"RAG Integrity Audit Failure: {e}")
            rag_ok = False

        status = {
            "timestamp": datetime.now().isoformat(),
            "disk_ok": disk_ok,
            "memory_ok": mem_ok,
            "rag_ok": rag_ok,
            "contradictions": contradictions,
            "system_integrity": "STABLE" if disk_ok and mem_ok and rag_ok and not contradictions else "UNSTABLE"
        }
        
        health_report_path = self.root_path / "logs" / "kairos_health_report.json"
        health_report_path.parent.mkdir(exist_ok=True)
        with open(health_report_path, "w", encoding="utf-8") as f:
            json.dump(status, f, indent=4)
        
        logger.info(f"Health Check Completed. Status: {status['system_integrity']}")
        
        # Trigger Auto-healing if needed (Layer 5)
        self.perform_auto_healing(status)
        
        return status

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
        logger.info(f"Change detected: {path}")
        
        # Run Health Check before processing heavy tasks
        health = self.check_health()
        if health["system_integrity"] == "UNSTABLE":
            logger.error("System UNSTABLE. Skipping proactive processing to protect kernel.")
            return

        # 1. Run Ruff Check
        logger.info(f"Running ruff check on {path}...")
        try:
            subprocess.run(
                ["ruff", "check", str(path)],
                timeout=TIMEOUT,
                check=False
            )
        except subprocess.TimeoutExpired:
            logger.warning(f"Ruff check timed out (> {TIMEOUT}s)")
        except Exception as e:
            logger.error(f"Ruff error: {e}")

        # 2. Run Pytest
        # If it's a test file, run it. If it's a src file, try to find matching test.
        test_path = None
        if path.parts[0] == "tests":
            test_path = path
        else:
            # Simple mapping: src/module/file.py -> tests/module/test_file.py
            # or tests/test_file.py
            try:
                potential_test = Path("tests") / path.relative_to("src").parent / f"test_{path.name}"
                if potential_test.exists():
                    test_path = potential_test
                else:
                    # Try flat tests directory
                    potential_test = Path("tests") / f"test_{path.name}"
                    if potential_test.exists():
                        test_path = potential_test
            except Exception:
                pass

        if test_path:
            logger.info(f"Running pytest on {test_path}...")
            try:
                subprocess.run(
                    ["pytest", str(test_path), "-v"],
                    timeout=TIMEOUT,
                    check=False
                )
            except subprocess.TimeoutExpired:
                logger.warning(f"Pytest timed out (> {TIMEOUT}s)")
            except Exception as e:
                logger.error(f"Pytest error: {e}")
        else:
            logger.info(f"No matching test found for {path}")

def main():
    """Main entry point for KAIROS watcher."""
    path = Path(".").resolve()
    handler = KairosHandler()
    
    # Run initial health check
    handler.check_health()
    
    observer = Observer()
    
    for d in WATCH_DIRS:
        dir_path = path / d
        if dir_path.exists():
            observer.schedule(handler, str(dir_path), recursive=True)
            logger.info(f"Monitoring: {d}/")
    
    observer.start()
    logger.info("Watcher active. Press Ctrl+C to stop.")
    
    try:
        while True:
            time.sleep(10)  # Sleep longer to reduce polling overhead
            # Periodically run health check even if no files changed
            handler.check_health()
    except KeyboardInterrupt:
        observer.stop()
        logger.info("Watcher stopped.")
    
    observer.join()

if __name__ == "__main__":
    main()
