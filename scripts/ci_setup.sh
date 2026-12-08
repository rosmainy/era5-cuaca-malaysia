#!/bin/bash
# Sprint 34C: CI/Headless Environment Setup Script
# This script prepares the environment for Junie in a headless/CI environment.

echo "--- 🛠️ Headless/CI Environment Setup ---"

# 1. Export TERM=dumb for non-interactive output compatibility
export TERM=dumb
echo "✅ TERM=dumb set."

# 2. Set character encoding for consistent output
export LANG=C.UTF-8
echo "✅ LANG=C.UTF-8 set."

# 3. Check working directory
PROJECT_ROOT="/mnt/c/Users/rosma/github/era5-cuaca-malaysia"
if [ "$PWD" != "$PROJECT_ROOT" ]; then
    echo "⚠️ Warning: Not in project root. Switching to $PROJECT_ROOT"
    cd "$PROJECT_ROOT" || exit 1
fi
echo "✅ Working directory: $PWD"

# 4. Java 21 Check (Required by Junie)
# Note: In CI, Java 21+ must be pre-installed in the PATH.
if ! command -v java &> /dev/null; then
    echo "❌ Error: Java is not in the PATH."
    # For local WSL troubleshooting, check common paths
    # (Optional: Add common Java paths here if needed)
else
    JAVA_VER=$(java -version 2>&1 | head -n 1)
    echo "✅ Java version found: $JAVA_VER"
fi

# 5. Authentication Secret Injection (CI Only)
if [ -z "$JUNIE_API_KEY" ]; then
    echo "⚠️ Warning: JUNIE_API_KEY is not set. Junie may fail to authenticate."
else
    echo "✅ JUNIE_API_KEY detected (Length: ${#JUNIE_API_KEY})."
fi

# 6. Binary Path check
JUNIE_BIN="/home/rosma/.local/share/junie/versions/888.219/junie-app/bin/junie"
if [ -f "$JUNIE_BIN" ]; then
    echo "✅ Junie binary found at $JUNIE_BIN"
else
    echo "⚠️ Warning: Junie binary not found at $JUNIE_BIN. Ensure path is correct for the current version."
fi

echo "--- Setup Complete ---"
