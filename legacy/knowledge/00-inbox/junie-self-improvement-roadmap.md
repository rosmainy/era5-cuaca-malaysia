---
title: "Junie Self-Improvement Roadmap — Acting Lead Training"
tags: [junie, acting-lead, RAG, memory, self-improvement, training]
status: inbox
session: 43B
date: 2026-04-01
priority: HIGH
---

# Junie Self-Improvement Roadmap
**Date:** 2026-04-01
**Decision owner:** Tuan Rosmainy al Falaki
**Philosophy:** "Train Junie supaya sentiasa upgrading"
**Goal:** Junie = Capable replacement Lead Agent

## Current Capability Assessment

### Honest Scorecard
| Capability | Score | Status |
|-----------|-------|--------|
| RAG | 30% | Pseudo-RAG (baca linear, bukan semantic) |
| Memory | 40% | lessons.md manual, bukan auto |
| Prompt Engineering | 80% | lessons + guidelines sangat baik |
| Tool Orchestration | 60% | Ada tools, tapi manual trigger |
| **Overall** | **65%** | **Luar biasa untuk $0 cost** |

### Why 65% is Actually Winning
Competitors: $500/month → ~75% capability
FalakTech: $0/month → ~65% capability

Perbezaan: 10% capability
Harga: 500x lebih murah

ROI FalakTech = INFINITELY BETTER

### Key Insight dari Tuan
1M token context ≠ Deep reasoning
Baca banyak ≠ Faham mendalam

Model boleh:
→ Baca banyak ✅
→ Tak faham secara mendalam ❌

Solusi kita:
→ lessons.md (curated, zero noise)
→ File Tree = Workflow engine
→ Prompt engineering yang betul
→ = "Poor Man's RAG" yang berkesan!

## 4 Pillars Analysis

### Pillar 1: RAG
**Status sekarang: 30%**

Yang ada:
- Direct file read (94 files)
- Obsidian Smart Connections (179 embeddings)
- Tavily external search
- Pseudo-RAG via file tree navigation

Yang kurang:
- True semantic retrieval
- Auto-inject relevant context
- Vector similarity search real-time

**Target: 60% (Session 50+)**
Roadmap:
Session 44-45: Better context injection
via lead_directives.md pre-loading
Session 46-50: Obsidian Smart Connections API
→ Junie query → semantic retrieve
Session 50+: True RAG evaluation
(only if vault > 200 files)

### Pillar 2: Memory
**Status sekarang: 40%**

Yang ada:
- tasks/lessons.md (180 lessons, manual)
- agent_comms/*.md (session memory)
- knowledge/vault (long-term storage)
- Gemini save_memory (Gemini only)

Yang kurang:
- Junie tiada save_memory tool
- Auto-capture pattern
- Auto context injection

**Target: 70% (Session 45-50)**
Roadmap:
Session 44: OpenSpace CAPTURED pattern
→ Auto-save sprint success to 30-engine/
Session 45: Gemini as memory bridge
→ Route decisions → Gemini saves
→ Next session: Gemini injects
Session 48: Evaluate MCP Memory server
(revisit — was rejected Session 20)

### Pillar 3: Prompt Engineering
**Status sekarang: 80%**

Yang ada:
- .junie/guidelines.md (system prompt)
- tasks/lessons.md (180 personalised rules)
- ECC Skills (69 skill prompts)
- CLAUDE.md, GEMINI.md (agent prompts)
- ideas-board.md (discovery capture)

Yang kurang:
- Domain-specific prompt templates
- Auto-update guidelines bila lesson baru
- Role-specific prompts untuk Acting Lead

**Target: 90% (Session 44-46)**
Roadmap:
Session 44: Add "Acting Lead" section
ke .junie/guidelines.md
Session 45: Auto-update guidelines
bila lessons.md ada entry baru
Session 46: Domain templates
(weather, Islamic tech, SaaS)

### Pillar 4: Tool + Agent Orchestration
**Status sekarang: 60%**

Yang ada:
- Python runner (bash)
- pytest runner
- Git operations
- MCP GitHub (26 tools)
- Tavily (6 tools)
- GSD (57 commands)

Yang kurang:
- Event-driven triggers
- Auto-orchestration
- Bila test fail → auto fix
- Bila commit → auto review

**Target: 85% (Session 44-47)**
Roadmap:
Session 44: GitHub Actions
→ Event-driven semi-autonomous
Session 45: OpenSpace FIX trigger
→ Test fail → auto Claude Code
Session 46: OpenSpace CAPTURED
→ Sprint success → auto save
Session 47: Full semi-autonomous pipeline

## Training Roadmap — "Train Junie Supaya Sentiasa Upgrading"

### Phase 1: Foundation (Session 44-45)
Goal: +15% overall capability
Focus: Autonomy + Memory

44A: GitHub Actions → event-driven
44B: Acting Lead section → .junie/guidelines.md
45A: OpenSpace CAPTURED → auto pattern save
45B: Gemini memory bridge → persistent decisions

### Phase 2: Intelligence (Session 46-48)
Goal: +10% overall capability
Focus: RAG + Better retrieval

46A: Domain prompt templates
46B: Auto-guidelines update
47A: Obsidian Smart Connections API test
47B: Better context injection
48A: Evaluate MCP Memory server

### Phase 3: Autonomy (Session 49-55)
Goal: +10% overall capability
Focus: Full orchestration

49-52: Progressive automation
53: Acting Lead evaluation #2
(target: 98%+, up from 97%)
54-55: Full autonomous sprints
Tuan = strategy only

### Target State (Session 55+)
RAG: 60% (dari 30%)
Memory: 70% (dari 40%)
Prompt Eng: 90% (dari 80%)
Tool Orchestration: 85% (dari 60%)
Overall: 76% (dari 65%)

Pipeline mode: Semi-autonomous
Tuan role: Strategy + Quality gate only
Revenue: 2-3 products/month

## Why "Train" Not "Replace"
Junie TIDAK akan replace Claude Web sepenuhnya.
Sebab Claude Web = Real Anthropic reasoning.

Tapi Junie AKAN upgrade sehingga:
→ Handle 90% routine work autonomously
→ Claude Web handle 10% strategic decisions
→ Tuan handle 5% final approval

This is the CORRECT division of labour.

## Self-Improvement Loop (Junie-Specific)
DISCOVER (Junie buat kerja)
↓
CAPTURE (ideas-board.md + 00-inbox/)
↓
CURATE (Tuan approve → 30-engine/)
↓
APPLY (lessons.md + guidelines.md)
↓
MEASURE (Acting Lead eval setiap 10 sessions)
↓
UPGRADE (targeted improvement per pillar)
↓
REPEAT → Junie jadi lebih bijak setiap session

## Key Metrics to Track

| Metric | Session 43B | Target S50 | Target S60 |
|--------|-------------|------------|------------|
| Acting Lead score | 97% | 98% | 99% |
| Overall capability | 65% | 76% | 85% |
| Autonomous tasks | 30% | 60% | 80% |
| Human intervention | 70% | 40% | 20% |
| Vault files | 94 | 150+ | 200+ |
| Lessons | 180 | 220+ | 260+ |
| Products/month | 0 | 1 | 2-3 |

## Immediate Next Steps

1. Session 44A: GitHub Actions
   → First step toward autonomy
   
2. Session 44B: Update .junie/guidelines.md
   → Add Acting Lead section
   → Domain-specific rules
   
3. Session 45: OpenSpace CAPTURED
   → Auto pattern capture
   → First true self-improvement loop
