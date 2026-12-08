---
tags: [ci, headless, infrastructure]
---

# Headless & CI Readiness Checklist

Based on the Sprint 33-AUDIT findings, this document outlines the requirements and blockers for running Junie in a non-interactive (headless/CI) environment.

## 🛠️ Required Environment Variables
- `JUNIE_API_KEY`: Required for authentication with the agent backend.
- `JUNIE_DATA`: Path to the data directory (e.g., `~/.junie`).
- `TERM`: Set to `dumb` for non-interactive output compatibility.
- `LANG`: `C.UTF-8` or `en_US.UTF-8` for consistent character encoding.

## 🔑 Authentication Model
- Junie uses a token-based authentication system stored in `~/.junie/config.json`.
- For CI, the `JUNIE_API_KEY` must be injected as a secret.
- The `allowlist.json` must be pre-configured to avoid interactive tool approval prompts.

## 📂 Path Requirements
- **Binary Path:** `/home/rosma/.local/share/junie/versions/888.219/junie-app/bin/junie` (Note: Version numbers may change).
- **Workspace:** Must be executed from the project root (`/mnt/c/Users/rosma/era5-cuaca-malaysia`).
- **Dependencies:** Java 21+ must be available in the system PATH.

## 🛑 Current Blockers
- **Interactive Approvals:** By default, certain tool calls require manual user confirmation. This must be disabled via `settings.json` (auto-approve mode).
- **Output Truncation:** Large command outputs are truncated, which may hide critical CI logs.
- **Dumb Terminal Limitations:** No support for ANSI escape codes or progress bars; logs must be plain text.

## ⚠️ NOT Recommended (Until Validated)
- **Direct System Mutation:** Do not run Junie with root/sudo privileges in CI.
- **Automatic Git Push:** Headless pushes are risky without a pre-validated git credential helper or SSH key setup.
- **Bypass Mode:** Do not attempt to bypass the Java-based wrapper as it handles the core logic and tool delegation.

## ✅ Safe Readiness Checklist
1. [ ] Java 21 installed and verified.
2. [ ] `JUNIE_API_KEY` injected as a CI secret.
3. [ ] `allowlist.json` configured for target tools.
4. [ ] `settings.json` configured for `autoApprove: true`.
5. [ ] `TERM=dumb` exported in the CI script.
6. [ ] Working directory set to project root.