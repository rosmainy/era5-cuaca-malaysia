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

## Structure
- **00-inbox/**: 21 files (research-ecc, ecc-pilot-results, ecc-skills-inventory, session-28-priority)
- **10-agents/**: 4 files (agent profiles)
- **20-codex/**: 6 files (domain knowledge)
- **30-engine/**: 21 files (production-ready patterns and SOPs)
- **40-projects/**: 2 files (active projects)
- **README**: 1 file
- **Total**: 54 files total (Session 31-Close: +2 engine, 2 new inbox files accounted) ✅
- **Ghost links**: 0

## ECC Skills
- **Total Active Skills**: 56 (46 ECC base, 10 FalakTech) 🔥
- **Inventory**: [[ecc-skills-inventory]]
- **Last Migration Log**: [[ecc-skill-migration]]

## Conventions
- Filenames: kebab-case.md (NO spaces)
- Links: bidirectional always
- Frontmatter: YAML tags on every note
- Updates: Junie pushes, agents read

## Access
- Claude Code: Direct file read/write
- Gemini CLI: MCP Obsidian (pending setup)
- Junie: MCP Obsidian (pending setup)
- Tuan: Obsidian app (visual graph)

**Session 23 Update:** Vault doubled from 15 to 29 files. Ghost links resolved. 4 pattern research notes in inbox awaiting Tuan curation.

**Session 27 Strategy:** Transitioning from manual pattern injection (`vault_reader.py`) to automated "ECC Instincts". Migration of 15 curated patterns to `.md` skills for Pipeline v3.0 🔥. Initial hook harmonization for automated session summaries and context-aware tool use.

⚠️ **CRITICAL:** Session 27F discovery revealed 56 TOTAL skills (46 ECC + 10 FalakTech). Session 28 priority review: [[session-28-priority-56-skills-review]].