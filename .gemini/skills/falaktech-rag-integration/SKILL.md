---
name: falaktech-rag-integration
description: Semantic search layer for conceptual discovery within the knowledge vault.
---
# SKILL: FalakTech RAG Integration
**Version:** 1.0.0
**Status:** PRODUCTION
**Pattern:** Semantic search for conceptual vault discovery.

## 1. Goal
Enable conceptual search across the knowledge vault to discover related notes without exact keyword matches.

## 2. Implementation
- **Provider:** Smart Connections v4.1.8.
- **Model:** Local bge-micro-v2 embeddings.
- **Cost:** $0 (local browser-based embedding).
- **Performance:** Avg 0.696 similarity across queries, <1s response.

## 3. When to Use
- Researching concepts across the vault.
- Identifying related patterns when building new components.
- Onboarding agents to new domain areas.

## 4. RAG Metrics
- 31 files indexed.
- 179 embedding chunks.
- Instant sub-second semantic search.

## 5. Links
- [[rag-integration]]
- [[file-tree-abstraction]]
