---
name: falaktech-lessons-learned
description: Universal persistent knowledge and critical rules that all agents must follow.
---
# SKILL: FalakTech Lessons Learned
**Version:** 1.0.0
**Status:** PRODUCTION
**Pattern:** Universal persistent knowledge for all agents.

## 1. Goal
Provide a single source of truth for project-wide rules, failures, and style guidelines.

## 2. Requirements
- **Universal Rule:** ALL agents MUST read `tasks/lessons.md` at the start of every session.
- **Categorization:** Critical (red), Style (yellow), and Project-specific (green).
- **Format:** Date | What happened | Rule to prevent repetition.
- **Updates:** New rules added after every review that identifies a critical or minor issue.

## 3. Top Critical Rules
1. **ERA5 Proxy:** `proxy_v3.py` is for AI API only, not ERA5 data (use `cdsapi` direct).
2. **Coordinate Order:** shapely `Point(longitude, latitude)` ALWAYS.
3. **Federal Territories:** Use `W.P.` prefix for KL, Putrajaya, and Labuan.
4. **Encoding:** Save all text files as UTF-8 without BOM.

## 4. When to Use
- Start of session.
- Code review.
- Bug fixing.
- Designing new components.

## 5. Links
- [[lessons-learned]]
