---
title: Andrej Karpathy autoresearch Evaluation
tags: [research, power-up, agent, pipeline]
status: inbox
session: 42
date: 2026-03-30
---

# autoresearch by Karpathy — FalakTech Evaluation

## Lead Decision (CONFIRMED — Primary Mission)
- **Score:** 48/50 (Elite Fit)
- **Decision:** PRIMARY MISSION — adopt pattern, hold other sessions
- **Owner:** Tuan Rosmainy al Falaki
- **Confirmed:** 2026-03-30
- **Philosophy:** "Adopt the PATTERN, not the application" (Gemini + Tuan)
- **Execution:** Session 43 pilot → Session 44+ production
- **Holds:** All other pipeline additions deferred until autoresearch proven

## What It Does
`autoresearch` is an autonomous experimentation framework designed to let AI agents (like Claude Code) iteratively improve a target file (typically a training script) to optimize a specific numerical metric. It automates the "tweak-run-evaluate-decide" loop that human researchers usually perform manually.

## How It Works
The system operates on a "One File, One Metric" principle:
1. **Instructions (`program.md`)**: A human provides high-level goals and constraints in Markdown.
2. **Playground (`train.py`)**: The agent is given access to a single editable file.
3. **Execution (`prepare.py` / `train.py`)**: The agent makes a code change, commits it via Git, runs the script for a fixed budget (e.g., 5 minutes), and reads the output metric.
4. **Decision Logic**: If the metric improves, the commit is kept. If not, the agent reverts the change (`git revert`).
5. **Recursion**: The loop repeats indefinitely, accumulating small improvements into significant gains.

## FalakTech Fit Score

| Dimension | Score | Notes |
|-----------|-------|-------|
| Cost | 10/10 | $0 possible via our `proxy_v3.py` (MiniMax M2.5) and local compute. |
| Compatibility | 10/10 | Perfectly aligns with our "File Tree Abstraction" and coding agent stack. |
| Complexity | 10/10 | Extremely minimalist (just a few Python scripts and a pattern). |
| Power-up value | 9/10 | Enables "Self-Improving Skills" and autonomous hyperparameter tuning for weather models. |
| Risk | 9/10 | Low risk due to Git-based rollback mechanism. |

**Total Score: 48/50 (Elite Fit)**

## Gap Analysis
- **Already have**: Multi-agent coordination (`agent_comms/`), validation gates, and structured skills (`ECC`).
- **Would add**: An *autonomous optimization loop*. Currently, our builders make changes and we review them once. `autoresearch` allows the builder to "grind" through 100 variations overnight to find the absolute best implementation of a specific algorithm or visualization.

## Integration Assessment
- **Effort**: 2-4 hours to set up a pilot `program.md` and a target script.
- **Risk**: LOW. The pattern is non-destructive and isolated.
- **Cost**: $0 (using our existing free-tier LLM infrastructure).

## Recommendation: **PILOT**
We should not "install" it as a tool, but **ADOPT THE PATTERN** for Session 43+. 
**Concrete Pilot Use Case**: 
Automate the refinement of our `visualization/map_generator.py`. Define a "Performance Metric" (rendering time) or a "Quality Metric" (visual completeness via Gemini Inspector) and let an agent run 20 iterations to optimize the Folium code.

## References
- Repository: [github.com/karpathy/autoresearch](https://github.com/karpathy/autoresearch)
- Karpathy's Analysis: [X / Twitter Post](https://x.com/karpathy/status/1892641680323330303)
- Community Review: [Latent Space AINews](https://www.latent.space/p/ainews-autoresearch-sparks-of-recursive)
