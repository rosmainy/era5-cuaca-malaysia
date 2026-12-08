"""
FalakTech Weather - Configuration
Centralized configuration and credentials for ERA5 Cuaca Malaysia.
"""

import logging
import os
import requests
from pathlib import Path
from typing import Optional, Type, Any

from dotenv import load_dotenv

try:
    import cdsapi
    CDSAPI_AVAILABLE = True
except ImportError:
    cdsapi = None
    CDSAPI_AVAILABLE = False

# Import constants from the package (relative import within src/)
from .constants import (
    PROJECT_ROOT,
    DATA_DIR,
    OUTPUT_DIR,
    GEOJSON_PATH,
    MALAYSIA_BBOX,
    MALAYSIA_STATES,
    STATE_CODES,
    PRECIPITATION_THRESHOLD,
    COLOR_SCALE,
    DEFAULT_MAP_ZOOM,
    LOG_FILE,
    LOG_FORMAT
)

# ═══════════════════════════════════════════════════════════
# API CREDENTIALS
# ═══════════════════════════════════════════════════════════

load_dotenv(PROJECT_ROOT / ".env")
CDS_API_URL = "https://cds.climate.copernicus.eu/api"
CDS_API_KEY: Optional[str] = os.getenv("CDS_API_KEY")
logger = logging.getLogger(__name__)

def get_cds_client(session: Optional[requests.Session] = None) -> 'cdsapi.Client':
    """
    Get configured CDS API client.

    Args:
        session: Optional requests.Session with custom adapters/retry logic.
                 If provided, the session will be used instead of the default.

    Reads API key from ~/.cdsapirc file first, then falls back to CDS_API_KEY
    environment variable.

    Returns:
        Configured cdsapi.Client instance

    Raises:
        RuntimeError: If cdsapi is not installed or API key is missing
        FileNotFoundError: If no API key is found in either location
    """
    if not CDSAPI_AVAILABLE:
        raise RuntimeError(
            "cdsapi library not installed. "
            "Add 'cdsapi' to requirements.txt and run pip install."
        )

    # Check for API key in ~/.cdsapirc
    cdsapirc_path = Path.home() / ".cdsapirc"
    if cdsapirc_path.exists():
        # cdsapi.Client() reads ~/.cdsapirc automatically
        logger.info(f"Using CDS API key from {cdsapirc_path}")
        if session is not None:
            return cdsapi.Client(session=session)
        return cdsapi.Client()

    # Fallback to environment variable
    if CDS_API_KEY:
        logger.info("Using CDS API key from CDS_API_KEY environment variable")
        if session is not None:
            return cdsapi.Client(url=CDS_API_URL, key=CDS_API_KEY, session=session)
        return cdsapi.Client(url=CDS_API_URL, key=CDS_API_KEY)

    # No key found
    raise FileNotFoundError(
        "CDS API key not found. "
        "Create ~/.cdsapirc file or set CDS_API_KEY environment variable.\n"
        "See: https://cds.climate.copernicus.eu/how-to-api"
    )


# Logging is configured by cuaca.log.setup_logging.
