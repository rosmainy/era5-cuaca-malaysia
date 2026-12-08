# FalakTech Prayer Time MCP Server

Islamic prayer times MCP server built using `mcp-server-patterns` skill from Session 40.

## Overview

This MCP server provides:
- **get_prayer_times**: Calculate Islamic prayer times for any location
- **get_hijri_date**: Get current Hijri (Islamic) calendar date
- **prayer-times-reference**: Resource with calculation method documentation

## Installation

```bash
cd mcp-servers/prayer-time
npm install
```

## Usage

### Standalone (stdio transport)
```bash
npm start
```

### Integration with Claude Desktop

Add to your Claude Desktop config:
```json
{
  "mcpServers": {
    "prayer-time": {
      "command": "node",
      "args": ["/path/to/era5-cuaca-malaysia/mcp-servers/prayer-time/src/index.js"]
    }
  }
}
```

## Development

Built with:
- `@modelcontextprotocol/sdk` - MCP server SDK
- `zod` - Input validation
- Node.js 18+

## Context

Created during Session 41 GSD Pilot to validate:
- mcp-server-patterns skill from Session 40
- GSD orchestration for MCP development
- Context rot solution effectiveness