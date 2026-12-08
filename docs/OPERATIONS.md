# Operations guide

This is the local-first operating manual. There is no deployment in the current
plan; the user asked to build and verify locally first.

## Prerequisites

- Windows 11 with Python 3.11+ (the project uses a `.venv`).
- Git for the repo.
- A Copernicus CDS account for ERA5 downloads (`.cdsapirc` or
  `CDS_API_KEY` environment variable).
- No key for Open-Meteo or data.gov.my.

## Install

```powershell
cd C:\Users\rosma\github\era5-cuaca-malaysia
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If the virtual environment is already present, `pip install -r requirements.txt`
is still safe and should be run after pulling changes.

## Run the three tools

### ERA5 map

```powershell
python app.py --date 2026-12-02 --format both
```

- `--date` is required.
- `--format` is `html`, `png`, or `both` (default: `both`).
- `--states "Selangor" "Johor"` limits processing to named states.
- `--output-dir output` is the default.
- The app reuses `data/raw/era5_precip_YYYYMMDD.nc` when present.

The latest complete ERA5 day available to the app is `2026-12-02`. CDS has
partial data through `2026-12-03 08:00` only, so a request for the current day
may fail or produce an incomplete map. When CDS extends further, rerun for the
new date.

### Current conditions

```powershell
python weather_now.py
```

This writes `output/weather_now.html` and `output/weather_now.json` for six
cities. It uses Open-Meteo; no key is needed. It is a local, non-commercial
use case.

### MET forecast

```powershell
python met_forecast.py --location "Kuala Lumpur" --days 7
```

Options:

- `--location "Name"`: resolve a location by name (first match).
- `--location-id Ds001`: use an exact MET location ID.
- `--days 1..7`: number of daily forecast records.
- `--no-warnings`: omit the warning section.
- `--refresh`: ignore the cache and refetch.
- `--output-dir output`: where to write HTML/JSON.

The command writes `output/met_forecast.html` and `.json`. It prints the
location ID, each day, and the warning count.

## Outputs

| File | Purpose |
|---|---|
| `output/radar_hujan_YYYYMMDD.html` | Interactive Folium map |
| `output/radar_hujan_YYYYMMDD.png` | Static map (if `--format png/both`) |
| `output/weather_now.html` / `.json` | Current conditions |
| `output/met_forecast.html` / `.json` | MET 7-day forecast + warnings |

`output/` is ignored by Git. It is a working directory, not part of the repo.

## Cache and rate limits

MET's public endpoint allows 4 requests per minute. The client enforces 15
seconds between calls and caches:

- Forecast: 6 hours.
- Warnings: 15 minutes.

Cache files live under `cache/met_forecast/` and are ignored by Git. To force a
fresh fetch:

```powershell
python met_forecast.py --location "Kuala Lumpur" --days 7 --refresh
```

If MET returns HTTP 429 and a cached forecast exists, the client serves the
cached forecast and marks it stale in the page. If there is no cache, it fails
with a clear message. Do not add a retry loop that hammers the API.

## Logs

- App log: `logs/era5_cuaca.log` (created on first ERA5 run).
- Terminal output includes the stage, date, state count, and output path.
- The log is rotated safely on Windows; if a locked file causes an issue, stop
  any other process holding the log and rerun.

## Tests

```powershell
python -m pytest tests -q
```

Expected: `95 passed`. The suite is offline and does not require a CDS account
or network access.

## Troubleshooting

| Symptom | Cause / fix |
|---|---|
| `No data for ...` / empty map | Date is beyond CDS coverage, or the netCDF has no valid land points. Use a complete date such as `2026-12-02`. |
| CDS 401 / 403 | `.cdsapirc` missing, key invalid, or account not authorized for the dataset. |
| CDS 400 / 404 | Request parameters or dataset version; check the error text and the date. |
| MET 429 | Too many calls. Wait 15+ seconds; the client already spaces calls. Use cache/refresh sparingly. |
| MET 403 | Token/permission problem (only relevant for V2.1); data.gov.my is keyless. |
| `ModuleNotFoundError: src...` | Run from the repo root with `.venv\Scripts\python.exe`, not from another directory. |
| Log rotation error on Windows | Another process may hold the log; close it and rerun. The client uses a safe rotate handler. |
| Map shows only some states | The grid has no valid land points for the others; the log lists skipped sea points and processed states. |

## What not to do yet

- Do not deploy to Vercel: the app is a CLI/data pipeline, not a long-running
  web entrypoint.
- Do not deploy to Cloudflare Pages: the user chose local-first; the site can
  link to a static gallery only after local verification and a separate data
  refresh design.
- Do not add per-user MET calls for radar/nowcast; that needs MET API V2.1,
  a token, and a caching design.
- Do not treat ERA5 as a forecast.