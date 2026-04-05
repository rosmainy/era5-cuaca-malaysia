---
name: diagnose
description: Run pipeline health diagnostics and cross-check metrics
---
1. Count vault: find knowledge/ -name "*.md" | wc -l
2. Count lessons: highest number in tasks/lessons.md
3. Run: python3 scripts/pipeline_doctor.py --verbose
4. Cross-check TASK_BOARD.md vs actual counts
5. Check agent_comms/ for stale files
6. Report mismatches
