"""Command-line interface for the MET Malaysia 7-day forecast and warnings."""
from __future__ import annotations

import argparse
import html
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

from .data_sources.met_malaysia import (
    ForecastCache,
    Location,
    MetMalaysiaError,
    find_location,
    get_forecast,
    get_warnings,
)

SOURCE = "MET Malaysia via data.gov.my"
LICENSE = "CC BY 4.0"


def _esc(value: object) -> str:
    return html.escape("" if value is None else str(value))


def _fmt_temp(record: dict) -> str:
    min_temp = record.get("min_temp")
    max_temp = record.get("max_temp")
    if min_temp is None and max_temp is None:
        return "—"
    if min_temp is None:
        return f"{max_temp}°C"
    if max_temp is None:
        return f"{min_temp}°C"
    return f"{min_temp}–{max_temp}°C"


def build_payload(
    location: Location,
    records: list,
    warnings: list,
    *,
    generated_at: str,
    stale: bool = False,
) -> dict:
    return {
        "source": SOURCE,
        "license": LICENSE,
        "generated_at": generated_at,
        "stale": stale,
        "location": {
            "location_id": location.location_id,
            "location_name": location.location_name,
        },
        "forecast": [record.to_dict() for record in records],
        "warnings": [warning.to_dict() for warning in warnings],
    }


def render_html(payload: dict) -> str:
    location = payload["location"]
    forecast = payload["forecast"]
    warnings = payload["warnings"]
    stale_badge = (
        '<p class="stale">Data dikongsi dari cache (mungkin telah lamar).</p>'
        if payload.get("stale")
        else ""
    )

    rows = []
    for record in forecast:
        rows.append(
            "<tr>"
            f"<td>{_esc(record['date'])}</td>"
            f"<td>{_esc(record['morning_forecast'])}</td>"
            f"<td>{_esc(record['afternoon_forecast'])}</td>"
            f"<td>{_esc(record['night_forecast'])}</td>"
            f"<td>{_esc(record['summary_forecast'])}"
            f"<div class=\"when\">{_esc(record['summary_when'])}</div></td>"
            f"<td class=\"temp\">{_esc(_fmt_temp(record))}</td>"
            "</tr>"
        )
    if not rows:
        rows.append('<tr><td colspan="6">Tiada rekod ramalan.</td></tr>')

    warning_blocks = []
    for warning in warnings:
        valid = f"{_esc(warning.get('valid_from') or '—')} → {_esc(warning.get('valid_to') or '—')}"
        text = warning.get("text_bm") or warning.get("text_en") or ""
        title = warning.get("title_bm") or warning.get("title_en") or "Amaran"
        warning_blocks.append(
            "<details>"
            f"<summary>{_esc(title)}</summary>"
            f"<p><strong>Masa:</strong> {valid}</p>"
            f"<p>{_esc(text)}</p>"
            "</details>"
        )
    if not warning_blocks:
        warning_blocks.append("<p>Tiada amaran aktif.</p>")

    return f"""<!doctype html>
<html lang="ms">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ramalan {len(forecast)} Hari — {_esc(location['location_name'])}</title>
<style>
  :root {{ color-scheme: light dark; }}
  body {{ font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
         margin: 0; padding: 2rem 1.25rem 3rem; background: #f6f7f9; color: #17212b; }}
  main {{ max-width: 1100px; margin: 0 auto; }}
  h1 {{ font-size: 1.6rem; margin: 0 0 .25rem; }}
  .meta {{ color: #5b6773; margin: 0 0 1rem; font-size: .9rem; }}
  .stale {{ background: #fff4d6; border: 1px solid #e6c86b; border-radius: 10px;
           padding: .6rem .8rem; }}
  table {{ width: 100%; border-collapse: collapse; background: #fff;
          border-radius: 14px; overflow: hidden; box-shadow: 0 1px 2px rgba(0,0,0,.05); }}
  th, td {{ padding: .7rem .8rem; border-bottom: 1px solid #e3e7eb;
           vertical-align: top; font-size: .9rem; }}
  th {{ background: #eef2f6; text-align: left; font-weight: 600; }}
  tr:last-child td {{ border-bottom: 0; }}
  .temp {{ white-space: nowrap; }}
  .when {{ color: #5b6773; font-size: .8rem; margin-top: .2rem; }}
  details {{ background: #fff; border: 1px solid #dfe3e8; border-radius: 12px;
            padding: .8rem 1rem; margin: .6rem 0; }}
  summary {{ cursor: pointer; font-weight: 600; }}
  footer {{ max-width: 1100px; margin: 1.5rem auto 0; color: #5b6773; font-size: .8rem; }}
  @media (prefers-color-scheme: dark) {{
    body {{ background: #12161a; color: #e8edf2; }}
    .meta, .when, footer {{ color: #a6b0bb; }}
    table, details {{ background: #1a2027; border-color: #2b343d; }}
    th {{ background: #222a32; }}
    th, td {{ border-color: #2b343d; }}
    .stale {{ background: #3a2f12; border-color: #8a6d22; }}
  }}
</style>
</head>
<body>
<main>
  <h1>Ramalan {len(forecast)} Hari — {_esc(location['location_name'])}</h1>
  <p class="meta">
    Sumber: {_esc(payload['source'])} · Lesen: {_esc(payload['license'])} ·
    Dijelaskan: {_esc(payload['generated_at'])}
  </p>
  {stale_badge}
  <table>
    <thead>
      <tr><th>Tarikh</th><th>Pagi</th><th>Petang</th><th>Malam</th>
          <th>Ringkasan</th><th>Suhu</th></tr>
    </thead>
    <tbody>
      {chr(10).join(rows)}
    </tbody>
  </table>
  <h2>Amaran cuaca</h2>
  {chr(10).join(warning_blocks)}
  <footer>
    Sumber rasmi: Jabatan Meteorologi Malaysia (MET Malaysia) melalui data.gov.my.
    Ramalan ialah ramalan am harian, bukan grid satu jam.
    Boleh teruskan ke <code>weather_now.py</code> untuk cuaca semasa.
  </footer>
</main>
</body>
</html>
"""


def parse_args(argv: Optional[list[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Ramalan 7 hari dan amaran cuaca MET Malaysia"
    )
    parser.add_argument("--location", default="Kuala Lumpur", help="Nama lokasi")
    parser.add_argument("--location-id", default=None, help="ID lokasi (lewati carian)")
    parser.add_argument("--days", type=int, default=7, choices=range(1, 8))
    parser.add_argument("--output-dir", type=Path, default=Path("output"))
    parser.add_argument("--refresh", action="store_true", help="Skip cache and fetch fresh data")
    parser.add_argument("--no-warnings", action="store_true")
    return parser.parse_args(argv)


def main(argv: Optional[list[str]] = None) -> int:
    args = parse_args(argv)
    cache = ForecastCache()
    try:
        if args.location_id:
            location = Location(args.location_id, args.location)
        else:
            location = find_location(cache, args.location)
        records = get_forecast(
            cache, location.location_id, limit=args.days, refresh=args.refresh
        )
        forecast_stale = cache.last_stale
        if not records:
            raise MetMalaysiaError("Tiada rekod ramalan dijana.")
        warnings = (
            [] if args.no_warnings else get_warnings(cache, refresh=args.refresh)
        )
    except MetMalaysiaError as exc:
        print(f"Ralat: {exc}", file=sys.stderr)
        return 1

    generated_at = datetime.now().astimezone().isoformat(timespec="seconds")
    stale = forecast_stale

    payload = build_payload(
        location, records, warnings, generated_at=generated_at, stale=stale
    )
    args.output_dir.mkdir(parents=True, exist_ok=True)
    json_path = args.output_dir / "met_forecast.json"
    html_path = args.output_dir / "met_forecast.html"
    json_path.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    html_path.write_text(render_html(payload), encoding="utf-8")

    print(f"Wrote {html_path} and {json_path}")
    print(f"Lokasi: {location.location_name} ({location.location_id})")
    for record in records:
        print(
            f"  {record.date}: {record.summary_forecast} "
            f"({record.min_temp}–{record.max_temp}°C)"
        )
    print(f"Amaran: {len(warnings)}")
    return 0