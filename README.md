# 🌧️ ERA5 Cuaca Malaysia

![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)

ERA5 Cuaca Malaysia (FalakTech Weather) is a specialized tool for downloading, processing, and visualizing precipitation data for Malaysia using ERA5 climate reanalysis data from the Copernicus Climate Data Store (CDS). It provides a complete pipeline from raw data acquisition to interactive and static map generation, specifically tailored for the Malaysian geographic context.

### 🚀 Features

The following features have been implemented as part of the Phase 1 MVP:

- **Automated Data Acquisition**: Integrated with Copernicus CDS API to download hourly precipitation data.
- **Geospatial Processing**: Built-in support for Malaysia's bounding box and state boundaries.
- **State-by-State Analysis**: Aggregates precipitation data for all 16 Malaysian states and federal territories.
- **Radar Intensity Classification**: Converts raw precipitation values (mm/hr) into human-readable categories (No Rain, Light, Moderate, Heavy, Very Heavy).
- **Interactive Map Generation**: Creates web-based (HTML) maps using Folium for detailed exploration.
- **Static Map Export**: Generates PNG images for easy sharing and reporting.
- **Multi-State Filtering**: Ability to process and visualize specific states via CLI flags.
- **Comprehensive Logging**: Detailed execution logs for monitoring and debugging.
- **Automated Testing Suite**: Robust test coverage for all core components.

### 📦 Installation

#### 1. Clone the Repository
```bash
git clone https://github.com/rosmainyalfalaki/era5-cuaca-malaysia.git
cd era5-cuaca-malaysia
```

#### 2. Create and Activate Virtual Environment
**Windows:**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**WSL / Linux:**
```bash
python -m venv .venv-wsl
source .venv-wsl/bin/activate
```

#### 3. Install Dependencies
```bash
python -m pip install -r requirements.txt
```

#### 4. Configure CDS API
The project requires a Copernicus Climate Data Store (CDS) API key.
1. Create an account at [CDS Portal](https://cds.climate.copernicus.eu).
2. Copy your API key and create a `.cdsapirc` file in your home directory:
   - **Windows:** `C:\Users\<Username>\.cdsapirc`
   - **WSL/Linux:** `~/.cdsapirc`

Example `.cdsapirc` content:
```text
url: https://cds.climate.copernicus.eu/api/v2
key: YOUR_UID:YOUR_API_KEY
```

### 🛠️ Usage

#### Basic Command
Download and process data for a specific date:
```bash
python app.py --date 2024-01-15
```

#### Advanced Options
Generate only PNG format for specific states:
```bash
python app.py --date 2024-01-15 --format png --states "Selangor" "Johor" "W.P. Kuala Lumpur"
```

#### CLI Flags
- `--date YYYY-MM-DD`: (Required) Target date for data download.
- `--output-dir PATH`: Directory for generated files (default: `output/`).
- `--format {html,png,both}`: Output format (default: `both`).
- `--states [STATE1 STATE2 ...]`: Filter specific states (default: all states).
- `--verbose`: Enable DEBUG logging.

**Supported States & Territories:**
- Johor, Kedah, Kelantan, Melaka, Negeri Sembilan, Pahang, Pulau Pinang, Perak, Perlis, Sabah, Sarawak, Selangor, Terengganu.
- Federal Territories: W.P. Kuala Lumpur, W.P. Labuan, W.P. Putrajaya.

### 🏗️ Project Structure

```text
src/
├── config.py           # Centralized configuration & API keys
├── data_sources/
│   └── era5_api.py     # ERA5 CDS API client implementation
├── processing/
│   ├── geojson_handler.py  # Geographic boundary management
│   └── radar_processor.py  # Precipitation processing logic
├── utils/
│   ├── constants.py    # Global constants & geographic settings
│   ├── logger.py       # Centralized logging configuration
│   └── vault_reader.py # Obsidian vault integration utilities
└── visualization/
    ├── map_generator.py # Interactive Folium map generation
    └── static_exporter.py # Static Matplotlib/PNG export
```

### 🧪 Running Tests

Ensure your virtual environment is activated, then run:
```bash
python -m pytest tests/ -v
```

### 💻 Tech Stack

- **Core**: Python 3.11+
- **Data Acquisition**: [CDS API](https://github.com/ecmwf/cdsapi)
- **Data Analysis**: [xarray](https://xarray.pydata.org/), [NumPy](https://numpy.org/), [Pandas](https://pandas.pydata.org/)
- **Geospatial**: [Shapely](https://shapely.readthedocs.io/), [GeoJSON](https://geojson.org/)
- **Visualization**: [Folium](https://python-visualization.github.io/folium/), [Matplotlib](https://matplotlib.org/)

### 📄 License

This project is licensed under the [MIT License](LICENSE) - see the license file for details. (Placeholder)

---
Developed by **FalakTech** | Lead: Tuan Rosmainy al Falaki
