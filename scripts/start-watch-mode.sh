#!/bin/bash
# FalakTech pytest watcher — Session 44C
cd /mnt/c/Users/rosma/github/era5-cuaca-malaysia
source .venv-wsl/bin/activate
echo "Watching tests/... Press Ctrl+C to stop"
ptw tests/ -- -v --tb=short --timeout=30
