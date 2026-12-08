# Junie Terminal & IDE Capability Audit (Session 33)

**Date:** 2026-03-28
**Environment:** PyCharm + WSL2 (Ubuntu)
**Runtime:** Junie v888.219 (OpenJDK 21.0.7)

## 1. Environment & Mode Detection
- **Terminal Type:** `dumb` (PyCharm Integrated Terminal)
- **OS:** Linux (WSL2 / Ubuntu 24.04-ish based on kernel 6.6)
- **Python:** 3.12.3
- **Junie Runtime:** Java-based (OpenJDK 21), running from `/home/rosma/.local/share/junie/versions/888.219/junie-app/`
- **CLI Binary:** Not in system `PATH`, but exists at `/home/rosma/.local/share/junie/versions/888.219/junie-app/bin/junie`
- **Configuration:** Stored in `~/.junie/`, specifically `settings.json` and `secure_credentials.json`.
- **API Status:** `googleModelIsSelected: true` with `hasFreeAI: true` (Gemini Flash).

## 2. "Junie in IDE" — Runtime Observations
Junie in this environment is not a simple script but a sophisticated Java application integrated into the IDE.
- **Integration Mechanism:** The terminal is a subprocess of the Junie agent, which itself is managed by the IDE.
- **Terminal Capabilities:** The `TERM=dumb` setting indicates a non-interactive, non-scrolling terminal.
- **Streaming & Stdout:** Stdout is captured and processed in real-time. Large outputs (like the audit command) are truncated to prevent context overflow.
- **Input Handling:** No support for interactive `stdin` prompts (like `[Y/n]`). All commands must be non-interactive (e.g., `apt-get -y`).
- **Control & Interrupts:** Standard `Ctrl+C` behavior is handled by the IDE wrapper, which may lead to cleaner or harder stops depending on the task state.
- **Context Management:** Junie has a significant history retention (890 KB `history.jsonl`), indicating strong multi-session memory.

## 3. Programmable Power-ups (Read-Only Inventory)
Based on configuration and environment analysis:
- **Brave Mode (`braveMode: true`):** Active. Enables direct web search and advanced research capabilities.
- **MCP (Model Context Protocol):** Directory `~/.junie/mcp` exists. Can be expanded with specialized servers (e.g., JetBrains IDE, Notion, Postgres) if configured.
- **Session Persistence:** Intermediate summaries can be saved to the `sessions/` directory or project-specific logs.
- **Environment Variables:** `JUNIE_API_KEY` and `JUNIE_DATA` are exposed, allowing for custom scripting that interacts with the Junie infrastructure.
- **Model Routing:** Current configuration uses Gemini Flash (Free AI), but the structure supports multiple models if paid keys are provided in `secure_credentials.json`.
- **Parallelism:** The IDE handles task concurrency, but the agent itself prefers sequential steps for complex multi-file edits (Pipeline v3.8).

## 4. Headless/CI Feasibility
### Requirements for Non-Interactive Run:
1. **Environment Variables:** Must set `JUNIE_API_KEY`, `JUNIE_DATA`, and `LD_LIBRARY_PATH` (pointing to the app libs).
2. **Auth Model:** `secure_credentials.json` must be present or keys injected via env.
3. **Dependencies:** Java 21 (OpenJDK) is the primary requirement.
4. **Stdout Contract:** Output should be redirected to a file or piped to a parser, as it contains both tool call markers and human-readable text.
5. **No-Input Mode:** All commands MUST use non-interactive flags.

### Recommendations:
- ✅ **DO:** Use for automated code audits, documentation generation, and test execution in CI.
- ✅ **DO:** Leverage the existing `history.jsonl` for continuous learning across CI runs.
- ❌ **DO NOT:** Attempt to run interactive shell scripts or commands requiring manual approval in a headless environment without a pre-configured `allowlist.json`.

## 5. Risk Assessment
- **Context Overflow:** Large logs can fill the context window, causing performance degradation.
- **Tool Timeouts:** Network-dependent tools (like `web_search` or external MCPs) may fail under high load or restricted network (as seen with Obsidian REST API).
- **Environment Drift:** Running on a host vs. WSL vs. CI may change the behavior of certain path-dependent tools.
