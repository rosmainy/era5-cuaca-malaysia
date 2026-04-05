#!/bin/bash
# start-kairos.sh
# Utility to start the KAIROS proactive watcher in WSL environment.

VENV_PATH="/mnt/c/Users/rosma/era5-cuaca-malaysia/.venv-wsl"

if [ ! -d "$VENV_PATH" ]; then
    echo "Error: Virtual environment not found at $VENV_PATH"
    exit 1
fi

echo "Starting KAIROS Watcher..."
source "$VENV_PATH/bin/activate"
export PYTHONPATH=$PYTHONPATH:.
python3 scripts/kairos_watcher.py
