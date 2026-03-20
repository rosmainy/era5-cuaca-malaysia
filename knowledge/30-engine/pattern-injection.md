---
tags: [engine, pattern, workflow]
---

# Pattern Injection Workflow

Since Claude Code cannot use MCP ([[lessons-learned]]), patterns are injected via files:

1. Gemini/Junie search GitHub → extract patterns
2. Save to knowledge/20-codex/ or patterns/
3. Claude Code reads pattern files before building
4. Result: Pattern-aware code output

## Links
- [[lessons-learned]]
- [[weather-viz-patterns]]