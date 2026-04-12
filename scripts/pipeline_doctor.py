#!/usr/bin/env python3
"""
FalakTech Pipeline Doctor — Self-Healing Health Monitor.
Diagnoses pipeline health issues and prescribes specific fixes.
Inspired by Claude Code's self-healing Query Engine patterns.
Reference: Session 46 — Claude Code architecture leak.
"""

import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Optional, Dict

# Try to import yaml (for frontmatter and dream results)
try:
    import yaml
except ImportError:
    yaml = None


@dataclass
class CheckResult:
    """Result of a single health check."""
    name: str
    status: str  # PASS, WARN, FAIL
    message: str
    fix_command: Optional[str] = None


@dataclass
class Prescription:
    """A specific fix recommendation."""
    issue: str
    recommendation: str
    command: Optional[str] = None


@dataclass
class DiagnosisReport:
    """Overall diagnosis report."""
    timestamp: str
    overall_health: str  # HEALTHY, WARNING, CRITICAL
    checks: List[CheckResult] = field(default_factory=list)
    prescriptions: List[Prescription] = field(default_factory=list)
    vault_health_score: int = 0


class PipelineDoctor:
    """Diagnoses and prescribes fixes for the FalakTech pipeline."""

    def __init__(self, project_root: Path):
        self.root = project_root
        self.agent_comms = self.root / "agent_comms"
        self.knowledge = self.root / "knowledge"
        self.inbox = self.agent_comms / "inbox"
        self.vault_inbox = self.knowledge / "00-inbox"
        self.scripts = self.root / "scripts"
        self.tasks = self.root / "tasks"

    def _run_cmd(self, cmd: List[str]) -> subprocess.CompletedProcess:
        """Helper to run shell commands."""
        return subprocess.run(
            cmd, capture_output=True, text=True, cwd=self.root
        )

    def check_coordination_freshness(self) -> CheckResult:
        """Check 1: COORDINATION FRESHNESS."""
        issues = []
        status = "PASS"
        fix_cmds = []

        # 1. Check bloat
        for f_name in ["builder_output.md", "editor_fixes.md"]:
            p = self.agent_comms / f_name
            if p.exists():
                lines = p.read_text(encoding="utf-8").count("\n")
                if lines > 100:
                    status = "WARN"
                    issues.append(f"{f_name} is bloated ({lines} lines).")
                    fix_cmds.append(f"# Run archive process for {f_name}")

        # 2. Check staleness
        for p in self.agent_comms.glob("*.md"):
            if p.name in ["lead_directives.md", "TASK_BOARD.md"]:
                mtime = datetime.fromtimestamp(p.stat().st_mtime)
                if datetime.now() - mtime > timedelta(days=7):
                    status = "WARN" if status == "PASS" else status
                    issues.append(f"{p.name} is stale (>7 days since update).")

        # 3. Check inbox pending
        if self.inbox.exists():
            for p in self.inbox.glob("*.md"):
                if p.name == "_protocol.md":
                    continue
                content = p.read_text(encoding="utf-8")
                if "Status: PENDING" in content:
                    mtime = datetime.fromtimestamp(p.stat().st_mtime)
                    if datetime.now() - mtime > timedelta(hours=48):
                        status = "FAIL"
                        issues.append(f"Pending message in {p.name} is >48h old.")

        if not issues:
            return CheckResult("COORDINATION FRESHNESS", "PASS", "Coordination files are lean and fresh.")
        
        return CheckResult(
            "COORDINATION FRESHNESS", 
            status, 
            " | ".join(issues),
            fix_cmds[0] if fix_cmds else None
        )

    def check_vault_integrity(self) -> CheckResult:
        """Check 2: VAULT INTEGRITY."""
        issues = []
        status = "PASS"
        
        # 1. File counts
        v_count = len(list(self.knowledge.rglob("*.md")))
        e_count = len(list((self.knowledge / "30-engine").glob("*.md")))
        
        if v_count < 103:
            status = "WARN"
            issues.append(f"Vault count low: {v_count} (expected 103+)")
        
        if e_count < 42:
            status = "WARN"
            issues.append(f"30-engine count low: {e_count} (expected 42+)")

        # 2. Dream report
        dream_report = self.vault_inbox / "_dream_report.md"
        if not dream_report.exists():
            status = "FAIL"
            issues.append("_dream_report.md is missing.")
        else:
            mtime = datetime.fromtimestamp(dream_report.stat().st_mtime)
            if datetime.now() - mtime > timedelta(days=7):
                status = "WARN" if status == "PASS" else status
                issues.append("_dream_report.md is stale (>7 days).")
            
            # Check health score from report
            content = dream_report.read_text(encoding="utf-8")
            match = re.search(r"Vault Health: (\d+)/100", content)
            if match:
                score = int(match.group(1))
                if score < 80:
                    status = "FAIL"
                    issues.append(f"Vault health score is critical: {score}/100")

        if not issues:
            return CheckResult("VAULT INTEGRITY", "PASS", f"Vault is healthy ({v_count} files).")
        
        return CheckResult("VAULT INTEGRITY", status, " | ".join(issues), "python3 scripts/dream.py")

    def check_lesson_sync(self) -> CheckResult:
        """Check 3: LESSON SYNC."""
        lessons_md = self.tasks / "lessons.md"
        task_board = self.root / "TASK_BOARD.md"
        
        if not lessons_md.exists() or not task_board.exists():
            return CheckResult("LESSON SYNC", "FAIL", "Missing lessons.md or TASK_BOARD.md")

        # Count in lessons.md - Find HIGHEST lesson number
        l_content = lessons_md.read_text(encoding="utf-8")
        lesson_numbers = re.findall(r"Lesson #(\d+)", l_content)
        l_count = max([int(n) for n in lesson_numbers]) if lesson_numbers else 0
        
        # Count in TASK_BOARD.md
        tb_content = task_board.read_text(encoding="utf-8")
        match = re.search(r"(?:Total Lessons:|\*\*Lessons:\*\*)\s*\*?\*?(\d+)", tb_content)
        tb_count = int(match.group(1)) if match else 0
        
        diff = abs(l_count - tb_count)
        if diff > 2:
            return CheckResult(
                "LESSON SYNC", 
                "FAIL", 
                f"Lesson count mismatch: lessons.md (max)={l_count}, TASK_BOARD.md={tb_count}",
                "# Update TASK_BOARD.md metrics to match lessons.md"
            )
        
        return CheckResult("LESSON SYNC", "PASS", f"Lessons synced ({l_count} total).")

    def check_git_health(self) -> CheckResult:
        """Check 4: GIT HEALTH."""
        res = self._run_cmd(["git", "status", "--short"])
        uncommitted = len(res.stdout.strip().split("\n")) if res.stdout.strip() else 0
        
        # Check ahead/behind
        res_branch = self._run_cmd(["git", "status", "-uno"])
        remote_info = res_branch.stdout
        
        issues = []
        status = "PASS"
        
        if uncommitted > 5:
            status = "WARN"
            issues.append(f"{uncommitted} uncommitted files (too many).")
        
        if "Your branch is ahead" in remote_info:
            status = "WARN" if status == "PASS" else status
            issues.append("Branch is ahead of remote (unsynced).")
            
        if "Your branch is behind" in remote_info:
            status = "FAIL"
            issues.append("Branch is behind remote (STALE LOCAL).")

        if not issues:
            return CheckResult("GIT HEALTH", "PASS", "Git status is clean and synced.")
        
        return CheckResult("GIT HEALTH", status, " | ".join(issues), "git add -A && git commit -m 'sync'")

    def check_agent_deadlock(self) -> CheckResult:
        """Check 5: AGENT COMMS DEADLOCK."""
        builder_out = self.agent_comms / "builder_output.md"
        reviewer_fb = self.agent_comms / "reviewer_feedback.md"
        
        if not builder_out.exists() or not reviewer_fb.exists():
            return CheckResult("AGENT DEADLOCK", "PASS", "Coordination files missing (normal for new repo).")

        b_content = builder_out.read_text(encoding="utf-8")
        r_content = reviewer_fb.read_text(encoding="utf-8")
        
        # Extract last Task ID from builder_output
        b_tasks = re.findall(r"## (\[?Task [^\]\n]+\]?)", b_content)
        r_tasks = re.findall(r"## (\[?Task [^\]\n]+\]?)", r_content)
        
        if b_tasks and (not r_tasks or b_tasks[-1] not in r_content):
            # Check time of builder_output
            mtime = datetime.fromtimestamp(builder_out.stat().st_mtime)
            if datetime.now() - mtime > timedelta(hours=12):
                return CheckResult(
                    "AGENT DEADLOCK", 
                    "WARN", 
                    f"Orphaned build report: {b_tasks[-1]} has no matching review for >12h.",
                    "# Assign Gemini to review builder_output.md"
                )

        return CheckResult("AGENT DEADLOCK", "PASS", "No agent deadlocks detected.")

    def check_script_health(self) -> CheckResult:
        """Check 6: SCRIPT HEALTH."""
        issues = []
        status = "PASS"
        
        # Check dream.py
        res = self._run_cmd(["python3", "scripts/dream.py", "--dry-run"])
        if res.returncode != 0:
            status = "FAIL"
            issues.append("scripts/dream.py failed execution.")
            
        # Check sentiment.py
        res = self._run_cmd(["python3", "scripts/detect_sentiment.py", "test"])
        if res.returncode != 0:
            status = "FAIL"
            issues.append("scripts/detect_sentiment.py failed execution.")
            
        # Check requirements
        reqs = self.root / "requirements.txt"
        if reqs.exists():
            # Basic check if pyyaml is present if needed
            if yaml is None:
                status = "FAIL"
                issues.append("PyYAML is missing (required for dream.py).")

        if not issues:
            return CheckResult("SCRIPT HEALTH", "PASS", "Critical scripts are functional.")
        
        return CheckResult("SCRIPT HEALTH", status, " | ".join(issues))

    def check_obsidian_api(self) -> CheckResult:
        """Check 7: OBSIDIAN REST API."""
        cmd = [
            "python3", "-c",
            "import sys; from pathlib import Path; sys.path.insert(0, str(Path.cwd() / 'src')); from utils.vault_api import VaultApiClient; client = VaultApiClient(); sys.exit(0 if client.is_available() else 1)"
        ]
        res = self._run_cmd(cmd)
        if res.returncode == 0:
            return CheckResult("OBSIDIAN API", "PASS", "Obsidian REST API is connected and authenticated.")
        else:
            return CheckResult("OBSIDIAN API", "FAIL", "Obsidian REST API is offline or UNAUTHORIZED (40101).", fix_command="Check .env for OBSIDIAN_API_KEY and ensure Obsidian is running with REST API plugin enabled.")

    def calculate_utility_score(self) -> float:
        """
        Calculates the Utility Score (Layer 6).
        Formula: (Tests Pass Rate * 0.5) + (Vault Health * 0.3) + (Git Cleanliness * 0.2).
        """
        # 1. Tests Pass Rate (0.5)
        # We'll run a subset of critical tests or just check pytest output if we were in a CI
        # For this script, we'll try to get the last test status from TASK_BOARD.md
        task_board = self.root / "TASK_BOARD.md"
        test_rate = 1.0 # Default to 1.0 if not found
        if task_board.exists():
            tb_content = task_board.read_text(encoding="utf-8")
            match = re.search(r"(\d+)/(\d+) \(\d+P\)", tb_content)
            if match:
                passed, total = map(int, match.groups())
                test_rate = passed / total if total > 0 else 1.0

        # 2. Vault Health (0.3)
        # Try to get it from _dream_report.md
        vault_health = 0.8 # Default to 0.8
        dream_report = self.vault_inbox / "_dream_report.md"
        if dream_report.exists():
            content = dream_report.read_text(encoding="utf-8")
            # More robust match for **Vault Health Score:** `96/100` or similar
            match = re.search(r"Vault Health.*?:.*?(\d+)/100", content)
            if match:
                vault_health = int(match.group(1)) / 100

        # 3. Git Cleanliness (0.2)
        # Based on uncommitted files. 0 files = 1.0 score, 10+ files = 0.0 score.
        res = self._run_cmd(["git", "status", "--short"])
        uncommitted = len(res.stdout.strip().split("\n")) if res.stdout.strip() else 0
        git_cleanliness = max(0.0, 1.0 - (uncommitted / 10.0))

        score = (test_rate * 0.5) + (vault_health * 0.3) + (git_cleanliness * 0.2)
        return round(score, 2)

    def diagnose(self) -> DiagnosisReport:
        """Runs all checks and generates a report."""
        report = DiagnosisReport(
            timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            overall_health="HEALTHY"
        )
        
        # Calculate Utility Score
        utility_score = self.calculate_utility_score()
        
        checks = [
            self.check_coordination_freshness(),
            self.check_vault_integrity(),
            self.check_lesson_sync(),
            self.check_git_health(),
            self.check_agent_deadlock(),
            self.check_script_health(),
            self.check_obsidian_api()
        ]
        
        report.checks = checks
        
        # SICA Optimization Check (Layer 1 Trigger)
        if utility_score < 0.8:
            report.overall_health = "WARNING"
            report.prescriptions.append(Prescription(
                issue=f"[SICA_OPTIMIZATION_REQUIRED] Utility Score is {utility_score} (< 0.8)",
                recommendation="Perform autonomous optimization cycle to improve system performance."
            ))
        
        # Determine overall health
        fails = [c for c in checks if c.status == "FAIL"]
        warns = [c for c in checks if c.status == "WARN"]
        
        if fails:
            report.overall_health = "CRITICAL"
        elif warns:
            report.overall_health = "WARNING"
            
        # Generate prescriptions
        for check in checks:
            if check.status != "PASS":
                report.prescriptions.append(Prescription(
                    issue=f"[{check.name}] {check.message}",
                    recommendation=f"Address the {check.status.lower()} in {check.name.lower()}.",
                    command=check.fix_command
                ))
                
        return report

    def save_report(self, report: DiagnosisReport):
        """Saves the report to scripts/pipeline_health_report.md."""
        p = self.scripts / "pipeline_health_report.md"
        
        lines = [
            f"# Pipeline Health Report — {report.timestamp}",
            f"\n**Overall Status:** {report.overall_health}",
            "\n## Diagnostics",
            "| Check | Status | Message |",
            "|-------|--------|---------|"
        ]
        
        for c in report.checks:
            lines.append(f"| {c.name} | {c.status} | {c.message} |")
            
        if report.prescriptions:
            lines.append("\n## Prescriptions")
            for p_obj in report.prescriptions:
                lines.append(f"### Issue: {p_obj.issue}")
                lines.append(f"- **Recommendation:** {p_obj.recommendation}")
                if p_obj.command:
                    lines.append(f"- **Fix Command:** `{p_obj.command}`")
        else:
            lines.append("\nNo issues detected. Pipeline is healthy.")
            
        p.write_text("\n".join(lines), encoding="utf-8")


def main():
    """CLI entrypoint."""
    root = Path.cwd()
    doctor = PipelineDoctor(root)
    
    verbose = "--verbose" in sys.argv
    show_fix = "--fix" in sys.argv
    
    report = doctor.diagnose()
    doctor.save_report(report)
    
    print(f"\n[PIPELINE DOCTOR] Diagnosis: {report.overall_health}")
    
    # Display Utility Score
    # Find the report from the caller or recalculate if needed, 
    # but here we can just get it from the report object if we add it there.
    # For now, let's just calculate it again for display or pass it in report.
    u_score = doctor.calculate_utility_score()
    print(f"[@calculate_utility_score] Utility Score: {u_score}")
    
    # Use simplified icons for Windows console compatibility
    status_icons = {
        "PASS": "[PASS]",
        "WARN": "[WARN]",
        "FAIL": "[FAIL]"
    }
    
    for check in report.checks:
        status_icon = status_icons.get(check.status, f"[{check.status}]")
        print(f"{status_icon} {check.name}: {check.status}")
        if verbose and check.status != "PASS":
            print(f"   Message: {check.message}")
            
    if show_fix and report.prescriptions:
        print("\n[PRESCRIPTIONS]")
        for p in report.prescriptions:
            print(f"- {p.issue}")
            if p.command:
                print(f"  Fix: {p.command}")
                
    # Exit codes
    if report.overall_health == "CRITICAL":
        sys.exit(2)
    elif report.overall_health == "WARNING":
        sys.exit(1)
    else:
        sys.exit(0)


if __name__ == "__main__":
    main()
