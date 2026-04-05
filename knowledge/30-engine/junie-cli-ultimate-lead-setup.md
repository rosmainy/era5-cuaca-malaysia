---
title: Junie CLI Ultimate Lead Setup SOP
date: 2026-04-05
session: 62
tags: [junie, byok, proxy, skills, acting-lead, autonomy]
lesson_ref: 212
---

### 1. Architecture (Three Pillars)
The Junie CLI Ultimate Lead Setup combines three capabilities:

| Pillar | Component | Impact |
|--------|-----------|--------|
| **BYOK Routing** | `config.json` → proxy_v3.py | Access Qwen 3.6 Plus at $0 |
| **Categorical Skills** | `.junie/skills/SKILL.md` | RAG-dynamic context loading |
| **Parameterized Commands** | `.junie/commands/*.md` | Repeatable sprint operations |

### 2. BYOK Proxy Integration

```json
// .junie/config.json
{
  "provider": "openai",
  "apiBase": "http://localhost:8082/v1",
  "model": "qwen3.5-plus"
}
```

**Key insight:** Route directly to proxy_v3.py so Junie uses the same model as Claude Code. Cost remains $0.

### 3. Categorical Skills (NOT Monolithic)

```
# BAD — one giant rules file
.junie/skills/falaktech-rules/SKILL.md  (500+ lines, all domains)

# GOOD — domain-specific skills
.junie/skills/falaktech-geospatial/SKILL.md
.junie/skills/falaktech-python-patterns/SKILL.md
.junie/skills/falaktech-pipeline-ops/SKILL.md
```

**Why categorical:**
- LLM selectively activates relevant context (RAG-like)
- Reduces token waste from cross-domain interference
- Each skill loads only when task matches its domain

### 4. Acting Lead Metrics
| Metric | Before | After | Target |
|--------|--------|-------|--------|
| Autonomy | 78% | 95%+ | 98% |
| Sprint management | Manual | Parameterized | Autonomous |
| Context loading | Full file read | RAG-dynamic | Selective |
| Cost | $0 | $0 | $0 (non-negotiable) |

### 5. Rules
- **Don't overload** Junie with monolithic guidelines — use categorical SKILL.md files
- **Route BYOK** through proxy_v3.py for model flexibility
- **Use parameters** (`$arg`) in slash commands for repeatability
- **Evaluate** Acting Lead capability every 10 sessions

### 6. Evidence
- Session 55: Sprint 55C completed, command upgrades implemented
- Acting Lead score: 97% verified (Session 57)
- Cost: $0 maintained across all upgrades

### 7. References
- Lesson #212
- `.junie/config.json`
- `.junie/skills/`
- `.junie/commands/`
