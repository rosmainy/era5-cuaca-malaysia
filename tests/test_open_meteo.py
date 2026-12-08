from unittest.mock import MagicMock, patch

from src.cuaca.data_sources.open_meteo import describe_weather, fetch_current


def test_describe_known_codes():
    assert describe_weather(0) == "Cerah"
    assert describe_weather(1) == "Sedikit cuaca"
    assert describe_weather(61) == "Hujan renda"
    assert describe_weather(95) == "Thunder"
    assert describe_weather(999) == "Tidak diketahui"


def test_fetch_current_maps_payload():
    payload = {
        "current": {
            "time": "2026-12-08T15:00",
            "temperature_2m": 31.5,
            "precipitation": 0.0,
            "weather_code": 1,
            "wind_speed_10m": 12.3,
            "relative_humidity_2m": 78,
        }
    }
    response = MagicMock()
    response.json.return_value = payload
    response.raise_for_status.return_value = None

    with patch("src.cuaca.data_sources.open_meteo.requests.get", return_value=response) as get:
        weather = fetch_current(3.139, 101.6869, city="Kuala Lumpur")

    assert weather.city == "Kuala Lumpur"
    assert weather.temperature_c == 31.5
    assert weather.precipitation_mm == 0.0
    assert weather.wind_kmh == 12.3
    assert weather.humidity_pct == 78
    assert weather.condition == "Sedikit cuaca"
    assert get.call_args.kwargs["params"]["timezone"] == "auto"