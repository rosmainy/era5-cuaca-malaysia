---
tags: [pattern, production, mcp]
created: 2026-03-30
status: active
source: lessons #132, #118, #130
---

# Tavily-MCP Configuration Lifecycle

## Context
Tavily MCP is a remote server (not npx-based like GitHub MCP). Configuration requires the correct package name, URL format, and session restart. This pattern documents the full lifecycle from installation to verification.

## Problem
Wrong package name causes 404 errors:
- `@tavily-ai/mcp-server` (WRONG)
- `tavily-mcp` (CORRECT)

Additionally:
- MCP config changes require CLI restart to take effect
- Environment variables don't auto-expand in MCP configs
- API key must be embedded in URL query params

## Solution
Follow this lifecycle:

1. **Install**: `npm install -g tavily-mcp` (NOT @tavily-ai/mcp-server)

2. **Configure** (in `.gemini/settings.json`):
```json
{
  "mcpServers": {
    "tavily": {
      "command": "npx",
      "args": ["-y", "tavily-mcp"],
      "env": {
        "TAVILY_API_KEY": "${TAVILY_API_KEY}"
      }
    }
  }
}
```

3. **Alternative (Remote Server)**:
```json
{
  "mcpServers": {
    "tavily-remote": {
      "url": "https://mcp.tavily.com/mcp/?api_key=YOUR_KEY"
    }
  }
}
```

4. **Restart**: Close and reopen Claude Code/Gemini CLI

5. **Verify**: Run `/mcp list` to confirm server appears

## Code Example
```json
// .gemini/settings.json (working configuration)
{
  "mcpServers": {
    "tavily": {
      "url": "https://mcp.tavily.com/mcp/",
      "env": {
        "TAVILY_API_KEY": "tvly-..."
      }
    }
  }
}
```

## Evidence
- Lesson #132: Correct package name verified via npx
- Lesson #118: Remote MCP URL format documented (no npx needed)
- Lesson #130: Env variable expansion issue noted (manual pass-through required)
- Session 35: Root cause analysis in `knowledge/00-inbox/tavily-mcp-fix-session-35.md`

## Related Patterns
- [[exp-10-gemini-mcp-github]]
- [[mcp-preflight-verification]]
- [[junie-vault-integration]]