---
title: Git Hooks Quality Gate
category: Production SOP
tags: [git, automation, quality, orchestration]
version: 1.0
last_updated: 2026-04-01
---

# Git Hooks Quality Gate

## Pattern: Autonomous Pre-commit Validation

This pattern implements a local quality enforcement system that prevents sub-standard code from being committed to the repository. It bridges the gap between local development and CI/CD pipelines.

### 1. The Pre-commit Hook
The hook lives in `.git/hooks/pre-commit` and is executed automatically by Git before every commit.

**Core Logic:**
1. Identify staged Python files using `git diff --cached`.
2. For each file, run the `scripts/composite-score-metric.py`.
3. Compare the resulting score against a configurable threshold (default: 0.75).
4. Block the commit if any file fails to meet the threshold.

### 2. The Composite Metric
The quality is measured using a weighted multi-dimensional score:
- **Correctness (40%)**: Ensures no side-effects (e.g., GeoJSON in-place mutation).
- **Memory (25%)**: Optimizes for low peak memory usage.
- **File Size (20%)**: Optimizes for efficient storage (precision reduction).
- **Coverage (15%)**: Ensures unit tests are passing.

### 3. Usage & Installation

**To install hooks:**
```bash
bash scripts/install-git-hooks.sh
```

**To bypass in emergencies:**
```bash
git commit -m "Emergency fix" --no-verify
```

### 4. Benefits
- **Zero Regression**: Catch performance and mutation bugs before they hit the branch.
- **Continuous Alignment**: Keeps local code quality aligned with CI/CD expectations.
- **Developer Training**: Immediate feedback on code quality metrics (Memory/Size).

### 5. Lessons Learned
- **Lesson #189**: Pre-commit hooks serve as the first line of defense in an autonomous quality gate system. They reduce CI failure rates and enforce architectural decisions (like GeoJSON immutability) early in the cycle.
