---
tags: [sop, pattern, production, 30-engine]
created: 2026-03-28
status: active
lesson: [#129]
---

# VaultBridge Pattern

## Context
Use this pattern when you have multiple agents in a hybrid environment (Windows + WSL) that need to access a shared knowledge vault (Obsidian).

## Problem
Different agents have different network and filesystem access levels. Gemini CLI (Windows) can access the Obsidian Local REST API, but Junie (WSL) is often blocked by the Windows Firewall from reaching the same API on `localhost`.

## Solution
Implement a "REST-first, File-fallback" strategy. Agents that can reach the API should use it for rich metadata and search, while agents blocked by the firewall should fall back to direct filesystem access via the WSL mount point (`/mnt/c/...`).

```python
import os
from pathlib import Path

class VaultBridge:
    def __init__(self, vault_path="/mnt/c/Users/rosma/era5-cuaca-malaysia/knowledge"):
        self.vault_path = Path(vault_path)
        self.api_url = "http://localhost:27123/vault/"
        self.api_key = os.getenv("OBSIDIAN_API_KEY")

    def read_note(self, relative_path):
        # Fallback to direct file read for WSL agents
        file_path = self.vault_path / relative_path
        if file_path.exists():
            return file_path.read_text(encoding="utf-8")
        return None

# Usage
bridge = VaultBridge()
content = bridge.read_note("30-engine/vault-reader.md")
```

## Benefits
- **Resilience**: Agents remain functional even if the API server or firewall blocks access.
- **Universal Access**: 3/3 agents can access the vault (2 via REST/File, 1 via File).
- **No Extra Cost**: Direct file reading has zero API token cost and zero latency.

## Anti-patterns
- **API-only dependency**: Hard-failing when the REST API is unreachable.
- **Inconsistent paths**: Using different naming conventions between API and File access.

## References
- Lesson #129
- [[knowledge/30-engine/vault-reader.md]]
- [[knowledge/00-inbox/research-obsidian-api-bridge.md]]
