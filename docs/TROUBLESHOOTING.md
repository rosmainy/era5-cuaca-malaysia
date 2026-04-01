---
title: Troubleshooting Guide
type: reference
status: active
tags: [docs, troubleshooting, support]
created: 2026-03-13
updated: 2026-03-27
---

---
# 🔧 TROUBLESHOOTING GUIDE — ERA5 Cuaca Malaysia

**Project:** ERA5 Cuaca Malaysia / FalakTech Weather
**Last Updated:** 13 Mac 2026
**For:** Developers, agents, and project lead

---

## 🚨 COMMON ISSUES

### 1. ERA5 Download Failures

#### **Issue:** "CDS API request failed"
**Symptoms:**
- Timeout errors
- Connection refused
- Authentication failed

**Solutions:**
```bash
# A. Check API key
# Verify in src/config.py
CDS_API_KEY = "your-actual-key-here"

# B. Test connection
python -c "import cdsapi; c = cdsapi.Client(); print('OK')"

# C. Use proxy
# Ensure proxy_v3.py is being used
python proxy_v3.py  # Test proxy directly
```

**Root Causes:**
- Wrong API key
- CDS server down (check: https://cds.climate.copernicus.eu)
- Rate limit exceeded (wait 10 seconds between requests)
- Network firewall blocking

---

#### **Issue:** "Download too slow (>5 minutes)"
**Symptoms:**
- Download hangs
- Progress bar stuck
- Partial files in `data/raw/`

**Solutions:**
```python
# A. Reduce data size
# In era5_api.py, reduce time range
start_date = "2026-03-13"
end_date = "2026-03-13"  # Single day only

# B. Check bounding box
# Ensure you're not downloading whole Asia
bbox = {
    'north': 7.5,   # Not 50
    'south': 0.5,   # Not -20
    'east': 119.5,  # Not 180
    'west': 99.5    # Not 0
}

# C. Use lower resolution (if supported)
# Check ERA5 docs for 0.5° resolution option
```

**Prevention:**
- Always use proxy_v3.py
- Download 1 day at a time
- Cache downloaded files
- Add retry logic (3 attempts)

---

### 2. Proxy Issues

#### **Issue:** "proxy_v3.py not working"
**Symptoms:**
```
Error: [Errno 10061] No connection could be made
ProxyError: Cannot connect to proxy
```

**Solutions:**
```bash
# A. Check if proxy is running
# In separate terminal:
python proxy_v3.py
# Should see: "Proxy running on localhost:8080"

# B. Verify proxy settings
# In era5_api.py:
proxies = {
    'http': 'http://localhost:8080',
    'https': 'http://localhost:8080'
}

# C. Test proxy manually
curl -x http://localhost:8080 https://cds.climate.copernicus.eu

# D. Check firewall
# Allow Python through Windows Firewall
# Settings > Update & Security > Windows Security > Firewall
```

**Alternative (No Proxy):**
```python
# In era5_api.py, disable proxy temporarily
use_proxy = False  # For testing only
```

---

### 3. GeoJSON Issues

#### **Issue:** "State boundaries not loading"
**Symptoms:**
- `KeyError: 'features'`
- Empty map
- All states show as "Unknown"

**Solutions:**
```python
# A. Verify GeoJSON file exists
import os
path = "data/geojson/malaysia_states.geojson"
print(os.path.exists(path))  # Should be True

# B. Validate GeoJSON
import json
with open(path) as f:
    data = json.load(f)
    print(data['type'])  # Should be "FeatureCollection"
    print(len(data['features']))  # Should be 16

# C. Check coordinate system
# Must be WGS84 (EPSG:4326)
# If not, convert using QGIS or geopandas

# D. Re-download GeoJSON
# From: https://github.com/datasets/geo-boundaries-world-110m
# Or manually create from states list
```

---

#### **Issue:** "Point-in-polygon not working"
**Symptoms:**
- All points return None for state
- Wrong state assignments
- Coordinates outside Malaysia

**Solutions:**
```python
# A. Check coordinate order
# GeoJSON uses [longitude, latitude], not [lat, lon]
point = (103.8, 1.35)  # Correct: (lon, lat)
# NOT: (1.35, 103.8)

# B. Verify shapely installation
from shapely.geometry import Point, Polygon
p = Point(103.8, 1.35)
print(p)  # Should show: POINT (103.8 1.35)

# C. Test with known coordinates
# Kuala Lumpur: (101.6869, 3.1390)
state = handler.point_in_state(3.1390, 101.6869)
print(state)  # Should be "Selangor" or "Kuala Lumpur"
```

---

### 4. Processing Errors

#### **Issue:** "NetCDF file corrupt or unreadable"
**Symptoms:**
```
OSError: [Errno -51] NetCDF: Unknown file format
ValueError: Cannot open file
```

**Solutions:**
```bash
# A. Check file size
ls -lh data/raw/*.nc
# Should be >1 MB, not 0 bytes

# B. Verify with ncdump (if installed)
ncdump -h data/raw/precipitation_2026-03-13.nc

# C. Re-download file
rm data/raw/precipitation_2026-03-13.nc
python app.py --download --date 2026-03-13

# D. Check xarray version
pip show xarray
# Should be >=2023.1.0
```

---

#### **Issue:** "Precipitation values all zero or NaN"
**Symptoms:**
- Map shows all white (no rain)
- `state_data = {"Johor": 0, "Selangor": 0, ...}`

**Solutions:**
```python
# A. Check data extraction
import xarray as xr
ds = xr.open_dataset("data/raw/precipitation_2026-03-13.nc")
print(ds['tp'].values.min(), ds['tp'].values.max())
# Should NOT be (0.0, 0.0)

# B. Verify time selection
# ERA5 uses UTC, Malaysia is UTC+8
from datetime import datetime, timedelta
local_time = datetime(2026, 3, 13, 14, 0)  # 2pm MYT
utc_time = local_time - timedelta(hours=8)  # 6am UTC

# C. Check variable name
# Should be 'tp' (total precipitation)
# NOT 'precipitation' or 'precip'

# D. Unit conversion
# ERA5 gives meters, convert to mm
precipitation_mm = data['tp'].values * 1000
```

---

### 5. Visualization Errors

#### **Issue:** "Folium map not rendering"
**Symptoms:**
- Blank HTML page
- JavaScript errors in browser console
- Map shows ocean only (no Malaysia)

**Solutions:**
```python
# A. Check map center coordinates
center = (4.2105, 108.9758)  # Malaysia center
# NOT (108.9758, 4.2105) - wrong order!

# B. Verify zoom level
zoom = 6  # For country view
# NOT 1 (world view) or 15 (street view)

# C. Test base map only
import folium
m = folium.Map(location=[4.2105, 108.9758], zoom_start=6)
m.save("test_map.html")
# Open in browser - should show Malaysia

# D. Check Folium version
pip show folium
# Should be >=0.14.0
```

---

#### **Issue:** "Map colors not showing"
**Symptoms:**
- All states same color
- Legend missing
- No color gradient

**Solutions:**
```python
# A. Verify color map data
state_data = {
    "Johor": 12.5,
    "Selangor": 8.3,
    # ... must have values, not all 0
}

# B. Check color scale
from matplotlib import cm
cmap = cm.get_cmap('YlGnBu')
print(cmap(0.5))  # Should return RGBA tuple

# C. Debug choropleth
# In map_generator.py:
print(f"State: {state}, Value: {value}, Color: {color}")
# For each state

# D. Verify GeoJSON in Folium
# Ensure geojson_data matches state_data keys exactly
# "Johor" not "johor" or "JOHOR"
```

---

### 6. Agent Communication Issues

#### **Issue:** "Builder output not found by Reviewer"
**Symptoms:**
- Reviewer says "No tasks to review"
- Files in `agent_comms/` empty
- `TASK_BOARD.md` not updated

**Solutions:**
```bash
# A. Verify file paths
ls agent_comms/
# Should show:
# - builder_output.md
# - reviewer_feedback.md
# - editor_fixes.md
# - lead_directives.md

# B. Check file permissions
# On Windows, ensure not read-only
# Right-click > Properties > uncheck Read-only

# C. Verify Builder wrote correctly
cat agent_comms/builder_output.md
# Should have entry like:
# ## MVP-03 — Download ERA5 data
# Status: ✅ Siap
# ...

# D. Update TASK_BOARD.md manually if needed
# Change status from ACTIVE → REVIEW
```

---

#### **Issue:** "Agents working on wrong tasks"
**Symptoms:**
- Conflicts in Git
- Multiple agents editing same file
- Tasks duplicated

**Solutions:**
```markdown
# A. Check TASK_BOARD.md before starting
# Ensure task is in BACKLOG, not ACTIVE

# B. Update status immediately
# Move from BACKLOG → ACTIVE when starting

# C. Use agent_comms/ for coordination
# Builder: Write to builder_output.md
# Reviewer: Read from builder_output.md
# NO direct file sharing

# D. One task per agent at a time
# If Builder is on MVP-03, Reviewer waits
# Or Reviewer works on different task (MVP-02)
```

---

### 7. Dependency Issues

#### **Issue:** "Module not found"
**Symptoms:**
```
ModuleNotFoundError: No module named 'cdsapi'
ImportError: cannot import name 'DataArray'
```

**Solutions:**
```bash
# A. Verify virtual environment active
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# You should see (venv) in prompt

# B. Reinstall dependencies
pip install -r requirements.txt

# C. Check Python version
python --version
# Should be 3.11 or higher

# D. Individual package install
pip install cdsapi xarray netCDF4 folium shapely

# E. Clear pip cache if corrupt
pip cache purge
pip install --no-cache-dir -r requirements.txt
```

---

#### **Issue:** "Version conflicts"
**Symptoms:**
```
ERROR: package-a 1.0 requires package-b<2.0, but you have package-b 2.5
```

**Solutions:**
```bash
# A. Use exact versions from requirements.txt
pip install cdsapi==0.6.1

# B. Create fresh virtual environment
deactivate
rm -rf venv  # or rmdir /s venv on Windows
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# C. Check for conflicting packages
pip list
# Look for duplicates or odd versions

# D. Use pip-compile (advanced)
pip install pip-tools
pip-compile requirements.in
pip-sync
```

---

### 8. Git Hooks & Continuous Testing

#### **Issue:** "Commit rejected by pre-commit hook"
**Symptoms:**
- `git commit` fails with error: `🛑 Commit rejected. Please optimize your code to reach score >= 0.75`
- `Quality Gate: Checking staged Python files...`

**Solutions:**
- **Optimize Code**: Check `logs/hook-quality-log.json` to see which metrics failed (Memory, File Size, or Correctness).
- **In-place Mutation**: Ensure you are using `copy.deepcopy()` for GeoJSON objects (Correctness check).
- **Precision**: Reduce coordinate precision (File Size check).
- **Manual Bypass** (Emergency only): `git commit -m "..." --no-verify`

#### **Issue:** "pytest-watch (ptw) hanging in WSL"
**Symptoms:**
- `Watching tests/...` shows but nothing happens on file save.
- High CPU usage by `watchdog`.

**Solutions:**
- **Manual Trigger**: Press `Enter` in the ptw terminal to force a run.
- **Check Paths**: Ensure you are running from the project root `/mnt/c/Users/rosma/era5-cuaca-malaysia`.
- **WSL/Windows Notification**: WSL sometimes misses Windows file system events. Try `ptw --poll` if events are missed.
- **Restart Watcher**: `bash scripts/start-watch-mode.sh`

---

## 🛠️ DEBUGGING TOOLS

### Enable Debug Logging
```python
# In app.py or any module
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('debug.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)
logger.debug("This is a debug message")
```

### Test Individual Modules
```bash
# Test ERA5 API
python -m src.data_sources.era5_api

# Test GeoJSON handler
python -m src.processing.geojson_handler

# Test map generator
python -m src.visualization.map_generator
```

### Validate Data Files
```python
# Quick validation script
import xarray as xr
import json

# Check NetCDF
ds = xr.open_dataset("data/raw/test.nc")
print(ds.info())

# Check GeoJSON
with open("data/geojson/malaysia_states.geojson") as f:
    geojson = json.load(f)
    print(f"Features: {len(geojson['features'])}")
```

---

## 📞 ESCALATION PATH

### Level 1: Self-Debug
- Check this guide
- Read error messages carefully
- Test with minimal example

### Level 2: Agent Review
- Builder → Reviewer
- Post issue in `agent_comms/builder_output.md`
- Tag in `TASK_BOARD.md`

### Level 3: Lead Decision
- Complex architectural issues
- Multiple failed attempts
- Write to `agent_comms/lead_directives.md`
- Wait for Tuan Rosmainy's guidance

### Level 4: External Help
- **ERA5 forum:** https://forum.ecmwf.int/
- **Stack Overflow:** Tag [python] [era5] [cdsapi]
- **GitHub issues:** For library bugs

---

## 🔍 QUICK DIAGNOSTICS

Run this checklist when stuck:

```bash
# 1. Python version
python --version  # Should be 3.11+

# 2. Virtual environment
echo $VIRTUAL_ENV  # Should show venv path

# 3. Dependencies installed
pip list | grep -E "cdsapi|xarray|folium"

# 4. File structure
ls -R src/  # All modules present?

# 5. Config file
cat src/config.py  # API key present?

# 6. Data files
ls data/raw/  # NetCDF files present?
ls data/geojson/  # malaysia_states.geojson present?

# 7. Permissions
ls -la agent_comms/  # All files writable?

# 8. Git status
git status  # Clean working directory?
```

---

## 📚 USEFUL RESOURCES

### Official Docs:
- **ERA5 Documentation:** https://confluence.ecmwf.int/display/CKB/ERA5
- **CDS API Guide:** https://cds.climate.copernicus.eu/api-how-to
- **Folium Docs:** https://python-visualization.github.io/folium/
- **Xarray Tutorial:** https://xarray.pydata.org/en/stable/

### Community:
- **ECMWF Forum:** https://forum.ecmwf.int/
- **Python Weather Discord:** (invite link)
- **Stack Overflow:** Tag [era5] + [python]

---

Last Updated: 13 Mac 2026
Version: 1.0 (Extracted from SKILLS.md §3-6)