---
title: Shared Mailbox Protocol
version: 1.0
date: 2026-04-02
---

# Shared Mailbox Protocol

## Purpose
Per-agent inbox for targeted messages. Replaces broadcast-only 
communication with direct peer-to-peer messaging.

## Rules
1. Each agent has ONE inbox file (their name.md)
2. ANY agent can WRITE to any other agent's inbox
3. Each agent reads ONLY their own inbox at session start
4. Messages use YAML frontmatter for metadata
5. After actioning a message, agent marks it DONE
6. Lead clears inboxes periodically

## Message Format
[TIMESTAMP] From: [SENDER] | Priority: [HIGH/MEDIUM/LOW]
Subject: [one-line summary] Action Required: [YES/NO]

[message body]

Status: PENDING / DONE

## When to Use Inbox vs Broadcast
- lead_directives.md = broadcast to ALL agents (sprint goals)
- inbox/[agent].md = targeted message to ONE agent
- builder_output.md = build report (builder → lead)
- reviewer_feedback.md = review report (reviewer → lead)

## File Size Limit
Each inbox file: MAX 100 lines. Archive when exceeded.
