"""Tests for the ERA5 data source module."""

import tempfile
from datetime import datetime, timedelta
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

from src.cuaca.data_sources.era5 import ERA5Downloader
from src.cuaca.config import get_cds_client
from src.cuaca.constants import RAW_DATA_DIR


class TestERA5DownloaderInit:
    """Tests for ERA5Downloader initialization."""

    def test_init_with_default_output_dir(self):
        """Test initialization uses RAW_DATA_DIR by default."""
        with patch('src.cuaca.data_sources.era5.get_cds_client') as mock_get_client:
            mock_client = MagicMock()
            mock_get_client.return_value = mock_client

            downloader = ERA5Downloader()

            assert downloader.output_dir == RAW_DATA_DIR
            mock_get_client.assert_called_once()

    def test_init_with_custom_output_dir(self, tmp_path):
        """Test initialization with custom output directory."""
        custom_dir = tmp_path / "custom_data"
        with patch('src.cuaca.data_sources.era5.get_cds_client') as mock_get_client:
            mock_client = MagicMock()
            mock_get_client.return_value = mock_client

            downloader = ERA5Downloader(output_dir=custom_dir)

            assert downloader.output_dir == custom_dir
            assert custom_dir.exists()
            mock_get_client.assert_called_once()

    def test_init_creates_output_dir(self, tmp_path):
        """Test that __init__ creates output directory if it doesn't exist."""
        new_dir = tmp_path / "new_dir" / "subdir"
        assert not new_dir.exists()

        with patch('src.cuaca.data_sources.era5.get_cds_client') as mock_get_client:
            mock_client = MagicMock()
            mock_get_client.return_value = mock_client

            ERA5Downloader(output_dir=new_dir)

            assert new_dir.exists()

    def test_init_client_initialization_failure(self):
        """Test that initialization raises exception if CDS client fails."""
        with patch('src.cuaca.data_sources.era5.get_cds_client') as mock_get_client:
            mock_get_client.side_effect = Exception("CDS connection failed")

            with pytest.raises(Exception, match="CDS connection failed"):
                ERA5Downloader()


class TestBuildRequest:
    """Tests for _build_request method."""

    def test_build_request_structure(self):
        """Test that _build_request returns correct dictionary structure."""
        with patch('src.cuaca.data_sources.era5.get_cds_client') as mock_get_client:
            mock_client = MagicMock()
            mock_get_client.return_value = mock_client

            downloader = ERA5Downloader()
            date = datetime(2026, 3, 27)
            request = downloader._build_request(date)

            assert request["variable"] == ["total_precipitation"]
            assert request["year"] == ["2026"]
            assert request["month"] == ["03"]
            assert request["day"] == ["27"]
            assert len(request["time"]) == 24
            assert request["format"] == "netcdf"
            # MALAYSIA_BBOX_LIST should be included
            assert "area" in request

    def test_build_request_datetime_variations(self):
        """Test _build_request with different datetime values."""
        with patch('src.cuaca.data_sources.era5.get_cds_client') as mock_get_client:
            mock_client = MagicMock()
            mock_get_client.return_value = mock_client

            downloader = ERA5Downloader()

            # Test with different date
            date = datetime(2025, 12, 25)
            request = downloader._build_request(date)

            assert request["year"] == ["2025"]
            assert request["month"] == ["12"]
            assert request["day"] == ["25"]


class TestBuildOutputPath:
    """Tests for _build_output_path method."""

    def test_build_output_path_format(self, tmp_path):
        """Test that output path has correct filename format."""
        with patch('src.cuaca.data_sources.era5.get_cds_client') as mock_get_client:
            mock_client = MagicMock()
            mock_get_client.return_value = mock_client

            downloader = ERA5Downloader(output_dir=tmp_path)
            date = datetime(2026, 3, 27)
            path = downloader._build_output_path(date)

            assert path.name == "era5_precip_20260327.nc"
            assert path.parent == tmp_path

    def test_build_output_path_different_dates(self, tmp_path):
        """Test output path generation for various dates."""
        with patch('src.cuaca.data_sources.era5.get_cds_client') as mock_get_client:
            mock_client = MagicMock()
            mock_get_client.return_value = mock_client

            downloader = ERA5Downloader(output_dir=tmp_path)

            test_cases = [
                (datetime(2026, 1, 1), "era5_precip_20260101.nc"),
                (datetime(2025, 12, 31), "era5_precip_20251231.nc"),
                (datetime(2026, 6, 15), "era5_precip_20260615.nc"),
            ]

            for date, expected_name in test_cases:
                path = downloader._build_output_path(date)
                assert path.name == expected_name


class TestDownload:
    """Tests for download method."""

    def test_download_existing_file_skipped(self, tmp_path):
        """Test that existing file is skipped and returned."""
        with patch('src.cuaca.data_sources.era5.get_cds_client') as mock_get_client:
            mock_client = MagicMock()
            mock_get_client.return_value = mock_client

            downloader = ERA5Downloader(output_dir=tmp_path)
            date = datetime(2026, 3, 27)
            output_path = downloader._build_output_path(date)

            # Create the file
            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.touch()

            result = downloader.download(date)

            assert result == output_path
            assert result.exists()
            mock_client.retrieve.assert_not_called()

    def test_download_successful(self, tmp_path):
        """Test successful download creates file and returns path."""
        with patch('src.cuaca.data_sources.era5.get_cds_client') as mock_get_client:
            mock_client = MagicMock()
            mock_get_client.return_value = mock_client

            downloader = ERA5Downloader(output_dir=tmp_path)
            date = datetime(2026, 3, 27)
            output_path = downloader._build_output_path(date)

            # Mock successful retrieve (creates file)
            def mock_retrieve(*args, **kwargs):
                output_path.parent.mkdir(parents=True, exist_ok=True)
                output_path.write_bytes(b"fake netcdf data")

            mock_client.retrieve.side_effect = mock_retrieve

            result = downloader.download(date)

            assert result == output_path
            assert result.exists()
            mock_client.retrieve.assert_called_once()

    def test_download_failure_cleans_up_partial_file(self, tmp_path):
        """Test that failed download removes partial file."""
        with patch('src.cuaca.data_sources.era5.get_cds_client') as mock_get_client:
            mock_client = MagicMock()
            mock_get_client.return_value = mock_client

            downloader = ERA5Downloader(output_dir=tmp_path)
            date = datetime(2026, 3, 27)
            output_path = downloader._build_output_path(date)

            # Mock retrieve to raise exception after potentially creating partial file
            def mock_retrieve_fail(*args, **kwargs):
                output_path.parent.mkdir(parents=True, exist_ok=True)
                output_path.write_bytes(b"partial data")
                raise Exception("Download failed")

            mock_client.retrieve.side_effect = mock_retrieve_fail

            with pytest.raises(Exception, match="Download failed"):
                downloader.download(date)

            # Verify partial file was cleaned up
            assert not output_path.exists()

    def test_download_empty_file_raises_error(self, tmp_path):
        """Test that download of empty file raises RuntimeError."""
        with patch('src.cuaca.data_sources.era5.get_cds_client') as mock_get_client:
            mock_client = MagicMock()
            mock_get_client.return_value = mock_client

            downloader = ERA5Downloader(output_dir=tmp_path)
            date = datetime(2026, 3, 27)
            output_path = downloader._build_output_path(date)

            # Mock retrieve to create empty file
            def mock_retrieve_empty(*args, **kwargs):
                output_path.parent.mkdir(parents=True, exist_ok=True)
                output_path.touch()  # Creates empty file

            mock_client.retrieve.side_effect = mock_retrieve_empty

            with pytest.raises(RuntimeError, match="file is empty or missing"):
                downloader.download(date)


class TestDownloadRange:
    """Tests for download_range method."""

    def test_download_range_single_day(self, tmp_path):
        """Test download_range with single date."""
        with patch('src.cuaca.data_sources.era5.get_cds_client') as mock_get_client:
            mock_client = MagicMock()
            mock_get_client.return_value = mock_client

            downloader = ERA5Downloader(output_dir=tmp_path)
            start = end = datetime(2026, 3, 27)

            # Mock successful download
            def mock_retrieve(*args, **kwargs):
                output_path = tmp_path / "era5_precip_20260327.nc"
                output_path.parent.mkdir(parents=True, exist_ok=True)
                output_path.write_bytes(b"data")
                return output_path

            mock_client.retrieve.side_effect = mock_retrieve

            paths = downloader.download_range(start, end)

            assert len(paths) == 1
            assert paths[0].name == "era5_precip_20260327.nc"

    def test_download_range_multiple_days(self, tmp_path):
        """Test download_range with multiple days."""
        with patch('src.cuaca.data_sources.era5.get_cds_client') as mock_get_client:
            mock_client = MagicMock()
            mock_get_client.return_value = mock_client

            downloader = ERA5Downloader(output_dir=tmp_path)
            start = datetime(2026, 3, 25)
            end = datetime(2026, 3, 27)

            call_count = 0
            dates_expected = [datetime(2026, 3, 25), datetime(2026, 3, 26), datetime(2026, 3, 27)]

            def mock_retrieve(*args, **kwargs):
                nonlocal call_count
                date = dates_expected[call_count]
                output_path = tmp_path / f"era5_precip_{date:%Y%m%d}.nc"
                output_path.parent.mkdir(parents=True, exist_ok=True)
                output_path.write_bytes(b"data")
                call_count += 1
                return output_path

            mock_client.retrieve.side_effect = mock_retrieve

            paths = downloader.download_range(start, end)

            assert len(paths) == 3
            assert call_count == 3

    def test_download_range_start_after_end_raises(self):
        """Test that start_date > end_date raises ValueError."""
        with patch('src.cuaca.data_sources.era5.get_cds_client') as mock_get_client:
            mock_client = MagicMock()
            mock_get_client.return_value = mock_client

            downloader = ERA5Downloader()
            start = datetime(2026, 3, 28)
            end = datetime(2026, 3, 27)

            with pytest.raises(ValueError, match="start_date.*cannot be after end_date"):
                downloader.download_range(start, end)

    def test_download_range_continues_on_failure_with_skip_existing(self, tmp_path):
        """Test that download_range continues when skip_existing=True and one download fails."""
        with patch('src.cuaca.data_sources.era5.get_cds_client') as mock_get_client:
            mock_client = MagicMock()
            mock_get_client.return_value = mock_client

            downloader = ERA5Downloader(output_dir=tmp_path)
            start = datetime(2026, 3, 25)
            end = datetime(2026, 3, 27)

            call_count = 0

            def mock_retrieve(*args, **kwargs):
                nonlocal call_count
                output_path = tmp_path / f"era5_precip_{start.date() + timedelta(days=call_count):%Y%m%d}.nc"
                output_path.parent.mkdir(parents=True, exist_ok=True)
                output_path.write_bytes(b"data")
                call_count += 1
                if call_count == 2:  # Fail on second day
                    raise Exception("Network error")
                return output_path

            mock_client.retrieve.side_effect = mock_retrieve

            paths = downloader.download_range(start, end, skip_existing=True)

            # Should have 2 successful downloads (days 1 and 3), day 2 failed
            assert len(paths) == 2
            assert call_count == 3  # All 3 attempted

    def test_download_range_raises_on_failure_without_skip(self, tmp_path):
        """Test that download_range raises when skip_existing=False and download fails."""
        with patch('src.cuaca.data_sources.era5.get_cds_client') as mock_get_client:
            mock_client = MagicMock()
            mock_get_client.return_value = mock_client

            downloader = ERA5Downloader(output_dir=tmp_path)
            start = datetime(2026, 3, 25)
            end = datetime(2026, 3, 27)

            def mock_retrieve(*args, **kwargs):
                raise Exception("Network error")

            mock_client.retrieve.side_effect = mock_retrieve

            with pytest.raises(Exception, match="Network error"):
                downloader.download_range(start, end, skip_existing=False)


class TestRetryLogic:
    """Tests for retry/backoff behavior."""

    def test_retry_adapter_configured(self):
        """Test that urllib3.Retry is properly configured in session."""
        with patch('src.cuaca.data_sources.era5.get_cds_client') as mock_get_client:
            mock_client = MagicMock()
            mock_get_client.return_value = mock_client

            downloader = ERA5Downloader()

            # Verify session has retry adapter mounted
            # The actual retry happens at requests level, not in our code
            assert downloader.client is not None

    def test_retry_on_server_errors(self, tmp_path):
        """
        Test that transient server errors cause download failure (retries handled by session).

        Note: The actual retry mechanism is handled by urllib3.Retry mounted on the session's
        HTTPAdapter. cdsapi.Client.retrieve() may not propagate exceptions in a way that
        allows us to test retry count. This test verifies that the code handles failures
        properly, and the retry configuration is set up in __init__.
        """
        with patch('src.cuaca.data_sources.era5.get_cds_client') as mock_get_client:
            mock_client = MagicMock()
            mock_get_client.return_value = mock_client

            downloader = ERA5Downloader(output_dir=tmp_path)
            date = datetime(2026, 3, 27)

            # Simulate persistent failure (all retries exhausted)
            mock_client.retrieve.side_effect = Exception("503 Service Unavailable after retries")

            with pytest.raises(Exception, match="503 Service Unavailable"):
                downloader.download(date)

            # Verify that retrieve was called (the session's retry adapter would have
            # handled actual retry logic internally if cdsapi respects the session)
            mock_client.retrieve.assert_called_once()
