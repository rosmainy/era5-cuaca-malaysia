# Tavily MCP Fix — Session 35

## Problem
Tavily MCP failed in Session 34 and 35 with "Tool not found" error.

## Root Cause
Wrong npm package name in .gemini/settings.json:
- ❌ Incorrect: `@tavily-ai/mcp-server` (returns 404)
- ✅ Correct: `tavily-mcp`

## Fix Applied
Updated .gemini/settings.json:
```json
"tavily": {
  "command": "npx",
  "args": ["-y", "tavily-mcp"],  // CORRECTED
  "env": { "TAVILY_API_KEY": "${TAVILY_API_KEY}" }
}
```

## Verification
- Session restart required for MCP reload.
- Test command: `tavily_search query "python pytest best practices"`
- Expected: 6 Tavily tools available.
- Total MCP tools: 32 (26 GitHub + 6 Tavily).

## Memory Saved
- Key: "tavily-mcp-package-name"
- Value: "Official Tavily MCP package is 'tavily-mcp' not '@tavily-ai/mcp-server'. This was the root cause of Session 34 and 35 failures."

## Prevention
- Lesson #132 created.
- Memory key saved (permanent).
- Fix documented in vault.
