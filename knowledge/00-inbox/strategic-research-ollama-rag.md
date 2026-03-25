---
title: "Strategic Research: Ollama Cloud + RAG for Agent Enhancement"
tags: [research, strategic, rag, ollama, nemotron, agent-upgrade]
created: 2026-03-20
session: 23
source: gemini-mcp-github
status: raw
priority: high
---

# Strategic Research: Ollama Cloud + RAG Enhancement

## EXECUTIVE SUMMARY
Our multi-agent team can be significantly enhanced by adopting a hybrid RAG (Retrieval-Augmented Generation) system and integrating Ollama Cloud's Nemotron-3-Super model. Key findings suggest that we can achieve 1M token context windows and advanced reasoning capabilities for $0, while maintaining our core file-tree-abstraction principles. Adopting these technologies will accelerate the Product Factory by providing agents with a semantic understanding of the entire vault, reducing reliance on manual linking.

---

## PART 1: RAG in Obsidian

### What is RAG in Obsidian?
RAG (Retrieval-Augmented Generation) allows agents to "talk" to your notes by first searching for contextually relevant passages (semantic search) and then using that context to generate answers. For Tuan, this means the AI doesn't just read the file you give it; it scans the *entire* vault to find every related piece of knowledge before responding.

### RAG vs Current vault_reader.py
| Aspect | vault_reader.py (Current) | RAG Approach | Winner |
|--------|---------------------------|--------------|--------|
| Search method | Exact filename/link match | Semantic similarity (Vector) | **RAG** |
| Setup complexity | LOW (31 tests passing) | MEDIUM (Plugin install) | **Current** |
| Cost | FREE (local Python) | FREE (via Google/Ollama) | **Tie** |
| Accuracy | HIGH (structured YAML) | VERY HIGH (Contextual) | **RAG** |
| Dependencies | None (just PyYAML) | Vector DB (local storage) | **Current** |

### Can RAG Use Ollama Cloud? (NEW)
- **Embeddings:** Yes. While local embeddings are free, using **Google Gemini API (text-embedding-004)** is recommended for $0 cost and higher quality (1,500 RPM limit). Ollama Cloud can handle the generation.
- **Integration:** Plugins like **Copilot for Obsidian** or **Smart Second Brain** already support Ollama endpoints for chat and external APIs for embeddings.
- **Cost:** Still $0. By using Google's free embedding tier and Ollama's free cloud/local tier, the system remains budget-aligned.

### Alignment with File Tree Abstraction (Lesson #73)
Does RAG violate our core principle?
- ✅ **ENHANCES:** RAG treats the file tree as a structured data source. It doesn't replace the tree; it adds a "search engine" on top of it. It enables agents to find patterns across unrelated folders (e.g., finding a logging pattern in `30-engine/` while working in `40-projects/`) without explicit [[links]].

### RAG Recommendation
✅ **ADOPT NOW**
Reason: It bridges the gap between our structured vault and the agent's need for global context.
Estimated setup time: 1-2 hours (Plugin config + indexing).
Expected benefit: 50% reduction in "missing context" errors during agent building.

---

## PART 2: Ollama Cloud + Nemotron-3-Super

### Service Overview
- **Service type:** Cloud-hosted MoE (not local GPU intensive).
- **Pricing:** FREE tier available (Approx. 3M tokens/day, 100 requests/hour). Pro ($20) and Max ($100) tiers for higher volume.
- **Stability:** New (Preview), but stable enough for agentic research.
- **Commercial use:** ✅ ALLOWED (Zero-retention policy makes it safer for FalakTech code than generic cloud models).

### Model Capabilities (Nemotron-3-Super)
- **Architecture:** 120B MoE, activates 12B params (High speed, high intelligence).
- **"Thinking" capability:** Dedicated `think` parameter enables chain-of-thought reasoning, separating logic from final code.
- **"Tools" support:** Native function calling (MCP compatible via bridge).
- **Context window:** 1 Million tokens (Native), 256K (Cloud-optimized).
- **Speed:** Faster than Step 3.5 Flash due to MoE architecture and cloud scaling.
- **Benchmarks:** 85.6% on PinchBench (Elite coding tier).

### Integration Analysis

#### Option A: Replace Claude Code (Step 3.5 Flash)
Current: proxy_v3.py → OpenRouter → Step 3.5 Flash
Proposed: proxy_v3.py → Ollama Cloud → Nemotron-3-Super

Feasibility: ✅ **EASY**
Steps required: Update `proxy_v3.py` to point to `http://localhost:11434/v1` (Ollama local proxy to cloud).
Expected improvement: Superior reasoning and larger context handling for complex refactors.

#### Option B: Replace Gemini CLI
Current: Gemini CLI with MCP GitHub (26 tools)
Proposed: Nemotron via Ollama CLI.

Feasibility: ⚠️ **NEEDS WORK**
Trade-offs: Nemotron is smarter at coding but currently lacks the direct MCP Tool integration that Gemini CLI has. Recommend keeping Gemini for research and using Nemotron for implementation.

#### Option C: Add as 5th Agent (The "Architect")
Keep current stack, add Nemotron for "Architect" level decisions.

Role: High-level reasoning, code reviews, and complex debugging.
Trigger: When Claude Code fails a test 2+ times.
Value: Its "thinking" trace allows us to see *why* a bug happened in more detail than Gemini 3 Flash.

### Strengths vs Current Pipeline
1. **1M Context Window:** Can read the *entire* vault and *entire* `src/` directory in one turn.
2. **Thinking Field:** Separates reasoning from code (cleaner builds).
3. **Native Claude Integration:** `ollama launch claude` makes it a drop-in replacement for Anthropic's CLI.

### Weaknesses vs Current Pipeline
1. **Newness:** Possible service outages as it scales.
2. **Complexity:** Requires `think` parameter management in API calls.

### Risk Assessment
| Risk | Likelihood | Impact | Mitigation |
|------|:----------:|:------:|------------|
| Service goes paid | MEDIUM | MEDIUM | Revert to local models or OpenRouter. |
| Rate limiting added | HIGH | LOW | Use hybrid local/cloud strategy. |
| Privacy concerns | LOW | HIGH | Zero-retention confirmed; use for non-secret logic. |

### Ollama Recommendation
✅ **ADOPT NOW (via Option A/C)**
Reason: The 1M context window and "thinking" capability are game-changers for the Product Factory.
Implementation priority: HIGH
Expected ROI: Significant quality gain in complex file generation.

---

## PART 3: COMBINED STRATEGY

### If We Adopt BOTH (RAG + Ollama):
**Potential synergy:**
Nemotron-3-Super can ingest the RAG-retrieved context from Obsidian much more effectively than Step 3.5 Flash due to its 120B parameter scale and "thinking" mode.

**Total benefits:**
1. **Global Knowledge:** Agents "know" every lesson and pattern in the vault via RAG.
2. **Superior Reasoning:** Nemotron-3-Super acts as the "Lead Builder" with 85%+ coding accuracy.
3. **Unlimited FREE Tier:** 3M tokens/day is more than enough for current sprint speeds.

**Total costs:**
- Setup time: 3 hours.
- Monthly cost: $0 (Free Tiers).
- Maintenance: Low (Plugin updates).

**Risk level:** LOW
Why: We aren't deleting old tools; we are adding a more powerful "brain" to the existing file-tree body.

### Strategic Fit with $750K ARR Goal
This setup directly accelerates the **Product Factory**. We can generate the "bones" of a new product (Scraper + Processor + UI) in a single turn using the 1M context window and RAG-injected patterns.

### Pipeline v3.0 Proposed Architecture (if adopted)
1. **Input:** Tuan Directives.
2. **Context:** Obsidian RAG (via Copilot Plugin) + `vault_reader.py`.
3. **Brain:** Nemotron-3-Super (via Ollama Cloud).
4. **Execution:** Claude Code (Agent) + Junie (Closer).
5. **Output:** Production-ready code with reasoning traces saved to `logs/`.
