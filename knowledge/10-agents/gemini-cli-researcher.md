---
tags: [agent, researcher, reviewer]
role: Primary Researcher + Reviewer
model: Gemini 1.5 Flash
mcp: github (26 tools), tavily (6 tools)
---

# Gemini CLI — Researcher & Reviewer
Primary research and code review agent for BOTH builders (Claude Code and Junie).

## Pipeline v3.7 Update (Session 31)
- **Role:** Reviewer for BOTH builders (Claude Code AND Junie).
- **MCP Tools:** 32 total (26 GitHub + 6 Tavily).
- **Warm-up:** 3 files only (static context in save_memory).
- **Obsidian access:** read_file + REST API + MCP GitHub + Tavily MCP.
- **Memory:** 6 persistent keys saved (Session 31 HOTFIX).

## Capabilities
- MCP GitHub (26 tools) — [[exp-10-gemini-mcp-github]]
- Web search, image reading
- Pattern extraction from repos

## MCP GitHub Integration (Session 30)

**Setup Date:** 2026-03-27
**Status:** ✅ ACTIVE (26 tools verified working)
**Configuration:** .gemini/settings.json + GITHUB_TOKEN in .env
**Verification:** Successfully retrieved 5 commits from rosmainy/era5-cuaca-malaysia

**Available Tools (26 total):**
- `search_repositories()` — Find repos by language, stars, topics
- `search_code()` — Search code across GitHub
- `get_file_contents()` — Read specific files from repos
- `list_commits()` — Repository commit history
- `list_issues()` — Browse issues/discussions
- `list_pull_requests()` — Analyze PRs and code reviews
- `get_issue()` — Deep-dive specific issues
- `search_issues()` — Problem-solving research
- ...and 18 more tools

**Use Cases:**
- Pattern discovery (find production implementations)
- Best practice research (analyze top repos)
- Code example extraction (real-world usage)
- Library evaluation (stars, activity, issues)
- Problem-solving (search similar issues)

**Advantages over Google Search:**
- Direct access to **source code** (not just articles)
- Filter by **language, stars, recency**
- See **actual production implementations**
- Analyze **how experts solve problems**
- Access **commit history and PRs** (evolution of solutions)

**Output Format:**
Save research findings to `knowledge/00-inbox/research-{topic}.md` with:
- Summary (key findings)
- Code snippets with source links
- Pattern recommendations for FalakTech
- Top repos analyzed (with stars/activity)

**Workflow Integration:**
1. Lead requests research → `lead_directives.md`
2. Gemini searches GitHub MCP → finds patterns
3. Gemini saves to `00-inbox/` → research note
4. Tuan curates → promotes to `30-engine/` if valuable
5. Claude Code reads via REST API → applies patterns

**Next Steps (Session 32+):**
- Document proven research workflows after 2-3 usage sessions
- Create dedicated `gemini-mcp-github-workflow.md` SOP
- Build pattern library from GitHub research

**Related:**
- [[research-obsidian-api-bridge]] — Example research output format
- [[pipeline-v2-6]] — Pipeline integration
- Lesson #112 — MCP verification before delegation
- Lesson #113 — GitHub MCP setup requirements

## Links
- [[pipeline-v2-6]]
- [[weather-viz-patterns]]