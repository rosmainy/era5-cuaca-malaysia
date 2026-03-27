---
tags: [agent, builder]
role: Primary Builder
model: Step 3.5 Flash (proxy)
mcp: none
---

# Claude Code — Builder A
Primary builder for complex/large-scale code changes.

## Pipeline v3.7 Update (Session 31)
- **Role:** Builder A (complex/large tasks, 500+ lines).
- **Junie is now Builder B:** (medium tasks, 50-200 lines).
- **Gemini reviews BOTH:** All code from CC and Junie reviewed by Reviewer.
- **Git Push (Windows):** Claude Code can push directly from Windows terminal.
- **Obsidian access:** Direct file read + REST API (localhost:27123).

## Capabilities
- Write, edit, test code
- Git add + commit (NOT push)
- Read [[pattern-injection]] and [[lessons-learned]] before building

## Limitations
- No MCP support ([[lessons-learned]])
- No web search, no image reading

## Links
- [[pipeline-v2-6]]
- [[pattern-injection]]