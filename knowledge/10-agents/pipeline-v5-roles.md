---
title: Pipeline v5.1 Agent Roles — Dual-Builder Balance (Updated Session 70)
date: 2026-04-08
status: ACTIVE
version: 5.1
---

# 🤖 FalakTech Pipeline v5.1 — Agent Role Mapping (Refined)

This document defines the refined roles and boundaries of the FalakTech AI Operating System to ensure high performance and prevent API rate-limiting (HTTP 429).

## 1. Claude Code (Builder A — Utility Support)
- **Model:** Qwen 3.6 Plus (via OpenRouter Proxy v3)
- **Primary Focus:** **Minor Coding Tasks** & **Utility Scripts**.
- **Scope of Work:**
  - Writing **Unit Tests** for existing modules.
  - Improving **Documentation** (Docstrings, README, Knowledge Vault).
  - **PEP 8 Linting** and code style cleanup.
  - Small utility scripts (Log management, file renaming, metadata updates).
- **Constraint:** Limited to 1-2 small tasks per turn to avoid HTTP 429 "Too Many Requests".
- **Interaction:** Works in parallel with Junie, focusing on supporting the core logic built by Junie.

## 2. Junie (Builder B / Acting Lead 95% — High-Stakes Architect)
- **Model:** Claude 3.5 Sonnet (Native Junie CLI)
- **Primary Focus:** **High-Stakes Implementation** & **System Integrity**.
- **Scope of Work:**
  - **Complex API Integrations** (Sentinel Hub, ERA5, CDS).
  - **Core Architecture** and System Refactoring.
  - **Integrity Audits** (GIS Coordinate Standards, Karpathy Protocol).
  - **OSINT Probing** and Strategic Intelligence.
- **Responsibility:** Ensuring the core "Engine" of FalakTech is robust and accurate.
- **Workflow State:** `ACTING_LEAD / CORE_EXECUTOR`.

## 3. Gemini CLI (The Reviewer — The Gatekeeper)
- **Model:** Gemini 1.5/2.0 Pro
- **Primary Focus:** **Quality Assurance** & **Strategic Audit**.
- **Scope of Work:**
  - Final review of all code before merge.
  - Image reading and visual validation of maps/satellite data.
  - Analyzing project-wide contradictions and "Technical Debt".
- **Workflow State:** `REVIEWER / AUDITOR`.

---
*Note: This v5.1 Refinement (Session 70) establishes Junie as the primary core builder for complex logic, while Claude Code acts as a focused utility team, ensuring the system remains responsive and free from API bottlenecks.*
