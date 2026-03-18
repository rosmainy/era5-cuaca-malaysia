---
tags: [engine, pattern, workflow]
---

# Pattern Injection Workflow

Since Claude Code cannot use MCP ([[lesson-58]]), patterns are injected via files:

1. Gemini/Junie search GitHub → extract patterns
2. Save to knowledge/20-codex/ or patterns/
3. Claude Code reads pattern files before building
4. Result: Pattern-aware code output

## Links
- [[lesson-58]]
- [[weather-viz-patterns]]