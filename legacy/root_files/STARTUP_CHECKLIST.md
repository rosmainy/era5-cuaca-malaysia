# STARTUP CHECKLIST — ERA5 Cuaca Malaysia

## Terminal Setup:
1. Terminal 1: Junie → Read .junie/guidelines.md
2. Terminal 2: Claude Code → Read CLAUDE.md, TASK_BOARD.md
3. Terminal 3: Gemini CLI → Read GEMINI.md
4. Terminal 4: OpenRouter Proxy → python proxy_v3.py
5. Terminal 5: PowerShell → Admin commands

## First Task (MVP-01):
- Claude Code implements src/config.py
- Claude Code implements src/utils/constants.py
- Write to agent_comms/builder_output.md
- Update TASK_BOARD.md (BACKLOG → REVIEW)

## Review Process:
- Gemini reads builder_output.md
- Gemini reviews code files
- Gemini writes to reviewer_feedback.md
- Update TASK_BOARD.md (REVIEW → DONE or ACTIVE)

## Commit:
- git add .
- git commit -m "feat: implement MVP-01 (project structure)"
- git push origin main

Last updated: 13 Mac 2026
