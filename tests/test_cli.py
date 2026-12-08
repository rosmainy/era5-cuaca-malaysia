"""Tests for the main CLI application (app.py)."""

import argparse
import logging
from datetime import datetime
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

from src.cuaca.cli import parse_args, run_pipeline


class TestParseArgs:
    """Test argument parsing."""

    def test_parse_args_date_required(self):
        """Test that --date is required."""
        with pytest.raises(SystemExit):
            parse_args()

    def test_parse_args_defaults(self, tmp_path):
        """Test default values when only --date is provided."""
        args = parse_args(['--date', '2026-03-17'])
        assert args.date == '2026-03-17'
        # OUTPUT_DIR from constants should be used (can't easily test exact value)
        assert args.output_dir is not None
        assert args.format == 'both'
        assert args.states is None
        assert args.verbose is False

    def test_parse_args_format_choices(self):
        """Test that --format accepts only specific choices."""
        for choice in ['html', 'png', 'both']:
            args = parse_args(['--date', '2026-03-17', '--format', choice])
            assert args.format == choice

    def test_parse_args_verbose_flag(self):
        """Test that --verbose sets True."""
        args = parse_args(['--date', '2026-03-17', '--verbose'])
        assert args.verbose is True

    def test_parse_args_states_list(self):
        """Test --states accepts multiple state names."""
        args = parse_args(['--date', '2026-03-17', '--states', 'Selangor', 'Johor'])
        assert args.states == ['Selangor', 'Johor']


class TestRunPipeline:
    """Test pipeline execution with mocking."""

    @pytest.fixture(autouse=True)
    def setup_logging_mock(self):
        """Mock setup_logging to avoid side effects."""
        with patch('src.cuaca.cli.setup_logging'):
            yield

    @pytest.fixture
    def mock_modules(self, tmp_path):
        """Create mocks for all pipeline modules."""
        mocks = {
            'ERA5Downloader': MagicMock(),
            'RadarProcessor': MagicMock(),
            'GeoJSONHandler': MagicMock(),
            'MapGenerator': MagicMock(),
            'StaticExporter': MagicMock(),
            'GEOJSON_PATH': Path('dummy.geojson'),
        }
        return mocks

    def test_run_pipeline_success_both_formats(self, mock_modules, tmp_path):
        """Test successful pipeline run with both formats."""
        with patch('src.cuaca.cli.ERA5Downloader', mock_modules['ERA5Downloader']), \
             patch('src.cuaca.cli.RadarProcessor', mock_modules['RadarProcessor']), \
             patch('src.cuaca.cli.GeoJSONHandler', mock_modules['GeoJSONHandler']), \
             patch('src.cuaca.cli.MapGenerator', mock_modules['MapGenerator']), \
             patch('src.cuaca.cli.StaticExporter', mock_modules['StaticExporter']), \
             patch('src.cuaca.cli.GEOJSON_PATH', mock_modules['GEOJSON_PATH']):

            # Configure mocks
            mock_downloader = mock_modules['ERA5Downloader'].return_value
            mock_downloader.download.return_value = Path('data/raw/test.nc')
            mock_processor = mock_modules['RadarProcessor'].return_value
            mock_processor.load_era5_data.return_value = MagicMock()
            mock_processor.aggregate_by_state.return_value = {'Selangor': 10.0, 'Johor': 5.0}
            mock_geo = mock_modules['GeoJSONHandler'].return_value
            mock_geo.get_state_names.return_value = ['Selangor', 'Johor']
            mock_mapgen = mock_modules['MapGenerator'].return_value
            mock_map = MagicMock()
            mock_mapgen.create_precipitation_map.return_value = mock_map
            mock_mapgen.save_html.return_value = tmp_path / 'test.html'
            mock_exporter = mock_modules['StaticExporter'].return_value
            mock_exporter.export_png.return_value = tmp_path / 'test.png'

            # Set output dir to tmp_path
            args = argparse.Namespace(
                date='2026-03-17',
                output_dir=tmp_path,
                format='both',
                states=None,
                verbose=False
            )

            rc = run_pipeline(args)
            assert rc == 0

            # Verify order of operations
            mock_downloader.download.assert_called_once()
            mock_processor.aggregate_by_state.assert_called_once()
            mock_geo.get_state_names.assert_called_once()
            mock_mapgen.create_precipitation_map.assert_called_once()
            mock_mapgen.save_html.assert_called_once()
            mock_exporter.export_png.assert_called_once()

    def test_run_pipeline_html_only(self, mock_modules, tmp_path):
        """Test pipeline with HTML only."""
        with patch('src.cuaca.cli.ERA5Downloader', mock_modules['ERA5Downloader']), \
             patch('src.cuaca.cli.RadarProcessor', mock_modules['RadarProcessor']), \
             patch('src.cuaca.cli.GeoJSONHandler', mock_modules['GeoJSONHandler']), \
             patch('src.cuaca.cli.MapGenerator', mock_modules['MapGenerator']), \
             patch('src.cuaca.cli.StaticExporter', mock_modules['StaticExporter']), \
             patch('src.cuaca.cli.GEOJSON_PATH', mock_modules['GEOJSON_PATH']):

            mock_downloader = mock_modules['ERA5Downloader'].return_value
            mock_downloader.download.return_value = Path('data/raw/test.nc')
            mock_processor = mock_modules['RadarProcessor'].return_value
            mock_processor.load_era5_data.return_value = MagicMock()
            mock_processor.aggregate_by_state.return_value = {'Selangor': 10.0}
            mock_geo = mock_modules['GeoJSONHandler'].return_value
            mock_geo.get_state_names.return_value = ['Selangor']
            mock_mapgen = mock_modules['MapGenerator'].return_value
            mock_map = MagicMock()
            mock_mapgen.create_precipitation_map.return_value = mock_map
            mock_mapgen.save_html.return_value = tmp_path / 'test.html'

            args = argparse.Namespace(
                date='2026-03-17',
                output_dir=tmp_path,
                format='html',
                states=None,
                verbose=False
            )

            rc = run_pipeline(args)
            assert rc == 0
            mock_mapgen.save_html.assert_called_once()
            mock_exporter = mock_modules['StaticExporter'].return_value
            mock_exporter.export_png.assert_not_called()

    def test_run_pipeline_png_only(self, mock_modules, tmp_path):
        """Test pipeline with PNG only."""
        with patch('src.cuaca.cli.ERA5Downloader', mock_modules['ERA5Downloader']), \
             patch('src.cuaca.cli.RadarProcessor', mock_modules['RadarProcessor']), \
             patch('src.cuaca.cli.GeoJSONHandler', mock_modules['GeoJSONHandler']), \
             patch('src.cuaca.cli.MapGenerator', mock_modules['MapGenerator']), \
             patch('src.cuaca.cli.StaticExporter', mock_modules['StaticExporter']), \
             patch('src.cuaca.cli.GEOJSON_PATH', mock_modules['GEOJSON_PATH']):

            mock_downloader = mock_modules['ERA5Downloader'].return_value
            mock_downloader.download.return_value = Path('data/raw/test.nc')
            mock_processor = mock_modules['RadarProcessor'].return_value
            mock_processor.load_era5_data.return_value = MagicMock()
            mock_processor.aggregate_by_state.return_value = {'Selangor': 10.0}
            mock_geo = mock_modules['GeoJSONHandler'].return_value
            mock_geo.get_state_names.return_value = ['Selangor']
            mock_exporter = mock_modules['StaticExporter'].return_value
            mock_exporter.export_png.return_value = tmp_path / 'test.png'

            args = argparse.Namespace(
                date='2026-03-17',
                output_dir=tmp_path,
                format='png',
                states=None,
                verbose=False
            )

            rc = run_pipeline(args)
            assert rc == 0
            mock_exporter.export_png.assert_called_once()
            mock_mapgen = mock_modules['MapGenerator'].return_value
            mock_mapgen.create_precipitation_map.assert_not_called()

    def test_run_pipeline_with_states_filter(self, mock_modules, tmp_path):
        """Test pipeline filters states correctly."""
        with patch('src.cuaca.cli.ERA5Downloader', mock_modules['ERA5Downloader']), \
             patch('src.cuaca.cli.RadarProcessor', mock_modules['RadarProcessor']), \
             patch('src.cuaca.cli.GeoJSONHandler', mock_modules['GeoJSONHandler']), \
             patch('src.cuaca.cli.MapGenerator', mock_modules['MapGenerator']), \
             patch('src.cuaca.cli.StaticExporter', mock_modules['StaticExporter']), \
             patch('src.cuaca.cli.GEOJSON_PATH', mock_modules['GEOJSON_PATH']):

            mock_downloader = mock_modules['ERA5Downloader'].return_value
            mock_downloader.download.return_value = Path('data/raw/test.nc')
            mock_processor = mock_modules['RadarProcessor'].return_value
            # Return data for 3 states
            full_data = {'Selangor': 10.0, 'Johor': 5.0, 'Kedah': 8.0}
            mock_processor.load_era5_data.return_value = MagicMock()
            mock_processor.aggregate_by_state.return_value = full_data
            mock_geo = mock_modules['GeoJSONHandler'].return_value
            mock_geo.get_state_names.return_value = ['Selangor', 'Johor', 'Kedah']
            mock_exporter = mock_modules['StaticExporter'].return_value
            mock_exporter.export_png.return_value = tmp_path / 'test.png'

            args = argparse.Namespace(
                date='2026-03-17',
                output_dir=tmp_path,
                format='png',
                states=['Selangor', 'Kedah'],
                verbose=False
            )

            rc = run_pipeline(args)
            assert rc == 0
            # Verify that exporter received filtered data
            call_args = mock_exporter.export_png.call_args
            assert call_args[1]['state_data'] == {'Selangor': 10.0, 'Kedah': 8.0}

    def test_run_pipeline_invalid_date(self, tmp_path, caplog):
        """Test pipeline with invalid date format."""
        with patch('src.cuaca.cli.setup_logging'):
            args = argparse.Namespace(
                date='invalid-date',
                output_dir=tmp_path,
                format='both',
                states=None,
                verbose=False
            )
            rc = run_pipeline(args)
            assert rc == 1

    def test_run_pipeline_output_dir_creation(self, mock_modules, tmp_path):
        """Test that output directory is created if it doesn't exist."""
        output_dir = tmp_path / "new_output"
        assert not output_dir.exists()

        with patch('src.cuaca.cli.ERA5Downloader', mock_modules['ERA5Downloader']), \
             patch('src.cuaca.cli.RadarProcessor', mock_modules['RadarProcessor']), \
             patch('src.cuaca.cli.GeoJSONHandler', mock_modules['GeoJSONHandler']), \
             patch('src.cuaca.cli.MapGenerator', mock_modules['MapGenerator']), \
             patch('src.cuaca.cli.StaticExporter', mock_modules['StaticExporter']), \
             patch('src.cuaca.cli.GEOJSON_PATH', mock_modules['GEOJSON_PATH']):

            mock_downloader = mock_modules['ERA5Downloader'].return_value
            mock_downloader.download.return_value = Path('data/raw/test.nc')
            mock_processor = mock_modules['RadarProcessor'].return_value
            mock_processor.load_era5_data.return_value = MagicMock()
            mock_processor.aggregate_by_state.return_value = {'Selangor': 10.0}
            mock_geo = mock_modules['GeoJSONHandler'].return_value
            mock_geo.get_state_names.return_value = ['Selangor']
            mock_exporter = mock_modules['StaticExporter'].return_value
            mock_exporter.export_png.return_value = output_dir / 'test.png'
            mock_mapgen = mock_modules['MapGenerator'].return_value
            mock_map = MagicMock()
            mock_mapgen.create_precipitation_map.return_value = mock_map
            mock_mapgen.save_html.return_value = output_dir / 'test.html'

            args = argparse.Namespace(
                date='2026-03-17',
                output_dir=output_dir,
                format='both',
                states=None,
                verbose=False
            )

            rc = run_pipeline(args)
            assert rc == 0
            assert output_dir.exists()


def test_main_function(capsys):
    """Test main() function with mock arguments."""
    with patch('src.cuaca.cli.parse_args') as mock_parse, \
         patch('src.cuaca.cli.run_pipeline') as mock_run:
        mock_parse.return_value = MagicMock()
        mock_run.return_value = 0

        from src.cuaca.cli import main
        rc = main()

        mock_parse.assert_called_once()
        mock_run.assert_called_once_with(mock_parse.return_value)
        assert rc == 0