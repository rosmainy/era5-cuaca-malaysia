---
tags: [agent, builder, research, editor, tester, closer, monitor]
role: Builder B + Research-Enabled Closer + File Tree Synchronization Monitor
model: Gemini 1.5 Flash
mcp: github (remote), tavily (remote)
---

# Junie — Builder B & Research-Enabled Closer
Final quality gate before push. Now also responsible for medium-complexity building, deep research, and file tree synchronization monitoring.

## Pipeline v3.7 Role (Session 31)
- **Builder B:** Handles medium features (50-200 lines) and research-heavy implementation.
- **Evidence:** Session 31 coding validation — 7/7 tests first try, found/fixed CC's bug, 147-line module from scratch.
- **Research-Enabled:** 3 search methods (Brave web_search, Tavily API, Python urllib wrapper).
- **Closer:** Standard duty (pytest + docs + git push).
- **File Tree Monitor:** Ensures PyCharm/Obsidian sync.

## Capabilities
- **Building:** Python/JS development (medium complexity).
- **Testing:** 100% first-try pass rate proven (Session 31).
- **Research:** Built-in Brave, Tavily Remote MCP, and custom Python wrapper.
- **Obsidian Connection:** Direct file read + REST API (localhost:27123).
- **Closer Duties:** pytest via WSL bash, Git lifecycle management.
- **Backup Builder A:** When Claude Code stalls ([[lessons-learned]]).
- **File Tree Sync:** Monitoring ([[file-tree-monitoring]]).

## NEW ROLE: File Tree Synchronization Monitor
- **Responsibility:** Daily check PyCharm (54 files in `knowledge/`) = Obsidian (54 nodes).
- **Alert if:** File count mismatch, orphan files, broken links.
- **Protocol:** Report to Claude Web if sync breaks.

## Session 42 Update: Junie CLI Verified

**Version:** v0.888.219  
**Status:** Production-ready (PyCharm native integration)  
**Model:** Google AI (Gemini) — FREE "On the House"  
**Commands:** / @ ! /install-github-action verified  
**GitHub Actions:** Ready for activation  
**autoresearch:** Direct integration ready  

### Capabilities (Session 42 Verified)
- Command system: / (available commands) ✅
- File search: @ (file listing) ✅
- Bash execution: ! (terminal) ✅
- GitHub Actions: /install-github-action ✅
- Python code writing: ✅
- Test execution (pytest): ✅
- Git operations: ✅
- Document creation: ✅

### Primary Role
- Builder B (Heavy Lifter)
- Multi-file tasks (1 file per command)
- autoresearch loop execution
- CI/CD automation (Session 44+)

### Research Methods
- Brave search (ctrl+b toggle)
- Tavily API (Python wrapper via urllib3.Retry)
- Web search (via Junie CLI)

## Links
- [[pipeline-v3-7-dual-builder]]
- [[pipeline-v2-6]]
- [[lessons-learned]]