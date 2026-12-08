"""
ERA5 Data Downloader for Malaysia Precipitation Data
Downloads total precipitation from Copernicus Climate Data Store (CDS).

Keywords: download ERA5 data, CDS API, NetCDF precipitation, Malaysia weather data.
"""

import logging
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional, List

import cdsapi
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from ..config import get_cds_client
from ..utils.constants import MALAYSIA_BBOX_LIST, RAW_DATA_DIR
from ..utils.proxy_manager import ProxyManager

logger = logging.getLogger(__name__)

# ════════════════════════════════════════════════════════════════════════════════
# STEP 3.5 FLASH REFACTOR PLAN (Task 5A):
# 1. Import urllib3.Retry and HTTPAdapter ✓ DONE
# 2. Create retry_strategy in __init__
# 3. Create session with adapter
# 4. Replace manual retry loop in download()
# 5. Update error handling
# 6. Run tests
# Estimated difficulty: Medium
# Estimated time: 15-20 minutes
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

    def __init__(self, output_dir: Optional[Path] = None, proxies: Optional[List[str]] = None):
        """
        Initialize ERA5 downloader for downloading weather data.

        How to download ERA5 data:
        1. Ensure CDS API key is configured in .env or ~/.cdsapirc
        2. Initialize ERA5Downloader()
        3. Call download_date_range(start, end)
        """
        self.output_dir = output_dir or RAW_DATA_DIR
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.proxy_manager = ProxyManager(proxies)

        # Create session with urllib3.Retry for automatic retry handling
        retry_strategy = Retry(
            total=3,
            backoff_factor=2,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["HEAD", "GET", "OPTIONS", "POST"]
        )
        adapter = HTTPAdapter(max_retries=retry_strategy)
        session = requests.Session()
        
        # Apply proxy to session if available
        proxy = self.proxy_manager.get_proxy()
        if proxy:
            session.proxies.update(proxy)
            logger.info(f"Using initial proxy: {proxy['http']}")
            
        session.mount("https://", adapter)
        session.mount("http://", adapter)

        try:
            self.client = get_cds_client(session=session)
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
            "variable": [self.VARIABLE],
            "year": [str(date.year)],
            "month": [f"{date.month:02d}"],
            "day": [f"{date.day:02d}"],
            "time": [f"{h:02d}:00" for h in range(24)],
            "format": "netcdf",
            "area": MALAYSIA_BBOX_LIST  # [north, west, south, east]
        }
        logger.debug(f"Built request for {date:%Y-%m-%d}: {request}")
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

        Retries are handled automatically by the underlying requests session
        with urllib3.Retry (3 attempts, exponential backoff, status codes: 429, 500-504).

        Args:
            request: CDS API request dictionary
            output_path: Path to save downloaded file

        Raises:
            Exception: If download fails after all automatic retries
        """
        # Remove partial file if it exists
        if output_path.exists():
            output_path.unlink()

        logger.info(f"Downloading to {output_path.name}")

        # The session's retry adapter handles all retry logic automatically.
        # We make one call; if it fails after 3 retries, the exception propagates.
        self.client.retrieve(
            self.DATASET,
            request,
            str(output_path)
        )

        # Verify file was created
        if output_path.exists() and output_path.stat().st_size > 0:
            logger.info(f"Successfully downloaded {output_path.name} "
                      f"({output_path.stat().st_size:,} bytes)")
        else:
            raise RuntimeError("Download completed but file is empty or missing")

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
        return paths# KAIROS Test
# KAIROS Test 2
