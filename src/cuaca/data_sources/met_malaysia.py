"""MET Malaysia 7-day forecast and warnings via data.gov.my.

The data.gov.my open API is free, needs no key, and is updated daily for the
general forecast. Warnings are updated when issued. This module is deliberately
small: one JSON cache per URL, a 15-second spacing between HTTP calls (the API
limit is 4 requests/minute), and stale-cache fallback on 429.

Attribution: MET Malaysia via data.gov.my, CC BY 4.0.
"""
from __future__ import annotations

import hashlib
import html
import json
import logging
import threading
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Optional
from urllib.parse import quote

import requests

LOGGER = logging.getLogger(__name__)

BASE_URL = "https://api.data.gov.my"
FORECAST_URL = f"{BASE_URL}/weather/forecast/"
WARNING_URL = f"{BASE_URL}/weather/warning/"
USER_AGENT = "FalakTechCuaca/1.0 (+https://falaktech.my)"
MIN_INTERVAL_SECONDS = 15.0
DEFAULT_CACHE_DIR = Path("cache/met_forecast")


class MetMalaysiaError(RuntimeError):
    """Raised when MET Malaysia data cannot be retrieved."""


def _as_int(value: Any) -> Optional[int]:
    if value is None or value == "":
        return None
    try:
        return int(float(value))
    except (TypeError, ValueError):
        return None


def _as_text(value: Any) -> str:
    if value is None:
        return ""
    return html.unescape(str(value))


@dataclass(frozen=True)
class ForecastRecord:
    location_id: str
    location_name: str
    date: str
    morning_forecast: str = ""
    afternoon_forecast: str = ""
    night_forecast: str = ""
    summary_forecast: str = ""
    summary_when: str = ""
    min_temp: Optional[int] = None
    max_temp: Optional[int] = None

    @classmethod
    def from_api(cls, row: dict[str, Any]) -> "ForecastRecord":
        location = row.get("location") or {}
        return cls(
            location_id=str(location.get("location_id") or ""),
            location_name=str(location.get("location_name") or ""),
            date=str(row.get("date") or ""),
            morning_forecast=_as_text(row.get("morning_forecast")),
            afternoon_forecast=_as_text(row.get("afternoon_forecast")),
            night_forecast=_as_text(row.get("night_forecast")),
            summary_forecast=_as_text(row.get("summary_forecast")),
            summary_when=_as_text(row.get("summary_when")),
            min_temp=_as_int(row.get("min_temp")),
            max_temp=_as_int(row.get("max_temp")),
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class WarningRecord:
    issued: Optional[str] = None
    title_bm: str = ""
    title_en: str = ""
    valid_from: Optional[str] = None
    valid_to: Optional[str] = None
    heading_bm: str = ""
    heading_en: str = ""
    text_bm: str = ""
    text_en: str = ""
    instruction_bm: str = ""
    instruction_en: str = ""

    @classmethod
    def from_api(cls, row: dict[str, Any]) -> "WarningRecord":
        issue = row.get("warning_issue") or {}
        return cls(
            issued=issue.get("issued"),
            title_bm=_as_text(issue.get("title_bm")),
            title_en=_as_text(issue.get("title_en")),
            valid_from=row.get("valid_from"),
            valid_to=row.get("valid_to"),
            heading_bm=_as_text(row.get("heading_bm")),
            heading_en=_as_text(row.get("heading_en")),
            text_bm=_as_text(row.get("text_bm")),
            text_en=_as_text(row.get("text_en")),
            instruction_bm=_as_text(row.get("instruction_bm")),
            instruction_en=_as_text(row.get("instruction_en")),
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class Location:
    location_id: str
    location_name: str


class ForecastCache:
    """Tiny JSON cache keyed by the full URL."""

    def __init__(self, root: Path | str = DEFAULT_CACHE_DIR) -> None:
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)
        self._last_call: Optional[float] = None
        self._lock = threading.Lock()
        self.min_interval = MIN_INTERVAL_SECONDS
        self.last_stale = False

    def _path(self, url: str) -> Path:
        digest = hashlib.sha256(url.encode("utf-8")).hexdigest()
        return self.root / f"{digest}.json"

    def read(self, url: str, ttl: float) -> tuple[Any, bool]:
        """Return (data, stale). Data is None when there is no cache."""
        path = self._path(url)
        if not path.exists():
            return None, False
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return None, False
        stale = (time.time() - path.stat().st_mtime) > ttl
        self.last_stale = stale
        return data, stale

    def set(self, url: str, data: Any) -> None:
        self._path(url).write_text(
            json.dumps(data, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def throttle(self) -> None:
        """Enforce the API's 4-requests-per-minute spacing."""
        with self._lock:
            now = time.monotonic()
            if self._last_call is not None:
                wait = self.min_interval - (now - self._last_call)
                if wait > 0:
                    time.sleep(wait)
            self._last_call = time.monotonic()


def _as_rows(payload: Any) -> list[dict[str, Any]]:
    if isinstance(payload, list):
        return [row for row in payload if isinstance(row, dict)]
    if isinstance(payload, dict):
        for key in ("forecast", "warnings", "data", "results"):
            value = payload.get(key)
            if isinstance(value, list):
                return [row for row in value if isinstance(row, dict)]
    return []


def fetch_json(
    cache: ForecastCache,
    url: str,
    ttl: float,
    *,
    refresh: bool = False,
) -> tuple[list[dict[str, Any]], bool]:
    """Fetch a JSON list, using cache and falling back to stale data on 429."""
    if not refresh:
        cache.last_stale = False
        cached, stale = cache.read(url, ttl)
        if cached is not None:
            return _as_rows(cached), stale

    cache.throttle()
    last_error: Optional[Exception] = None

    for attempt in range(2):
        try:
            response = requests.get(
                url,
                headers={"User-Agent": USER_AGENT},
                timeout=30,
            )
        except requests.RequestException as exc:
            last_error = exc
            if attempt == 0:
                time.sleep(2)
                continue
            break

        if response.status_code == 429:
            if not refresh:
                cached, _ = cache.read(url, ttl=float("inf"))
                if cached is not None:
                    LOGGER.warning("MET Malaysia rate limit; serving cached data")
                    return _as_rows(cached), True
            raise MetMalaysiaError(
                "MET Malaysia telah hadkan permintaan (429). Cuba lagi kemudian."
            )

        if 500 <= response.status_code < 600 and attempt == 0:
            time.sleep(2)
            continue

        if response.status_code in (403, 404):
            raise MetMalaysiaError(
                f"Permintaan MET Malaysia gagal: HTTP {response.status_code}"
            )

        response.raise_for_status()
        data = response.json()
        cache.set(url, data)
        return _as_rows(data), False

    raise MetMalaysiaError(
        f"Tidak dapat dapat data MET Malaysia: {last_error or 'request failed'}"
    )


def find_location(cache: ForecastCache, name: str) -> Location:
    """Find a location_id by display name."""
    url = (
        f"{FORECAST_URL}?contains={quote(name, safe='')}"
        "@location__location_name&limit=1"
    )
    rows, _ = fetch_json(cache, url, ttl=6 * 3600)
    if not rows:
        raise MetMalaysiaError(f"Lokasi tidak ditemui: {name}")
    location = rows[0].get("location") or {}
    return Location(
        location_id=str(location.get("location_id") or ""),
        location_name=str(location.get("location_name") or name),
    )


def get_forecast(
    cache: ForecastCache,
    location_id: str,
    *,
    limit: int = 7,
    refresh: bool = False,
) -> list[ForecastRecord]:
    """Get up to `limit` daily forecast records for a location."""
    url = (
        f"{FORECAST_URL}?filter={quote(location_id, safe='')}"
        f"@location__location_id&limit={max(1, min(int(limit), 100))}"
    )
    rows, _ = fetch_json(cache, url, ttl=6 * 3600, refresh=refresh)
    records = [ForecastRecord.from_api(row) for row in rows]
    records.sort(key=lambda record: record.date)
    return records


def get_warnings(
    cache: ForecastCache,
    *,
    refresh: bool = False,
) -> list[WarningRecord]:
    """Get active MET Malaysia warnings."""
    url = f"{WARNING_URL}?limit=20"
    rows, _ = fetch_json(cache, url, ttl=15 * 60, refresh=refresh)
    return [WarningRecord.from_api(row) for row in rows]