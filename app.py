#!/usr/bin/env python3
"""Backward-compatible entry point for the ERA5 precipitation map.

Usage:
    python app.py --date YYYY-MM-DD [--format both] [--states ...]
"""
from src.cuaca.cli import main

if __name__ == "__main__":
    raise SystemExit(main())