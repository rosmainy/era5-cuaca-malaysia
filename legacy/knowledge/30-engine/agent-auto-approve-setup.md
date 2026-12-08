---
title: Agent Auto-Approve Setup
tags: [pipeline, automation, claude-code, gemini, configuration]
status: production
session: 27
lessons: [100]
---
# Agent Auto-Approve Setup

tags: #sop #configuration #automation
related: [[gemini-cli-researcher]], [[claude-code-builder]], [[pipeline-v2-6]]

## Overview
Configuration to eliminate manual permission prompts for all agents.
Enables autonomous tool/command execution within project scope.

## Gemini CLI Configuration
- File: `C:\Users\rosma\.gemini\settings.json`
- Settings:
  ```json
  {
    "autoApproveTools": true,
    "toolConfirmation": "never"
  }
  ```
- Backup: `settings.json.backup`
- Restart required: Yes

## Claude Code Configuration
- File: `C:\Users\rosma\.claude\config.json`
- Settings:
  ```json
  {
    "autoApproveCommands": true,
    "commandConfirmation": false
  }
  ```
- Backup: `config.json.backup`
- Restart required: Yes

## Security Context
Safe within FalakTech projects because:
1. Scope limited to project folder
2. Git safety net (all changes tracked)
3. Tuan final inspector (PyCharm + pytest)
4. Pipeline proven (27 sessions, zero incidents)

This is informed delegation, not blind trust.

## Verification Steps
After restart:
1. Gemini: Should execute mkdir, git, file ops without prompts
2. Claude Code: Should execute commands without confirmation
3. Monitor first few operations to confirm

## Rollback Procedure
If needed, restore from backups:
- `settings.json.backup` → `settings.json`
- `config.json.backup` → `config.json`
