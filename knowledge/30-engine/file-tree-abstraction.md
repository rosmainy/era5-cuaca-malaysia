---
tags: [engine, pattern, abstraction, workflow, sop, core]
created: 2026-03-19
source: youtube-tbVtt2
validated: falaktech-implementation
status: production
---

# File Tree Abstraction Layer — The Agent Framework Secret

## TL;DR
**AI agents should operate on file trees, not code frameworks.**

Why: Future-proof, cost-effective ($0 vs $3000/year), visual (Obsidian Graph), self-documenting, evolvable.

## The Problem

### Traditional Approach (WRONG)
```python
# Code-based frameworks (LangChain, Anthropic SDK, Semantic Kernel)
agent = LangChain.create_agent(
    model="gpt-4",
    tools=[search_tool, code_tool],
    memory=VectorDB()  # $50/month
)
agent.run("Build feature X")
```

Issues:
❌ Breaks on model updates (GPT-4 → GPT-5)
❌ Expensive ($200-500/month: subscriptions + vector DBs)
❌ Vendor lock-in (can't easily swap providers)
❌ Hard to visualize (code = black box)
❌ Not self-documenting (need separate docs)

### Why It Fails: Wrong Abstraction Layer
People route agents through code logic instead of file structure. 
When model updates, code breaks. When features change, rewrites needed.

## The Solution: File Trees
Core Principle:
- **Workflows** = Folders
- **Tasks** = Files
- **Instructions** = File content
- **Tools** = MCP servers
- **Data** = Vault notes
- **Monitor** = IDE + Obsidian Graph

### Why File Trees?
1. **Universal:** Every OS understands folders/files
2. **Visual:** Obsidian Graph shows structure
3. **Editable:** Change instructions = edit file (no code deploy)
4. **Version-controlled:** Git tracks all changes
5. **Model-agnostic:** Swap GPT-4 → Claude → Gemini, structure unchanged
6. **Future-proof:** New features = new files, not code rewrites
7. **Self-documenting:** Vault IS the documentation

## FalakTech Implementation
Structure:
```text
knowledge/
├── 00-inbox/          — Agent discoveries (auto-write)
│   ├── research-*.md
│   └── vault-audit-*.md
│
├── 10-agents/         — Agent profiles (instructions)
│   ├── claude-code-builder.md
│   ├── gemini-cli-researcher.md
│   ├── junie-editor.md
│   └── claude-web-brain.md
│
├── 20-codex/          — Domain knowledge (data)
│   ├── weather-visualization.md
│   └── islamic-tech/ (future)
│
├── 30-engine/         — Workflows + patterns (SOPs)
│   ├── pipeline-v2-6.md
│   ├── pattern-injection.md
│   └── file-tree-abstraction.md (this file)
│
└── 40-projects/       — Active projects (tasks)
    ├── era5-cuaca-malaysia.md
    └── strategic-pivot.md
```

### Mapping Agents to File Trees
| Agent Concept | File Tree Implementation | Example |
|---------------|--------------------------|---------|
| Workflow | Folder: 30-engine/ or 40-projects/ | pipeline-v2-6.md |
| Task | Markdown file | MVP-01.md, MVP-02.md |
| Instructions | File content (prompts, blueprints) | CLAUDE_WEB_LEAD.md |
| Tools | MCP servers | 26 GitHub + 11 Obsidian |
| Data | Vault notes | weather-visualization.md |
| Sub-agents | Linked notes via bidirectional links | [[claude-code-builder]] |
| Memory | Obsidian vault (local) | tasks/lessons.md (68 lessons) |
| Monitor | PyCharm + Obsidian Graph | Ctrl+G shows connections |

### Agent Routing Flow
1. **Step 1: Agent reads folder**
   → `VaultReader.read_note("30-engine/pipeline-v2-6")`
2. **Step 2: Agent gets context**
   → Finds `[[pattern-injection]]` link
   → Reads `pattern-injection.md`
3. **Step 3: Agent executes with patterns**
   → `ClaudeCode.build_with_vault_context()`
4. **Step 4: Agent writes output**
   → Creates file in `00-inbox/`
   → Tuan reviews → promotes to `20-codex/` or `30-engine/`
5. **Step 5: Knowledge compounds**
   → Next agent reads updated vault
   → More patterns available
   → Smarter execution

## Cost Comparison
| Item | Traditional Framework | FalakTech File Tree |
|------|-----------------------|---------------------|
| LLM subscription | ChatGPT Pro: $200/mo | FREE agents: $0/mo |
| Vector database | Pinecone/Weaviate: $50/mo | Obsidian vault: $0/mo |
| Framework license | LangChain Cloud: $100/mo | Open MCP: $0/mo |
| Monitoring | Cloud dashboards: $20/mo | PyCharm + Obsidian: $0/mo |
| **Total/year** | **$4,440** | **$0** |
| **Savings** | — | **$4,440/year** |

## Future-Proofing Example
**Scenario:** OpenAI releases GPT-5 with breaking changes

- **Traditional approach:** 
  - Code breaks.
  - Rewrite `LangChain.create_agent(model="gpt-5", ...)`.
  - Update all agent calls.
  - 2-4 weeks of work.
- **FalakTech approach:** 
  - Update 1 file: `proxy_v3.py`.
  - `TARGET_MODEL = "openai/gpt-5:free"`.
  - Done. 5 minutes of work.

*Why: Agents read instructions from files, not hardcoded prompts. Model swap = config change.*

## Advanced Patterns

### Pattern 1: Workflow as Folder
```text
40-projects/era5-cuaca-malaysia/
├── era5-cuaca-malaysia.md      — Project overview
├── mvp-01-setup.md             — Task 1
├── mvp-02-api-config.md        — Task 2
├── mvp-03-downloader.md        — Task 3
└── deployment-plan.md          — Next steps
```
*Agent reads folder → knows all tasks → executes in sequence.*

### Pattern 2: Instructions as Content
```markdown
# Task: Build ERA5 Downloader

## Instructions for Claude Code
1. Read [[pattern-injection]] for best practices
2. Use vault_reader.py to access patterns
3. Reference [[weather-visualization]] for domain context
4. Write to src/data_sources/era5_api.py
5. Commit with message: "Applied [[retry-pattern]]"

## Tools Available
- MCP GitHub: Search retry patterns in top repos
- vault_reader: Read 30-engine/retry-pattern.md
- pytest: Verify tests pass

## Success Criteria
- [ ] 3-retry exponential backoff implemented
- [ ] Tests pass (13/13)
- [ ] Committed (NOT pushed)
```
*Agent parses markdown → extracts steps → executes → self-verifies.*

### Pattern 3: Self-Evolving Knowledge
- **Session N:** Agent discovers pattern → writes to `00-inbox/new-pattern.md`. Tuan reviews → promotes to `30-engine/new-pattern.md`.
- **Session N+1:** Different agent reads `30-engine/new-pattern.md` → applies to new task. Knowledge compounded.

## Why This Works

### Computer Science Fundamentals
- **File systems** are universal abstractions (Unix philosophy: everything is a file).
- **Trees** enable hierarchical organization.
- **Text files** are human + machine readable.
- **Version control** tracks changes (git = time-travel for knowledge).

### AI-Specific Benefits
- Context windows love structured text (markdown > code).
- **Links** enable graph reasoning.
- **YAML frontmatter** = metadata (tags, dates, agents).
- **Obsidian Graph** = visual debugging.

### Business Benefits
- **$0 cost** (no subscriptions, no cloud, no licenses).
- **No vendor lock-in** (own your data, swap providers anytime).
- **Impossible to replicate quickly** (vault = 6+ months of curated knowledge).
- **Scales infinitely** (add domain = add folder, no code changes).

## Validation
- ✅ 68 lessons learned (all in files).
- ✅ 20 vault notes (growing 40%+ per session).
- ✅ 58 tests passing (verified via file-based patterns).
- ✅ $0 spent (vs $4,440/year traditional).
- ✅ 2 successful model swaps (Claude → Step 3.5 Flash).

## Implementation Checklist
□ Choose IDE (PyCharm, VS Code, Cursor)
□ Install Obsidian (knowledge vault)
□ Create folder structure (00-inbox, 10-agents, 20-codex, 30-engine, 40-projects)
□ Configure MCP servers (GitHub, Obsidian, etc.)
□ Define agent profiles (instructions as markdown)
□ Implement vault_reader.py (file-based routing)
□ Configure Obsidian Graph (filters, color groups)
□ Document first workflow (pipeline.md)
□ Run first agent → capture output in inbox
□ Review + promote quality to codex/engine

## Related Patterns
- [[pipeline-v2-6]] — FalakTech execution flow using file trees
- [[pattern-injection]] — How agents read vault patterns
- [[vault-reader]] — Python tool for file-based routing
- [[strategic-pivot]] — Why we chose this architecture

## External References
- Video: https://youtube.com/shorts/tbVtt2-qUJo
- Transcript: [[youtube-agent-workflow-tbVtt2]]
- MCP Specification: https://modelcontextprotocol.io
- Obsidian: https://obsidian.md

---
Updated: 2026-03-19
Status: Production (validated by FalakTech implementation)
Impact: Core competitive advantage, $4,440/year savings, future-proof architecture
