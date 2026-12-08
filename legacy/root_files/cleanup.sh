#!/bin/bash

echo "===================================="
echo "ERA5 CUACA MALAYSIA - CLEANUP"
echo "===================================="
echo

# STEP 1: Create archive folder
echo "[1/14] Creating archive folder..."
mkdir -p docs/archive

# STEP 2: Archive old docs
echo "[2/14] Archiving old documentation..."
mv CONTEXT_FOR_NEW_CHAT.md docs/archive/ 2>/dev/null
mv FINAL_SNAPSHOT.txt docs/archive/ 2>/dev/null
mv HANDOVER.md docs/archive/ 2>/dev/null
mv MULTI_AGENT_GUIDE.md docs/archive/ 2>/dev/null
mv SKILLS.md docs/archive/ 2>/dev/null
[ -f README.md ] && mv README.md docs/archive/README_old.md 2>/dev/null
echo "   ✅ Archived 6 files"

# STEP 3: Delete root Python scripts
echo "[3/14] Deleting root Python scripts..."
rm -f analyze_temperature.py analyze_weather.py compare_temps.py
rm -f create_google_style_map.py create_met_style_rainfall.py
rm -f create_rainfall_satellite_map.py create_weather_map.py
rm -f download_boundaries.py download_districts.py download_rainfall.py
rm -f download_today.py download_weather_full.py plot_timeseries.py
rm -f proxy.py test_era5_download.py
rm -f visualize_test.py visualize_today.py visualize_weather_full.py
echo "   ✅ Deleted 18 scripts"

# STEP 4: Delete old data files
echo "[4/14] Deleting old data files..."
rm -f data/era5_rainfall_20260222.nc data/era5_temp_20260222.nc
rm -f data/era5_temp_test.nc data/era5_weather_feb2026_full.nc
rm -rf data/gfs data/geospatial
echo "   ✅ Deleted old data"

# STEP 5: Delete output/figures
echo "[5/14] Deleting generated outputs..."
rm -rf figures output
echo "   ✅ Deleted figures/ and output/"

# STEP 6: Delete experiments
echo "[6/14] Deleting experiment folders..."
rm -rf agency notebooks
echo "   ✅ Deleted agency/ and notebooks/"

# STEP 7: Delete scripts folder
echo "[7/14] Deleting scripts folder..."
rm -rf scripts
echo "   ✅ Deleted scripts/"

# STEP 8: Delete Junie old memory
echo "[8/14] Deleting old Junie memory..."
rm -rf .junie/memory
echo "   ✅ Deleted .junie/memory/"

# STEP 9: Delete duplicate requirements
echo "[9/14] Deleting duplicate requirements..."
rm -f requirements_backup.txt requirements_clean.txt
echo "   ✅ Deleted duplicates"

# STEP 10: Delete temporary files
echo "[10/14] Deleting temporary files..."
rm -f project_tree.txt settings.json
echo "   ✅ Deleted temp files"

# STEP 11: Update .gitignore
echo "[11/14] Updating .gitignore..."
cat >> .gitignore << 'EOF'

# IDE settings
.idea/
.vscode/

# Generated outputs
figures/
output/

# Temporary
*.log
project_tree.txt
CLEAN_STRUCTURE.txt
EOF
echo "   ✅ Updated .gitignore"

# STEP 12: Create new README.md
echo "[12/14] Creating new README.md..."
cat > README.md << 'EOF'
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
EOF
echo "   ✅ Created new README.md"

# STEP 13: Verify cleanup
echo "[13/14] Verifying cleanup..."
echo
echo "===================================="
echo "CLEANUP VERIFICATION"
echo "===================================="
echo
echo "Root Python files remaining:"
ls -1 *.py 2>/dev/null || echo " (none found)"
echo
echo "Main folders:"
ls -d */ 2>/dev/null | grep -v "^.git/" | grep -v "^.venv/" | grep -v "pycache"
echo
echo "Archived files:"
ls -1 docs/archive/ 2>/dev/null || echo " (archive folder empty)"
echo

# STEP 14: Generate clean tree
echo "[14/14] Generating clean structure..."
if command -v tree &> /dev/null; then
tree -L 3 -I '.git|.venv|pycache|*.pyc' > CLEAN_STRUCTURE.txt
else
find . -type d -name ".git" -o -name ".venv" -o -name "__pycache__" -prune -o -print | head -100 > CLEAN_STRUCTURE.txt
fi
echo "   ✅ Saved to CLEAN_STRUCTURE.txt"
echo

echo "===================================="
echo "✅ CLEANUP COMPLETE"
echo "===================================="
echo
echo "Summary:"
echo "- ✅ Archived: 6 old documentation files"
echo "- ✅ Deleted: 18 root Python scripts"
echo "- ✅ Deleted: scripts/, agency/, notebooks/"
echo "- ✅ Deleted: old data files, figures/, output/"
echo "- ✅ Deleted: .junie/memory/ (fresh start)"
echo "- ✅ Kept: .idea/ (PyCharm settings)"
echo "- ✅ Created: New README.md"
echo "- ✅ Updated: .gitignore"
echo
echo "Next steps:"
echo "1. Review CLEAN_STRUCTURE.txt"
echo "2. Test structure: python app.py"
echo "3. Commit: git add . && git commit -m 'cleanup: consolidate to Team Agents structure'"
echo
echo "Structure sekarang CLEAN untuk Phase 1 MVP! 🚀"
echo