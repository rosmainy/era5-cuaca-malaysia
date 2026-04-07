---
title: SOP: Human-in-the-Loop OSINT Decision Matrix
date: 2026-04-08
type: SOP
status: active
---

# [SOP-FT-005] — Human-in-the-Loop (HITL) OSINT Decision Matrix

### 1. Atomic (Intent)
Ensure high-stakes geospatial and OSINT findings are validated by Tuan (Human) to prevent AI hallucination in critical business decisions.

### 2. Associative (Links)
- **Knowledge:** `knowledge/30-engine/osint-operational-patterns.md`
- **Lessons:** Lesson #226 (SAR Satellites)
- **Tools:** Sentinel Hub, Maigret, Tavily

### 3. Archive (Decision Matrix)

| Trigger Scenario | AI Action | Escalation to Tuan? | Reason |
| :--- | :--- | :--- | :--- |
| **Cloud-Covered Flood** | Auto-fetch Sentinel-1 SAR. | **YES (MANDATORY)** | SAR interpretation is complex; requires human verification for insurance-grade proof. |
| **B2B Prospecting** | Maigret/Tavily profiling. | **NO** | Safe for draft marketing pitches. |
| **Client PII Verification** | Cross-ref OSINT sources. | **YES (ADVISORY)** | Legal/Privacy risks; Tuan must approve before storing PII. |
| **Clear Sky Verification** | Sentinel-2 NDVI/NDWI. | **NO** | High confidence automated visual assessment. |
| **Contradictory OSINT** | Source A != Source B. | **YES (URGENT)** | AI cannot resolve conflicting "Ground Truth" without guidance. |

### 4. Knowledge (Execution Pattern)
- **Step 1:** If trigger = YES, pause autonomous execution.
- **Step 2:** Generate `HITL_REQUEST.md` in `agent_comms/inbox/antigravity.md`.
- **Step 3:** Include: (a) Evidence link, (b) AI hypothesis, (c) Specific question for Tuan.
- **Step 4:** Wait for Tuan's "ACK" or "REJECT" before proceeding with the pipeline.

**Standard:** AAAK Pattern v1.1
