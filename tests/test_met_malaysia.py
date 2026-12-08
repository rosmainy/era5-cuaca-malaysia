"""Tests for the MET Malaysia data.gov.my client and forecast page."""
from __future__ import annotations

import os

import pytest
import requests

from src.cuaca.data_sources import met_malaysia as mm
from src.cuaca.data_sources.met_malaysia import (
    ForecastCache,
    ForecastRecord,
    Location,
    MetMalaysiaError,
    WarningRecord,
    find_location,
    get_forecast,
)
from src.cuaca.forecast import build_payload, render_html


class FakeResponse:
    def __init__(self, payload, status_code: int = 200):
        self._payload = payload
        self.status_code = status_code

    def json(self):
        return self._payload

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError(f"HTTP {self.status_code}")


@pytest.fixture
def cache(tmp_path):
    client = ForecastCache(tmp_path / "cache")
    client.min_interval = 0
    return client


def _forecast_row(date: str = "2026-12-14") -> dict:
    return {
        "location": {"location_id": "Ds001", "location_name": "Langkawi"},
        "date": date,
        "morning_forecast": "Tiada Hujan",
        "afternoon_forecast": "Hujan",
        "night_forecast": "Tiada hujan",
        "summary_forecast": "Hujan di beberapa tempat",
        "summary_when": "Petang",
        "min_temp": 26,
        "max_temp": 33,
    }


def test_find_location_uses_contains(monkeypatch, cache):
    calls = []

    def fake_get(url, **kwargs):
        calls.append(url)
        return FakeResponse([_forecast_row()])

    monkeypatch.setattr(mm.requests, "get", fake_get)
    location = find_location(cache, "Langkawi")
    assert location.location_id == "Ds001"
    assert location.location_name == "Langkawi"
    assert "contains=Langkawi@location__location_name" in calls[0]


def test_get_forecast_uses_filter_and_sorts(monkeypatch, cache):
    calls = []
    rows = [_forecast_row("2026-12-14"), _forecast_row("2026-12-13")]

    def fake_get(url, **kwargs):
        calls.append(url)
        return FakeResponse(rows)

    monkeypatch.setattr(mm.requests, "get", fake_get)
    records = get_forecast(cache, "Ds001", limit=2)
    assert [record.date for record in records] == ["2026-12-13", "2026-12-14"]
    assert "filter=Ds001@location__location_id" in calls[0]
    assert "limit=2" in calls[0]


def test_cache_hit_avoids_second_http(monkeypatch, cache):
    calls = []

    def fake_get(url, **kwargs):
        calls.append(url)
        return FakeResponse([_forecast_row()])

    monkeypatch.setattr(mm.requests, "get", fake_get)
    get_forecast(cache, "Ds001", limit=1)
    get_forecast(cache, "Ds001", limit=1)
    assert len(calls) == 1


def test_429_serves_stale_cache(monkeypatch, cache):
    url = "https://api.data.gov.my/weather/forecast/?filter=Ds001@location__location_id&limit=1"
    cache.set(url, [_forecast_row()])
    os.utime(cache._path(url), (0, 0))

    def fake_get(*args, **kwargs):
        return FakeResponse([], status_code=429)

    monkeypatch.setattr(mm.requests, "get", fake_get)
    rows, stale = mm.fetch_json(cache, url, ttl=0)
    assert rows
    assert stale is True


def test_403_raises(monkeypatch, cache):
    monkeypatch.setattr(
        mm.requests, "get", lambda *args, **kwargs: FakeResponse([], status_code=403)
    )
    with pytest.raises(MetMalaysiaError):
        mm.fetch_json(cache, "https://api.data.gov.my/weather/forecast/?limit=1", ttl=0)


def test_warning_null_dates_and_entities():
    warning = WarningRecord.from_api(
        {
            "warning_issue": {"issued": None, "title_bm": "Amaran & Selamat"},
            "valid_from": None,
            "valid_to": None,
            "text_bm": "Ribu & ribu",
        }
    )
    assert warning.valid_to is None
    assert warning.title_bm == "Amaran & Selamat"
    assert warning.text_bm == "Ribu & ribu"


def test_render_html_escapes_user_text():
    record = ForecastRecord.from_api(
        {
            **_forecast_row(),
            "summary_forecast": "<script>alert(1)</script>",
        }
    )
    payload = build_payload(
        Location("Ds001", "Langkawi"),
        [record],
        [],
        generated_at="2026-12-08T00:00:00+08:00",
    )
    page = render_html(payload)
    assert "<script>alert(1)</script>" not in page
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in page