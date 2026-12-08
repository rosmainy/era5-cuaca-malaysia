# Migration notes: old root tree -> active `src/cuaca`

This is the mapping used by the weather-app restructure. The old code is
preserved under `legacy/`; the active package is `src/cuaca/`.

## Root entry points

| Old path | New path | Notes |
|---|---|---|
| `app.py` (root) | `src/cuaca/cli.py` | Root `app.py` is a shim to `src.cuaca.cli:main` |
| `weather_now.py` (root) | `src/cuaca/current.py` | Root `weather_now.py` is a shim to `src.cuaca.current:main` |
| `met_forecast.py` (root) | `src/cuaca/forecast.py` | New entry point for MET forecast |
| `app_cli_old.py` | `legacy/root_files/app_cli_old.py` | Frozen old CLI |
| `weather_now_old.py` | `legacy/root_files/weather_now_old.py` | Frozen old current script |
| `streamlit_app.py` | `legacy/root_files/streamlit_app.py` | Frozen, not active |
| `env-backup-2026-03-28.zip` | `legacy/root_files/` | Frozen backup |

## Source modules

| Old path | New path | Change |
|---|---|---|
| `src/config.py` | `src/cuaca/config.py` | Relative imports; added `logger` |
| `src/constants.py` | `src/cuaca/constants.py` | Moved; same constants |
| `src/utils/logger.py` | `src/cuaca/log.py` | Renamed; safe rotation |
| `src/utils/proxy_manager.py` | `src/cuaca/proxy.py` | Renamed |
| `src/data_sources/era5_api.py` | `src/cuaca/data_sources/era5.py` | Relative imports |
| `src/data_sources/open_meteo.py` | `src/cuaca/data_sources/open_meteo.py` | Renamed |
| `src/data_sources/met_malaysia.py` (new) | `src/cuaca/data_sources/met_malaysia.py` | New |
| `src/processing/geojson_handler.py` | `src/cuaca/processing/geojson.py` | Renamed |
| `src/processing/radar_processor.py` | `src/cuaca/processing/precipitation.py` | Renamed; `valid_time` sum fix |
| `src/visualization/map_generator.py` | `src/cuaca/visualization/folium_map.py` | Renamed |
| `src/visualization/static_exporter.py` | `src/cuaca/visualization/static_map.py` | Renamed |

## Tests

| Old test | New test |
|---|---|
| `tests/test_app.py` | `tests/test_cli.py` |
| `tests/test_era5_api.py` | `tests/test_era5.py` |
| `tests/test_open_meteo.py` | `tests/test_open_meteo.py` |
| `tests/test_precipitation.py` | `tests/test_precipitation.py` |
| `tests/test_geojson.py` | `tests/test_geojson.py` |
| `tests/test_folium_map.py` | `tests/test_folium_map.py` |
| `tests/test_static_map.py` | `tests/test_static_map.py` |
| `tests/test_met_malaysia.py` | `tests/test_met_malaysia.py` (new) |

Old tests that were moved or removed are in `legacy/tests/`. They are not part
of the active `95 passed` suite.

## Import changes

Inside `src/cuaca`, imports are relative:

```python
from .constants import ...
from .data_sources.era5 import ...
```

At the repo root, tests use the package path:

```python
from src.cuaca.cli import main
from src.cuaca.data_sources.met_malaysia import get_forecast
```

The old `from app import ...` / `from src.data_sources.era5_api import ...`
patterns were replaced in the active tests. Do not reintroduce them.

## Why `legacy/` instead of deleting

The old tree contains the AI OS/agent layer, documentation archives, raw data,
and old utilities. Deleting it immediately would remove recovery options and
make the migration hard to audit. `legacy/` is frozen: the active app never
imports it. It can be removed after the new tree is verified and pushed.

To restore an old file:

```powershell
git log --oneline -- path/to/old/file
git checkout <commit> -- path/to/old/file
```

To move it back:

```powershell
git mv legacy/src/file.py src/file.py
```

Then run the active tests and fix imports before relying on it.

## Verification checklist

- [ ] `python app.py --help`
- [ ] `python weather_now.py --help`
- [ ] `python met_forecast.py --help`
- [ ] `python app.py --date 2026-12-02 --format html`
- [ ] `python weather_now.py`
- [ ] `python met_forecast.py --location "Langkawi" --days 2`
- [ ] `python -m pytest tests -q` (95 passed)
- [ ] No `legacy` imports in `src/cuaca` or `tests`.