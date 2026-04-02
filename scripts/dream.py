#!/usr/bin/env python3
"""
FalakTech Auto Dream Prototype
Implements a 4-phase memory consolidation system for knowledge/00-inbox/.
Reference: Session 46A - inspired by Claude Code's memory management.
"""

import argparse
import sys
import yaml
import re
from pathlib import Path
from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Dict, Any, Optional, Set
from collections import Counter

@dataclass
class OrientationReport:
    """Results from Phase 1: Orientation."""
    total_files: int
    categories: Dict[str, int]
    file_list: List[Path]

@dataclass
class FileSignal:
    """Metrics for an individual file from Phase 2: Gather Signal."""
    path: Path
    title: str
    date: datetime
    tags: List[str]
    status: str
    promote_to: Optional[str]
    word_count: int
    staleness_days: int
    has_actionable: bool
    readiness_score: float  # 0.0 to 1.0

@dataclass
class ConsolidationReport:
    """Results from Phase 3: Consolidation."""
    duplicate_topics: List[List[Path]]
    suggested_merges: List[Dict[str, Any]]
    stale_files: List[Path]
    low_substance_files: List[Path]

@dataclass
class DreamReport:
    """Final output from Phase 4: Prune & Index."""
    orientation: OrientationReport
    signals: List[FileSignal]
    consolidation: ConsolidationReport
    health_score: int
    ready_for_promotion: List[Path]
    files_to_archive: List[Path]
    generated_at: datetime

class DreamConsolidator:
    """Consolidates knowledge vault inbox through 4 distinct phases."""

    def __init__(self, inbox_path: Path, verbose: bool = False):
        self.inbox_path = inbox_path
        self.verbose = verbose
        self.files: List[Path] = []
        
    def _parse_frontmatter(self, content: str) -> Dict[str, Any]:
        """Extract YAML frontmatter from markdown content."""
        match = re.match(r'^---\s*\n(.*?)\n---\s*\n', content, re.DOTALL)
        if match:
            try:
                return yaml.safe_load(match.group(1))
            except yaml.YAMLError:
                return {}
        return {}

    def _get_word_count(self, content: str) -> int:
        """Calculate word count excluding frontmatter."""
        body = re.sub(r'^---\s*\n.*?\n---\s*\n', '', content, flags=re.DOTALL)
        return len(re.findall(r'\w+', body))

    def _has_actionable_items(self, content: str) -> bool:
        """Check for actionable keywords."""
        keywords = ["ACTION:", "TODO:", "UPGRADE:"]
        return any(kw in content for kw in keywords)

    def phase_orientation(self) -> OrientationReport:
        """Phase 1: Orientation - Scan and categorize inbox files."""
        if self.verbose:
            print(f"[*] Starting Phase 1: Orientation in {self.inbox_path}")
            
        self.files = sorted([f for f in self.inbox_path.glob("*.md") if not f.name.startswith("_")])
        tags_counter = Counter()
        
        for f in self.files:
            content = f.read_text(encoding='utf-8')
            fm = self._parse_frontmatter(content)
            tags = fm.get('tags', [])
            if isinstance(tags, list):
                for tag in tags:
                    tags_counter[tag] += 1
            elif isinstance(tags, str):
                tags_counter[tags] += 1
                    
        report = OrientationReport(
            total_files=len(self.files),
            categories=dict(tags_counter),
            file_list=self.files
        )
        
        if self.verbose:
            print(f"    Vault Inbox: {report.total_files} files, {len(report.categories)} categories")
            
        return report

    def phase_gather_signal(self) -> List[FileSignal]:
        """Phase 2: Gather Signal - Calculate metrics for each file."""
        if self.verbose:
            print("[*] Starting Phase 2: Gather Signal")
            
        signals = []
        now = datetime.now()
        
        for f in self.files:
            content = f.read_text(encoding='utf-8')
            fm = self._parse_frontmatter(content)
            
            # Extract basic info
            title = fm.get('title', f.stem)
            dt_str = fm.get('date')
            if isinstance(dt_str, datetime):
                dt = dt_str
            elif isinstance(dt_str, str):
                try:
                    dt = datetime.strptime(dt_str, '%Y-%m-%d')
                except ValueError:
                    dt = datetime.fromtimestamp(f.stat().st_mtime)
            else:
                dt = datetime.fromtimestamp(f.stat().st_mtime)
                
            tags = fm.get('tags', [])
            status = fm.get('status', 'inbox')
            promote_to = fm.get('promote-to')
            
            # Metrics
            word_count = self._get_word_count(content)
            staleness_days = (now - dt).days
            has_actionable = self._has_actionable_items(content)
            
            # Readiness Score Calculation
            score = 0.0
            if promote_to: score += 0.4
            if word_count > 200: score += 0.2
            if word_count > 500: score += 0.1
            if has_actionable: score += 0.2
            if staleness_days < 7: score += 0.1
            
            signal = FileSignal(
                path=f,
                title=title,
                date=dt,
                tags=tags if isinstance(tags, list) else [tags] if tags else [],
                status=status,
                promote_to=promote_to,
                word_count=word_count,
                staleness_days=staleness_days,
                has_actionable=has_actionable,
                readiness_score=min(score, 1.0)
            )
            signals.append(signal)
            
        # Rank by readiness
        signals.sort(key=lambda x: x.readiness_score, reverse=True)
        return signals

    def phase_consolidation(self, signals: List[FileSignal]) -> ConsolidationReport:
        """Phase 3: Consolidation - Detect duplicates and overlaps."""
        if self.verbose:
            print("[*] Starting Phase 3: Consolidation")
            
        duplicates: List[List[Path]] = []
        merges: List[Dict[str, Any]] = []
        stale_files: List[Path] = []
        low_substance: List[Path] = []
        
        # Simple duplicate detection based on title similarity (primitive fuzzy)
        seen_titles: Dict[str, Path] = {}
        for s in signals:
            normalized_title = re.sub(r'[^a-z0-9]', '', s.title.lower())
            if normalized_title in seen_titles:
                # Potential duplicate
                found = False
                for group in duplicates:
                    if seen_titles[normalized_title] in group:
                        group.append(s.path)
                        found = True
                        break
                if not found:
                    duplicates.append([seen_titles[normalized_title], s.path])
            else:
                seen_titles[normalized_title] = s.path
                
            # Stale check (>30 days, no promote-to)
            if s.staleness_days > 30 and not s.promote_to:
                stale_files.append(s.path)
                
            # Low substance check (<100 words)
            if s.word_count < 100:
                low_substance.append(s.path)
                
        return ConsolidationReport(
            duplicate_topics=duplicates,
            suggested_merges=merges,
            stale_files=stale_files,
            low_substance_files=low_substance
        )

    def phase_report(self, orientation: OrientationReport, signals: List[FileSignal], 
                    consolidation: ConsolidationReport) -> DreamReport:
        """Phase 4: Prune & Index - Generate final report."""
        if self.verbose:
            print("[*] Starting Phase 4: Report")
            
        ready = [s.path for s in signals if s.promote_to]
        
        # Archive candidates: stale OR low substance
        to_archive = list(set(consolidation.stale_files) | set(consolidation.low_substance_files))
        
        # Health score calculation
        # Base 100, deduct for issues
        health = 100
        health -= len(consolidation.duplicate_topics) * 5
        health -= len(consolidation.stale_files) * 2
        health -= len(consolidation.low_substance_files) * 3
        
        # Add for good stuff
        health += len(ready) * 2
        health = max(0, min(100, health))
        
        report = DreamReport(
            orientation=orientation,
            signals=signals,
            consolidation=consolidation,
            health_score=health,
            ready_for_promotion=ready,
            files_to_archive=to_archive,
            generated_at=datetime.now()
        )
        
        self._write_report_file(report)
        return report

    def _write_report_file(self, report: DreamReport):
        """Write the results to _dream_report.md."""
        report_path = self.inbox_path / "_dream_report.md"
        
        lines = [
            "---",
            "title: Auto Dream Consolidation Report",
            f"date: {report.generated_at.strftime('%Y-%m-%d')}",
            "status: dream-report",
            "---",
            "",
            "# 🌙 Auto Dream Consolidation Report",
            "",
            f"**Generated At:** `{report.generated_at.isoformat()}`",
            f"**Vault Health Score:** `{report.health_score}/100`",
            "",
            "## 📊 Orientation Overview",
            f"- **Total Inbox Files:** {report.orientation.total_files}",
            f"- **Active Categories:** {len(report.orientation.categories)}",
            "",
            "### Categories Distribution",
        ]
        
        for cat, count in sorted(report.orientation.categories.items(), key=lambda x: x[1], reverse=True):
            lines.append(f"- `{cat}`: {count}")
            
        lines.extend([
            "",
            "## 🚀 Ready for Promotion",
        ])
        
        if report.ready_for_promotion:
            for p in report.ready_for_promotion:
                lines.append(f"- [ ] {p.name}")
        else:
            lines.append("- *No files ready for promotion*")
            
        lines.extend([
            "",
            "## ⚠️ Consolidation Flags",
        ])
        
        if report.consolidation.duplicate_topics:
            lines.append("### Duplicate Topics")
            for group in report.consolidation.duplicate_topics:
                lines.append(f"- {', '.join([p.name for p in group])}")
        
        if report.consolidation.stale_files:
            lines.append("### Stale Files (>30 days)")
            for p in report.consolidation.stale_files:
                lines.append(f"- {p.name}")
                
        if report.consolidation.low_substance_files:
            lines.append("### Low Substance (<100 words)")
            for p in report.consolidation.low_substance_files:
                lines.append(f"- {p.name}")
                
        lines.extend([
            "",
            "## 📋 Ranked File Signals (Top 10)",
            "| File | Score | Words | Days Stale | Actionable |",
            "| :--- | :---: | :---: | :---: | :---: |",
        ])
        
        for s in report.signals[:10]:
            action_mark = "✅" if s.has_actionable else "❌"
            lines.append(f"| {s.path.name} | {s.readiness_score:.2f} | {s.word_count} | {s.staleness_days} | {action_mark} |")
            
        report_path.write_text("\n".join(lines), encoding='utf-8')
        if self.verbose:
            print(f"[+] Report saved to {report_path}")

def main():
    parser = argparse.ArgumentParser(description="FalakTech Auto Dream - Memory Consolidation")
    parser.add_argument("--inbox", type=str, default="knowledge/00-inbox", help="Path to vault inbox")
    parser.add_argument("--verbose", action="store_true", help="Enable detailed output")
    parser.add_argument("--dry-run", action="store_true", default=True, help="Don't make any changes (default: True)")
    
    args = parser.parse_args()
    
    inbox_path = Path(args.inbox)
    if not inbox_path.exists():
        print(f"Error: Inbox path {inbox_path} not found.")
        sys.exit(1)
        
    consolidator = DreamConsolidator(inbox_path, args.verbose)
    
    # Run 4 phases
    orientation = consolidator.phase_orientation()
    signals = consolidator.phase_gather_signal()
    consolidation = consolidator.phase_consolidation(signals)
    report = consolidator.phase_report(orientation, signals, consolidation)
    
    print(f"\n[DREAM COMPLETE]")
    print(f"Vault Health: {report.health_score}/100")
    print(f"Files Scanned: {report.orientation.total_files}")
    print(f"Ready for Promotion: {len(report.ready_for_promotion)}")
    print(f"Issues Flagged: {len(report.consolidation.stale_files) + len(report.consolidation.low_substance_files)}")

if __name__ == "__main__":
    main()
