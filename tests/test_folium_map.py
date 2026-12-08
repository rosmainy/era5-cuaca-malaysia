import pytest
import folium
from pathlib import Path
from src.cuaca.visualization.folium_map import MapGenerator
from src.cuaca.constants import GEOJSON_PATH, COLOR_MAP
from src.cuaca.processing.precipitation import RadarProcessor

def test_map_generator_init():
    """Test that MapGenerator initializes correctly and loads 16 states."""
    generator = MapGenerator(GEOJSON_PATH)
    assert hasattr(generator, 'geojson_data')
    assert len(generator.geojson_data['features']) == 16

def test_create_map_returns_folium():
    """Test that create_precipitation_map returns a folium.Map instance."""
    generator = MapGenerator(GEOJSON_PATH)
    state_data = {"Selangor": 5.0, "Johor": 15.0}
    m = generator.create_precipitation_map(state_data)
    assert isinstance(m, folium.Map)

def test_get_color_all_levels():
    """Test get_color for all precipitation levels (Daily Scale)."""
    # Using the static method directly from RadarProcessor
    # Scale: 0-1 (No Rain), 1-10 (Light), 10-30 (Moderate), 30-60 (Heavy), >60 (Very Heavy)
    assert RadarProcessor.get_color(0.0) == COLOR_MAP["No Rain"]
    assert RadarProcessor.get_color(0.5) == COLOR_MAP["No Rain"]
    assert RadarProcessor.get_color(1.5) == COLOR_MAP["Light"]
    assert RadarProcessor.get_color(15.0) == COLOR_MAP["Moderate"]
    assert RadarProcessor.get_color(45.0) == COLOR_MAP["Heavy"]
    assert RadarProcessor.get_color(75.0) == COLOR_MAP["Very Heavy"]

def test_get_intensity_label():
    """Test _get_intensity_label for BM labels (Daily Scale)."""
    # Scale: 0-1 (Tiada), 1-10 (Ringan), 10-30 (Sederhana), 30-60 (Lebat), >60 (Sangat Lebat)
    assert MapGenerator._get_intensity_label(0.0) == "Tiada"
    assert MapGenerator._get_intensity_label(0.5) == "Tiada"
    assert MapGenerator._get_intensity_label(1.5) == "Ringan"
    assert MapGenerator._get_intensity_label(15.0) == "Sederhana"
    assert MapGenerator._get_intensity_label(45.0) == "Lebat"
    assert MapGenerator._get_intensity_label(75.0) == "Sangat Lebat"

def test_save_html_creates_file(tmp_path):
    """Test that save_html creates an HTML file."""
    generator = MapGenerator(GEOJSON_PATH)
    m = folium.Map()
    output_file = tmp_path / "test_map.html"
    saved_path = generator.save_html(m, output_path=output_file)
    assert saved_path.exists()
    assert saved_path == output_file

def test_missing_state_data():
    """Test map creation with partial state data (should not crash)."""
    generator = MapGenerator(GEOJSON_PATH)
    # Only 1 state provided, others should default to 0.0
    state_data = {"Selangor": 5.0}
    try:
        m = generator.create_precipitation_map(state_data)
        assert isinstance(m, folium.Map)
    except Exception as e:
        pytest.fail(f"Map creation failed with partial data: {e}")
