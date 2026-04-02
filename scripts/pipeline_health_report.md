# Pipeline Health Report — 2026-04-03 00:28:17

**Overall Status:** WARNING

## Diagnostics
| Check | Status | Message |
|-------|--------|---------|
| COORDINATION FRESHNESS | PASS | Coordination files are lean and fresh. |
| VAULT INTEGRITY | PASS | Vault is healthy (106 files). |
| LESSON SYNC | PASS | Lessons synced (205 total). |
| GIT HEALTH | WARN | 110 uncommitted files (too many). |
| AGENT DEADLOCK | PASS | No agent deadlocks detected. |
| SCRIPT HEALTH | PASS | Critical scripts are functional. |

## Prescriptions
### Issue: [GIT HEALTH] 110 uncommitted files (too many).
- **Recommendation:** Address the warn in git health.
- **Fix Command:** `git add -A && git commit -m 'sync'`