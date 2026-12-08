---
title: "Junie CLI Skill Usage Patterns — How to Use Each Skill"
tags: [junie-cli, skills, usage-patterns, guide]
status: inbox
session: 43
date: 2026-03-30
---

# Junie CLI Skill Usage Patterns

## Quick Reference: How to Trigger Each Skill

### Coding Skills (Tier 1)
How to use:
"Junie, write a function that calculates rainfall intensity"
"Create a REST API endpoint for weather data"
"Build a Python class for map generation"

Junie automatically:
✅ Writes the code
✅ Adds type hints
✅ Includes docstrings
✅ Tests imports

---

### Debugging Skills (Tier 2)
How to use:
"Why is my test failing?"
"Debug this error: TypeError: 'NoneType' object is not subscriptable"
"Write tests for the map_generator module"

Junie automatically:
✅ Traces the error
✅ Suggests fixes
✅ Writes tests
✅ Verifies tests pass

---

### Research Skills (Tier 3)
How to use:
"Research how to optimize Folium map rendering"
"Find examples of automated testing patterns"
"Look for performance optimization techniques"

Junie uses:
✅ Brave search (ctrl+b)
✅ Tavily API (Python wrapper)
✅ GitHub repository analysis

Result: Findings compiled in 5-15 min

---

### Git Skills (Tier 4)
How to use:
"Commit these changes: Fix map rendering bug"
"Create a PR for the optimization feature"
"Push to main branch"

Junie automatically:
✅ Stages files
✅ Writes commit message
✅ Pushes to git
✅ Creates PR with description

---

### File Operations (Tier 5)
How to use:
"Create a new test file test_performance.py"
"List all Python files in src/"
"Count how many markdown files in knowledge/"

Junie automatically:
✅ Creates/modifies files
✅ Organizes directories
✅ Provides statistics

---

### Documentation (Tier 6)
How to use:
"Write a README for this project"
"Add docstrings to all functions"
"Create an API documentation file"

Junie automatically:
✅ Generates documentation
✅ Formats markdown
✅ Creates tables of contents

---

### Architecture (Tier 7)
How to use:
"Design a system for scaling this app"
"Suggest a refactoring for this complex module"
"Identify design patterns in this code"

Junie automatically:
✅ Analyzes architecture
✅ Suggests improvements
✅ Provides reasoning

---

### Autonomous Execution (Tier 8)
How to use:
"Run 20 optimization iterations and keep the best"
"Execute this bash loop and measure results"
"Measure performance for each iteration"

Junie automatically:
✅ Runs loop unattended
✅ Tracks metrics
✅ Keeps best result
✅ Commits to git

---

### Specialized Skills (Tier 9-10)
- Data processing: "Parse this CSV and extract rainfall data"
- Network: "Test this API endpoint with different parameters"
- Database: "Write a SQL query to get monthly rainfall"
- Containers: "Create a Dockerfile for this Python app"

---

### GitHub Actions (Tier 11)
How to use:
"Set up GitHub Actions for this repository"
"Create a workflow that runs tests on every push"
"Add auto-fix for failing tests"

Junie automatically:
✅ Runs /install-github-action
✅ Creates workflow files
✅ Configures triggers
✅ Sets up MCP servers

---

### Performance Optimization (Tier 12)
How to use:
"Profile this code to find bottlenecks"
"Optimize this for 20% speed improvement"
"Compare performance before and after"

Junie automatically:
✅ Profiles code
✅ Identifies slow parts
✅ Suggests optimizations
✅ Measures improvement

---

## SKILL COMBINATION PATTERNS

### Pattern 1: Feature Implementation
Skills needed:
1. Code writing (write feature)
2. Test writing (test feature)
3. Documentation (document feature)
4. Git operations (commit feature)
5. GitHub Actions (deploy feature)

Timeline: 45 min

### Pattern 2: Performance Optimization
Skills needed:
1. Performance profiling (find bottleneck)
2. Loop execution (test 20 variants)
3. Metric measurement (track improvements)
4. Decision making (keep best)
5. Git operations (commit best)

Timeline: 60 min

### Pattern 3: Bug Fix
Skills needed:
1. Debugging (identify issue)
2. Research (find similar issues)
3. Code modification (fix issue)
4. Test writing (prevent regression)
5. Git operations (commit fix)

Timeline: 30 min

### Pattern 4: Refactoring
Skills needed:
1. Code analysis (identify issues)
2. Refactoring strategies (improve code)
3. Test execution (ensure nothing breaks)
4. Performance comparison (before/after)
5. Git operations (commit refactoring)

Timeline: 45 min

---

Created: 2026-03-30 (Session 43A)
Status: Complete skill inventory
Next: Session 43B application
