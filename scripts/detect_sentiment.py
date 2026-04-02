#!/usr/bin/env python3
"""
FalakTech Frustration Detection Utility
Inspired by Claude Code's userPromptKeywords.ts
Uses regex (not LLM) for speed and $0 cost.
Reference: Session 46 — Claude Code architecture leak.
"""

import re
import sys
from dataclasses import dataclass
from typing import Optional
from pathlib import Path

@dataclass
class SentimentResult:
    """Result of sentiment analysis on text."""
    text: str
    is_frustrated: bool
    is_urgent: bool
    is_positive: bool
    detected_keywords: list[str]
    confidence: str  # LOW, MEDIUM, HIGH

# Regex patterns (same approach as Claude Code)
FRUSTRATION_PATTERNS = [
    r'\b(frustrat\w*)\b',
    r'\b(annoy\w*)\b', 
    r'\b(angry|anger)\b',
    r'\b(upset)\b',
    r'\b(broken|breaking)\b',
    r'\b(wrong|incorrect)\b',
    r'\b(fail\w*)\b',
    r'\b(bug|bugs|buggy)\b',
    r'\b(stuck)\b',
    r'\b(waste|wasting)\b',
    r'\b(terrible|horrible|awful)\b',
    r'\b(kenapa tak|tak boleh|salah|rosak)\b',  # Bahasa Melayu
]

URGENCY_PATTERNS = [
    r'\b(urgent|asap|segera|cepat)\b',
    r'\b(deadline|critical|emergency)\b',
    r'\b(immediately|now|sekarang)\b',
    r'!!+',
    r'\b(PENTING|KRITIKAL)\b',
]

POSITIVE_PATTERNS = [
    r'\b(great|excellent|perfect|awesome)\b',
    r'\b(good job|well done|nice)\b',
    r'\b(bagus|sempurna|tahniah|hebat)\b',
    r'\b(love it|amazing)\b',
    r'\b(proceed|approved|lgtm)\b',
]


def detect_sentiment(text: str) -> SentimentResult:
    """Analyze text for frustration, urgency, and positivity.
    
    Args:
        text: Input text to analyze.
        
    Returns:
        SentimentResult with detected patterns.
    """
    text_lower = text.lower()
    keywords = []
    
    # Check frustration
    frust_count = 0
    for pattern in FRUSTRATION_PATTERNS:
        matches = re.findall(pattern, text_lower)
        if matches:
            frust_count += len(matches)
            keywords.extend(matches)
    
    # Check urgency
    urgent_count = 0
    for pattern in URGENCY_PATTERNS:
        matches = re.findall(pattern, text_lower)
        if matches:
            urgent_count += len(matches)
            keywords.extend(matches)
    
    # Check positive
    positive_count = 0
    for pattern in POSITIVE_PATTERNS:
        matches = re.findall(pattern, text_lower)
        if matches:
            positive_count += len(matches)
            keywords.extend(matches)
    
    # Determine confidence
    total = frust_count + urgent_count + positive_count
    if total >= 3:
        confidence = "HIGH"
    elif total >= 1:
        confidence = "MEDIUM"
    else:
        confidence = "LOW"
    
    return SentimentResult(
        text=text[:100],
        is_frustrated=frust_count >= 1,
        is_urgent=urgent_count >= 1,
        is_positive=positive_count >= 1,
        detected_keywords=keywords,
        confidence=confidence,
    )


def main():
    """CLI entrypoint for testing sentiment detection."""
    if len(sys.argv) > 1:
        text = " ".join(sys.argv[1:])
    else:
        try:
            text = input("Enter text to analyze: ")
        except EOFError:
            print("\nError: No input provided.")
            sys.exit(1)
    
    result = detect_sentiment(text)
    
    print(f"\n[SENTIMENT ANALYSIS]")
    print(f"Text: {result.text}")
    print(f"Frustrated: {'YES' if result.is_frustrated else 'no'}")
    print(f"Urgent: {'YES' if result.is_urgent else 'no'}")
    print(f"Positive: {'YES' if result.is_positive else 'no'}")
    print(f"Keywords: {result.detected_keywords}")
    print(f"Confidence: {result.confidence}")


if __name__ == "__main__":
    main()
