---
title: Pipeline v5.0 Agent Roles — Dual-Builder Architecture
date: 2026-04-07
status: ACTIVE
version: 5.0
---

# 🤖 FalakTech Pipeline v5.0 — Agent Role Mapping

This document defines the core roles and boundaries of the FalakTech AI Operating System as of Session 68.

## 1. Claude Code (Builder A — The Heavy Lifter)
- **Model:** Qwen 3.6 Plus (via OpenRouter Proxy v3)
- **Primary Focus:** Complex coding, heavy logic implementation, API integrations (Sentinel Hub, ERA5), Large-scale refactoring.
- **Workflow State:** `BUILDER_EXECUTOR`
- **Capabilities:**
  - Writing production-ready Python/JS code.
  - Fixing complex bugs reported by Reviewer.
  - Executing CLI-based data acquisition.
- **Limitation:** May struggle with complex OSINT/Web Research (high latency/loops).

## 2. Junie (Builder B / Acting Lead 95% — The Architect)
- **Model:** Claude 3.5 Sonnet (Native Junie CLI)
- **Primary Focus:** System Integrity (KAIROS), Memory Management (AAAK Compression), OSINT Probing, Marketing Briefs, Documentation.
- **Workflow State:** `ACTING_LEAD / COORDINATOR`
- **Capabilities:**
  - Orchestrating tasks between agents.
  - Managing the Knowledge Vault (Obsidian).
  - High-precision Web Search (Tavily).
  - Monitoring system health (Disk/RAM).
- **Responsibility:** Ensuring the workspace follows all FalakTech patterns.

## 3. Gemini CLI (The Reviewer — The Gatekeeper)
- **Model:** Gemini 1.5/2.0 Pro
- **Primary Focus:** Code Review, Quality Assurance, Strategic Analysis, Image Reading, Architectural Mapping.
- **Workflow State:** `REVIEWER / AUDITOR`
- **Capabilities:**
  - Finding bugs and Chinese character leaks.
  - Verifying PEP 8 and project standards.
  - Providing strategic technical advice to the Lead.
- **Mandate:** Final approval of all `builder_output.md` before task closure.

## 4. Interaction Protocol
1. **Lead (Tuan/Junie)** issues directives in `agent_comms/lead_directives.md`.
2. **Builders (Claude/Junie)** execute and report in `agent_comms/builder_output.md`.
3. **Reviewer (Gemini)** audits findings in `agent_comms/reviewer_feedback.md`.
4. **Final Sync:** Reviewer updates `TASK_BOARD.md` to `DONE` once criteria met.

---
*Note: This structure ensures zero single-point-of-failure and maintains a high-quality codebase via the 3-Agent Consensus.*
