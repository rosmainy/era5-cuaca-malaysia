---
tags: [engine, workflow, file-tree, coordination, competitive-advantage]
status: active
created: 2026-03-28
severity: foundational
---

# File Tree = Workflow Pattern

## Academic Validation

This pattern was independently validated by Van Clief & McDermott (2026)
in "Interpretable Context Methodology: Folder Structure as Agent Architecture"
(arXiv:2603.16021, 17 Mar 2026). Their "Model Workspace Protocol" (MWP)
formalizes the same core insight: folder structure replaces framework-level
orchestration.

FalakTech discovered this concept independently (Session 22, ~19 Mar 2026)
and extends it with multi-agent orchestration, knowledge compounding,
self-improvement loops, and $0 cost infrastructure.

### MWP vs FalakTech Comparison

| Dimension | MWP | FalakTech |
|-----------|-----|-----------|
| Agent count | 1 (context switching) | 3+ (distinct roles) |
| Knowledge | Static workspace | Compounds each session |
| Self-improvement | Future work | Already implemented |
| Cost | Paid (Claude Opus 4.6) | $0 (free agents) |
| Search | None | RAG + Omnisearch + OCR |
| Parallelism | Sequential only | Dual builders |
| Evidence | 52 practitioners | 35 sessions empirical |
| Academic | arXiv paper, 54 citations | Internal documentation |

## FalakTech Competitive Advantage

**Core Insight:** File paths ARE the API. Folder structure IS the coordination layer.

## Tuan's File Tree = Workflow Mapping

File Tree (main folder) = WORKFLOW
├── Task folder (prompts + tools + data) = STAGE
│ ├── task-file.md = TASK CONTRACT
│ │ - Input: what to read
│ │ - Process: what to do
│ │ - Output: what to produce
│ └── subtask-folder/ = SUBTASK SCOPE
└── output/ = STAGE RESULT → input to next stage

### Concrete Example: Pattern Mining Workflow (Session 35)

WORKFLOW: Pattern Mining
│
├── STAGE 1: ANALYSIS (Gemini)
│ ├── Input: knowledge/ (61 files) + tests/ (144 tests)
│ ├── Process: Scan, identify patterns, rank by ROI
│ ├── Output: 00-inbox/pattern-mining-session-35.md
│ └── Tool: codebase_investigator + google_web_search
│
├── STAGE 2: EXTRACTION (Claude Code)
│ ├── Input: 00-inbox/pattern-mining-session-35.md
│ ├── Process: Convert top 5 patterns to SOPs
│ ├── Output: 30-engine/pytest-parametrize-pattern.md (+ 4 more)
│ └── Tool: read_file + write_file
│
├── STAGE 3: VALIDATION (Junie)
│ ├── Input: 30-engine/*.md (5 new patterns)
│ ├── Process: Check frontmatter, code examples, links
│ ├── Output: agent_comms/editor_fixes.md (validation report)
│ └── Tool: bash (find, grep) + git
│
└── STAGE 4: COMPOUNDING (Automatic)
├── Input: 30-engine/ patterns now in vault
├── Process: Next session, agents read these patterns
├── Output: Better code quality in future builds
└── Tool: Smart Connections RAG + Omnisearch

Zero API calls. Zero databases. Zero subscriptions.
The folder structure IS the orchestration logic.

## The Traditional Approach (Competitors)
```text
AI Agent Framework
↓ (uses)
Code Framework (LangChain, LlamaIndex, Semantic Kernel)
↓ (calls)
Vector Database API (Pinecone, Weaviate)
↓ (stores)
Temporary Memory (lost after session ends)
```
Cost: $200-500/month subscriptions + $100+/month vector DB = $4,440/year
Knowledge: Volatile, not persistent, locked in code
Replication: Easy (install npm packages)

## The FalakTech Approach (File Tree Abstraction)
```text
AI Agents (Claude Code, Gemini, Junie)
↓ (read/write)
File Tree (knowledge/ folder structure)
↓ (organized as)
Workflows = Task Folders + Subtask Files
↓ (contains)
Persistent Knowledge (lessons, patterns, research)
```
Cost: $0/year (local Obsidian + free agents + local embeddings)
Knowledge: Compounds every session, Git-versioned, AI-searchable
Replication: 18-24 months (need to discover patterns through production use)

## File Tree = Workflow Structure

### Template:
```text
knowledge/
├── 00-inbox/ # TASK: Capture raw discoveries
│ ├── [agent]-research-[topic].md
│ └── [session]-analysis.md
│
├── 10-agents/ # TASK: Agent profiles + capabilities
│ ├── claude-code-builder.md
│ ├── gemini-cli-researcher.md
│ └── junie-editor.md
│
├── 20-codex/ # TASK: Domain knowledge maps (MOCs)
│ ├── weather-visualization.md
│ └── testing-patterns.md
│
├── 30-engine/ # TASK: Production SOPs (curated patterns)
│ ├── pipeline-v3-9.md
│ ├── pytest-parametrize-pattern.md
│ └── file-tree-workflow-pattern.md # THIS FILE
│
└── 40-projects/ # TASK: Project-specific notes
├── era5-status.md
└── strategic-pivot.md
```

### Each Folder = Workflow Stage:

| Folder | Workflow Stage | Agent Role | Output |
|--------|---------------|------------|--------|
| **00-inbox/** | Discovery | Any agent writes | Raw research, unfiltered |
| **10-agents/** | Capability Tracking | Lead documents | Agent profiles, tool inventories |
| **20-codex/** | Knowledge Mapping | Gemini researches | Domain MOCs, cross-references |
| **30-engine/** | Production Patterns | Claude Code formalizes | Battle-tested SOPs |
| **40-projects/** | Project Memory | Junie tracks | Sprint notes, decisions |

## File = Task + Subtasks Pattern

### Example: Pattern Extraction Workflow

**Task File:** `knowledge/00-inbox/pattern-mining-session-35.md`
```markdown
# Pattern Mining — Session 35

## TASK: Analyze vault for reusable patterns

### SUBTASK 1: Scan Vault Structure
- Tool: codebase_investigator
- Input: knowledge/ folder (61 files)
- Output: File inventory with tags

### SUBTASK 2: Identify Recurring Patterns
- Tool: read_file (multiple)
- Input: tests/ folder (144 tests)
- Output: Pattern candidates with usage count

### SUBTASK 3: Rank by ROI
- Tool: Analysis (manual)
- Input: Pattern candidates
- Output: Top 10 ranked list

### SUBTASK 4: Extract to 30-engine/
- Tool: write_file
- Input: Top 5 patterns
- Output: 5 new SOP files

## DATA: [Pattern analysis results embedded in file]
```

**Output Files (Subtask Results):**
- `30-engine/pytest-parametrize-pattern.md` (Subtask 4.1)
- `30-engine/pydantic-validation-pattern.md` (Subtask 4.2)
- `30-engine/cli-orchestration-pattern.md` (Subtask 4.3)
- `30-engine/dual-rendering-pattern.md` (Subtask 4.4)
- `30-engine/coordinate-order-standard.md` (Subtask 4.5)

## Why This Works

### 1. File Paths = Natural API
```python
# Traditional API call
result = vector_db.query("find pytest patterns", top_k=5)
# Cost: API call, token usage, network latency

# File Tree approach
result = vault_reader.read_note("30-engine/pytest-parametrize-pattern.md")
# Cost: $0, instant, works offline
```

### 2. Folder Structure = State Machine
```text
00-inbox/     → UNPROCESSED (agent writes here first)
20-codex/     → MAPPED (Tuan curates from inbox)
30-engine/    → PRODUCTION (proven in real projects)
```
Agent knows: "Write to inbox, Lead promotes to engine when ready."

### 3. Git = Time Machine
```bash
# See pattern evolution
git log knowledge/30-engine/pytest-parametrize-pattern.md

# Rollback if needed
git checkout HEAD~1 knowledge/30-engine/
```

### 4. Markdown = Universal Format
- ✅ Human-readable (Tuan edits in Obsidian)
- ✅ AI-readable (agents parse with read_file)
- ✅ Git-friendly (diff/merge works)
- ✅ Searchable (Omnisearch, grep, Smart Connections)
- ✅ Linkable ([[wikilinks]] between notes)

## Competitive Moat Breakdown

| Advantage | Detail | Replication Time |
|-----------|--------|------------------|
| File paths = API | No framework lock-in | 6 months (conceptual shift) |
| Vault = AI memory | Knowledge persists + grows | 12 months (build 60+ files) |
| Folder = workflow | Self-documenting process | 6 months (discover via use) |
| Pattern library | 23+ production SOPs | 18 months (curate from real projects) |
| Lessons (132 rules) | Empirical, not theoretical | 24 months (live iterations) |

**Total moat: 18-24 months for competitors to replicate from scratch.**

## Real-World Evidence (Session 35)
- **Input:**
  - Gemini task: "Analyze 61 vault files, find patterns"
  - Gemini writes: `00-inbox/pattern-mining-session-35.md`
- **Processing:**
  - Claude Code reads: `00-inbox/pattern-mining-session-35.md`
  - Claude Code writes: 5 files in `30-engine/`
- **Output:**
  - Junie validates: 5 files exist, have frontmatter, >100 lines
  - Junie commits: All to Git

**Zero API calls. Zero databases. Zero subscriptions. 100% file operations.**

## Workflow Types Supported

### Type 1: Sequential (Pipeline)
`Task → Subtask 1 → Subtask 2 → Subtask 3 → Output`
Example: ERA5 data download → process → render → export

### Type 2: Parallel (Fan-out)
`Task → [Subtask A, Subtask B, Subtask C] → Merge`
Example: Pattern extraction (5 patterns in parallel)

### Type 3: Iterative (Loop)
`Task → Subtask → Review → (if fail) Subtask → Review → ...`
Example: Code → Review → Fix → Review → Approve

### Type 4: Hierarchical (Nested)
`Project → Phase → Sprint → Task → Subtask`
Example: FalakTech → ERA5 → Session 35 → Pattern Mining → Extract #1

**All supported by folder + file structure alone!**

## Anti-Patterns (What NOT to Do)

❌ **Flat structure:**
```text
knowledge/
├── note1.md
├── note2.md
├── note3.md
└── ... (100+ files)
```
No workflow, no organization, agent confused.

❌ **Deep nesting:**
```text
knowledge/category/subcategory/sub-subcategory/topic/subtopic/file.md
```
Cognitive overhead, hard to navigate.

❌ **Mixing stages:**
```text
30-engine/experimental-idea.md  # NO! Use 00-inbox/
00-inbox/production-sop.md       # NO! Promote to 30-engine/
```
Breaks workflow state machine.

## Best Practices
- ✅ One file = one task (or well-defined subtask)
- ✅ Folder = workflow stage (inbox → codex → engine)
- ✅ Frontmatter = metadata (tags, status, created date)
- ✅ Wikilinks = relationships ([[related-pattern]])
- ✅ Git commits = checkpoints (every sprint end)

## Related
- [[file-tree-abstraction]] — Original abstraction doc
- [[pipeline-v3-9]] — How agents coordinate via files
- [[vault-reader]] — Python utility for file access
- tasks/lessons.md — Lesson #63 (kebab-case filenames)

## Implementation Reference
Session 35 workflow files:
- Task: `00-inbox/pattern-mining-session-35.md`
- Outputs: `30-engine/pytest-parametrize-pattern.md` (+ 4 more)
- Tracking: `TASK_BOARD.md` (sprint status)
- Coordination: `agent_comms/lead_directives.md` (agent briefing)

**Zero frameworks. Zero APIs. Pure file operations. $0 cost. 18-24 month moat. ✅**
