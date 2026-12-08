# Architecture

## Mental model

This project has three independent jobs. Each has its own source of truth and
its own output. Do not mix them:

| Job | Source | Command | Output |
|---|---|---|---|
| Historical precipitation map | ERA5 (Copernicus CDS) | `python app.py --date YYYY-MM-DD` | `output/radar_hujan_YYYYMMDD.html` / `.png` |
| Current conditions | Open-Meteo | `python weather_now.py` | `output/weather_now.html` / `.json` |
| Official 7-day forecast + warnings | MET Malaysia via `api.data.gov.my` | `python met_forecast.py` | `output/met_forecast.html` / `.json` |

The important distinction is **reanalysis vs forecast**. ERA5 is a
reanalysis: it reconstructs the past from observations and model output, and it
lags real time by several days. It is the right tool for "what happened on
2026-12-02", not "what will happen today". MET's forecast is produced from
current observations and its own models; data.gov.my exposes the official
daily 7-day text forecast. Open-Meteo is a forecast/current data provider for
current and hourly conditions.

## Package layout

```text
src/cuaca/
├── cli.py                  ERA5 pipeline entry and orchestration
├── current.py              Open-Meteo current conditions and HTML/JSON
├── forecast.py             MET forecast, warnings, payload, HTML/JSON
├── config.py               Credentials, paths, CDS/Open-Meteo settings
├── constants.py            Geographic bounds, state codes, color scales
├── log.py                  Logging setup
├── proxy.py                Optional proxy support for data downloads
├── data_sources/
│   ├── era5.py             CDS download and ERA5 netCDF handling
│   ├── open_meteo.py       Open-Meteo current/hourly client
│   └── met_malaysia.py     data.gov.my forecast/warning client + cache
├── processing/
│   ├── geojson.py          State boundary loading and geometry helpers
│   └── precipitation.py    ERA5 grid aggregation to state totals
└── visualization/
    ├── folium_map.py       Interactive HTML map
    └── static_map.py       Matplotlib/PNG export
```

Legacy code that was moved out of the active tree lives under `legacy/`. The
active package never imports from it.

## ERA5 flow

`app.py` is a thin shim to `src.cuaca.cli:main`.

1. Parse `--date`, `--format`, `--output-dir`, `--states`, `--verbose`.
2. `ERA5Downloader.download(date, output_dir)`:
   - Builds the CDS request for total precipitation (`tp`) over the Malaysia
     bounding box for the requested date.
   - Checks whether `data/raw/era5_precip_YYYYMMDD.nc` already exists. If it
     does, it skips the download and reuses the file.
   - Otherwise it downloads through `cdsapi` and writes a short-lived `.part`
     file before the final rename (implementation detail of the helper).
3. `GeoJSONHandler` loads `data/geojson/malaysia_states.geojson` and exposes
   state geometries. This is needed before the processor so grid points can be
   intersected with boundaries.
4. `RadarProcessor(geo_handler)`:
   - `load_era5_data()` opens the netCDF with xarray.
   - `aggregate_by_state()` reduces the grid to one value per state. For
     total precipitation, time is summed; for other variables the default is a
     mean. The code now recognizes the `valid_time` dimension as well as
     `time`, which is the dimension name in the current CDS export.
   - Results are a dictionary keyed by state code with aggregated
     precipitation values.
5. `MapGenerator` creates either a Folium HTML map, a Matplotlib PNG, or both.
6. A small log line reports the number of states processed and skipped sea
   points.

State counts are not necessarily 16 on every date: a grid may contain no
valid land points for a state (for example a very coarse grid or a date with
missing data), so the processor skips those states and logs it.

## Current conditions flow

`weather_now.py` shims to `src.cuaca.current:main`.

1. `current.py` defines six cities and their coordinates.
2. `fetch_current()` calls Open-Meteo for current weather and recent hourly
   precipitation.
3. `describe_weather()` maps WMO weather codes to Malay descriptions.
4. The CLI writes `output/weather_now.json` and `output/weather_now.html`.
5. If the HTTP request fails, the CLI reports a clear error and exits non-zero
   rather than writing a misleading "unknown" page.

## MET forecast flow

`met_forecast.py` shims to `src.cuaca.forecast:main`.

1. Resolve the location:
   - `--location-id` uses a known `location_id` directly.
   - Otherwise `find_location()` searches with
     `contains=<name>@location__location_name` and returns the first match.
   - Exact single-location requests use
     `filter={location_id}@location__location_id`.
2. `ForecastCache` serializes successful responses under
   `cache/met_forecast/<sha256(full url)>.json`.
   - Forecast TTL: 6 hours.
   - Warning TTL: 15 minutes.
   - Minimum spacing between calls: 15 seconds (the public limit is 4 requests
     per minute).
   - On HTTP 429, if a cached response exists, it serves the stale response and
     sets `stale=True` instead of raising.
3. `get_forecast()` requests `limit=days` and sorts the returned daily records
   ascending by date.
4. `get_warnings()` fetches the current warning list; `WarningRecord.from_api`
   decodes the Malay text and handles missing `valid_to`.
5. `build_payload()` assembles source, license, generated-at, location,
   forecast, warnings, and stale flags.
6. `render_html()` and `write_json()` write the two output files. The HTML is
   escaped for user/API text.

If the forecast endpoint fails and there is no cache, the CLI exits with a
clear error and does not create a page that looks current.

## Cache and failure policy

- **Cache keys are hashes of the full URL**, so query parameters and trailing
  slashes cannot collide. The hash is safe for Windows filenames.
- **Stale on 429**: the public API is rate limited; the cache is more useful
  than an error when a forecast is only minutes old.
- **No cache on 403**: a permission/account problem is not something stale
  data can fix.
- **No per-user realtime calls**: the app is local and low-traffic. It caches
  and refreshes; it does not call MET for every click.
- **No silent fallback to a different source**: if MET fails, the MET page
  says MET failed. Open-Meteo is not substituted for an official forecast.

## Testing

`tests/` contains the active suite. The legacy tests live under
`legacy/tests/` and are not part of the active count.

The suite covers:
- CLI argument parsing and pipeline wiring;
- ERA5 downloader/client and processor helpers;
- Open-Meteo request mapping and current-state formatting;
- MET location lookup, exact filtering, sorting, caching, 429 stale fallback,
  warning parsing, and HTML escaping;
- GeoJSON and precipitation aggregation;
- Folium and static map generation.

Run:

```powershell
python -m pytest tests -q
```

## Non-goals

- Running AIFS, OpenIFS, or WRF locally for this app. They are global or HPC
  models; they are not a substitute for the official MET daily forecast.
- Producing an hourly MET grid. data.gov.my's official endpoint is a daily
  general forecast; hourly grids come from Open-Meteo or a model API.
- Deployment. The current plan is local-first; sharing is a later phase.