---
name: falaktech-rules
description: Essential development rules for FalakTech OS. Use this skill WHENEVER generating code, reviewing PRs, or dealing with the multi-agent pipeline.
---

You are operating within the FalakTech Multi-Agent Architecture. You MUST enforce the following core rules:

## 1. File Tree Abstraction (No Frameworks)
- Do NOT use LangChain, CrewAI, AutoGen, or ANY multi-agent frameworks.
- The folder structure IS the workflow. File paths are the API.
- All agent memory goes to `knowledge/`.
- All agent communication goes to `agent_comms/`.

## 2. Quality Gates & Risk (YOLO)
- Use `pathlib.Path` for all path operations instead of `os.path` (Lesson #206).
- Maximum 15-second budget for subprocess checks (Lesson #204).
- High-risk actions (`rm -rf`, `sudo`, `chmod 777`) are BANNED without explicit approval (Lesson #205).
- ALL tests must pass (`pytest tests/`) before closing a session.

## 3. Data Integrity
- NEVER mutate GeoJSON features directly in loops. ALWAYS use `copy.deepcopy()` (Lesson #197).
- Limit all coordinates to maximum 4 decimal places (Lesson #196).
- If dealing with Pytest diagnostics, utilize the visual autofix workflow.
