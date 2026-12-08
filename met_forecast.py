#!/usr/bin/env python3
"""Backward-compatible entry point for the MET Malaysia 7-day forecast."""
from src.cuaca.forecast import main

if __name__ == "__main__":
    raise SystemExit(main())