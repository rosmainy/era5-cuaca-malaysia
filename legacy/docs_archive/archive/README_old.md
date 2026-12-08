---
title: ERA5-GEMPA: Malaysia Weather Analysis & Forecasting System
type: reference
status: archived
tags: [docs, readme, era5-gempa, archive]
created: 2026-03-01
updated: 2026-03-27
---

# 🌧️ ERA5-GEMPA: Malaysia Weather Analysis & Forecasting System

**Advanced weather data processing, visualization, and forecasting for Malaysia using ERA5 reanalysis data and GFS forecasts**

---

## 📋 Overview

ERA5-GEMPA is a comprehensive weather analysis and forecasting system focused on Malaysia, particularly the Ampang region. The project integrates historical ERA5 reanalysis data (1979-2025) with real-time GFS forecasts to provide accurate weather predictions and visualizations.

### Key Features

- 🔬 **46-year climatology** (1979-2025) for robust statistical analysis
- ⏰ **Real-time forecasting** using GFS (Global Forecast System) data
- 🗺️ **Interactive visualizations** including rainfall maps and satellite overlays
- 📊 **Hybrid forecasting model** combining multiple data sources
- 🌐 **Multi-API integration**: Open-Meteo, NOAA GFS, MET Malaysia
- 🎯 **Location-specific**: Focus on Ampang, Selangor with extensible architecture
- ⚡ **Automated deployment** with validation and logging

---

## 🏗️ Project Structure

```
era5-cuaca-malaysia/
├── src/
│   └── config.py              # Central configuration and path management
├── scripts/
│   ├── forecast/              # GFS download and hybrid forecasting
│   │   ├── download_gfs.py
│   │   ├── download_gfs_openmeteo.py
│   │   └── hybrid_model.py
│   ├── validation/            # Data access and accuracy testing
│   │   └── test_data_access.py
│   ├── visualization/         # Map and chart generation
│   │   ├── create_rainfall_map.py
│   │   ├── create_satellite_map.py
│   │   └── create_satellite_simple.py
│   └── deploy/                # Deployment utilities
│       └── logger.py
├── data/                      # Raw and processed datasets
│   ├── gfs/                   # Cached GFS forecasts
│   └── reference/             # Fallback data (if D: unavailable)
├── output/                    # Generated visualizations
│   ├── forecast/              # Forecast outputs
│   ├── validation/            # Validation results
│   └── malaysia_weather_satellite.html  # Interactive map
├── figures/                   # Static plots and charts
├── agency/                    # Simple demos and terminal outputs
├── models/                    # Trained models (if applicable)
├── notebooks/                 # Jupyter exploration notebooks
├── tests/                     # Unit and integration tests
├── reports/                   # Generated reports
├── *.py                       # Root-level utility scripts
├── requirements.txt           # Python dependencies
├── HANDOVER.md                # Complete project documentation
└── README.md                  # This file
```

---

## 🚀 Quick Start

### Prerequisites

- **Python 3.9+** with pip
- **External Storage**: `D:/ProjekFalak/` containing master datasets (or copy to `data/reference/`)
- **Internet Connection**: For downloading GFS forecasts and API access

### Installation

1. **Clone or download the repository**

```bash
cd era5-cuaca-malaysia
```

2. **Create and activate virtual environment**

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/macOS
source .venv/bin/activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

**Key packages**:
- `pandas`, `numpy`, `xarray` - Data processing
- `matplotlib`, `plotly` - Visualization
- `requests`, `ecmwf-datastore-client` - API integrations
- `netCDF4` - ERA5 NetCDF format support
- `tqdm` - Progress bars

### Data Setup

#### Option 1: Connect External Drive (Recommended)

The project expects master data on `D:/ProjekFalak/`:

- `data/historical_falak_weather.parquet` - 46-year climatology
- `data/era5_ampang_openmeteo_hourly_2020_2025.parquet` - Recent ERA5 data
- `data/weather_kotak_ajaib.sqlite` - API cache
- `Data_Mentah/IBTrACS/` - Typhoon database
- `Data_Mentah/Indeks_lklim/` - Climate indices (MJO, ONI)
- `Data_Mentah/ERA5/test_data_malaysia.nc` - Local ERA5 NetCDF

#### Option 2: Local Fallback

If `D:` drive is unavailable, copy essential data to:
```
data/reference/
```

The system will automatically detect and use the fallback.

### Validate Installation

Run configuration validation:

```bash
python -c "from src.config import validate_paths; validate_paths(verbose=True)"
```

Expected output:
```
🔍 VALIDATING DATA PATHS
✅ D: Drive
✅ Climatology (46yr)
✅ ERA5 Hourly (2020-25)
✅ API Cache
...
✅ ALL PATHS OK - Master data fully accessible!
```

---

## 📍 Location Configuration

**Default Location**: Ampang, Selangor, Malaysia

```python
LOCATION = {
    'name': 'Ampang, Selangor',
    'lat': 3.1500,
    'lon': 101.7600,
    'elevation': 50,  # meters
    'timezone': 'Asia/Kuala_Lumpur',
    'utc_offset': 8,
}
```

To modify for a different location, edit `src/config.py` line 86-94.

---

## 🎯 Usage Examples

### Generate Interactive Satellite Map

```bash
python scripts/visualization/create_satellite_simple.py
```

Output: `output/malaysia_weather_satellite.html`

Features:
- 🌍 15 Malaysian states with color-coded weather markers
- 🛰️ Toggle between 4 basemaps: Google Satellite, Hybrid, OSM, Terrain
- 📊 Click markers for detailed forecasts
- ⛰️ Rainfall-based status: Cerah (<5mm), Mendung (5-20mm), Hujan (>20mm)

### Download Latest GFS Forecast

```bash
python scripts/forecast/download_gfs.py
```

Caches GFS data to `data/gfs/` for offline processing.

### Run Validation Tests

```bash
python scripts/validation/test_data_access.py
```

Verifies all data sources are accessible and readable.

### Historical Analysis

```bash
python analyze_temperature.py      # Temperature trends
python analyze_weather.py          # Full weather analysis
python plot_timeseries.py          # Time series visualization
```

---

## 🔌 API Integrations

| API | Purpose | Endpoint |
|-----|---------|----------|
| **Open-Meteo Archive** | Historical ERA5 data | `https://archive-api.open-meteo.com/v1/archive` |
| **Open-Meteo** | Real-time weather | `https://api.open-meteo.com/v1` |
| **NOAA GFS** | Global forecasts | `https://nomads.ncep.noaa.gov/dods/gfs_0p25` |
| **MET Malaysia** | Malaysian weather services | `https://api.data.gov.my/weather` |
| **BOM MJO** | Madden-Julian Oscillation index | `https://www.bom.gov.au/climate/mjo/` |

---

## 📊 Data Sources

### Master Data (D:/ProjekFalak/)

1. **Climatology** (`historical_falak_weather.parquet`)
   - 46 years (1979-2025) of hourly ERA5 data
   - Variables: temperature, precipitation, wind, pressure

2. **Recent ERA5** (`era5_ampang_openmeteo_hourly_2020_2025.parquet`)
   - Hourly observations 2020-2025
   - Ampang-specific processed data

3. **IBTrACS** (`ibtracs.WP.list.v04r01.csv`)
   - Western Pacific typhoon tracks
   - For storm impact analysis

4. **Climate Indices**
   - `mjo_historical.csv` - Madden-Julian Oscillation
   - `oni_historical.csv` - El Niño Southern Oscillation

5. **Local ERA5 NetCDF** (`test_data_malaysia.nc`)
   - Raw ERA5 grids over Malaysia
   - Spatial analysis ready

### New Data (Auto-generated)

- **GFS Forecasts** (cached in `data/gfs/`)
- **Processed outputs** (in `output/forecast/` and `output/validation/`)

---

## 🧪 Testing & Validation

### Configuration Validation

```bash
# Check all data paths
python -c "from src.config import validate_paths; validate_paths()"
```

### Data Access Tests

```bash
python scripts/validation/test_data_access.py
```

### Quick Health Check

```bash
python app.py  # Currently minimal placeholder
```

---

## 🔧 Development

### Adding New Features

1. **New visualization?** → Add to `scripts/visualization/`
2. **New data source?** → Update `src/config.py` with path/API
3. **New forecast model?** → Add to `scripts/forecast/`

### Code Style

The project follows PEP 8 with minimal comments. Configuration is centralized in `src/config.py`.

---

## 📈 Project Status

**Current Version**: v1.0 (Initial Release)

**Recent Updates**:
- ✅ Satellite map visualization (10 Mar 2026)
- ✅ Complete deployment automation (11 Mar 2026)
- ✅ VoltAgent v0.1.1 integration (11 Mar 2026)
- ✅ Streamlit + Bayesian ERA5 integration (26 Dec 2025)

**Production Ready**: Yes 🎯

---

## 📁 Generated Outputs

- **Interactive Maps**: `output/malaysia_weather_satellite.html`
- **Static Figures**: `figures/` directory
- **Forecasts**: `output/forecast/`
- **Validation Reports**: `output/validation/`

---

## ⚠️ Known Limitations

1. **D: Drive Dependency**: Master data stored on external drive with fallback to `data/reference/`
2. **Single Location**: Default focus on Ampang; multi-location support requires configuration
3. **Manual Trigger**: No automated scheduler (see `loop` skill for cron-like tasks)
4. **No Streamlit UI**: Currently CLI/script-based; Streamlit integration planned

---

## 📚 Documentation

- **HANDOVER.md** - Comprehensive technical documentation
- **SKILLS.md** - Available Claude Code skills for this project
- **Inline comments** -集中在 `src/config.py`

---

## 🤝 Contributing

This is a specialized research/operational project. For modifications:

1. Update `src/config.py` for any path/configuration changes
2. Follow existing directory structure
3. Test with `validate_paths()` before committing

---

## 📧 Contact & Credits

**Project**: ERA5-GEMPA (Malaysia Weather Analysis)
**Maintainer**: FalakTech Team
**Data Sources**: ECMWF ERA5, NOAA GFS, MET Malaysia, Open-Meteo

---

## 📄 License

Internal project. See repository for licensing information.

---

**Last Updated**: March 11, 2026
**Status**: Production Ready ✅