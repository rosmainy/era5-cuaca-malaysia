import pytest
from pathlib import Path
from src.processing.geojson_handler import GeoJSONHandler
from src.utils.constants import MALAYSIA_STATES

def test_load_geojson_returns_16_states():
    """Verify that the GeoJSON handler loads exactly 16 states."""
    handler = GeoJSONHandler()
    states = handler.get_state_names()
    assert len(states) == 16

def test_state_names_match_constants():
    """Verify that loaded state names match the official MALAYSIA_STATES constant."""
    handler = GeoJSONHandler()
    states = handler.get_state_names()
    assert set(states) == set(MALAYSIA_STATES)

def test_point_in_kuala_lumpur():
    """Verify that a point in KL is correctly identified."""
    handler = GeoJSONHandler()
    # KL coordinates: approx 3.139, 101.687 (a point inside W.P. Kuala Lumpur)
    state = handler.point_in_state(lat=3.139, lon=101.687)
    assert state == "W.P. Kuala Lumpur"

def test_point_in_sea_returns_none():
    """Verify that a point in the sea returns None."""
    handler = GeoJSONHandler()
    # South China Sea: 5.0, 110.0
    state = handler.point_in_state(lat=5.0, lon=110.0)
    assert state is None

def test_handles_multipolygon():
    """Verify that MultiPolygon states like Sabah or Sarawak are handled."""
    handler = GeoJSONHandler()

    # Use representative points guaranteed to be inside each polygon
    # Sabah representative: (5.425, 117.3125)
    state_sabah = handler.point_in_state(lat=5.425, lon=117.3125)
    assert state_sabah == "Sabah"

    # Sarawak representative: (2.725, 114.225)
    state_sarawak = handler.point_in_state(lat=2.725, lon=114.225)
    assert state_sarawak == "Sarawak"

    # Verify geometry type for Sabah/Sarawak (can be Polygon or MultiPolygon)
    geometries = handler.get_all_geometries()
    assert geometries["Sabah"].geom_type in ["Polygon", "MultiPolygon"]
    assert geometries["Sarawak"].geom_type in ["Polygon", "MultiPolygon"]
