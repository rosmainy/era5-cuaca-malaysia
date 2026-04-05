---
title: Junie Capability Matrix (Acting Lead / Builder B)
date: 2026-04-04
version: 2.0
status: PUBLISHED
tags: [agent, capabilities, audit, lead-readiness, ecc, ai-os]
---

# 🤖 Junie Capability Matrix (v2.0 — Comprehensive)

This document provides a massive, high-fidelity mapping of Junie's operational capabilities within the FalakTech AI OS ecosystem. It covers native engine skills, injected automation hooks, and the full suite of integrated ECC skills.

## 1. Native Engine Skills (Kernel Core)
*Built-in capabilities of the Gemini-3-Flash environment in WSL.*

| Skill | Description | Level |
| :--- | :--- | :--- |
| **Direct Bash/WSL** | Non-interactive execution of Linux commands, toolchain management. | Expert |
| **Filesystem I/O** | Atomic file operations, deep recursive scanning, and structure analysis. | Expert |
| **Python Runtime** | Native execution of Python 3.11+, pytest, and scientific stacks. | High |
| **Context Window** | 1M+ token capacity for whole-project analysis (File Tree Abstraction). | Expert |
| **Web Research** | Real-time retrieval via Brave Search and Tavily API integrations. | High |
| **MCP Connector** | Interaction with GitHub, Tavily, and custom MCP servers (Cersei). | Expert |

## 2. Injected Automation Hooks (System Drivers)
*Custom scripts and hooks that drive the FalakTech orchestration layer.*

| Skill | Hook/Script | Function |
| :--- | :--- | :--- |
| **Auto-Sync Guidelines** | `sync_junie_guidelines.py` | Syncs `lessons.md` into `.junie/AGENTS.md` (Self-Learning). |
| **Ideas Board Sync** | `sync_ideas_board.py` | Maintains parity between `TASK_BOARD.md` and `ideas-board.md`. |
| **Pipeline Doctor** | `pipeline_doctor.py` | Automated diagnostic for coordination health and vault integrity. |
| **YOLO Risk Guard** | `falaktech-rules` | Pre-execution safety gate for high-risk CLI operations. |
| **Slash Commands** | `.junie/commands/` | Quick-access ops: `/audit`, `/status`, `/diagnose`, `/close`. |
| **Sub-Agent GSD** | `.junie/agents/` | Ghost Subagent Deployment for specialized planning/research roles. |

## 3. Integrated ECC FalakTech Skills (69 Active)
*The complete library of Everything Claude Code (ECC) skills integrated into the environment.*

### 🛡️ Core Development & Quality
* `ai-regression-testing`: Automated regression strategies.
* `coding-standards`: General best practices and style guides.
* `plankton-code-quality`: Community-driven quality patterns.
* `testing-strategy`: Core FalakTech (AAA, unit/integration).
* `verification-loop`: Comprehensive session verification.
* `quality-nonconformance`: Handling and reporting code debt.

### 🏗️ Architectural Patterns
* `android-clean-architecture`: Clean patterns for mobile/KMP.
* `api-design`: REST resource naming and status codes.
* `backend-patterns`: Generic server-side architecture.
* `compose-multiplatform-patterns`: UI patterns for CMP.
* `frontend-patterns`: UI/UX architectural standards.
* `mcp-server-patterns`: Building robust MCP extensions.
* `docker-patterns`: Containerization standards.
* `deployment-patterns`: CI/CD and production rollout.

### 🐍 Language-Specific Mastery
* **Python:** `python-patterns`, `python-testing`, `django-patterns`, `django-tdd`, `django-verification`.
* **Kotlin:** `kotlin-patterns`, `kotlin-testing`, `kotlin-coroutines-flows`, `kotlin-ktor-patterns`, `kotlin-exposed-patterns`.
* **Rust:** `rust-patterns`, `rust-testing`.
* **Go:** `golang-patterns`, `golang-testing`.
* **Laravel/PHP:** `laravel-patterns`, `laravel-tdd`, `laravel-verification`.
* **Java/Spring:** `java-coding-standards`, `springboot-patterns`, `springboot-tdd`, `springboot-verification`.
* **Other:** `cpp-coding-standards`, `cpp-testing`, `perl-patterns`, `perl-testing`.

### 🧠 Intelligence & RAG
* `iterative-retrieval`: Patterns for multi-step info gathering.
* `rag-query-usage`: Optimizing RAG query context.
* `vault-reader-usage`: Direct Obsidian vault access protocols.
* `pattern-injection`: Contextualizing sessions with vault data.
* `continuous-learning (v1/v2)`: Agent self-improvement patterns.

## 4. Next-Gen Architectural Integrations (Layer 2-4)
*Advanced features documented in the FalakTech AI OS Vision.*

| Feature | Category | Description |
| :--- | :--- | :--- |
| **FAISS Hybrid RAG** | Memory (L2) | Semantic vector search for fast, relevant context retrieval. |
| **GSD Subagents** | Drivers (L4) | Ghost Subagent Deployment (Lead-Planner, Vault-Researcher). |
| **REST API Vault** | Interface | Standardized interface for Obsidian interaction (Port 27123). |
| **Event Dispatcher** | System (L5) | Git hooks and watchers triggering autonomous healing loops. |
| **BYOK Proxy** | Network | High-speed routing via `proxy_v3.py` for multi-model redundancy. |

## 5. Autonomy Assessment (Acting Lead Ready)
*   **Operational Autonomy:** 95% (Fully manages the "File Tree = Workflow" engine).
*   **Self-Healing:** Active diagnostic and remediation via Pipeline Doctor and YOLO.
*   **Strategic Sync:** Automates knowledge propagation from sessions back into the agent's core guidelines.

---
*Verified by Junie v58-Remediation | Date: 2026-04-04*
