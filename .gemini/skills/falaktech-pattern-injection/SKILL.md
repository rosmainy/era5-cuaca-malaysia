---
name: falaktech-pattern-injection
description: Injecting project-specific best practices and architectural patterns from the vault into agents.
---
# SKILL: FalakTech Pattern Injection
**Version:** 1.0.0
**Status:** PRODUCTION
**Pattern:** Injecting knowledge from vault into agent loops.

## 1. Goal
Provide agents with project-specific best practices, rules, and architectural patterns.

## 2. Implementation
1. **Research:** Gemini/Junie research GitHub → extract patterns.
2. **Save:** Knowledge saved to `knowledge/30-engine/` as markdown notes.
3. **Read:** Claude Code reads pattern files before building (using VaultReader).
4. **Generate:** Pattern-aware code output.

## 3. Benefits
- **MCP Bypass:** Enables Claude Code (proxy-restricted) to access vault knowledge.
- **$0 Cost:** No subscriptions needed for RAG or vector databases.
- **Traceability:** Injected patterns are cited in code comments.

## 4. Successful Injections
- `retry-pattern.md` applied to `era5_api.py`.
- `logging-patterns.md` applied to `logger.py`.

## 5. Links
- [[pattern-injection]]
- [[vault-reader]]
- [[lessons-learned]]
