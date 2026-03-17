"""Standardized logging configuration for ERA5 Cuaca Malaysia."""

import logging
import logging.handlers

from . import constants


def setup_logging(verbose: bool = False) -> None:
    """
    Configure root logger with console and rotating file handlers.

    Args:
        verbose: If True, console shows DEBUG level. Otherwise INFO.
    """
    # Ensure logs directory exists
    logs_dir = constants.LOGS_DIR
    logs_dir.mkdir(parents=True, exist_ok=True)

    # Get root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.DEBUG)  # Capture everything

    # Avoid duplicate handlers if called twice
    if root_logger.handlers:
        for handler in root_logger.handlers[:]:
            if isinstance(handler, (logging.StreamHandler, logging.handlers.RotatingFileHandler)):
                root_logger.removeHandler(handler)

    # Formatter: "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
    formatter = logging.Formatter(
        fmt="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt=constants.LOG_DATE_FORMAT
    )

    # Console handler: INFO default, DEBUG if verbose
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.DEBUG if verbose else logging.INFO)
    console_handler.setFormatter(formatter)
    root_logger.addHandler(console_handler)

    # Rotating file handler: always DEBUG, 5MB max, 3 backups
    log_file = logs_dir / "era5_cuaca.log"
    file_handler = logging.handlers.RotatingFileHandler(
        filename=log_file,
        maxBytes=5 * 1024 * 1024,  # 5 MB
        backupCount=3,
        encoding='utf-8'
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)
    root_logger.addHandler(file_handler)

    logging.getLogger("era5_cuaca").info("Logging initialized (verbose=%s)", verbose)