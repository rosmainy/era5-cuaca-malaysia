---
title: SOP: Cost-Benefit Research Pattern (Tavily vs Agent-Browser)
date: 2026-04-08
type: SOP
status: active
---

# [SOP-FT-006] — Cost-Benefit Research Pattern

### 1. Atomic (Intent)
Balance the speed/cost efficiency of Tavily API (Static) with the depth/accuracy of Agent-Browser (JS-Heavy/Human-Like) to maintain the $0 Cost Principle where possible.

### 2. Associative (Links)
- **Lessons:** Lesson #112 ($0 Cost Principle), Lesson #224 (Context Monitoring)
- **Tools:** Tavily (MCP), Agent-Browser, FireCrawl

### 3. Archive (Decision Matrix)

| Research Goal | Tool Choice | Why? |
| :--- | :--- | :--- |
| **Quick Factual Query** | Tavily | Fast, cheap ($0 with daily limits), low token overhead. |
| **JS-Heavy Website** | Agent-Browser | Tavily results often blank or partial on React/Vue apps. |
| **Deep OSINT (Maigret)** | Agent-Browser | Navigating multiple profile pages requires session handling. |
| **Technical Documentation** | Tavily | MDN/GitHub are easily crawled by static search. |
| **Interactive Map Search** | Agent-Browser | Required for Mapillary or Sentinel Hub playground interactions. |

### 4. Knowledge (Execution Pattern)
- **Default Strategy:** Start with Tavily. If result = "No data found" or "Access Denied", switch to Agent-Browser.
- **Budgeting:** Never exceed 5 Agent-Browser steps without explicit Tuan approval (prevents infinite reasoning loops).
- **Extraction:** If Agent-Browser captures a visual, save to `data/raw/visual_inbox/` (Lesson #221) and distill to AAAK.

**Standard:** AAAK Pattern v1.1
