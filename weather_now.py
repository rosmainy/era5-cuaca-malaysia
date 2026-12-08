#!/usr/bin/env python3
"""Backward-compatible entry point for current weather (Open-Meteo)."""
from src.cuaca.current import main

if __name__ == "__main__":
    raise SystemExit(main())