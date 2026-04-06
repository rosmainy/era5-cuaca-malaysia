# Pipeline Health Report — 2026-04-06 18:27:20

**Overall Status:** WARNING

## Diagnostics
| Check | Status | Message |
|-------|--------|---------|
| COORDINATION FRESHNESS | PASS | Coordination files are lean and fresh. |
| VAULT INTEGRITY | PASS | Vault is healthy (131 files). |
| LESSON SYNC | PASS | Lessons synced (217 total). |
| GIT HEALTH | WARN | 17 uncommitted files (too many). | Branch is ahead of remote (unsynced). |
| AGENT DEADLOCK | PASS | No agent deadlocks detected. |
| SCRIPT HEALTH | PASS | Critical scripts are functional. |

## Prescriptions
### Issue: [GIT HEALTH] 17 uncommitted files (too many). | Branch is ahead of remote (unsynced).
- **Recommendation:** Address the warn in git health.
- **Fix Command:** `git add -A && git commit -m 'sync'`