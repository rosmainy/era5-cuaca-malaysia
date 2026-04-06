# Pipeline Health Report — 2026-04-06 23:13:58

**Overall Status:** WARNING

## Diagnostics
| Check | Status | Message |
|-------|--------|---------|
| COORDINATION FRESHNESS | WARN | builder_output.md is bloated (117 lines). |
| VAULT INTEGRITY | PASS | Vault is healthy (132 files). |
| LESSON SYNC | PASS | Lessons synced (219 total). |
| GIT HEALTH | WARN | 148 uncommitted files (too many). | Branch is ahead of remote (unsynced). |
| AGENT DEADLOCK | PASS | No agent deadlocks detected. |
| SCRIPT HEALTH | PASS | Critical scripts are functional. |

## Prescriptions
### Issue: [COORDINATION FRESHNESS] builder_output.md is bloated (117 lines).
- **Recommendation:** Address the warn in coordination freshness.
- **Fix Command:** `# Run archive process for builder_output.md`
### Issue: [GIT HEALTH] 148 uncommitted files (too many). | Branch is ahead of remote (unsynced).
- **Recommendation:** Address the warn in git health.
- **Fix Command:** `git add -A && git commit -m 'sync'`