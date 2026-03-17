"""Tests for the StaticExporter module."""

import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend for headless testing
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

from datetime import datetime
from pathlib import Path

import pytest
from matplotlib.figure import Figure

from src.utils.constants import GEOJSON_PATH, OUTPUT_DIR, COLOR_MAP, MALAYSIA_STATES, MALAYSIA_BBOX
from src.visualization.static_exporter import StaticExporter
from src.processing.radar_processor import RadarProcessor


def test_init_default_paths():
    """Test that StaticExporter uses constants by default."""
    exporter = StaticExporter()
    assert exporter.geojson_path == GEOJSON_PATH
    assert exporter.output_dir == OUTPUT_DIR
    assert hasattr(exporter, 'geojson_data')
    assert len(exporter.geojson_data['features']) == 16


def test_init_custom_paths(tmp_path):
    """Test that StaticExporter accepts custom paths."""
    custom_geojson = tmp_path / "custom.geojson"
    custom_output = tmp_path / "output"

    # Copy real GeoJSON to custom location
    import shutil
    shutil.copy(GEOJSON_PATH, custom_geojson)

    exporter = StaticExporter(geojson_path=custom_geojson, output_dir=custom_output)
    assert exporter.geojson_path == custom_geojson
    assert exporter.output_dir == custom_output
    assert exporter.output_dir.exists()


def test_export_png_creates_file(tmp_path):
    """Test that export_png creates a PNG file."""
    exporter = StaticExporter(output_dir=tmp_path)
    state_data = {"Selangor": 12.5, "Johor": 3.2}
    timestamp = datetime(2026, 3, 17, 14, 30)

    output_path = exporter.export_png(state_data, timestamp)

    assert output_path.exists()
    assert output_path.suffix == '.png'
    assert output_path.name == "radar_hujan_20260317_1430.png"


def test_export_png_returns_path():
    """Test that export_png returns a Path object."""
    exporter = StaticExporter()
    state_data = {"Selangor": 5.0}
    timestamp = datetime.now()

    output_path = exporter.export_png(state_data, timestamp)

    assert isinstance(output_path, Path)


def test_filename_format():
    """Test that _generate_filename produces correct format."""
    timestamp = datetime(2026, 3, 17, 14, 30)
    filename = StaticExporter._generate_filename(timestamp)

    assert filename == "radar_hujan_20260317_1430.png"
    assert filename.startswith("radar_hujan_")
    assert filename.endswith(".png")


def test_empty_state_data(tmp_path):
    """Test that empty state data still produces a valid PNG."""
    exporter = StaticExporter(output_dir=tmp_path)
    state_data = {}
    timestamp = datetime.now()

    output_path = exporter.export_png(state_data, timestamp)

    assert output_path.exists()
    # File should have some size (at least a few KB)
    assert output_path.stat().st_size > 1000


def test_all_states_have_data(tmp_path):
    """Test that all 16 states appear on the map."""
    exporter = StaticExporter(output_dir=tmp_path)

    # Provide data for all states
    state_data = {state: 10.0 for state in [
        "Johor", "Kedah", "Kelantan", "Melaka", "Negeri Sembilan",
        "Pahang", "Pulau Pinang", "Perak", "Perlis", "Sabah",
        "Sarawak", "Selangor", "Terengganu", "W.P. Kuala Lumpur",
        "W.P. Labuan", "W.P. Putrajaya"
    ]}
    timestamp = datetime.now()

    output_path = exporter.export_png(state_data, timestamp)

    assert output_path.exists()
    assert output_path.stat().st_size > 10000  # Should be reasonably large with all states


def test_color_thresholds():
    """Test that color selection matches expected thresholds."""
    test_cases = [
        (0.0, "No Rain"),
        (0.05, "No Rain"),
        (0.1, "Light"),
        (1.5, "Light"),
        (2.5, "Moderate"),  # New threshold is [2.5, 7.5) for Moderate
        (5.0, "Moderate"),
        (7.5, "Heavy"),     # New threshold is [7.5, 15) for Heavy
        (10.0, "Heavy"),
        (15.0, "Very Heavy"), # New threshold is >= 15 for Very Heavy
        (50.0, "Very Heavy"),
    ]

    for precip, expected_label in test_cases:
        color = RadarProcessor.get_color(precip)
        expected_color = COLOR_MAP[expected_label]
        assert color == expected_color, f"Failed for {precip}mm: expected {expected_color}, got {color}"


def test_plot_states_has_all_polygons():
    """Test that _plot_states plots all state geometries."""
    exporter = StaticExporter()
    state_data = {state: 0.0 for state in MALAYSIA_STATES}

    # Create a simple figure for testing
    fig, ax = plt.subplots()
    exporter._plot_states(ax, state_data)

    # Should have added patches (one or more per state)
    patches = [p for p in ax.patches if isinstance(p, Polygon)]
    # At least 16 states have patches
    assert len(patches) >= 16


def test_output_dir_creation(tmp_path):
    """Test that output_dir is created if it doesn't exist."""
    new_output = tmp_path / "new_output"
    assert not new_output.exists()

    exporter = StaticExporter(output_dir=new_output)
    assert new_output.exists()
    assert new_output.is_dir()