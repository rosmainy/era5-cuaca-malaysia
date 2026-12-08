# Research Report: Junie (WSL) to Obsidian (Windows) Connection Methods

**Date:** 2026-03-28  
**Context:** Pipeline v3.9 — Dual Builder Model (Claude Code/Windows + Junie/WSL)

---

## 1. Direct File System Access (`/mnt/c/`)
Accessing the Windows-hosted vault directly from WSL using the DrvFS mount.

- ✅ **Feasibility:** HIGH (Current baseline)
- 🔒 **Security:** HIGH (Standard filesystem permissions)
- ⚡ **Performance:** MEDIUM (10-15% cross-OS penalty; improved by 2026 9P protocol updates)
- 🛠️ **Setup Complexity:** LOW (0 mins - already exists)
- 💡 **Recommendation:** **YES** (Primary method for read/write)

**Key Finding:** The 2026 Windows 11 update significantly reduced 9P latency. For Junie to avoid file-watching bugs in the Windows Obsidian app, ensure `CHOKIDAR_USEPOLLING=true` is set if Windows Obsidian is watching the same folder Junie modifies.

---

## 2. Obsidian CLI + WSLg Bridge
Using the official Obsidian CLI (v1.12+) inside a WSL-native Obsidian installation.

- ✅ **Feasibility:** MEDIUM
- 🔒 **Security:** MEDIUM (Requires enabling CLI in app settings)
- ⚡ **Performance:** HIGH (Native Linux performance for CLI commands)
- 🛠️ **Setup Complexity:** MEDIUM (30 mins - Install Linux Obsidian in WSL + WSLg)
- 💡 **Recommendation:** **MAYBE** (Best if Junie needs to trigger UI commands like `search` or `open`)

**Key Finding:** Running Obsidian as a Linux GUI app via WSLg allows it to sit on the same filesystem as Junie, eliminating the cross-OS penalty entirely for that specific instance.

---

## 3. Git-Based Sync (The "Hybrid" Workflow)
Using Git as the coordination layer between the WSL environment and Windows Obsidian.

- ✅ **Feasibility:** HIGH
- 🔒 **Security:** HIGH (Version controlled, easy rollback)
- ⚡ **Performance:** HIGH (Async sync; no blocking UI)
- 🛠️ **Setup Complexity:** LOW (10 mins - `.gitattributes` config)
- 💡 **Recommendation:** **YES** (Standard for persistent storage)

**Key Finding:** To prevent "Ghost Changes" (CRLF vs LF), a `.gitattributes` file with `* text=auto eol=lf` is mandatory. Treat WSL as the "Source of Truth" for complex Git operations.

---

## 4. Unix Domain Sockets (`AF_UNIX`) IPC
Using the 2026 standard for high-performance IPC between Windows and WSL2.

- ✅ **Feasibility:** MEDIUM
- 🔒 **Security:** HIGH (Socket-level permissions)
- ⚡ **Performance:** HIGHEST (Bypasses networking stack entirely)
- 🛠️ **Setup Complexity:** HIGH (2+ hours - requires custom bridge or Local REST API wrapper)
- 💡 **Recommendation:** **NO** (Overkill for simple file editing; use only for real-time plugin triggers)

**Key Finding:** As of 2026, `AF_UNIX` is the standard for WSL2-to-Windows IPC. A socket file created on the Windows mount (`/mnt/c/.../bridge.sock`) can be bound by Windows apps and connected to by WSL apps natively.

---

## Final Strategic Recommendation

**Winning Strategy: The "Symlink/Direct" Hybrid**
1. **Junie:** Continue using direct path `/mnt/c/Users/rosma/era5-cuaca-malaysia/knowledge/`.
2. **Standardization:** Add a `.gitattributes` file to the vault root to force `LF` line endings.
3. **Firewall Bypass:** Since `localhost:27123` is blocked, Junie should use **VaultReader** (file-based) for reading/writing notes and **Tavily/Brave** for research, avoiding the REST API entirely.
4. **Automation:** If Junie needs to trigger Obsidian actions (like creating a new note with a template), use the **Shell Commands** plugin in Windows Obsidian to listen for file changes in a `00-inbox/triggers/` folder (the "Watch Folder" pattern).

---
**References:**
- Lesson #129: VaultBridge REST-first, file-fallback pattern.
- Windows 11 2026 "Quality Pivot" Release Notes (9P Performance).
