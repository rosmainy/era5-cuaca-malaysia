# 🌧️ FalakTech Cuaca Malaysia

Peta rekod ERA5, cuaca semasa, dan ramalan rasmi MET Malaysia untuk Malaysia.

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)

## Apa yang boleh anda buat

| Perintah | Apa yang dijana |
|---|---|
| `python app.py --date YYYY-MM-DD` | Peta hujan interaktif (Folium/HTML) dan PNG berdasarkan ERA5 |
| `python weather_now.py` | Halaman cuaca semasa untuk 6 kota (Open-Meteo) |
| `python met_forecast.py` | Ramalan 7 hari + amaran MET Malaysia (data.gov.my) |

Contoh:

```powershell
# Peta rekod ERA5 (data lengkap terakhir: 2 Dis 2026)
python app.py --date 2026-12-02 --format both

# Cuaca semasa
python weather_now.py

# Ramalan 7 hari untuk Langkawi, tanpa amaran
python met_forecast.py --location "Langkawi" --days 7 --no-warnings
```

## Keperluan

- Python 3.11+
- Untuk ERA5: akaun [Copernicus CDS](https://cds.climate.copernicus.eu) dan `.cdsapirc`
  (`url: https://cds.climate.copernicus.eu/api` dan `key: <token-akses-peribadi>`) di
  `C:\Users\<Anda>\.cdsapirc` atau `~/.cdsapirc`.
- Tiada kunci untuk Open-Meteo dan data.gov.my.

### Persediaan (Windows)

```powershell
git clone https://github.com/rosmainy/era5-cuaca-malaysia.git
cd era5-cuaca-malaysia
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Persediaan (Linux/macOS/WSL)

```bash
git clone https://github.com/rosmainy/era5-cuaca-malaysia.git
cd era5-cuaca-malaysia
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Output

Semua command menulis ke `output/` (tertutup dalam `.gitignore`):

- `output/radar_hujan_YYYYMMDD.html` dan `.png` — peta ERA5.
- `output/weather_now.html` dan `.json` — cuaca semasa.
- `output/met_forecast.html` dan `.json` — ramalan MET Malaysia.

## Sumber data

| Sumber | Kegunaan | Kesan masa | Lesen |
|---|---|---|---|
| **ERA5** (Copernicus CDS) | Peta hujan mengikut negeri | Reanalysis; data lengkap biasanya ~5 hari lewat | Copernicus TERRA |
| **Open-Meteo** | Cuaca semasa/hourly 6 kota | Near-real-time | Percuma, non-komersial; data CC BY 4.0 |
| **MET Malaysia via data.gov.my** | Ramalan 7 hari + amaran | Harian/terbit bila perlu | CC BY 4.0 |
| **MET API V2.1** (pilihan) | Observation, radar, satellite, nowcast | Real-time | Perlu token; semak terma |

**Penting:** ERA5 ialah *reanalysis*, bukan ramalan. Ia tidak boleh dipakai untuk
hari ini; ia merekonstruksi masa lepas. Untuk "hari ini", guna
`weather_now.py` (cuaca semasa) atau `met_forecast.py` (ramalan rasmi).
Open-Meteo untuk Malaysia menggunakan model global (~9 km untuk IFS HRES);
tiada model 1–2 km setempat.

## Struktur projek

```text
app.py                     # Entri ERA5 map (kompatibel)
weather_now.py             # Entri cuaca semasa
met_forecast.py            # Entri ramalan MET
src/cuaca/
├── cli.py                 # Pipeline ERA5
├── current.py             # Cuaca semasa
├── forecast.py            # Ramalan MET + HTML/JSON
├── config.py
├── constants.py
├── log.py
├── proxy.py
├── data_sources/
│   ├── era5.py
│   ├── open_meteo.py
│   └── met_malaysia.py
├── processing/
│   ├── geojson.py
│   └── precipitation.py
└── visualization/
    ├── folium_map.py
    └── static_map.py
tests/                     # Ujian aktif (95)
docs/                      # Arsitektur, data sources, operations, migration
legacy/                    # Kod AI OS/uskubawa lama; tidak dipakai oleh app
data/geojson/              # Dinding negeri Malaysia
data/raw/                  # NetCDF ERA5 (file .nc tidak dipigvain)
output/                    # Output (tidak dipigvain)
```

`legacy/` disimpan untuk sejarah dan boleh dipulihkan; ia **tidak** diimport
oleh kod aktif. Jika mahu padam sepenuhnya, buang folder itu selepas
memastikan repo versi di GitHub memadai.

## Ujian

```powershell
python -m pytest tests -q
```

Kondisi semasa: **95 passed**.

## Penyelesaian masalah

- **ERA5 gagal / tiada data untuk hari ini**: CDS mempunyai kelewatan.
  Gunakan tarikh yang datanya lengkap (contoh: 2026-12-02). Semak
  `docs/OPERATIONS.md`.
- **MET 429**: API had 4 req/min. Kod ini berehat 15 saat antara pemanggilan
  dan memakai cache. Tolak cache dengan `--refresh` hanya jika perlu.
- **301/404**: pastikan URL ada trailing slash; kod ini sudah betulkan.
- **`ModuleNotFoundError: src...`**: jalankan dari root repo dan gunakan
  `.venv\Scripts\python.exe`.

## Atribusi

- Ramalan dan amaran: **Jabatan Meteorologi Malaysia (MET Malaysia)** melalui
  [data.gov.my](https://developer.data.gov.my/realtime-api/weather), licence
  CC BY 4.0.
- Cuaca semasa: **Open-Meteo** (data CC BY 4.0).
- Rekod: **ERA5** via Copernicus Climate Data Store.

---

Dibangunkan oleh **FalakTech** | Lead: Tuan Rosmainy al Falaki.