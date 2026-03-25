---
tags: [research, agent-upgrade, github, claude-code]
date: 2026-03-24
status: review
source: https://github.com/affaan-m/everything-claude-code
---

# Research: everything-claude-code Repository

## Overview
**Stars:** 50K+ | **Forks:** 6K+ | **Last Update:** March 2026 | **Language:** TypeScript, Python, Shell, Go, Java | **License:** MIT

## What It Does
Everything Claude Code (ECC) is a high-performance optimization system for AI agent harnesses (Claude Code, Cursor, Codex). It provides a complete infrastructure of specialized agents, automated hooks, workflow skills, and a self-learning "instinct" system to maximize agent productivity and token efficiency.

## Key Features
- **28 Specialized Agents:** Granular subagents for specific tasks (Build Resolver, Security Reviewer, TDD Guide, etc.).
- **Automated Lifecycle Hooks:** 20+ hooks that handle session persistence, auto-formatting, security scanning, and cost tracking without manual intervention.
- **Continuous Learning v2:** An instinct-based system that auto-extracts patterns from sessions into reusable skills and cluster-related instincts.
- **Selective Component Install:** Manifest-driven installation allows targeted adoption of specific agents, rules, or skills.

## Installation Requirements
- **Claude Code CLI:** v2.1.0 or later (mandatory for plugin/hook support).
- **Node.js:** Required for running the hook scripts and the installer.
- **Git:** For rule installation and version tracking.
- **OS:** Cross-platform (Windows, macOS, Linux).

## Integration Potential with FalakTech Pipeline
### ✅ Compatible
- **Model Routing:** Works perfectly with our `proxy_v3.py` setup as it respects `ANTHROPIC_BASE_URL` and `ANTHROPIC_AUTH_TOKEN`.
- **Knowledge Vault:** ECC uses a `skills/` folder which is structurally similar to our `30-engine/` and `20-codex/` folders.
- **MCP Servers:** Shares the same MCP architecture; can easily merge their `mcp-configs/mcp-servers.json` into our setup.

### ⚠️ Conflicts
- **Automated vs Manual Persistence:** ECC's `session-end.js` automatically creates summaries, which might compete with our `agent_comms/builder_output.md` if not harmonized.
- **Hook Overlap:** Some of our custom logic (like `vault_reader.py` injection) might need to be wrapped into their hook system for better performance.

### 🆕 New Capabilities
- **Self-Improving Skills:** The ability to auto-generate patterns from session transcripts via `/learn` and `/evolve`.
- **Active Quality Gates:** Auto-running tests, linters, and type-checks via hooks after every file edit.
- **Cross-Tool Parity:** Built-in support for Cursor and Codex, allowing us to use the same logic across different IDEs.

## Competitive Analysis
| Feature | Our Setup | everything-claude-code | Winner |
|---------|-----------|----------------------|--------|
| Claude routing | proxy_v3.py (Step 3.5 Flash) | Configurable via env/model-route | Tie (Compatible) |
| Pattern injection | vault_reader.py (Manual-ish) | Skills + Instincts (Automated) | everything-claude-code |
| MCP support | GitHub + Obsidian | 14+ Configured Servers | everything-claude-code |
| Session Persistence | Manual Board Updates | Automated Hook-based `.tmp` files | everything-claude-code |

## Recommendation
**Decision: INSTALL (Selective/Partial Adoption)**

### If PARTIAL:
- **Take:** The `hooks/` system (especially `session-start.js` and `session-end.js`), the `agents/` for specific languages (Python/Build resolvers), and the `/learn` / `/evolve` commands.
- **Leave:** Niche language rules (Java, Kotlin, Perl) that aren't relevant to ERA5 or current FalakTech projects.
- **Adaptation:** Integrate our `30-engine/` patterns into their `skills/` format and use their `Stop` hook to automate the population of our `TASK_BOARD.md` or similar summaries.

## Next Steps
1. **Pilot Install:** Install as a plugin in a separate test branch to verify hook behavior with `proxy_v3.py`.
2. **Skill Migration:** Convert our 15 production patterns into ECC-compatible `SKILL.md` files.
3. **Hook Customization:** Modify `session-end.js` to write its automated summary into our `agent_comms/` directory to maintain our existing workflow visibility.

## References
- Repo: https://github.com/affaan-m/everything-claude-code
- Related patterns: [[pattern-injection]], [[pipeline-v2-6]], [[file-tree-abstraction]]
- Session: 25 (Research) → 26 (Implementation Decision)
