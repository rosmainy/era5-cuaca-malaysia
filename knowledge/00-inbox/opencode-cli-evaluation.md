# OpenCode CLI Evaluation

## Summary
**Verdict: RECOMMEND (PILOT)**
OpenCode CLI is a high-performance, open-source AI coding agent that aligns perfectly with FalakTech's $0 cost and file-tree abstraction principles. Its native MCP support and superior planning capabilities make it a strong candidate to augment or potentially replace Claude Code as the primary "Architect" or "Heavy Lifter" in the pipeline.

## Architecture
OpenCode operates as a terminal-based agent (CLI/TUI) with a headless server mode (`opencode serve`) and a web interface. It uses a provider-based backend (Models.dev) supporting OpenRouter, Anthropic, Google, and others. Key architectural features include:
- **Specialized Agents**: Built-in support for scoped agents (e.g., `_arch` for planning, `_fix` for bug fixing).
- **Plugin System**: Extensible via community and custom plugins (WakaTime, Token Tracking, etc.).
- **Session Management**: Native export/import of sessions for traceability.
- **Context Scout**: Advanced context discovery from local pattern files (similar to our VaultBridge).

## Integration Analysis
OpenCode fits seamlessly into the current FalakTech "File Tree = Workflow" system:
- **Claude Code Match**: Can use the same MiniMax M2.5 engine via OpenRouter at $0 cost.
- **Gemini CLI Bridge**: Unlike Claude Code, OpenCode has **NATIVE MCP** support, allowing it to directly use our GitHub and Obsidian MCP tools without proxy workarounds.
- **Junie/WSL Synergy**: Officially recommended for WSL environments. Can run in Junie's WSL terminal while maintaining access to Windows files via `/mnt/c/`.
- **Workflow Orchestration**: Could act as the "Unified Commander" that coordinates between Gemini (Research) and Junie (Closing/Testing) via its `Task` tool and subagent orchestration.

## Cost Analysis
- **Model Cost**: $0 (via OpenRouter free-tier models like MiniMax M2.5 or Step 3.5 Flash).
- **Platform Cost**: $0 (Open-source, no subscription required).
- **Setup Effort**: Low (npm/bun install, standard JSON configuration).

## Pros
- **Native MCP**: Full support for local/remote MCP servers (huge advantage over Claude Code).
- **WSL Optimized**: First-class support for the hybrid Windows/WSL environments we use.
- **Planning Mode**: Superior architecture and planning agents that prevent "blind coding."
- **Open Ecosystem**: Not locked into Anthropic's proprietary CLI limitations.

## Cons
- **Learning Curve**: TUI/CLI interface is powerful but requires learning new keybinds/commands.
- **Experimental Features**: Some advanced features (file watchers) are still marked experimental.
- **Redundancy**: Overlaps with Claude Code's role, requiring a clear transition plan.

## Decision: PILOT
**Rationale**: OpenCode's native MCP support solves the single biggest bottleneck in our current pipeline (Claude Code's inability to use MCP). By piloting OpenCode in Session 38, we can test its ability to read the Obsidian vault directly via MCP and coordinate multi-file tasks more effectively than Claude Code.

## References
- Official Docs: [https://opencode.ai/docs/](https://opencode.ai/docs/)
- GitHub: [https://github.com/darrenhinde/OpenAgentsControl](https://github.com/darrenhinde/OpenAgentsControl) (Extensions)
- WSL Guide: [https://opencode.ai/docs/windows-wsl/](https://opencode.ai/docs/windows-wsl/)
