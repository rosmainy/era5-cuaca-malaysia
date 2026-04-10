# Pipeline Health Report — 2026-04-10 22:19:53

**Overall Status:** WARNING

## Diagnostics
| Check | Status | Message |
|-------|--------|---------|
| COORDINATION FRESHNESS | WARN | builder_output.md is bloated (113 lines). |
| VAULT INTEGRITY | PASS | Vault is healthy (143 files). |
| LESSON SYNC | PASS | Lessons synced (253 total). |
| GIT HEALTH | WARN | 9 uncommitted files (too many). |
| AGENT DEADLOCK | PASS | No agent deadlocks detected. |
| SCRIPT HEALTH | PASS | Critical scripts are functional. |

## Prescriptions
### Issue: [COORDINATION FRESHNESS] builder_output.md is bloated (113 lines).
- **Recommendation:** Address the warn in coordination freshness.
- **Fix Command:** `# Run archive process for builder_output.md`
### Issue: [GIT HEALTH] 9 uncommitted files (too many).
- **Recommendation:** Address the warn in git health.
- **Fix Command:** `git add -A && git commit -m 'sync'`