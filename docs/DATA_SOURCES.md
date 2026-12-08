# Data sources and limits

## At a glance

| Source | What it gives | Coverage / resolution | Latency | Auth | Public limit | License |
|---|---|---|---|---|---|---|
| ERA5 (Copernicus CDS) | Hourly total precipitation, reanalysis | Global; ~0.25° grid; state aggregation | Reanalysis; several days behind | `.cdsapirc` / API key | CDS terms | Copernicus TERRA |
| Open-Meteo | Current + hourly weather, WMO codes, maps | Global best-match; for Malaysia the global model is ~9 km for IFS HRES / 0.25° open-data, **not** 1–2 km local | Near-real-time | None (free) | 10,000 calls/day, non-commercial | Free tier non-commercial; data CC BY 4.0 |
| MET Malaysia via data.gov.my | Daily 7-day text forecast + warnings | 3,080 locations; daily general forecast, not hourly grid | Updated daily / as published | None | 4 requests/min | CC BY 4.0 |
| MET API V2.1 (`metapi4.met.gov.my`) | Observations, radar, satellite, nowcast, marine | Regional/real-time | Near-real-time | Token | 60 requests/min | Check MET terms |
| AIFS Single (ECMWF) | Global ML forecast | 0.25° (~28 km), 15 days, 6-hourly | Initial conditions lag operational analysis | Open weights / API depending on endpoint | Research/open-data use | CC BY 4.0 (weights) |
| OpenIFS / WRF | Global/regional NWP | HPC-scale | Run-time dependent | Compute cluster | Non-commercial/research | OpenIFS Apache 2.0; WRF public domain |

## ERA5

Use ERA5 for historical and climatological maps. It is a reanalysis, not a
forecast. The latest complete day is typically several days behind the
current date. Do not use it to answer "what is the weather today" or to
"predict tomorrow" as if it were a forecast.

The app reads total precipitation (`tp`) and aggregates it to state totals.
The current CDS export uses a `valid_time` dimension; the aggregator recognizes
both `time` and `valid_time` and sums `tp` over the time dimension.

## Open-Meteo

Open-Meteo is the right tool for current conditions and hourly data, and for
maps. It is free for non-commercial use; the free tier is 10,000 calls per
day. If the project becomes commercial, use a paid plan or another source.

Do not expect 1–2 km local resolution for Malaysia from Open-Meteo. The
available global models are coarse compared with local convective scales. The
app uses Open-Meteo for current conditions and hourly summaries, not as a
replacement for MET's official forecast.

## MET Malaysia via data.gov.my

Endpoint: `https://api.data.gov.my/weather/forecast/` and
`https://api.data.gov.my/weather/warning/`.

- No API key.
- 4 requests per minute (15 seconds between calls).
- Daily update; the 7-day forecast is a daily general forecast (morning,
  afternoon, night, summary, min/max temperature), not an hourly grid.
- 3,080 locations.
- CC BY 4.0; retain attribution.

Exact single-location requests use:

```text
filter={location_id}@location__location_id
```

`contains=<name>@location__location_name` is for search and can return multiple
matches. The app uses `filter` when it has an exact ID and `contains` only when
resolving a human-readable name.

The app caches forecasts for 6 hours and warnings for 15 minutes, hashes the
full URL as the cache key, and serves a stale cached forecast on HTTP 429 when
available.

## MET API V2.1 (optional later)

`metapi4.met.gov.my` offers a broader API: observations, radar, satellite,
nowcast, and marine data. It requires a token and has a 60 requests/min limit.
It is the right source for radar/nowcast imagery if the project later wants
more real-time detail. Do not call it per user request; cache aggressively and
respect the limit.

## AIFS / OpenIFS / WRF (research only)

AIFS Single v2 is a global machine-learned forecast at 0.25° (~28 km), 15 days,
6-hourly, with about a 1 GB checkpoint and roughly 2.5 minutes for a 10-day
forecast on one A100. It is not a local convective model, and open-data
initial conditions lag the operational analysis. It is interesting as a
research experiment, not as the app's forecast source.

OpenIFS is an atmospheric model developed by ECMWF and released under Apache
2.0; it needs HPC-class compute. WRF is a regional numerical weather
prediction model released as public domain by NCAR/UCAR. Both are unsuitable
for this app's local, interactive forecast use case. Do not describe WRF as
GPLv3.

## Attribution

- MET Malaysia / data.gov.my: CC BY 4.0.
- Open-Meteo: CC BY 4.0 data; free tier non-commercial.
- ERA5: Copernicus Climate Data Store / Copernicus TERRA.
- AIFS/OpenIFS/WRF: check the specific dataset/model license for any reuse.