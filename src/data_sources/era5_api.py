"""
ERA5 Data Downloader for Malaysia Precipitation Data
Downloads total precipitation from Copernicus Climate Data Store (CDS).
"""

import logging
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional

import cdsapi

from ..config import get_cds_client, logger
from ..utils.constants import MALAYSIA_BBOX_LIST, RAW_DATA_DIR

# ════════════════════════════════════════════════════════════════════════════════
# ERA5Downloader CLASS
# ════════════════════════════════════════════════════════════════════════════════

class ERA5Downloader:
    """
    Download ERA5 total precipitation data for Malaysia.

    Attributes:
        DATASET: ERA5 dataset name (reanalysis-era5-single-levels)
        VARIABLE: Variable to download (total_precipitation)
    """

    DATASET = "reanalysis-era5-single-levels"
    VARIABLE = "total_precipitation"

    def __init__(self, output_dir: Optional[Path] = None):
        """
        Initialize ERA5 downloader.

        Args:
            output_dir: Directory to save downloaded NetCDF files.
                       Defaults to RAW_DATA_DIR from constants.
        """
        self.output_dir = output_dir or RAW_DATA_DIR
        self.output_dir.mkdir(parents=True, exist_ok=True)

        try:
            self.client = get_cds_client()
            logger.info(f"ERA5Downloader initialized with output_dir: {self.output_dir}")
        except Exception as e:
            logger.error(f"Failed to initialize CDS client: {e}")
            raise

    def _build_request(self, date: datetime) -> dict:
        """
        Build CDS API request dictionary for a specific date.

        Args:
            date: Date to download (datetime object)

        Returns:
            Dictionary with CDS API request parameters
        """
        request = {
            "dataset": self.DATASET,
            "variable": self.VARIABLE,
            "year": str(date.year),
            "month": f"{date.month:02d}",
            "day": f"{date.day:02d}",
            "time": [f"{h:02d}:00" for h in range(24)],
            "format": "netcdf",
            "area": MALAYSIA_BBOX_LIST  # [north, west, south, east]
        }
        logger.debug(f"Built request for {date.date()}: {request}")
        return request

    def _build_output_path(self, date: datetime) -> Path:
        """
        Build output file path for a specific date.

        Args:
            date: Date to download

        Returns:
            Path object for output NetCDF file
        """
        filename = f"era5_precip_{date:%Y%m%d}.nc"
        return self.output_dir / filename

    def _execute_download(self, request: dict, output_path: Path) -> None:
        """
        Execute CDS API download with retry logic.

        Args:
            request: CDS API request dictionary
            output_path: Path to save downloaded file

        Raises:
            Exception: If all retries fail
        """
        max_retries = 3
        retry_delays = [2, 4, 8]  # exponential backoff in seconds
        last_error = None

        for attempt in range(1, max_retries + 1):
            try:
                logger.info(f"Download attempt {attempt}/{max_retries} to {output_path.name}")

                # Remove file if it exists (partial download from previous attempt)
                if output_path.exists():
                    output_path.unlink()

                # Execute download
                self.client.retrieve(
                    request["dataset"],
                    {
                        "variable": [request["variable"]],
                        "year": [request["year"]],
                        "month": [request["month"]],
                        "day": [request["day"]],
                        "time": request["time"],
                        "format": request["format"],
                        "area": request["area"]
                    },
                    str(output_path)
                )

                # Verify file was created
                if output_path.exists() and output_path.stat().st_size > 0:
                    logger.info(f"Successfully downloaded {output_path.name} "
                              f"({output_path.stat().st_size:,} bytes)")
                    return
                else:
                    raise RuntimeError("Download completed but file is empty or missing")

            except Exception as e:
                last_error = e
                logger.warning(f"Download attempt {attempt} failed: {e}")

                if attempt < max_retries:
                    delay = retry_delays[attempt - 1]
                    logger.info(f"Retrying in {delay} seconds...")
                    import time
                    time.sleep(delay)
                else:
                    logger.error(f"All {max_retries} attempts failed for {output_path.name}")

        # All retries exhausted
        raise Exception(f"Download failed after {max_retries} attempts") from last_error

    def download(self, date: datetime) -> Path:
        """
        Download ERA5 precipitation data for a specific date.

        Args:
            date: Date to download (datetime object)

        Returns:
            Path to downloaded NetCDF file

        Raises:
            Exception: If download fails
        """
        date_str = date.strftime("%Y-%m-%d")
        output_path = self._build_output_path(date)

        # Check if file already exists
        if output_path.exists():
            logger.info(f"File already exists for {date_str}: {output_path.name}, skipping")
            return output_path

        logger.info(f"Starting download for {date_str}")

        try:
            request = self._build_request(date)
            self._execute_download(request, output_path)
            return output_path
        except Exception as e:
            logger.error(f"Failed to download data for {date_str}: {e}")
            # Clean up partial file if it exists
            if output_path.exists():
                output_path.unlink()
            raise

    def download_range(
        self,
        start_date: datetime,
        end_date: datetime,
        skip_existing: bool = True
    ) -> list[Path]:
        """
        Download ERA5 data for a date range.

        Args:
            start_date: Start date (inclusive)
            end_date: End date (inclusive)
            skip_existing: Skip files that already exist

        Returns:
            List of paths to downloaded files

        Raises:
            ValueError: If start_date is after end_date
        """
        if start_date > end_date:
            raise ValueError(f"start_date ({start_date}) cannot be after end_date ({end_date})")

        logger.info(f"Downloading range: {start_date.date()} to {end_date.date()}")
        paths = []

        current_date = start_date
        while current_date <= end_date:
            try:
                output_path = self.download(current_date)
                paths.append(output_path)
            except Exception as e:
                logger.error(f"Failed to download {current_date.date()}: {e}")
                # Continue with next date instead of stopping entire batch
                if not skip_existing:
                    raise

            current_date += timedelta(days=1)

        logger.info(f"Downloaded {len(paths)} files out of "
                   f"{(end_date - start_date).days + 1} requested")
        return paths