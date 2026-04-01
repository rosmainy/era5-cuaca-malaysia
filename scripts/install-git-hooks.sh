#!/bin/bash
# Install Git Hooks — Session 44B
# Purpose: Team members can reinstall hooks fresh

HOOKS_DIR=".git/hooks"
PRE_COMMIT_SOURCE=".git/hooks/pre-commit"

if [ ! -d "$HOOKS_DIR" ]; then
    echo "❌ ERROR: .git/hooks directory not found. Are you in a Git repo?"
    exit 1
fi

echo "🔧 Installing Git hooks..."

# Ensure pre-commit is executable
if [ -f "$PRE_COMMIT_SOURCE" ]; then
    chmod +x "$PRE_COMMIT_SOURCE"
    echo "✅ Pre-commit hook installed and marked executable."
else
    echo "❌ ERROR: pre-commit hook source file missing."
    exit 1
fi

echo "🚀 Git hooks setup complete."
