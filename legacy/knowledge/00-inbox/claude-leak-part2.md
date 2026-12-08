# RESEARCH: Claude Code Leak (Part 2) — Advanced Patterns & Security
**Date:** 2026-04-02
**Context:** Source map leak analysis (512k lines TS) via npm.

## 1. KAIROS: Proactive Assistant Architecture
The leak reveals KAIROS as an "always-on" background agent.
- **Mechanism:** Monitors filesystem events and shell activity.
- **Budgeting:** Strictly limited to 15-second execution windows to prevent context/token runaway.
- **FalakTech Adaptation:**
    - **Junie Proactive Mode:** A `scripts/kairos_watcher.py` using `watchdog`.
    - **Actions:** Auto-trigger `ruff check` or `pytest` on specific modules when modified.
    - **Constraint:** Must not call LLM unless a specific "high-signal" event occurs (e.g., test failure).

## 2. ULTRAPLAN: Deep Planning Sprint
A unreleased planning mode for complex architectural tasks.
- **Mechanism:** Spawns a high-reasoning session (Opus-class) with extended context.
- **FalakTech Adaptation:**
    - **Protocol:** "Ultraplan Sprint" before any major refactor.
    - **Step 1:** Exhaustive RAG query of all 200+ lessons in `tasks/lessons.md`.
    - **Step 2:** Generate a 3-layer implementation plan (Data -> Logic -> UI).
    - **Step 3:** Review by Dual Builders (Claude + Junie).

## 3. YOLO Classifier: Risk-Based Autonomy
The system that determines when to ask for permission.
- **Classification:** Tool actions categorized as `LOW`, `MEDIUM`, or `HIGH` risk.
- **YOLO Mode:** If risk < threshold, execute without prompt.
- **FalakTech Adaptation (Risk Matrix):**
    - **LOW (Auto):** `read_file`, `grep_search`, `ls`, `git status`.
    - **MEDIUM (Conditional Auto):** `pytest` (on known safe paths), `scripts/dream.py`.
    - **HIGH (Always Prompt):** `replace`, `write_file`, `git commit`, `rm`.

## 4. Sourcemap & Repository Security Audit
Claude Code's leak was caused by failing to exclude `*.map` files in `.npmignore` while using Bun.
- **Local Audit (FalakTech):**
    - `.env` files are correctly listed in `.gitignore`.
    - **CRITICAL GAP:** `*.map` is NOT currently in our `.gitignore`.
- **Immediate Mitigation:**
    - Add `*.map` to `.gitignore` to prevent accidental inclusion in future deployments or uploads.
    - Ensure `.npmignore` (if using npm) mirror-matches `.gitignore`.

## 5. Implementation Roadmap (Next 3 Sessions)
1. **Sesi 47A:** Tambah `*.map` ke `.gitignore` dan audit `.env` locations.
2. **Sesi 47B:** Bina `scripts/kairos_watcher.py` (Proactive linting).
3. **Sesi 47C:** Implementasi YOLO Risk Matrix dalam `GSDEngine`.

---
*Note: This research is for internal architectural improvement only. Do not copy leaked source code directly.*
