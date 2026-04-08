#!/usr/bin/env python3
"""
scripts/context_pruner.py — Detects redundant or overlapping lessons in tasks/lessons.md.
Implements 'Gold Nugget: Context Engineering' from Antonio Gulli (2025).
"""

import re
import sys
from pathlib import Path
from dataclasses import dataclass
from typing import List, Dict, Set
import difflib

@dataclass
class Lesson:
    number: int
    title: str
    content: str
    full_block: str

class ContextPruner:
    def __init__(self, lessons_path: Path):
        self.lessons_path = lessons_path
        self.lessons: List[Lesson] = []

    def parse_lessons(self):
        """Parses lessons.md into individual Lesson objects."""
        if not self.lessons_path.exists():
            print(f"Error: {self.lessons_path} not found.")
            return

        content = self.lessons_path.read_text(encoding="utf-8")
        
        # Split by "### Lesson #"
        blocks = re.split(r'(?=### Lesson #)', content)
        
        for block in blocks:
            if not block.strip() or "### Lesson #" not in block:
                continue
                
            # Extract number
            num_match = re.search(r'### Lesson #(\d+)', block)
            if not num_match:
                continue
            num = int(num_match.group(1))
            
            # Extract title (the rest of the line)
            title_match = re.search(r'### Lesson #\d+ — (.*)', block)
            title = title_match.group(1).strip() if title_match else f"Lesson {num}"
            
            # Extract content (everything after the title line until the next lesson or end)
            # We strip metadata for comparison
            lines = block.split('\n')
            body_lines = []
            for line in lines[1:]: # Skip the title line
                if line.startswith("**Tarikh:**") or line.startswith("**Sesi:**"):
                    continue
                body_lines.append(line)
            
            body = "\n".join(body_lines).strip()
            
            self.lessons.append(Lesson(num, title, body, block))

    def detect_duplicates(self, threshold: float = 0.8) -> List[Dict]:
        """Detects lessons with high similarity scores."""
        duplicates = []
        seen_pairs = set()

        for i, l1 in enumerate(self.lessons):
            for j, l2 in enumerate(self.lessons):
                if i >= j:
                    continue
                
                pair = tuple(sorted((l1.number, l2.number)))
                if pair in seen_pairs:
                    continue
                seen_pairs.add(pair)

                # Title similarity
                title_ratio = difflib.SequenceMatcher(None, l1.title.lower(), l2.title.lower()).ratio()
                
                # Content similarity
                content_ratio = difflib.SequenceMatcher(None, l1.content.lower(), l2.content.lower()).ratio()
                
                # Combined score
                score = (title_ratio * 0.3) + (content_ratio * 0.7)
                
                if score >= threshold:
                    duplicates.append({
                        "lesson_a": l1.number,
                        "lesson_b": l2.number,
                        "score": score,
                        "title_a": l1.title,
                        "title_b": l2.title
                    })
        
        return sorted(duplicates, key=lambda x: x['score'], reverse=True)

    def report(self, threshold: float = 0.8):
        """Prints a report of redundant lessons."""
        self.parse_lessons()
        dupes = self.detect_duplicates(threshold)
        
        print(f"\n[CONTEXT PRUNER] Scanned {len(self.lessons)} lessons.")
        
        if not dupes:
            print(f"✅ No overlapping lessons detected (threshold={threshold}).")
            return

        print(f"⚠️ Detected {len(dupes)} overlapping lesson pairs:")
        print(f"{'Score':<10} | {'Lesson A':<15} | {'Lesson B':<15}")
        print("-" * 50)
        
        for d in dupes:
            print(f"{d['score']:.2f}      | #{d['lesson_a']:<14} | #{d['lesson_b']:<14}")
            print(f"   A: {d['title_a']}")
            print(f"   B: {d['title_b']}\n")

if __name__ == "__main__":
    root = Path(__file__).parent.parent
    pruner = ContextPruner(root / "tasks" / "lessons.md")
    
    threshold = 0.8
    if len(sys.argv) > 1:
        try:
            threshold = float(sys.argv[1])
        except ValueError:
            pass
            
    pruner.report(threshold)
