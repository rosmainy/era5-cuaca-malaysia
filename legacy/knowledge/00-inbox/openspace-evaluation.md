---
title: HKUDS OpenSpace Evaluation
tags: [research, power-up, agent, pipeline]
status: inbox
session: 42
date: 2026-03-30
---

# HKUDS/OpenSpace — FalakTech Evaluation

## What It Does
OpenSpace is a **Self-Evolving Skill Engine** designed to let AI agents learn, reuse, and optimize skills from every task they perform. Instead of reasoning from scratch, agents capture successful execution patterns, fix broken ones, and derive new capabilities, making them significantly more token-efficient and smarter over time.

## Core Mechanism
Technically, it functions as a middleware layer between the Agent and its Tools:
1. **Grounding Layer**: Unified interface for Shell, GUI (Computer Use), MCP, and Web backends.
2. **Skill Engine**:
   - **Capture**: Extracts successful sequences from conversation history.
   - **Fix**: Automatically repairs skills that failed during execution.
   - **Retriever**: Uses BM25 + Embedding hybrid ranking to fetch relevant skills for a given task.
3. **Persistence**: Stores evolved skills in a SQLite-backed registry with versioning (DAG) and quality metrics.

## FalakTech Fit Score

| Dimension | Score | Notes |
|-----------|-------|-------|
| Cost | 10/10 | $0. Open-source Python, works with our proxy infrastructure. |
| Compatibility | 9/10 | Excellent fit for our MCP and File Tree Abstraction. |
| Complexity | 6/10 | High. Requires setting up the evolution loop and analyzer. |
| Power-up value | 10/10 | First-class "Self-Improving Agent" capability. |
| Risk | 7/10 | Research-grade code; may require significant "FalakTech-tuning". |
| autoresearch fit| 10/10 | Perfect complement. autoresearch = code; OpenSpace = instructions. |

**Total Score: 52/60 (Strategic Fit)**

## Gap Analysis
- **Already have**: Manual skill curation (ECC), validation gates, and coordination via `agent_comms/`.
- **Would add**: **Autonomous Skill Evolution**. Currently, humans (Tuan) or Reviewers curate patterns into `30-engine/`. OpenSpace would allow the agents to "propose" and "commit" their own skill upgrades based on execution history.

## autoresearch Compatibility
**High Synergy**. While Karpathy's `autoresearch` focuses on optimizing *source code* (e.g., `train.py`) to hit a metric, OpenSpace focuses on optimizing the *agent's mental model and instructions* (`SKILL.md`). Together, they create a two-pronged self-improvement loop: better code + better skills.

## Recommendation: **PILOT**
We should **PILOT** OpenSpace as an upgrade to our `knowledge/10-agents/` and `30-engine/` workflows.
**Strategy**: Instead of adopting the full framework, extract the **Evolution Logic** (FIX/DERIVED/CAPTURED) and integrate it into our GSD/ECC pipeline as a "Skill Optimizer" agent.

## References
- Repository: [github.com/HKUDS/OpenSpace](https://github.com/HKUDS/OpenSpace)
- Community: [open-space.cloud](https://open-space.cloud/)
- Research: Developed by HKU Data Science Lab (University of Hong Kong).
