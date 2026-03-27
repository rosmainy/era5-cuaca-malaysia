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


# Additional tests to reach minimum 8 tests per file


def test_enclave_kl_inside_selangor():
    """
    Test enclave handling: KL (W.P. Kuala Lumpur) is inside Selangor.
    Due to sorted boundaries (smallest first), KL should match before Selangor.
    """
    handler = GeoJSONHandler()
    # KL coordinates
    state = handler.point_in_state(lat=3.139, lon=101.687)
    assert state == "W.P. Kuala Lumpur", "KL enclave should match W.P. Kuala Lumpur, not Selangor"


def test_enclave_putrajaya_inside_selangor():
    """Test Putrajaya (federal territory) is correctly identified inside Selangor."""
    handler = GeoJSONHandler()
    # Putrajaya coordinates: approx 2.93, 101.69
    state = handler.point_in_state(lat=2.93, lon=101.69)
    assert state == "W.P. Putrajaya", "Putrajaya enclave should match W.P. Putrajaya"


def test_get_state_boundaries_mutable_copy():
    """Test that get_state_boundaries returns a copy, not the internal dict."""
    handler = GeoJSONHandler()
    boundaries1 = handler.get_state_boundaries()
    boundaries2 = handler.get_state_boundaries()
    # Should be different objects
    assert boundaries1 is not boundaries2
    # But contain same keys
    assert set(boundaries1.keys()) == set(boundaries2.keys())


def test_sorted_boundaries_are_ascending_by_area():
    """Test that internal sorted_boundaries list is sorted by area ascending."""
    handler = GeoJSONHandler()
    areas = [geom.area for _, geom in handler._sorted_boundaries]
    assert areas == sorted(areas), "Boundaries should be sorted by area ascending"


def test_get_state_names_sorted_correctly():
    """
    Verify that smallest states (federal territories) come first in sorted boundaries.
    W.P. Kuala Lumpur and W.P. Putrajaya should be among the smallest.
    """
    handler = GeoJSONHandler()
    sorted_names = [name for name, _ in handler._sorted_boundaries]
    # Federal territories should be near the start (small areas)
    assert "W.P. Kuala Lumpur" in sorted_names[:5]
    assert "W.P. Putrajaya" in sorted_names[:5]
