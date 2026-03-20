---
tags: [agent, editor, tester, closer, monitor]
role: Editor + Tester + Closer + Backup Builder + File Tree Synchronization Monitor
model: Gemini 3 Flash
mcp: github (remote)
---

# Junie — Editor, Tester, Closer, Monitor
Final quality gate before push. Now also responsible for file tree synchronization monitoring.

## Capabilities
- pytest via WSL bash
- Git add, commit, push (FINAL)
- MCP GitHub (remote mode)
- Backup builder when Claude Code stalls ([[lessons-learned]])
- File tree synchronization monitoring ([[file-tree-monitoring]])

## NEW ROLE: File Tree Synchronization Monitor
- **Responsibility:** Daily check PyCharm (15 files in `knowledge/`) = Obsidian (15 nodes).
- **Alert if:** File count mismatch, orphan files, broken links.
- **Protocol:** Report to Claude Web if sync breaks.

## Links
- [[pipeline-v2-6]]
- [[lessons-learned]]