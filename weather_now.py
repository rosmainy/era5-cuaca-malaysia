#!/usr/bin/env python3
"""Build a local current-weather page from Open-Meteo.

Usage:
    python weather_now.py

Writes:
    output/weather_now.json
    output/weather_now.html
"""

from __future__ import annotations

import html
import json
from datetime import datetime, timezone
from pathlib import Path

from src.data_sources.open_meteo import describe_weather, fetch_current

CITIES = [
    ("Kuala Lumpur", 3.1390, 101.6869),
    ("George Town, Pulau Pinang", 5.4141, 100.3356),
    ("Ipoh", 4.5785, 101.0834),
    ("Johor Bahru", 1.4927, 103.7414),
    ("Kuching", 1.5535, 110.3428),
    ("Kota Kinabalu", 5.9804, 116.0712),
]

OUTPUT_HTML = Path("output/weather_now.html")
OUTPUT_JSON = Path("output/weather_now.json")


def collect() -> list[dict]:
    results: list[dict] = []
    for city, lat, lon in CITIES:
        try:
            record = fetch_current(lat, lon, city=city).to_dict()
            record["condition"] = describe_weather(record["weather_code"])
            results.append(record)
        except Exception as exc:  # keep the page usable if one city fails
            results.append(
                {
                    "city": city,
                    "latitude": lat,
                    "longitude": lon,
                    "observed_at": "",
                    "temperature_c": None,
                    "precipitation_mm": None,
                    "weather_code": None,
                    "wind_kmh": None,
                    "humidity_pct": None,
                    "condition": "Tidak dapat dimuatkan",
                    "error": str(exc),
                }
            )
    return results


def build_page(results: list[dict], generated_label: str) -> str:
    cards = []
    for row in results:
        city = html.escape(row["city"])
        if row.get("error"):
            cards.append(
                f'<article class="card"><h2>{city}</h1>'
                f'<p class="missing">{html.escape(row["condition"])}</p></article>'
            )
            continue
        temp = row["temperature_c"]
        precip = row["precipitation_mm"]
        wind = row["wind_kmh"]
        humidity = row["humidity_pct"]
        humidity_text = f"{humidity}%" if humidity is not None else "—"
        cards.append(
            f'<article class="card">'
            f"<h2>{city}</h2>"
            f'<p class="temp">{temp:.1f}<span>°C</span></p>'
            f'<p class="cond">{html.escape(row["condition"])}</p>'
            f"<dl>"
            f"<dt>Hujan</dt><dd>{precip:.1f} mm</dd>"
            f"<dt>Angin</dt><dd>{wind:.1f} km/j</dd>"
            f"<dt>Kelembapan</dt><dd>{humidity_text}</dd>"
            f"<dt>Masa</dt><dd>{html.escape(row['observed_at'])}</dd>"
            f"</dl>"
            f"</article>"
        )

    return f"""<!doctype html>
<html lang="ms">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>FalakTech Cuaca — Semasa</title>
<style>
  :root {{ color-scheme: light dark; }}
  body {{
    font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
    margin: 0; padding: 2rem 1.25rem 3rem;
    background: #f6f7f9; color: #17212b;
  }}
  main {{ max-width: 980px; margin: 0 auto; }}
  h1 {{ font-size: 1.6rem; margin: 0 0 .25rem; }}
  .meta {{ color: #5b6773; margin: 0 0 1.5rem; font-size: .9rem; }}
  .grid {{
    display: grid; gap: 1rem;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  }}
  .card {{
    background: #fff; border: 1px solid #dfe3e8; border-radius: 14px;
    padding: 1.1rem 1.2rem; box-shadow: 0 1px 2px rgba(0,0,0,.04);
  }}
  .card h2 {{ font-size: 1rem; margin: 0 0 .5rem; font-weight: 600; }}
  .temp {{ font-size: 2.2rem; margin: 0; font-weight: 700; }}
  .temp span {{ font-size: 1rem; font-weight: 500; color: #5b6773; }}
  .cond {{ margin: .2rem 0 .8rem; color: #5b6773; }}
  .missing {{ color: #a33; margin: .5rem 0 0; }}
  dl {{
    display: grid; grid-template-columns: auto 1fr; gap: .2rem .75rem;
    margin: 0; font-size: .88rem;
  }}
  dt {{ color: #5b6773; }}
  dd {{ margin: 0; text-align: right; }}
  footer {{ max-width: 980px; margin: 1.5rem auto 0; color: #5b6773; font-size: .8rem; }}
  @media (prefers-color-scheme: dark) {{
    body {{ background: #12161a; color: #e8edf2; }}
    .card {{ background: #1a2027; border-color: #2b343d; }}
    .meta, .cond, dt, footer {{ color: #a6b0bb; }}
    .temp span {{ color: #a6b0bb; }}
  }}
</style>
</head>
<body>
<main>
  <h1>FalakTech Cuaca — Semasa</h1>
  <p class="meta">Dijelaskan pukul {html.escape(generated_label)} · Data semasa: Open-Meteo</p>
  <section class="grid">
    {chr(10).join(cards)}
  </section>
  <footer>
    Cuaca semasa ini daripada Open-Meteo (percuma, tiada kunci). Rekod dan analisis
    iklim lama kekal menggunakan ERA5 dalam aplikasi. Boleh teruskan ke
    <code>app.py --date YYYY-MM-DD</code> untuk data rekod.
  </footer>
</main>
</body>
</html>
"""


def main() -> int:
    results = collect()
    OUTPUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    generated = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")

    OUTPUT_JSON.write_text(
        json.dumps(
            {
                "source": "Open-Meteo",
                "generated_at": generated,
                "units": {
                    "temperature": "°C",
                    "precipitation": "mm",
                    "wind": "km/h",
                    "humidity": "%",
                },
                "results": results,
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    OUTPUT_HTML.write_text(build_page(results, generated), encoding="utf-8")

    print(f"Wrote {OUTPUT_HTML} and {OUTPUT_JSON}")
    for row in results:
        if row.get("error"):
            print(f"  {row['city']}: ERROR {row['error']}")
        else:
            print(
                f"  {row['city']}: {row['temperature_c']:.1f}°C, "
                f"{row['condition']}, hujan {row['precipitation_mm']:.1f} mm"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())