---
title: Research — Obsidian API Bridge Alternatives
tags: [research, obsidian, api, mcp-alternative, game-changer]
status: inbox
created: 2026-03-26
session: 29
priority: HIGH
---

# Obsidian API Bridge — MCP Alternatives

## Context
MCP Obsidian FAILED with proxy_v3.py setup (lesson #107). Need alternative way for Claude Code to access Obsidian vault (2nd Brain) without MCP.

## Discovery (Session 29)
Obsidian has multiple API interfaces that bypass MCP entirely:

### Alternative 1: Obsidian Local REST API ⭐⭐⭐
- **Plugin:** coddingtonbear/obsidian-local-rest-api
- **Endpoint:** http://localhost:27123
- **Access:** Claude Code via bash curl (no proxy, no MCP)
- **Capabilities:** CRUD notes, search, list files
- **Example:** `curl http://localhost:27123/vault/agent_comms/lead_directives.md`
- **Status:** NEEDS RESEARCH (Session 30A)

### Alternative 2: Smart Connections API ⭐⭐
- **Already installed:** v4.1.8 with 179 embeddings
- **Potential:** ChatGPT-compatible API endpoint
- **Capabilities:** Semantic search (RAG), similarity scores
- **Example:** Query "find patterns related to logging" → ranked results
- **Status:** NEEDS RESEARCH (Session 30A)

### Alternative 3: Obsidian Terminal Bridge ⭐
- **Confirmed:** Terminal runs inside Obsidian (screenshot evidence)
- **Path:** C:\Users\rosma\era5-cuaca-malaysia\knowledge\
- **Method:** Python script queries → writes to shared file → Claude Code reads
- **Status:** VIABLE FALLBACK

## Why This Matters
- **Current:** Claude Code reads 2nd Brain via read_file (slow, rate-limited)
- **With REST API:** Claude Code queries 2nd Brain via curl (instant, no rate limit)
- **With Smart Connections:** Claude Code gets SEMANTIC SEARCH of 2nd Brain (RAG!)
- **Impact:** True AI-searchable knowledge base, zero proxy dependency

## Architecture Vision
Claude Code (Builder)
├── ECC Skills (auto-loaded, static) → 0 API calls
├── bash curl → REST API (dynamic) → instant, local
├── bash curl → Smart Connections (RAG) → semantic search
└── read_file (fallback) → only if REST fails


## Related
- [[file-tree-abstraction]] — Core architecture
- [[rag-integration]] — Current RAG setup
- [[pipeline-v2-6]] — Pipeline SOP
- Lesson #107 — MCP failure documentation
- Lesson #109 — REST API alternative
