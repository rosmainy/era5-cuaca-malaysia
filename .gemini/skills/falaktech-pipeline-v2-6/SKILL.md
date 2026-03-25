---
name: falaktech-pipeline-v2-6
description: Multi-agent role orchestration (Builder-Reviewer-Closer) for complex development tasks.
---
# SKILL: FalakTech Pipeline v2.6
**Version:** 2.6.0
**Status:** PRODUCTION
**Pattern:** Multi-agent role orchestration (Builder-Reviewer-Closer).

## 1. Goal
Execute complex development tasks through a highly structured multi-agent workflow.

## 2. Roles
- **Claude Web (Brain):** Blueprints and architecture.
- **Claude Code (Builder):** Code implementation and local commits.
- **Gemini CLI (Reviewer):** Code review, research, and image analysis.
- **Junie (Closer):** Fixes, final testing, and pushes.

## 3. Standard Execution Flow
1. **Brain:** Create `blueprint.md` in `40-projects/`.
2. **Builder:** Implement code based on blueprint.
3. **Reviewer:** Validate quality against `lessons.md` and patterns.
4. **Closer:** Verify tests pass and commit to main.

## 4. Key Rules
- Builder MUST NOT push.
- Reviewer MUST NOT write code.
- Closer MUST verify all 12+ tests pass before pushing.

## 5. Links
- [[pipeline-v2-6]]
- [[claude-code-builder]]
- [[gemini-cli-researcher]]
- [[junie-editor]]
