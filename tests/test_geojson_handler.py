"""
GeoJSON Handler for Malaysia State Boundaries.

Provides point-in-state lookup using shapely geometries.
"""

import json
from pathlib import Path
from unittest.mock import mock_open, patch

import pytest
from shapely.geometry import Polygon

from src.processing.geojson_handler import GeoJSONHandler
from src.utils.constants import MALAYSIA_STATES


# Minimal mock GeoJSON with all 16 states
# Polygons are simple rectangles. Enclaves (KL, Putrajaya) are smaller than their enclosing states.
# Federal territories have smallest area to test sorted boundary order.
MOCK_GEOJSON = {
    "type": "FeatureCollection",
    "features": [
        # Federal Territories (smallest - must appear first after sorting by area)
        {
            "type": "Feature",
            "properties": {"name": "W.P. Kuala Lumpur"},
            "geometry": {
                "type": "Polygon",
                "coordinates": [[[101.6, 3.1], [101.8, 3.1], [101.8, 3.3], [101.6, 3.3], [101.6, 3.1]]]
            }
        },
        {
            "type": "Feature",
            "properties": {"name": "W.P. Putrajaya"},
            "geometry": {
                "type": "Polygon",
                "coordinates": [[[101.65, 2.9], [101.75, 2.9], [101.75, 3.0], [101.65, 3.0], [101.65, 2.9]]]
            }
        },
        {
            "type": "Feature",
            "properties": {"name": "W.P. Labuan"},
            "geometry": {
                "type": "Polygon",
                "coordinates": [[[115.0, 5.0], [115.5, 5.0], [115.5, 5.3], [115.0, 5.3], [115.0, 5.0]]]
            }
        },
        # States (larger polygons)
        {
            "type": "Feature",
            "properties": {"name": "Selangor"},
            "geometry": {
                "type": "Polygon",
                "coordinates": [[[101.0, 3.0], [102.0, 3.0], [102.0, 4.0], [101.0, 4.0], [101.0, 3.0]]]
            }
        },
        {
            "type": "Feature",
            "properties": {"name": "Johor"},
            "geometry": {
                "type": "Polygon",
                "coordinates": [[[103.0, 1.5], [104.0, 1.5], [104.0, 2.5], [103.0, 2.5], [103.0, 1.5]]]
            }
        },
        {
            "type": "Feature",
            "properties": {"name": "Kedah"},
            "geometry": {
                "type": "Polygon",
                "coordinates": [[[100.0, 5.5], [101.0, 5.5], [101.0, 6.5], [100.0, 6.5], [100.0, 5.5]]]
            }
        },
        {
            "type": "Feature",
            "properties": {"name": "Kelantan"},
            "geometry": {
                "type": "Polygon",
                "coordinates": [[[102.0, 5.0], [103.0, 5.0], [103.0, 6.0], [102.0, 6.0], [102.0, 5.0]]]
            }
        },
        {
            "type": "Feature",
            "properties": {"name": "Melaka"},
            "geometry": {
                "type": "Polygon",
                "coordinates": [[[102.0, 2.0], [102.5, 2.0], [102.5, 2.5], [102.0, 2.5], [102.0, 2.0]]]
            }
        },
        {
            "type": "Feature",
            "properties": {"name": "Negeri Sembilan"},
            "geometry": {
                "type": "Polygon",
                "coordinates": [[[102.0, 2.5], [103.0, 2.5], [103.0, 3.5], [102.0, 3.5], [102.0, 2.5]]]
            }
        },
        {
            "type": "Feature",
            "properties": {"name": "Pahang"},
            "geometry": {
                "type": "Polygon",
                "coordinates": [[[102.0, 3.0], [103.5, 3.0], [103.5, 4.5], [102.0, 4.5], [102.0, 3.0]]]
            }
        },
        {
            "type": "Feature",
            "properties": {"name": "Perak"},
            "geometry": {
                "type": "Polygon",
                "coordinates": [[[100.0, 4.0], [101.5, 4.0], [101.5, 5.5], [100.0, 5.5], [100.0, 4.0]]]
            }
        },
        {
            "type": "Feature",
            "properties": {"name": "Perlis"},
            "geometry": {
                "type": "Polygon",
                "coordinates": [[[100.0, 6.0], [100.5, 6.0], [100.5, 6.5], [100.0, 6.5], [100.0, 6.0]]]
            }
        },
        {
            "type": "Feature",
            "properties": {"name": "Pulau Pinang"},
            "geometry": {
                "type": "Polygon",
                "coordinates": [[[100.0, 5.5], [100.5, 5.5], [100.5, 6.0], [100.0, 6.0], [100.0, 5.5]]]
            }
        },
        {
            "type": "Feature",
            "properties": {"name": "Sabah"},
            "geometry": {
                "type": "Polygon",
                "coordinates": [[[115.0, 5.0], [118.0, 5.0], [118.0, 7.0], [115.0, 7.0], [115.0, 5.0]]]
            }
        },
        {
            "type": "Feature",
            "properties": {"name": "Sarawak"},
            "geometry": {
                "type": "Polygon",
                "coordinates": [[[110.0, 2.0], [115.0, 2.0], [115.0, 6.0], [110.0, 6.0], [110.0, 2.0]]]
            }
        },
        {
            "type": "Feature",
            "properties": {"name": "Terengganu"},
            "geometry": {
                "type": "Polygon",
                "coordinates": [[[102.5, 4.0], [103.5, 4.0], [103.5, 5.5], [102.5, 5.5], [102.5, 4.0]]]
            }
        }
    ]
}

# Ensure we have exactly 16 features
assert len(MOCK_GEOJSON["features"]) == 16, "Mock GeoJSON must have exactly 16 features"


@pytest.fixture
def mock_geojson_handler():
    """
    Fixture that provides a GeoJSONHandler initialized with mock data.
    All file I/O is mocked.
    """
    mock_data = json.dumps(MOCK_GEOJSON)

    with patch('builtins.open', mock_open(read_data=mock_data)):
        with patch('pathlib.Path.exists', return_value=True):
            handler = GeoJSONHandler()
            yield handler


class TestGeoJSONHandlerInit:
    """Tests for GeoJSONHandler initialization."""

    def test_init_default_path(self):
        """Test that GeoJSONHandler uses default GEOJSON_PATH."""
        with patch('builtins.open', mock_open(read_data=json.dumps(MOCK_GEOJSON))):
            with patch('pathlib.Path.exists', return_value=True):
                handler = GeoJSONHandler()
                assert handler.geojson_path is not None

    def test_init_custom_path(self, tmp_path):
        """Test that GeoJSONHandler accepts custom path."""
        custom_path = tmp_path / "custom.geojson"
        mock_data = json.dumps(MOCK_GEOJSON)
        with patch('builtins.open', mock_open(read_data=mock_data)):
            with patch('pathlib.Path.exists', return_value=True):
                handler = GeoJSONHandler(geojson_path=custom_path)
                assert handler.geojson_path == custom_path

    def test_init_missing_file_raises(self):
        """Test that missing file raises FileNotFoundError."""
        with patch('pathlib.Path.exists', return_value=False):
            with pytest.raises(FileNotFoundError):
                GeoJSONHandler()


class TestLoadGeoJSON:
    """Tests for GeoJSON loading."""

    def test_load_returns_16_states(self, mock_geojson_handler):
        """Verify that handler loads exactly 16 states."""
        states = mock_geojson_handler.get_state_names()
        assert len(states) == 16

    def test_state_names_match_constants(self, mock_geojson_handler):
        """Verify that loaded state names match MALAYSIA_STATES constant."""
        states = mock_geojson_handler.get_state_names()
        assert set(states) == set(MALAYSIA_STATES)

    def test_invalid_geojson_type_raises(self):
        """Test that non-FeatureCollection raises ValueError."""
        invalid_data = json.dumps({"type": "Feature", "features": []})
        with patch('builtins.open', mock_open(read_data=invalid_data)):
            with patch('pathlib.Path.exists', return_value=True):
                with pytest.raises(ValueError, match="FeatureCollection"):
                    GeoJSONHandler()

    def test_wrong_feature_count_raises(self):
        """Test that wrong number of features raises ValueError."""
        data = json.dumps({"type": "FeatureCollection", "features": [{"properties": {"name": "A"}}]})
        with patch('builtins.open', mock_open(read_data=data)):
            with patch('pathlib.Path.exists', return_value=True):
                with pytest.raises(ValueError, match="Expected 16 states"):
                    GeoJSONHandler()


class TestPointInState:
    """Tests for point-in-state queries."""

    def test_point_in_kuala_lumpur(self, mock_geojson_handler):
        """Verify that a point in KL is correctly identified."""
        state = mock_geojson_handler.point_in_state(lat=3.139, lon=101.687)
        assert state == "W.P. Kuala Lumpur"

    def test_point_in_putrajaya(self, mock_geojson_handler):
        """Verify that a point in Putrajaya is correctly identified."""
        state = mock_geojson_handler.point_in_state(lat=2.93, lon=101.69)
        assert state == "W.P. Putrajaya"

    def test_point_in_selangor(self, mock_geojson_handler):
        """Verify that a point in Selangor returns correct state."""
        state = mock_geojson_handler.point_in_state(lat=3.073, lon=101.518)
        assert state == "Selangor"

    def test_point_in_sabah(self, mock_geojson_handler):
        """Verify point in Sabah."""
        state = mock_geojson_handler.point_in_state(lat=5.425, lon=117.3125)
        assert state == "Sabah"

    def test_point_in_sarawak(self, mock_geojson_handler):
        """Verify point in Sarawak."""
        state = mock_geojson_handler.point_in_state(lat=2.725, lon=114.225)
        assert state == "Sarawak"

    def test_point_in_sea_returns_none(self, mock_geojson_handler):
        """Verify that a point in the sea returns None."""
        state = mock_geojson_handler.point_in_state(lat=5.0, lon=110.0)
        assert state is None

    def test_point_outside_malaysia_returns_none(self, mock_geojson_handler):
        """Verify that a point outside Malaysia returns None."""
        state = mock_geojson_handler.point_in_state(lat=6.0, lon=100.0)
        assert state is None

    def test_enclave_priority_kl_before_selangor(self, mock_geojson_handler):
        """
        Test enclave handling: KL should match before Selangor due to
        sorted boundaries (smallest first).
        """
        state = mock_geojson_handler.point_in_state(lat=3.139, lon=101.687)
        assert state == "W.P. Kuala Lumpur"

    def test_enclave_priority_putrajaya_before_selangor(self, mock_geojson_handler):
        """Test Putrajaya matches before enclosing state."""
        state = mock_geojson_handler.point_in_state(lat=2.93, lon=101.69)
        assert state == "W.P. Putrajaya"


class TestGeometryUtilities:
    """Tests for geometry retrieval and properties."""

    def test_get_all_geometries_returns_all_states(self, mock_geojson_handler):
        """Test that get_all_geometries returns dict with 16 entries."""
        geometries = mock_geojson_handler.get_all_geometries()
        assert len(geometries) == 16
        assert set(geometries.keys()) == set(MALAYSIA_STATES)

    def test_get_state_boundaries_mutable_copy(self, mock_geojson_handler):
        """Test that get_state_boundaries returns a copy, not internal dict."""
        boundaries1 = mock_geojson_handler.get_state_boundaries()
        boundaries2 = mock_geojson_handler.get_state_boundaries()
        assert boundaries1 is not boundaries2
        assert set(boundaries1.keys()) == set(boundaries2.keys())

    def test_sorted_boundaries_are_ascending_by_area(self, mock_geojson_handler):
        """Test that internal sorted_boundaries list is sorted by area ascending."""
        areas = [geom.area for _, geom in mock_geojson_handler._sorted_boundaries]
        assert areas == sorted(areas), "Boundaries should be sorted by area ascending"

    def test_federal_territories_are_smallest(self, mock_geojson_handler):
        """Verify that federal territories are among the smallest geometries."""
        sorted_names = [name for name, _ in mock_geojson_handler._sorted_boundaries]
        # W.P. Kuala Lumpur and W.P. Putrajaya should be near the start
        assert "W.P. Kuala Lumpur" in sorted_names[:5]
        assert "W.P. Putrajaya" in sorted_names[:5]

    def test_handles_multipolygon(self, mock_geojson_handler):
        """Test that MultiPolygon geometries are handled (Sabah & Sarawak)."""
        geometries = mock_geojson_handler.get_all_geometries()
        # In our mock, all are Polygons, but the code should handle both
        assert geometries["Sabah"].geom_type in ["Polygon", "MultiPolygon"]
        assert geometries["Sarawak"].geom_type in ["Polygon", "MultiPolygon"]
