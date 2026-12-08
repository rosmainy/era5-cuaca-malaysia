---
title: Experiment 10 — Gemini MCP GitHub
tags: [experiment, research, github]
created: 2026-03-20
session: 23
status: active
---

# Experiment 10: Gemini GitHub MCP SOP

This experiment (Lesson #57, #60, #113) validated the use of Gemini with the GitHub MCP server for autonomous code search and repository analysis. It is now a production-standard capability for research-heavy tasks.

## Status: PRODUCTION (Active since Session 20)
Gemini 3.1 is the primary research engine for pattern mining and architectural audits, using 26 available MCP tools to scan repositories.

## Configuration & Setup
- **Authentication**: Requires a GitHub Personal Access Token (PAT) with appropriate scopes.
- **MCP Config**: Configured in `.gemini/settings.json`.
- **Primary Tools**: `search_code`, `get_file_contents`, `list_commits`, and `get_issue`.

## Core Use Cases
- **Pattern Research**: Identifying how industry-standard repositories (e.g., ECMWF, NCAR) handle ERA5 data.
- **Repository Analysis**: Auditing the current repository for dead code or structural inconsistencies.
- **Code Search**: Finding similar implementations across public repositories to improve local logic.

## Key Findings (Lesson #113)
- **High Recall**: GitHub MCP search is 3x faster than manual browser-based research for deep-code patterns.
- **Context Injection**: Directly injecting code blocks from MCP tools into the agent's context window avoids truncation errors.
- **Zero-Trust Validation**: Patterns found on GitHub must be validated against the project's specific BBOX (Malaysia) and constraints.

## Reference
- [[weather-viz-patterns]]
- [[junie-cli-deep-research]]
- Lesson #57, #60, #113
