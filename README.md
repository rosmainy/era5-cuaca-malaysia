# ERA5 Cuaca Malaysia

**Phase 1 MVP:** Radar Hujan Malaysia

## Quick Start

```bash
# Setup
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Configure
# Edit src/config.py and add your CDS API key

# Run
python app.py
```

## Documentation

- **Project Overview:** docs/PROJECT.md
- **Technical Specs:** docs/SPECS.md
- **Troubleshooting:** docs/TROUBLESHOOTING.md
- **Task Board:** TASK_BOARD.md

## Agent Guidelines

- **Builder (Claude Code):** CLAUDE.md
- **Reviewer (Gemini CLI):** GEMINI.md
- **Editor (Junie):** .junie/guidelines.md

## Project Structure

```
era5-cuaca-malaysia/
├── src/                  # Source code
├── docs/                 # Documentation
├── data/geojson/         # GeoJSON boundaries
├── agent_comms/          # Inter-agent communication
├── TASK_BOARD.md         # Live task tracker
└── app.py                # Main entry point
```

## Development

See TASK_BOARD.md for current tasks and priorities.

**Last Updated:** 13 Mac 2026
