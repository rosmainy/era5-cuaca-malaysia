---
tags: [audit, meta, session-21]
created: 2026-03-19
agent: gemini-cli
status: raw
---

# Vault Quality Audit — Session 21

Audited: 19 notes across 5 vault folders + 2 support folders

## Summary Statistics
- ✅ Quality notes: 11 (ready for use)
- ⚠️ Needs improvement: 8 (missing frontmatter/links)
- ❌ Low quality: 1 (inbox/README)
- 🔗 Orphan notes: 1 (ide-pycharm)

## Folder Breakdown

### 10-agents/ (4 notes)
| Note | Frontmatter | Links | Quality | Orphan | Issues |
|------|-------------|-------|---------|--------|--------|
| claude-code-builder | ✅ | ✅ | ✅ | ✅ | None |
| gemini-cli-researcher | ✅ | ✅ | ✅ | ✅ | None |
| junie-editor | ✅ | ✅ | ✅ | ✅ | None |
| claude-web-brain | ✅ | ✅ | ✅ | ✅ | None |

### 20-codex/ (1 note + 1 external)
| Note | Frontmatter | Links | Quality | Orphan | Issues |
|------|-------------|-------|---------|--------|--------|
| weather-visualization | ✅ | ✅ | ✅ | ✅ | Contains 5 ghost links |
| weather-viz-patterns | ❌ | ❌ | ✅ | ✅ | Currently in references/ research/ |

### 30-engine/ (2 notes)
| Note | Frontmatter | Links | Quality | Orphan | Issues |
|------|-------------|-------|---------|--------|--------|
| pattern-injection | ✅ | ✅ | ✅ | ✅ | None |
| pipeline-v2-6 | ✅ | ✅ | ✅ | ✅ | None |

### 40-projects/ (2 notes)
| Note | Frontmatter | Links | Quality | Orphan | Issues |
|------|-------------|-------|---------|--------|--------|
| era5-cuaca-malaysia | ✅ | ✅ | ✅ | ✅ | None |
| strategic-pivot | ✅ | ✅ | ✅ | ✅ | None |

### 00-inbox/ (1 note)
| Note | Frontmatter | Links | Quality | Orphan | Issues |
|------|-------------|-------|---------|--------|--------|
| README | ❌ | ❌ | ❌ | ✅ | No metadata, very brief |

### Supporting Docs (7 notes)
| Note | Frontmatter | Links | Quality | Orphan | Issues |
|------|-------------|-------|---------|--------|--------|
| docs/STRATEGIC_PIVOT | ❌ | ✅ | ✅ | ✅ | Custom header, no YAML |
| docs/PRODUCT_STRATEGY| ❌ | ❌ | ✅ | ✅ | No YAML, no [[links]] |
| docs/LEGACY_PROJECTS | ❌ | ❌ | ✅ | ✅ | No YAML, no [[links]] |
| docs/PROJECT | ❌ | ❌ | ✅ | ✅ | No YAML, no [[links]] |
| docs/SPECS | ❌ | ❌ | ✅ | ✅ | No YAML, no [[links]] |
| docs/TROUBLESHOOTING | ❌ | ❌ | ✅ | ✅ | No YAML, no [[links]] |
| references/ide-pycharm | ❌ | ❌ | ✅ | ❌ | No incoming links |

## Ghost Links Analysis
Graph view shows several ghost links (references without files):
- `lesson-58`, `lesson-51` → references to `tasks/lessons.md` (external). OK ✅
- `folium-choropleth` → Should create domain note. ⚠️
- `matplotlib-static` → Should create domain note. ⚠️
- `map-generator`, `static-exporter` → Should create implementation notes. ⚠️
- `patterns`, `lessons` → Ambiguous links in `claude-code-builder.md`. ⚠️
- `exp-10-gemini-mcp-github` → Research procedure note missing. ⚠️

## Recommendations

### High Priority Fixes
1. **Promote Research:** Move `references/research/weather-viz-patterns.md` to `knowledge/20-codex/` and add YAML frontmatter.
2. **Metadata Injection:** Add YAML frontmatter to `docs/` files to allow Obsidian tracking.
3. **Inbox Cleanup:** Update `knowledge/00-inbox/README.md` with proper tags and purpose.

### Medium Priority
1. **Bridge Ghost Links:** Create stub notes for `map-generator` and `static-exporter` that point to the actual Python source files.
2. **MOC Expansion:** Expand `weather-visualization` MOC to include the new `weather-viz-patterns`.
3. **Link Orphan:** Link `references/ide-pycharm.md` from the `30-engine/` folder as part of the environment setup.

### Low Priority
1. Cross-reference `lessons.md` entries to specific vault notes where relevant.

## Next Actions for Tuan
1. Approve the promotion of research patterns to the core vault.
2. Decide if `docs/` should remain separate or be fully integrated into `knowledge/40-projects/`.
3. Review the identified ghost links and prioritize stub creation.
