"""
FalakTech Weather - Configuration
Centralized configuration and credentials for ERA5 Cuaca Malaysia.
"""

import logging
import os
import requests
from pathlib import Path
from typing import Optional, Type, Any

try:
    import cdsapi
    CDSAPI_AVAILABLE = True
except ImportError:
    cdsapi = None
    CDSAPI_AVAILABLE = False

# Import constants from utils package (relative import within src/)
from .utils.constants import (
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

CDS_API_URL = "https://cds.climate.copernicus.eu/api/v2"
CDS_API_KEY: Optional[str] = os.getenv("CDS_API_KEY")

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
        "See: https://cds.climate.copernicus.eu/api-how-to"
    )

# ═══════════════════════════════════════════════════════════
# LOGGING SETUP
# ═══════════════════════════════════════════════════════════

def setup_logging(level: str = "INFO") -> logging.Logger:
    """
    Configure logging for the application.

    Args:
        level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)

    Returns:
        Logger instance configured with console and file handlers.
    """
    logger = logging.getLogger("era5_cuaca")
    logger.setLevel(getattr(logging, level.upper()))

    # Avoid adding handlers multiple times
    if logger.handlers:
        return logger

    formatter = logging.Formatter(LOG_FORMAT)

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # File handler
    file_handler = logging.FileHandler(LOG_FILE, encoding='utf-8')
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger

# Auto-configure root logger on import (can be overridden)
_root_logger = setup_logging()
logger = _root_logger  # Export for other modules

logger.info("Loading FalakTech Weather Configuration...")

# Verify credentials (only log warning if both environment and .cdsapirc are missing)
cdsapirc_path = Path.home() / ".cdsapirc"
if not CDS_API_KEY and not cdsapirc_path.exists():
    logger.warning("CDS API credentials not found in environment or ~/.cdsapirc")
    logger.info("Set CDS_API_KEY environment variable or create ~/.cdsapirc")
elif CDS_API_KEY:
    logger.info("CDS API key available via environment variable")
elif cdsapirc_path.exists():
    logger.info("CDS API credentials available via ~/.cdsapirc")

logger.info("Configuration loaded successfully")
