# SOP: Dual-Memory Layer Architecture (Obsidian + Memvid)

**Version:** 1.0 (2026-04-06)
**Objective:** Optimize AI agent performance and human alignment by separating "Semantic Knowledge" from "Episodic Technical Traces."

---

## 1. The Two Layers

### Layer A: Obsidian Vault (Semantic / Long-Term)
- **Format:** Human-readable Markdown (`.md`).
- **Storage:** `knowledge/` folder.
- **Content:** SOPs, Lessons Learned, final reports, project decisions, and domain rules.
- **Role:** **Source of Truth (SoT).** This is what the human (Tuan) reviews to ensure the agent is aligned with FalakTech values.
- **Access:** RAG search via `src/utils/hybrid_search.py`.

### Layer B: Memvid Engine (Episodic / Execution)
- **Format:** Binary Memory Capsule (`.mv2`).
- **Storage:** `data/memory/` (not tracked by Git, except for metadata).
- **Content:** Reasoning traces, raw tool logs, temporary state, high-frequency "frames" of agent thought process.
- **Role:** **Agent Sandbox Memory.** This provides sub-millisecond recall for the agent to "remember" what it did 5 seconds ago without cluttering the vault.
- **Access:** `memvid-sdk` via `src/utils/memvid_logger.py`.

---

## 2. Decision Logic: Where to Store?

| Data Type | Primary Storage | Reason |
| :--- | :--- | :--- |
| **New Lesson** | Obsidian (`tasks/lessons.md`) | Needs human audit & persistence. |
| **Debug Log (1000+ lines)** | Memvid (`logs.mv2`) | Bloats context, human won't read daily. |
| **Reasoning Trace** | Memvid (`traces.mv2`) | High-frequency, episodic only. |
| **Approved SOP** | Obsidian (`knowledge/30-engine/`) | Strategic asset, needs to be searchable. |
| **Weather Map Metadata** | Both | Obsidian for results, Memvid for raw audit trail. |

---

## 3. Implementation Guardrails
- **Rule 1:** Never store API keys or secrets in Memvid (even though it's binary, it's not a vault).
- **Rule 2:** The agent must "distill" Memvid episodic memory into Obsidian semantic memory at the end of each session (summarization).
- **Rule 3:** The `.mv2` files should be rotated/archived to prevent infinite growth.

---
**Status:** ✅ APPROVED PATTERN
**References:** Lesson #222, Memvid (2026)
