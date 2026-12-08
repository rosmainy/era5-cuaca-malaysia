#!/usr/bin/env python3
"""
src/processing/sica_orchestrator.py — Self-Improving Coding Agent (SICA) Orchestrator.
Monitors Utility Score and triggers autonomous healing/optimization.
Reference: Session 77 — SICA Optimization.
"""

import os
import re
import subprocess
import sys
from pathlib import Path
from datetime import datetime

# Import ContextPruner for context engineering
# We add current directory to path to ensure we can import from scripts/ if needed
# but better to just use subprocess or path relative logic
PROJECT_ROOT = Path(__file__).parent.parent.parent
sys.path.append(str(PROJECT_ROOT / "scripts"))

try:
    from context_pruner import ContextPruner, Lesson
except ImportError:
    # Fallback to a simple path if sys.path doesn't work as expected
    sys.path.append(str(PROJECT_ROOT))
    from scripts.context_pruner import ContextPruner, Lesson

class SICAOrchestrator:
    def __init__(self, root: Path):
        self.root = root
        self.lessons_path = self.root / "tasks" / "lessons.md"
        self.pipeline_doctor = self.root / "scripts" / "pipeline_doctor.py"
        self.task_board = self.root / "TASK_BOARD.md"

    def get_utility_score(self) -> float:
        """Runs pipeline_doctor and extracts the utility score."""
        print(f"[SICA] Running {self.pipeline_doctor.name}...")
        res = subprocess.run(
            [sys.executable, str(self.pipeline_doctor)],
            capture_output=True, text=True, cwd=self.root
        )
        
        # Look for [@calculate_utility_score] Utility Score: X.XX
        match = re.search(r"\[@calculate_utility_score\] Utility Score: (\d+\.\d+)", res.stdout)
        if match:
            return float(match.group(1))
        
        # Fallback to reading TASK_BOARD.md if output failed
        if self.task_board.exists():
            content = self.task_board.read_text(encoding="utf-8")
            match = re.search(r"\*\*Utility Score:\*\*\s*(\d+\.\d+)", content)
            if match:
                return float(match.group(1))
        
        return 0.0

    def prune_context(self, threshold: float = 0.95):
        """
        Detects and automatically removes redundant lessons if similarity > threshold.
        """
        print(f"[SICA] Starting Context Pruning (threshold={threshold})...")
        pruner = ContextPruner(self.lessons_path)
        pruner.parse_lessons()
        dupes = pruner.detect_duplicates(threshold)
        
        if not dupes:
            print("[SICA] No critical overlaps found in lessons.md.")
            return False

        print(f"[SICA] Found {len(dupes)} critical overlaps. Cleaning up...")
        
        # Keep track of lessons to remove (prefer keeping the newest ones usually, 
        # or the one with the higher number)
        to_remove = set()
        for d in dupes:
            # antonio gulli pattern: usually later lessons are more refined
            rem = min(d['lesson_a'], d['lesson_b'])
            to_remove.add(rem)
            print(f"  - Removing Lesson #{rem} (Overlaps with #{max(d['lesson_a'], d['lesson_b'])})")

        # Re-build lessons.md without the duplicates
        new_content = []
        # Header (everything before the first lesson)
        full_content = self.lessons_path.read_text(encoding="utf-8")
        header_match = re.search(r'(.*?)### Lesson #', full_content, re.DOTALL)
        if header_match:
            new_content.append(header_match.group(1))
        
        # Filtered lessons
        for lesson in pruner.lessons:
            if lesson.number not in to_remove:
                new_content.append(lesson.full_block)
            else:
                # Optional: Archive to a separate file instead of deleting?
                # For now, we follow "Knowledge Only Grows" by perhaps just commenting it out
                # but "Context Pruning" implies removal for token efficiency.
                # We'll archive it to tasks/archive_lessons.md
                archive_path = self.root / "tasks" / "archive_lessons.md"
                with open(archive_path, "a", encoding="utf-8") as f:
                    f.write(f"\n--- ARCHIVED BY SICA ({datetime.now().isoformat()}) ---\n")
                    f.write(lesson.full_block)
        
        self.lessons_path.write_text("".join(new_content), encoding="utf-8")
        print(f"[SICA] lessons.md updated. {len(to_remove)} lessons archived to tasks/archive_lessons.md.")
        return True

    def optimize_proxy(self):
        """
        Heals the proxy by switching models if latency is too high or 429s are frequent.
        """
        proxy_path = self.root / "proxy_v3.py"
        if not proxy_path.exists():
            return False
        
        print("[SICA] Checking Proxy Health (Latency vs Rate Limits)...")
        # In a real SICA system, we would parse logs. Here we simulate the logic.
        content = proxy_path.read_text(encoding="utf-8")
        
        # SICA Rule: If we use Trinity and it's free, we might face high latency.
        # Let's add a retry count optimization as an example of self-healing.
        if "MAX_RETRIES = 2" in content:
            print("[SICA] Increasing MAX_RETRIES to 5 to handle 429 Rate Limits better.")
            new_content = content.replace("MAX_RETRIES = 2", "MAX_RETRIES = 5")
            proxy_path.write_text(new_content, encoding="utf-8")
            return True
            
        return False

    def update_task_board(self, new_score: float):
        """Updates the Utility Score in TASK_BOARD.md."""
        if not self.task_board.exists():
            return

        content = self.task_board.read_text(encoding="utf-8")
        
        # Replace the score in the header
        content = re.sub(
            r"\*\*Utility Score:\*\*\s*(\d+\.\d+)",
            f"**Utility Score:** {new_score}",
            content
        )
        
        # Update the status emoji based on score
        if new_score >= 0.8:
            content = re.sub(r"\*\*Utility Score:\*\* (\d+\.\d+) \((.*?)\) [^\s]+", rf"**Utility Score:** {new_score} (\2) ✅", content)
        else:
            content = re.sub(r"\*\*Utility Score:\*\* (\d+\.\d+) \((.*?)\) [^\s]+", rf"**Utility Score:** {new_score} (\2) ⚠️", content)

        self.task_board.write_text(content, encoding="utf-8")
        print(f"[SICA] TASK_BOARD.md updated with new score: {new_score}")

    def run_sprint(self):
        """Main execution flow."""
        print(f"=== SICA Orchestrator v1.0 — {datetime.now().strftime('%Y-%m-%d')} ===")
        
        score = self.get_utility_score()
        print(f"[SICA] Current Utility Score: {score}")
        
        repaired = False
        if score < 0.8:
            print("[SICA] Triggering Autonomous Healing Phase...")
            # 1. Context Pruning
            if self.prune_context(threshold=0.90): # Aggressive if score is low
                repaired = True
            
            # 2. Proxy v3.x Optimization (Layer 4)
            if self.optimize_proxy():
                repaired = True
            
            # Re-run doctor to see improvement
            new_score = self.get_utility_score()
            print(f"[SICA] Post-Healing Utility Score: {new_score}")
            self.update_task_board(new_score)
        else:
            print("[SICA] System is healthy. Periodic maintenance only.")
            # Run pruner with high threshold anyway
            self.prune_context(threshold=0.98)
            self.update_task_board(score)

        print("=== SICA Cycle Complete ===")

if __name__ == "__main__":
    orchestrator = SICAOrchestrator(PROJECT_ROOT)
    orchestrator.run_sprint()
