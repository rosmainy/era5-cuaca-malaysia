# Pipeline Health Report — 2026-04-13 14:09:11

**Overall Status:** WARNING

## Diagnostics
| Check | Status | Message |
|-------|--------|---------|
| COORDINATION FRESHNESS | PASS | Coordination files are lean and fresh. |
| VAULT INTEGRITY | PASS | Vault is healthy (151 files). |
| LESSON SYNC | PASS | Lessons synced (275 total). |
| GIT HEALTH | WARN | 6 uncommitted files (too many). | Branch is ahead of remote (unsynced). |
| AGENT DEADLOCK | PASS | No agent deadlocks detected. |
| SCRIPT HEALTH | PASS | Critical scripts are functional. |
| OBSIDIAN API | PASS | Obsidian REST API is connected and authenticated. |

## Prescriptions
### Issue: [GIT HEALTH] 6 uncommitted files (too many). | Branch is ahead of remote (unsynced).
- **Recommendation:** Address the warn in git health.
- **Fix Command:** `git add -A && git commit -m 'sync'`