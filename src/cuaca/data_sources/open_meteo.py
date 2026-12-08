"""Current weather from Open-Meteo (free, no API key).

Open-Meteo is used for *now* conditions. ERA5 stays for historical/
reanalysis records — it is not real-time.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

import requests

BASE_URL = "https://api.open-meteo.com/v1/forecast"
CURRENT_FIELDS = (
    "temperature_2m,precipitation,weather_code,wind_speed_10m,relative_humidity_2m"
)

# WMO weather interpretation codes (Open-Meteo / WMO).
WMO_CODES: dict[int, str] = {
    0: "Cerah",
    1: "Sedikit cuaca",
    2: "Kabut / purut",
    3: "Mendung",
    45: "Hujan papan",
    48: "Hujan papan beku",
    51: "Hujan berkitar",
    53: "Hujan sederhana",
    55: "Hujan lebat",
    56: "Hujan beku berkitar",
    57: "Hujan beku lebat",
    61: "Hujan renda",
    63: "Hujan sederhana",
    65: "Hujan lebat",
    66: "Hujan beku renda",
    67: "Hujan beku lebat",
    71: "Salir renda",
    73: "Salir sederhana",
    75: "Salir lebat",
    77: "Salir pekat",
    80: "Hujan ingat",
    81: "Hujan sederhana",
    82: "Hujan lebat",
    85: "Hujan salir ingat",
    86: "Hujan salir lebat",
    95: "Thunder",
    96: "Thunder + hujan salir",
    99: "Thunder + hujan salir lebat",
}


def describe_weather(code: int) -> str:
    """Return a short Malay description for a WMO weather code."""
    return WMO_CODES.get(int(code), "Tidak diketahui")


@dataclass(frozen=True)
class CurrentWeather:
    city: str
    latitude: float
    longitude: float
    observed_at: str
    temperature_c: float
    precipitation_mm: float
    weather_code: int
    wind_kmh: float
    humidity_pct: int | None = None

    @property
    def condition(self) -> str:
        return describe_weather(self.weather_code)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def fetch_current(
    latitude: float,
    longitude: float,
    city: str = "Location",
    timeout: float = 15.0,
) -> CurrentWeather:
    """Fetch current conditions for one coordinate."""
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": CURRENT_FIELDS,
        "timezone": "auto",
    }
    response = requests.get(BASE_URL, params=params, timeout=timeout)
    response.raise_for_status()
    current = (response.json() or {}).get("current") or {}

    return CurrentWeather(
        city=city,
        latitude=float(latitude),
        longitude=float(longitude),
        observed_at=str(current.get("time", "")),
        temperature_c=float(current.get("temperature_2m", 0.0)),
        precipitation_mm=float(current.get("precipitation", 0.0)),
        weather_code=int(current.get("weather_code", 0)),
        wind_kmh=float(current.get("wind_speed_10m", 0.0)),
        humidity_pct=(
            int(current["relative_humidity_2m"])
            if current.get("relative_humidity_2m") is not None
            else None
        ),
    )