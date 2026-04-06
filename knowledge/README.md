---
tags: [meta]
---

# FalakTech Knowledge Vault
Obsidian-powered knowledge base for FalakTech multi-agent team.

---
## 🔄 Vault = Workflow Engine (NOT Storage)

This vault is the **orchestration engine** for FalakTech
multi-agent development. Every folder is a workflow stage:

| Folder | Workflow Stage | Input | Output |
|--------|---------------|-------|--------|
| 00-inbox/ | DISCOVERY | Raw research | Curated candidates |
| 10-agents/ | CAPABILITY TRACKING | Agent updates | Capability matrix |
| 20-codex/ | KNOWLEDGE MAPPING | Domain research | MOC files |
| 30-engine/ | PRODUCTION PATTERNS | Curated patterns | Active SOPs |
| 40-projects/ | PROJECT MEMORY | Session notes | Decision log |

### Self-Improvement Loop
DISCOVER → Agent writes to 00-inbox/
↓
CURATE → Tuan promotes to 30-engine/
↓
APPLY → Agent reads from 30-engine/
↓
LEARN → New lesson in tasks/lessons.md
↓
COMPOUND → Next session agent is smarter
↓
REPEAT → Knowledge grows, competitors cannot replicate
---

## Structure (Session 65 FINAL)
- **00-inbox/**: 54 files (Discovery, research, pilot logs)
- **10-agents/**: 4 files (Agent profiles, tool configs)
- **20-codex/**: 6 files (Domain maps, MOCs)
- **30-engine/**: 65 files (Production patterns, SOPs, and Domain Rules)
- **40-projects/**: 3 files (Project history, memory)
- **README**: 1 file (this file)
- **Total**: **133 files total** (Session 65 FINAL) ✅
- **Vault Status**: 100% HEALTHY (filesystem = git = Obsidian)

## Recent Updates
- **Session 65 FINAL (2026-04-06):** RAG Optimization (Option B) + Architecture Audit (Option C). Lesson #220 (Adversarial Agent Traps Defense) added. Vault count 133.
- **Session 62 FINAL (2026-04-05):** Branch merge, dedup, stub SOPs, protocol fix, trinity research. Vault count 128.
- **Session 62 (2026-04-05):** Metrics Sync + Pattern Mining R5 (+5 SOPs). Vault count 127.
- **Session 52 (2026-04-03):** Abstract CLI (Cersei) benchmarked. Domain rules (6 files) and vision SOP added. Vault count 113.
- **Session 48 (2026-04-03):** Hybrid RAG (BM25+FAISS) live. BM25 index generated.
- **Session 45A (2026-04-01):** FAISS RAG live. torch CPU-only fix. 101 vault files indexed. HF cache moved to native WSL filesystem.
- **Session 43A (2026-03-31):** +17 new files in total (94 unique .md + README)
  - junie-cli-deep-research.md (Strategic discovery)
  - junie-cli-complete-skill-inventory.md (180+ skills)
  - junie-cli-skill-usage-guide.md
  - map-generator-optimization-analysis.md (Claude Code)
  - map-generator-research.md (Gemini)
  - autoresearch measurement infrastructure (scripts/)

## ECC Skills
- **Total Active Skills**: 69 (46 ECC base + 23 expanded) 🔥
- **Inventory**: [[ecc-skills-inventory]]
- **Last Migration Log**: [[ecc-skill-migration]]

## Conventions
- Filenames: kebab-case.md (NO spaces)
- Links: bidirectional always
- Frontmatter: YAML tags on every note
- Updates: Junie pushes, agents read
- **Source of Truth:** Obsidian Vault Statistics (Plugin)

## Access
- Claude Code: Direct file read/write (Windows)
- Gemini CLI: Obsidian REST API (Windows) + File read (WSL)
- Junie (Builder B): Direct file path /mnt/c/... (WSL)
- Tuan: Obsidian app (visual graph, Smart Connections RAG)

**Session 39 Update:** Vault reconciled from 72 to 78 files via filesystem audit. Obsidian Vault Statistics confirmed as the source of truth for file counts. Pattern Mining Round 3 added 5 production SOPs (total 37). File Tree Abstraction validated as the core framework-less competitive advantage.

**Session 27 Strategy:** Transitioning from manual pattern injection (`vault_reader.py`) to automated "ECC Instincts". Migration of 15 curated patterns to `.md` skills for Pipeline v3.0 🔥. Initial hook harmonization for automated session summaries and context-aware tool use.

⚠️ **CRITICAL:** Session 27F discovery revealed 56 TOTAL skills (46 ECC + 10 FalakTech). Session 28 priority review: [[session-28-priority-56-skills-review]].