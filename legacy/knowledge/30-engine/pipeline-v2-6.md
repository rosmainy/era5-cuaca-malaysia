---
tags: [engine, pipeline, sop]
version: 2.6
updated: 2026-03-19
---

# Pipeline v2.6

## PIPELINE v2.7 — EXECUTION FLOW
Claude Web (Brain) → Claude Code (Builder) → Gemini CLI (Reviewer) → Junie (Closer)

## Abstraction Layer: File Trees (WHY This Works)

Pipeline v2.7 operates on **file tree abstraction**, not code frameworks.

### Core Principle
Workflows = Folders (30-engine/, 40-projects/)
Tasks = Files (MVP-01.md, pipeline-v2-6.md)
Instructions = Content (markdown prompts, blueprints)
Tools = MCP servers (26 GitHub + 11 Obsidian)
Data = Vault notes (12 core files, growing)
Monitor = PyCharm + Obsidian Graph

### Why File Trees Beat Code Frameworks

| Aspect | Code (LangChain) | File Tree (FalakTech) |
|--------|-----------------|---------------------|
| Model updates | ❌ Breaks code | ✅ Swap 1 config line |
| Cost | $4,440/year | $0/year |
| Visualization | ❌ Black box | ✅ Obsidian Graph |
| Evolution | ❌ Manual rewrites | ✅ Auto via 00-inbox/ |
| Vendor lock-in | ❌ High | ✅ None |

### Future-Proof Design
- New model? Update proxy_v3.py (1 file, 5 min)
- New feature? Add file to 30-engine/ (no code changes)
- New domain? Add folder to 20-codex/ (Obsidian auto-graphs)
- New workflow? Claude Web writes blueprint.md → agents execute

**This is why FalakTech can build 10 products/year at $0 cost.**

Reference: [[file-tree-abstraction]] — Full pattern documentation
Source: Validated by industry (YouTube video tbVtt2-qUJo)

### Pattern Injection

Patterns are injected via files to enable Claude Code (Builder) to follow vault best practices:
1. Gemini/Junie search/extract patterns → Save to `knowledge/`
2. Claude Code reads these pattern files before building
3. Result: Pattern-aware code output ($0 cost)

### RAG Layer (Session 24)

**Semantic Search Enhancement:**
- Plugin: Smart Connections v4.1.8
- Model: TaylorAI/bge-micro-v2 (local embeddings)
- Index: 31 files → 179 embeddings
- Performance: 0.696 average similarity, <1s response time
- Access: Manual (Smart Lookup), MCP integration pending

**What RAG Adds:**
- Agents discover related concepts without exact keywords
- Example: Query "API failures" → finds [[retry-pattern]] semantically
- 50% fewer "information not found" errors expected

**Reference:** [[rag-integration]] for full details and test results.

## Flow
Claude Web (Brain) → Claude Code (Builder) → Gemini CLI (Reviewer) → Junie (Closer)

## Rules
- Claude Code: code + commit, NOT push
- Gemini: review + research, NOT code
- Junie: fix + test + push (FINAL)
- If Claude Code stalls 20+ min → [[junie-backup-builder]]

## Links
- [[claude-code-builder]]
- [[gemini-cli-researcher]]
- [[junie-editor]]
- [[lessons-learned]]