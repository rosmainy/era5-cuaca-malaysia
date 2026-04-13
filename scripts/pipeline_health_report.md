# Pipeline Health Report — 2026-04-13 13:31:00

**Overall Status:** WARNING

## Diagnostics
| Check | Status | Message |
|-------|--------|---------|
| COORDINATION FRESHNESS | PASS | Coordination files are lean and fresh. |
| VAULT INTEGRITY | PASS | Vault is healthy (151 files). |
| LESSON SYNC | PASS | Lessons synced (273 total). |
| GIT HEALTH | WARN | Branch is ahead of remote (unsynced). |
| AGENT DEADLOCK | PASS | No agent deadlocks detected. |
| SCRIPT HEALTH | PASS | Critical scripts are functional. |
| OBSIDIAN API | PASS | Obsidian REST API is connected and authenticated. |

## Prescriptions
### Issue: [GIT HEALTH] Branch is ahead of remote (unsynced).
- **Recommendation:** Address the warn in git health.
- **Fix Command:** `git add -A && git commit -m 'sync'`