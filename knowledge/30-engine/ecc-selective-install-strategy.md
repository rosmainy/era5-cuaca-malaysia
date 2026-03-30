---
tags: [pattern, production, ecc, skills, strategy]
created: 2026-03-30
status: active
source: lessons #144
related: ecc-skills-strategic-map.md
---

# ECC Selective Install Strategy

## Context
When installing Everything Claude Code (ECC), teams face a choice:
install the Full profile (135+ skills) or a Selective subset.
This pattern defines when and how to expand skill sets gradually.

## Problem
Installing all 135+ ECC skills at once causes:
- Cognitive overload (Claude Code gets confused by too many rules)
- Context window bloat (more skills = more instructions loaded)
- Stability risk (untested skills may conflict)
- Discovery paralysis (hard to know which skill to use)

## Solution
**Selective Install + Gradual Expansion:**
1. Start with Core/Developer profile (40-60 skills)
2. Validate stability across 10+ sessions
3. Identify USE CASE gaps (what do we need next?)
4. Add targeted batch of 10-20 skills
5. Test stability, then repeat

## Expansion Criteria
Add new skills ONLY when:
- Clear use case identified (not speculative)
- Current skills proven stable (10+ sessions)
- Batch size ≤ 20 (avoid overload)
- Test coverage maintained after install

## FalakTech Implementation

### Phase 1 (Sessions 1-39): SELECTIVE ✅
```bash
# What we installed (Session 26)
./install.sh --profile developer
# Result: 46 base + 14 custom = 60 skills
# Status: PROVEN STABLE (39 sessions)
```

### Phase 2 (Session 41): TARGETED +20
```bash
# Security batch
/security-review    # Auto security audit
/audit-credentials  # Find hardcoded secrets
/xss-check         # XSS vulnerability scan

# CI/CD batch
/setup-ci          # GitHub Actions pipeline
/dockerize         # Dockerfile generation
/deploy-streamlit  # Streamlit Cloud deploy

# Quality batch
/complexity-check  # Cyclomatic complexity
/smell-detect      # Code smell detection
/coverage-report   # Test coverage analysis

# API batch
/api-scaffold      # REST API boilerplate
/endpoint-test     # API endpoint testing
/auth-helper       # Authentication helpers
```

### Phase 3 (Session 50+): EVALUATE FULL
```bash
# Only if clear need for remaining 55+ skills
./install.sh --profile full
# Risk: High (55 untested skills at once)
# Mitigation: Test on isolated branch first
```

## Evidence
- Lesson #144: Selective install validated (39 sessions, $0 cost)
- Session 26: ECC pilot install (46 skills, stable)
- Sessions 27-39: +14 custom skills (zero conflicts)
- Session 39: 60 skills, flawless execution (5 SOPs, vault audit)

## Anti-Patterns (DO NOT)
```bash
# NEVER do this (cognitive overload):
./install.sh --profile full  # 135+ skills at once!

# NEVER add skills speculatively:
# "This might be useful someday" ← WRONG reason

# NEVER skip stability testing:
# Install → test 5+ sessions → then expand
```

## Related Patterns
- [[ecc-skills-strategic-map]]
- [[agent-session-timekeeping]]
- [[cost-effective-model-switching]]

## Skill Growth Target
```text
60 skills (now) → 80 skills (Session 41) → Evaluate (Session 50+)
     ↓                    ↓                        ↓
  Proven stable      +20 targeted           Full if needed
  44% of ECC         59% of ECC             100% of ECC
```
