#!/usr/bin/env python3
"""Pipeline Health Scorer - measures overall system health with objective metrics."""

import subprocess
import re
from pathlib import Path
from datetime import datetime
import yaml

PROJECT_ROOT = Path(__file__).parent.parent
KNOWLEDGE_DIR = PROJECT_ROOT / "knowledge"
LESSONS_FILE = PROJECT_ROOT / "tasks" / "lessons.md"
TESTS_DIR = PROJECT_ROOT / "tests"
FAISS_INDEX = PROJECT_ROOT / "models" / "faiss_vault_index.bin"
OUTPUT_FILE = PROJECT_ROOT / "models" / "pipeline_health.yaml"


def count_lessons() -> int:
    """Count lessons in tasks/lessons.md - parse from header like '(Total: N)'."""
    if not LESSONS_FILE.exists():
        return 0
    content = LESSONS_FILE.read_text(encoding="utf-8")
    # Parse "Total: N" from header line
    match = re.search(r"Total:\s*(\d+)", content)
    if match:
        return int(match.group(1))
    return 0


def count_vault_files() -> int:
    """Count .md files in knowledge/ directory."""
    return len(list(KNOWLEDGE_DIR.rglob("*.md"))) if KNOWLEDGE_DIR.exists() else 0


def count_sops() -> int:
    """Count .md files in knowledge/30-engine/ directory."""
    engine_dir = KNOWLEDGE_DIR / "30-engine"
    return len(list(engine_dir.glob("*.md"))) if engine_dir.exists() else 0


def run_tests() -> tuple[int, int, int]:
    """Run pytest and parse results. Returns (passed, failed, skipped)."""
    try:
        result = subprocess.run(
            ["python", "-m", "pytest", str(TESTS_DIR), "--tb=no", "-q"],
            capture_output=True,
            text=True,
            timeout=120,
        )
        output = result.stdout + result.stderr
        # Parse pytest output: "X passed" or "X passed, Y failed"
        passed = failed = skipped = 0
        # Match patterns like "5 passed" or "3 passed, 1 failed"
        match = re.search(r"(\d+)\s+passed", output)
        if match:
            passed = int(match.group(1))
        match = re.search(r"(\d+)\s+failed", output)
        if match:
            failed = int(match.group(1))
        match = re.search(r"(\d+)\s+skipped", output)
        if match:
            skipped = int(match.group(1))
        return passed, failed, skipped
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return 0, 0, 0


def check_faiss() -> bool:
    """Check if FAISS index exists and is non-empty."""
    return FAISS_INDEX.exists() and FAISS_INDEX.stat().st_size > 0


def compute_score(value: float, target: float) -> float:
    """Compute normalized score capped at 1.0."""
    return min(value / target, 1.0) if target > 0 else 0.0


def main():
    """Compute all health metrics and output results."""
    # Compute individual metrics
    lessons_count = count_lessons()
    vault_count = count_vault_files()
    sops_count = count_sops()
    passed, failed, skipped = run_tests()
    faiss_exists = check_faiss()

    # Normalize to scores
    lessons_score = compute_score(lessons_count, 200)
    vault_score = compute_score(vault_count, 120)
    sops_score = compute_score(sops_count, 50)
    total_tests = passed + failed
    test_score = passed / total_tests if total_tests > 0 else 0.0
    faiss_score = 1.0 if faiss_exists else 0.0

    # Composite score (weighted)
    composite = (
        lessons_score * 0.15 +
        vault_score * 0.20 +
        sops_score * 0.20 +
        test_score * 0.30 +
        faiss_score * 0.15
    )

    # Build results
    results = {
        "timestamp": datetime.now().isoformat(),
        "metrics": {
            "lessons_health": {
                "count": lessons_count,
                "target": 200,
                "score": round(lessons_score, 4)
            },
            "vault_health": {
                "count": vault_count,
                "target": 120,
                "score": round(vault_score, 4)
            },
            "sop_health": {
                "count": sops_count,
                "target": 50,
                "score": round(sops_score, 4)
            },
            "test_health": {
                "passed": passed,
                "failed": failed,
                "skipped": skipped,
                "score": round(test_score, 4)
            },
            "faiss_health": {
                "exists": faiss_exists,
                "score": faiss_score
            }
        },
        "composite_score": round(composite, 4)
    }

    # Print table
    print(f"\n{'='*60}")
    print(f"Pipeline Health Report - {results['timestamp']}")
    print(f"{'='*60}")
    print(f"{'Metric':<20} {'Count':<10} {'Target':<10} {'Score':<10}")
    print(f"{'-'*50}")
    print(f"{'LESSONS_HEALTH':<20} {lessons_count:<10} {200:<10} {lessons_score:.4f}")
    print(f"{'VAULT_HEALTH':<20} {vault_count:<10} {120:<10} {vault_score:.4f}")
    print(f"{'SOP_HEALTH':<20} {sops_count:<10} {50:<10} {sops_score:.4f}")
    print(f"{'TEST_HEALTH':<20} {passed}/{total_tests:<10} {'':<10} {test_score:.4f}")
    print(f"{'FAISS_HEALTH':<20} {'Yes' if faiss_exists else 'No':<10} {'':<10} {faiss_score:.4f}")
    print(f"{'-'*50}")
    print(f"{'COMPOSITE SCORE':<20} {'':<20} {composite:.4f}")
    print(f"{'='*60}\n")

    # Save to YAML
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(yaml.dump(results, default_flow_style=False), encoding="utf-8")
    print(f"Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()