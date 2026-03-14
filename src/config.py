"""
FalakTech Weather - Configuration
Centralized configuration and credentials for ERA5 Cuaca Malaysia.
"""

import logging
import os
from typing import Optional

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

if CDS_API_KEY:
    logger.info("CDS API key loaded from environment")
else:
    logger.warning("CDS_API_KEY not found in environment")
    logger.info("Set with: export CDS_API_KEY='your-key'")

logger.info("Configuration loaded successfully")