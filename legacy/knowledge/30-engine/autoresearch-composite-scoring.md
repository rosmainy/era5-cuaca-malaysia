---
title: Autoresearch Composite Scoring
tags: [optimization, metrics, testing]
status: production
created: 2026-04-03
---
# Autoresearch Composite Scoring

## When to use
Use the composite scoring pattern in an `autoresearch` loop to optimize components, especially for fast code operations where measuring latency alone is insufficient or misleading.

## Pattern / Rules
1. **Multi-dimensional Metrics:** Do not evaluate using just one metric. Use a formula like:
   `Score = w1*(Correctness) + w2*(Memory) + w3*(Size) + w4*(Coverage)`
2. **Define First:** The metric formula must be explicitly defined *before* measuring the baseline.
3. **Prevent Silent Mutation:** In functions handling shared structures (like GeoJSON), in-place mutation can boost speed but corrupt subsequent runs. Always use `copy.deepcopy()` to preserve states.
4. **CI Enforcement:** Any automated commit blocking mechanism (like pre-commit hooks) should rely on this composite score (e.g. `Score >= 0.75`).

## Reference
- Lesson #175: Very fast code needs different metrics.
- Lesson #176: GeoJSON In-Place Mutation Bug.
- Lesson #186: Autoresearch Loop composite scoring mechanism.
- Lesson #189: Pre-commit hooks as autonomous quality gate.
