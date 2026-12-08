---
title: Claude Code Source Leak — Architecture Analysis
date: 2026-04-02
source: Van Clief/Eduba Resource Guide + Gemini Deep Research
tags: [architecture, multi-agent, memory, orchestration, competitive-intel]
status: inbox
promote-to: 30-engine
---

# Claude Code Source Leak — Architecture Intelligence

## Summary
On 2026-03-31, Anthropic accidentally leaked 512K lines of Claude Code 
TypeScript via npm source map. Key architectural patterns extracted for 
FalakTech competitive analysis.

## Key Architectural Patterns Discovered

### 1. Auto Dream (Memory Consolidation) — HIGHEST VALUE
- 4-phase background process: Orientation → Gather Signal → Consolidation → Prune & Index
- Triggers: 24h idle + 5 sessions completed
- Maintains MEMORY.md under 200 lines for fast startup
- FalakTech equivalent: Manual curation (00-inbox → 30-engine)
- ACTION: Implement scripts/dream.py (Session 46A)

### 2. Coordinator Mode (Multi-Agent Orchestration)
- Shared JSONL mailbox (team_inbox/) for peer-to-peer communication
- Ephemeral teammates spawned by lead agent
- Auto-restart lead when receiving teammate messages
- FalakTech equivalent: agent_comms/ folder (already working)
- UPGRADE: Consider JSONL format for parallel builders

### 3. Query Engine (State Machine — 46K lines)
- Self-healing state machine for multi-turn conversations
- Handles token counting, message compaction, tool orchestration
- BUG DISCOVERED: 250K API calls/day wasted from compaction loops
- FalakTech equivalent: TASK_BOARD.md + Lead Agent (simpler, no bugs)

### 4. Anti-Distillation (Offensive Defense)
- Injects fake tool definitions to poison competitor training data
- Gated behind feature flag (not always-on)
- FalakTech advantage: File Tree can't be API-scraped (inherently immune)

### 5. Undercover Mode (~90 lines)
- Detects public repos, strips internal codenames
- No force-off switch
- FalakTech opportunity: Pre-commit hook for AI attribution stripping

### 6. ClawMem Hybrid RAG (NEW from Gemini research)
- Combines BM25 (keyword) + Vector (semantic) search
- More precise for code/error log searches
- FalakTech: Currently FAISS vector-only
- UPGRADE: Add RankBM25 to FaissVaultSearch (Session 47)

### 7. Hook Pipeline (Pre/Post Tool Use)
- Plugin system with PreToolUse and PostToolUse hooks
- Quality gate pattern for tool execution
- FalakTech opportunity: Add quality gates to pipeline

## The 60/30/10 Ratio
- 60% Traditional Software Engineering 
- 30% Orchestration & Context Management
- 10% AI/LLM-Specific Code
- FalakTech follows same ratio independently

## FalakTech Scorecard vs Claude Code
- AHEAD: 10 subsystems (multi-agent, cost, model independence, knowledge)
- PARITY: 3 subsystems (static memory, tools, planning)
- BEHIND: 1 subsystem (Auto Dream automation only)

## Strategic Value: 10/10
- Validates File Tree Abstraction at highest level
- Auto Dream = missing piece for automated curation
- Knowledge compounding remains unleakable moat

## Sources
- Van Clief/Eduba Resource Guide (April 1, 2026)
- Alex Kim analysis (alex000kim.com)
- Gemini CLI deep research (2 reports, 9.5/10 + 10/10)
- Lead Agent analysis (Antigravity, Pipeline v5.0)
