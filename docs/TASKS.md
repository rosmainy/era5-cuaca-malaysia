# Task plan: weather app restructure

Status: branch `restructure/weather-app`, local active suite **95 passed**.
The plan is split so each phase is independently reviewable and reversible.

## Phase 0 — Baseline and guardrails (DONE)

Goal: a clean active tree with the old code preserved, not deleted.

- [x] Create branch `restructure/weather-app` and a snapshot commit.
- [x] Move the old AI OS/agent layer and old source modules to `legacy/`.
- [x] Move the OS scripts folder to the external archive (not the repo).
- [x] Create `src/cuaca/` with `config`, `constants`, `log`, `proxy`, `cli`,
      `current`, `forecast`, and the `data_sources`/`processing`/
      `visualization` packages.
- [x] Add backward-compatible root entry points:
      `app.py`, `weather_now.py`, `met_forecast.py`.
- [x] Fix imports after the move (`src.data_sources.*` -> `src.cuaca.*`,
      relative imports inside the package).
- [x] Fix the ERA5 `valid_time` aggregation so total precipitation is summed,
      not averaged.
- [x] Rename active tests and fix their imports.
- [x] Add `tests/test_met_malaysia.py` (7 tests: location lookup, exact
      filter, sorting, cache hit, 429 stale fallback, 403, warning parsing,
      HTML escaping).
- [x] Verify 95 tests pass.

Acceptance: `python -m pytest tests -q` is green; the three `--help` commands
work; no active import from `legacy/`.

## Phase 1 — MET 7-day forecast (DONE)

Goal: official daily forecast + warnings from `api.data.gov.my`, no key.

- [x] `src/cuaca/data_sources/met_malaysia.py`: location lookup, exact
      `filter=`, forecast/warning fetching.
- [x] `ForecastCache`: sha256 full-URL keys, 6 h forecast TTL, 15 min warning
      TTL, 15 s spacing, stale-on-429.
- [x] `src/cuaca/forecast.py`: CLI, payload, HTML/JSON, source/license labels,
      stale flags, HTML escaping.
- [x] `met_forecast.py` shim.
- [x] Tests for lookup/filter/sort/cache/429/403/warnings/escaping.
- [x] Live smoke test with a real forecast (Langkawi, 2 days, 3 warnings).
- [x] README, architecture, data-sources, operations, migration docs.

Acceptance: `python met_forecast.py --location "Langkawi" --days 2` writes
`output/met_forecast.html`/`.json`; the page shows the source, the daily
records, warnings, and the license.

## Phase 2 — Local verification and polish (DONE)

Goal: prove the repo works from a clean clone, not just from the current
workspace.

- [x] Reinstalled the venv from `requirements.txt` in a clean clone and ran
      the three commands.
- [x] Ran the full active suite from the clean clone.
- [x] Reviewed `README.md` and `docs/OPERATIONS.md` for stale commands or paths.
- [x] Confirmed the GitHub clone URL is `rosmainy/era5-cuaca-malaysia` (the old
      `rosmainyalfalaki` URL is broken).
- [x] Recorded the clean-clone results below.
- [ ] Add a short `docs/DEMO.md` only if a static demo is wanted later.
- [ ] Open a PR / merge (after user approval; do not deploy).

Acceptance: a fresh clone can install, run the smoke commands, and pass the
tests with the documented commands.

Verified (clean clone):

- Clone: `git clone --depth 1 --branch restructure/weather-app https://github.com/rosmainy/era5-cuaca-malaysia.git .clean-test`
- Fresh venv: `.venv-clean` + `pip install -r requirements.txt`
- Tests: **95 passed, 3 warnings** in 22.88s
- `--help` for `app.py`, `weather_now.py`, and `met_forecast.py`: exit 0
- Live smoke: `weather_now.py` exit 0 (`output/weather_now.html`/`.json`);
  `met_forecast.py --location "Langkawi" --days 2` exit 0
  (`output/met_forecast.html`/`.json`);
  `app.py --date 2026-12-02 --format html` exit 0
  (`output/radar_hujan_20261202.html`)
- Remaining risk: this verifies the branch, not `main`; `main` still has the
  old tree. No merge or deploy without approval.

## Phase 3 — Static demo / sharing (after local success)

The user chose local-first and explicitly said no Cloudflare Pages yet.

- [ ] Decide: static gallery of generated HTML/JSON, or a small always-on
      Python server.
- [ ] Build the gallery from `output/` or a committed sample dataset; do not
      commit large netCDF files.
- [ ] Add "data as of" labels and a clear "historical/ERA5" or "forecast/MET"
      badge.
- [ ] Add attribution and a link back to the repo.
- [ ] Only then consider hosting. The site card should link to the live app
      near "Alat Falak", not as a main-page external link.

## Phase 4 — MET API V2.1 (later, optional)

Goal: radar, satellite, observations, nowcast, and marine data.

- [ ] Register for a token; read the current V2.1 docs and terms.
- [ ] Build a separate client with 60 req/min awareness and aggressive cache.
- [ ] Add an observation/radar/nowcast view only if the user wants it.
- [ ] Keep the daily forecast on data.gov.my unless V2.1 proves better/cheaper.

## Phase 5 — Model research (optional, not required)

AIFS/OpenIFS/WRF are documented as research, not as the app's forecast source.

- [ ] If a GPU is available: run one AIFS Single 10-day forecast and compare
      with MET's daily forecast for the same region.
- [ ] Record the runtime, resolution, and limitations.
- [ ] Do not add a model runner to the app unless the user asks for a research
      mode.

## Phase 6 — Deployment (only after local success)

- [ ] Choose the hosting model (static gallery vs always-on server).
- [ ] Verify cost, permissions, and data freshness.
- [ ] Add monitoring/alerting for failed refreshes.
- [ ] Add the link from the FalakTech site card after the app is proven.
- [ ] Re-check the commercial-use terms for Open-Meteo and MET before any
      public/commercial deployment.

## Ordered task list

1. Clean-clone verification: DONE (95 passed, fresh venv, smoke exit 0).
2. Docs/path review: no stale commands found; README and OPERATIONS updated.
3. Restructure + MET commit `756349f` pushed; this verification commit follows.
4. PR / merge: pending user approval (do not merge to `main` or deploy).
5. Branch smoke tests: done on a fresh clone; rerun after any merge.
6. Decide the demo format with the user; build only that.
7. Add V2.1 radar/nowcast only if the user confirms the need.
8. Do the AIFS research only if time/GPU allow.
9. Deploy only after local success and user approval.