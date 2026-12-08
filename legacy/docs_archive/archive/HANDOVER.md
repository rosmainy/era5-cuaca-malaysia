---
title: HANDOVER DOCUMENT
type: reference
status: archived
tags: [docs, handover, archive]
created: 2026-03-12
updated: 2026-03-27
---

# ?? HANDOVER DOCUMENT — ERA5 Cuaca Malaysia (FalakTech Weather)

> Tarikh Kemaskini: 12 March 2026
> Dikemaskini oleh: Claude Code (Pekerja 2)
> Projek: ERA5 Cuaca Malaysia / FalakTech Weather
> User: Rosmainy al Falaki (Tuan Rosmainy)

---

## 1. RINGKASAN PROJEK

Projek ini bertujuan membina **dashboard cuaca Malaysia** setanding MET Malaysia / Windy.com.
Fokus utama: **radar hujan hyperlocal**, ramalan per jam, multi-model ensemble, 72 jam ke depan.

| Item | Detail |
|------|--------|
| Nama | ERA5 Cuaca Malaysia / FalakTech Weather |
| Lokasi | C:\Users\rosma\era5-cuaca-malaysia |
| GitHub | https://github.com/rosmainy/era5-cuaca-malaysia |
| Branch | main |
| Python | 3.11 (venv: era5-cuaca-malaysia) |
| IDE | PyCharm + Junie + Claude Code + PowerShell |
| Fokus | Ampang, Selangor (3.15°N, 101.76°E) |

---

## 2. SEJARAH PERUBAHAN

### 12 March 2026 — MAJOR UPDATE
- ? Buat CLAUDE.md (Anthropic standard — auto-baca oleh Claude Code)
- ? Update CONTEXT_FOR_NEW_CHAT.md (diperkemas)
- ? Fix nama projek PyCharm: era5-gempa-malaysia ? era5-cuaca-malaysia
- ? Fix .idea/modules.xml dan .iml file
- ? Fix Python interpreter: era5-gempa-malaysia ? era5-cuaca-malaysia
- ? Buat GitHub repo baru: rosmainy/era5-cuaca-malaysia
- ? Push 91 objects (3.56 MiB) ke GitHub
- ? Rancang FalakTech Weather Dashboard (3 Fasa)
- ? Buat folder structure baru (src/data_sources, processing, visualization, utils, tests)
- ? Install packages: openmeteo-requests, streamlit, streamlit-folium, folium, plotly, metpy, windrose, xarray, netCDF4
- ? Buat Malaysia states GeoJSON (16 negeri + WP)
- ? Buat WORKFLOW_WEATHER.md (pelan kerja detail)

### 11 March 2026
- ? Setup 3-terminal workflow (Junie + Claude Code + PowerShell)
- ? Buat proxy_v3.py dengan tool use support
- ? Buat README.md (353 baris)
- ? Buat SKILLS.md v2.0
- ? Buat CONTEXT_FOR_NEW_CHAT.md

### Sebelum March 2026
- Data download scripts (ERA5, GFS, rainfall)
- Visualization scripts (maps, charts)
- src/config.py configuration
- ERA5 climatology 46 tahun (1979-2025)

---

## 3. STRUKTUR PROJEK TERKINIera5-cuaca-malaysia/
+-- CLAUDE.md # ? Claude Code auto-baca
+-- SKILLS.md # ? Panduan workflow v2.0
+-- HANDOVER.md # ? Fail ini
+-- CONTEXT_FOR_NEW_CHAT.md # ? Konteks untuk chat baru
+-- WORKFLOW_WEATHER.md # ? Pelan kerja dashboard
+-- README.md # ? 353 baris
+-- requirements.txt # ? Dependencies
¦
+-- app.py # ?? BELUM IMPLEMENT
+-- proxy_v3.py # ? OpenRouter proxy (JANGAN PADAM)
+-- proxy.py # Backup proxy lama
¦
+-- src/
¦ +-- init.py # ? Baru
¦ +-- config.py # ? Config utama
¦ +-- data_sources/ # ? Baru
¦ ¦ +-- init.py
¦ ¦ +-- openmeteo.py # ? PERLU CODING
¦ ¦ +-- rainviewer.py # ? PERLU CODING
¦ ¦ +-- met_malaysia.py # ? Fasa 2
¦ +-- processing/ # ? Baru
¦ ¦ +-- init.py
¦ ¦ +-- grid_malaysia.py # ? PERLU CODING
¦ ¦ +-- state_mapper.py # ? PERLU CODING
¦ ¦ +-- ensemble.py # ? PERLU CODING
¦ +-- visualization/ # ? Baru
¦ ¦ +-- init.py
¦ ¦ +-- rainfall_map.py # ? PERLU CODING
¦ ¦ +-- timeline.py # ? PERLU CODING
¦ ¦ +-- state_cards.py # ? PERLU CODING
¦ +-- utils/ # ? Baru
¦ +-- init.py
¦ +-- constants.py # ? PERLU CODING
¦
+-- scripts/
¦ +-- deploy/logger.py
¦ +-- forecast/
¦ ¦ +-- download_gfs.py
¦ ¦ +-- download_gfs_openmeteo.py
¦ ¦ +-- hybrid_model.py
¦ +-- validation/test_data_access.py
¦ +-- visualization/
¦ +-- create_rainfall_map.py
¦ +-- create_satellite_map.py
¦ +-- create_satellite_simple.py
¦ +-- create_weather_maps.py
¦ +-- create_weather_maps_v2.py
¦
+-- data/
¦ +-- geojson/
¦ ¦ +-- malaysia_states.geojson # ? 16 negeri + WP
¦ +-- logs/
¦
+-- tests/ # ? Baru
¦ +-- init.py
¦
+-- agency/
+-- figures/
+-- models/
+-- notebooks/
+-- output/
+-- reports/
+-- master_data/ # Symlink ? D:\era5_data\master_data
¦
+-- .claude/settings.json # Claude Code config
+-- .streamlit/config.toml # Streamlit theme
+-- .junie/ # Junie config
+-- .venv/ # Python 3.11 virtual env

text


---

## 4. PELAN FASA — FALAKTECH WEATHER DASHBOARD

### FASA 1 — MVP "Radar Hujan Malaysia" (Sedang Berjalan)
| # | Task | Status |
|---|------|--------|
| 1 | Folder structure + __init__.py | ? Siap |
| 2 | Install dependencies | ? Siap |
| 3 | Malaysia GeoJSON | ? Siap |
| 4 | src/utils/constants.py | ? Belum |
| 5 | src/data_sources/openmeteo.py | ? Belum |
| 6 | src/data_sources/rainviewer.py | ? Belum |
| 7 | src/processing/state_mapper.py | ? Belum |
| 8 | src/processing/ensemble.py | ? Belum |
| 9 | src/visualization/rainfall_map.py | ? Belum |
| 10 | src/visualization/state_cards.py | ? Belum |
| 11 | app.py (Streamlit dashboard) | ? Belum |
| 12 | Tests | ? Belum |

### FASA 2 — Enhanced (Rancangan)
- Animated precipitation radar
- Wind visualization
- Amaran auto hujan lebat > 50mm
- ERA5 climatology comparison
- Auto-update setiap 6 jam
- Scrape MET Malaysia (crawl4ai)

### FASA 3 — Windy-like (Rancangan)
- WebGL animated wind particles
- Multi-layer toggle
- Satellite overlay
- MJO integration
- Deploy ke domain FalakTech

---

## 5. SUMBER DATA

| # | Sumber | Guna | Kos |
|---|--------|------|-----|
| 1 | Open-Meteo Multi-Model | Forecast 72 jam (GFS, ICON, ECMWF, JMA, GEM) | PERCUMA |
| 2 | RainViewer API | Radar hujan real-time | PERCUMA |
| 3 | Open-Meteo ERA5 Archive | Climatology 46 tahun | PERCUMA |
| 4 | MET Malaysia | Data rasmi (Fasa 2) | Scrape |
| 5 | NASA GPM IMERG | Satelit hujan (Fasa 2) | PERCUMA |

---

## 6. TECH STACK

| Layer | Teknologi |
|-------|-----------|
| Frontend | Streamlit |
| Peta | Folium + streamlit-folium |
| Data | openmeteo-requests, requests-cache |
| Meteorologi | MetPy, windrose |
| Data Processing | xarray, netCDF4, pandas, numpy, scipy |
| Visualization | plotly, matplotlib |
| Scraping (Fasa 2) | crawl4ai |
| Animation (Fasa 3) | leaflet-velocity |

---

## 7. SETUP 3-TERMINAL

| Terminal | Peranan | Tool |
|----------|---------|------|
| ?? Junie | Pekerja 1 — coding, debug | PyCharm native |
| ?? Claude Code | Pekerja 2 + Penasihat — full power | proxy_v3.py ? OpenRouter |
| ?? PowerShell | Pelaksana — run, test, git | Native terminal |

### SOP Harian:
1. PowerShell: `Start-ClaudeProxy` (jangan tutup)
2. PowerShell baru: `claude` (Claude Code)
3. Junie: Terus guna dalam PyCharm
4. PowerShell: Run scripts, git

---

## 8. PACKAGES INSTALLED (12 March 2026)
openmeteo-requests==1.7.5
requests-cache==1.3.1
retry-requests==2.0.0
streamlit==1.55.0
streamlit-folium==0.26.2
folium==0.20.0
plotly==6.5.2
metpy==1.7.1
windrose==1.9.2
xarray==2026.2.0
netCDF4==1.7.4
pandas==2.3.3
numpy==1.26.4
scipy==1.15.3
matplotlib==3.10.8
pyproj==3.7.2
pint==0.25.2

text


---

## 9. GIT INFO

| Item | Detail |
|------|--------|
| Remote | https://github.com/rosmainy/era5-cuaca-malaysia.git |
| Branch | main |
| Last Push | 12 March 2026 — 91 objects, 3.56 MiB |

---

## 10. FAIL PENTING — JANGAN PADAM

| Fail | Kenapa |
|------|--------|
| proxy_v3.py | Claude Code bergantung pada ini |
| .claude/settings.json | Config Claude Code |
| CLAUDE.md | Auto-baca oleh Claude Code |
| src/config.py | Config utama projek |
| data/geojson/malaysia_states.geojson | Sempadan negeri |

---

## 11. NEXT SESSION — SAMBUNG DARI SINI

Tugas seterusnya (ikut urutan):
1. Buat `src/utils/constants.py` — koordinat negeri, threshold hujan, warna
2. Buat `src/data_sources/openmeteo.py` — fetch multi-model forecast
3. Buat `src/data_sources/rainviewer.py` — radar real-time
4. Buat `src/processing/state_mapper.py` — map data ke negeri
5. Buat `src/processing/ensemble.py` — multi-model confidence
6. Buat `src/visualization/rainfall_map.py` — peta Folium
7. Buat `src/visualization/state_cards.py` — info negeri
8. Buat `app.py` — Streamlit entry point
9. Testing + git push

Rujuk WORKFLOW_WEATHER.md untuk spesifikasi penuh setiap fail.

---

> Dokumen ini: HANDOVER.md
> Projek: ERA5 Cuaca Malaysia / FalakTech Weather
> User: Rosmainy al Falaki | FalakTech
> Kemaskini: 12 March 2026
