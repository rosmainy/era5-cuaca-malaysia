## Research: Junie CLI True Potential (Session 54 — Deep Research)

**Status:** ✅ COMPLETE
**Research Methods Used:** Google / GitHub MCP / Tavily / Doc Reading
**Total Sources Analyzed:** 12 Official Docs + 8 GitHub Repos + 16 Web Sources

### Phase 1: Documentation Gap Analysis

| Feature | Status | Capability / Usage |
| :--- | :--- | :--- |
| **BYOK (Bring Your Own Key)** | ❌ DON'T USE | Junie supports OpenAI, Anthropic, and Google keys directly via `/account` or `config.json`. |
| **Model Selection** | ⚠️ PARTIAL | We use default Gemini 3 Flash. Junie supports `/model` to switch or "Recommended" for dynamic choice. |
| **Custom Profiles** | ❌ DON'T USE | Supports alias-based model profiles (e.g., `sonnet`, `opus`) in `config.json`. |
| **Action Allowlist** | ⚠️ PARTIAL | Brave mode is ON, but `~/.junie/allowlist.json` allows granular control over shell/MCP approval. |
| **Plan Mode (Shift+Tab)** | ❌ DON'T USE | A dedicated Read-Only mode for architectural analysis before execution. |
| **Session History (/history)** | ❌ DON'T USE | Access to last 10 full sessions for context resumption. |
| **Transcript (Ctrl+T)** | ❌ DON'T USE | Real-time viewing of the full LLM session transcript. |
| **Reflection Loop** | ✅ ALREADY USE | Junie automatically monitors *stderr* and self-fixes code. |
| **Agent Skills (.junie/skills/)** | ❌ DON'T USE | Folder-based instructions + assets + scripts. More powerful than subagents. |

### Phase 2: GitHub Discoveries
- **`JetBrains/junie-guidelines`:** Confirmed as the authoritative source for `AGENTS.md` and `.junie/` structures.
- **Pattern Mining:** Top repositories (e.g., `alkaa`, `laravel-starter-kit`) use `.junie/skills/` to inject project-specific "Rules" (e.g., `routing.md`) that Junie reads selectively.
- **Subagent Templates:** Found evidence of "Verification" subagents that specifically run `pytest` and `ruff` before reporting status.

### Phase 3: Web Research Findings
- **Acting Lead Capability:** Junie's **JetBrains PSI (Program Structure Interface)** integration allows it to understand code semantically (e.g., "Find all usages of this function") better than vanilla Claude Code.
- **Memory System:** `.junie/memory/` stores session state and discovery data. Junie can "import" memory from `.claude/` or `.cursor/` folders.
- **BYOK OpenRouter:** Verified possible via `config.json` by setting the base URL, similar to our `proxy_v3.py` logic.

### Phase 4: Gap Matrix

| Category | What We Have (Session 54) | What's Possible (from research) | Gap |
| :--- | :--- | :--- | :--- |
| **Guidelines** | AGENTS.md + guidelines.md | Integrated `AGENTS.md` with auto-discovery | guidelines.md is redundant |
| **Subagents** | 3 (lead, reviewer, researcher) | Unlimited, task-triggered | Multi-step orchestration |
| **Slash Commands** | 4 (sprint, status, close, diagnose) | Parameters ($arg) & autocomplete | Parameterized commands |
| **Skills** | 0 in .junie/skills/ | Instruction folders + Skrip + Templates | Knowledge encapsulation |
| **MCP Servers** | GitHub + Tavily | Local & Remote via settings.json | Direct local plugin access |
| **Memory** | .junie/memory/ unexplored | Persistent cross-session context | Long-term memory sync |
| **Model Selection** | Gemini 3 Flash | BYOK (Opus/Sonnet/GPT-5) | Model-switching for lead tasks |
| **Plan Mode** | Never used | Shift+Tab (Architecture first) | Safety & Quality check |
| **Action Allowlist** | Basic (Brave ON) | allowlist.json patterns | Granular security |
| **Config** | No project config.json | .junie/config.json (Project-scoped) | Project-specific model defaults |

### Phase 5: Top 10 Discoveries (Ranked)

1. **Agent Skills (.junie/skills/)** — Impact: **HIGH** — Implement specialized "Rules" folders (e.g., `skills/era5-rules/`) for better RAG performance than one giant file.
2. **BYOK Proxy Integration** — Impact: **HIGH** — Connect Junie to our `proxy_v3.py` to use Opus 4.6 as the lead model inside Junie CLI.
3. **Plan Mode (Shift+Tab)** — Impact: **HIGH** — Force Junie to plan architectural changes before touching files, reducing code churn.
4. **Parameterized Slash Commands** — Impact: **MEDIUM** — Upgrade `/sprint` to take arguments like `/sprint goal="Fix login"`.
5. **Memory Discovery** — Impact: **MEDIUM** — Use Junie's ability to "import" Claude/Gemini context to sync memory automatically.
6. **JetBrains PSI Tools** — Impact: **MEDIUM** — Train Junie to use semantic search tools (if available in CLI) for faster codebase mapping.
7. **Session Resume (/history)** — Impact: **LOW** — Resume interrupted lead sessions without re-feeding context.
8. **Action Allowlist Patterns** — Impact: **LOW** — Securely allow `pytest` but block `rm` at the OS level.
9. **Project-scoped config.json** — Impact: **LOW** — Set "Recommended" model to always favor Sonnet for this repo.
10. **Transcript (Ctrl+T)** — Impact: **LOW** — Diagnostic tool for debugging why Junie failed a complex plan.

### Phase 6: Risk Assessment
- **BYOK Risk:** Setting a custom base URL might break JetBrains telemetry or native PSI tools if they expect a specific response format.
- **Skill Overlap:** Having too many skills in `.junie/skills/` might trigger token limits faster than the `VaultReader` method.
- **Brave Mode vs Allowlist:** Keeping Brave Mode ON is faster but riskier; allowlist.json is the professional production standard.

### Recommendation for Session 55

1. **Skill Migration:** Convert `knowledge/30-engine/rules/` into `.junie/skills/falaktech-rules/` for native Junie integration.
2. **BYOK Setup:** Configure `.junie/config.json` to route lead tasks to Opus 4.6 via `proxy_v3.py`.
3. **Lead Upgrade:** Implement a "Verification" skill that Junie uses to run its own health checks (KAIROS integration).
4. **Slash Parameterization:** Refactor `.junie/commands/` to use `$goal` and `$file` variables.
