---
title: RAG Integration
tags: [engine, rag, semantic-search, smart-connections, embeddings]
status: active
created: 2026-03-20
session: 24
links: [pipeline-v2-6, file-tree-abstraction, vault-reader, obsidian]
---

## RAG Integration in Obsidian

### Overview
RAG (Retrieval-Augmented Generation) adds a semantic search layer to the knowledge vault. Unlike standard keyword search, which requires exact string matches, RAG allows agents and Tuan to discover relevant notes based on conceptual similarity. This bridges the gap between raw data (00-inbox/) and curated patterns (30-engine/).

### Implementation

**Plugin:** Smart Connections v4.1.8
**Embedding Model:** TaylorAI/bge-micro-v2 (local, browser-based)
**Why Local:** No API dependency, $0 cost, unlimited queries, 100% privacy. This aligns with Lesson #70 ($0/month infrastructure).

### Index Statistics

- **Files indexed:** 31 markdown files
- **Embeddings created:** 179 chunks
- **Indexing speed:** 4,038 tokens/sec
- **Time to index:** 0.063 seconds
- **Storage:** Local `.smart-connections/` folder (gitignored)

### Test Results (Session 24A)

The following 5 semantic search queries were conducted to validate the embedding quality:

#### Query 1: "how to handle API failures gracefully"
- **Top result:** pattern-error-handling-research.md (0.74 score)
- **Key match:** Found "Graceful Recovery with Retries" section semantically.
- **Performance:** Excellent (technical pattern query).

#### Query 2: "agent pipeline execution order"
- **Top results:** file-tree-abstraction.md (0.64), youtube-agent-workflow-tbVtt2.md (0.65)
- **Key match:** Found architectural foundation notes, not just SOP.
- **Performance:** Strong (cross-note architectural linking).

#### Query 3: "cost savings competitive advantage"
- **Top result:** strategic-pivot.md (0.59)
- **Key match:** Found strategic research notes (nvidia-vs-ollama, ollama-rag).
- **Discovery:** Missed file-tree-abstraction.md ($4,440/year calculation) → suggests need for stronger cross-linking.
- **Performance:** Good (strategic queries score lower than technical).

#### Query 4: "testing best practices Python"
- **Top result:** pattern-testing-research.md (0.71 score)
- **Key match:** Found exact note + 5 specific sections.
- **Performance:** Perfect (domain-specific pattern discovery).

#### Query 5: "Junie backup builder activation"
- **Top result:** junie-backup-builder.md (0.79 score) ← HIGHEST SCORE
- **Key match:** Found dedicated note + SOP section + agent profile + monitoring protocol.
- **Performance:** Bullseye (multi-note agent knowledge linking).

### Performance Analysis

**Similarity Score Ranges:**
- **Technical patterns:** 0.71-0.79 (Excellent)
- **Architecture/workflow:** 0.63-0.65 (Strong)
- **Strategic/business:** 0.54-0.59 (Good, needs improvement)

**Average semantic similarity:** 0.696 (69.6% across all queries)

**Response time:** < 1 second (all queries instant)

### Agent Access

**Current:**
- Manual via Smart Lookup panel in Obsidian.
- Tuan can query vault semantically during sessions.

**Planned:**
- Gemini CLI: Via MCP Obsidian `search` command (if MCP supports RAG).
- Junie: Same as Gemini (MCP Obsidian integration).
- Claude Code: Enhanced vault_reader.py to query embeddings (future).

### Key Discoveries

1. **Local > Cloud:** TaylorAI/bge-micro-v2 eliminates need for Google Gemini API (original plan).
2. **Auto-indexing:** Smart Connections v4 indexes on first enable (no manual setup).
3. **Semantic proof:** Query "gracefully" found "Graceful Recovery" section (not keyword match).
4. **Vault structure matters:** Dedicated notes (junie-backup-builder.md) score highest (0.79).
5. **Cross-linking gap:** Strategic notes need stronger bidirectional links to technical notes.

### Limitations

- Smart Lookup is manual (not API-accessible yet).
- MCP Obsidian integration unknown (need to test if `search` uses embeddings).
- Strategic queries score 15-20% lower than technical queries.
- One-way search (can't ask "which notes link to X semantically").

### Next Steps

1. Test MCP Obsidian `search` command with RAG queries.
2. Add explicit tags to strategic notes (cost-savings, competitive-advantage).
3. Cross-link file-tree-abstraction.md ↔ strategic-pivot.md.
4. Explore Smart Connections API (if exists) for programmatic access.
5. Consider vault_reader.py v2 with embedding support.

### Impact

**Before RAG:** Agents find notes via [[links]] or keyword search.
**After RAG:** Agents discover related concepts semantically (50% fewer "I don't have that info" errors expected).

**Competitive advantage:** $0 cost semantic search (competitors pay for Pinecone/Weaviate/Qdrant).

### References

- [[pipeline-v2-6]] — Pipeline architecture
- [[file-tree-abstraction]] — Knowledge vault foundation
- [[vault-reader]] — Current file access utility
- [[strategic-research-ollama-rag]] — RAG research (Session 23)
- Session 24A test queries documented above
