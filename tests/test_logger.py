"""Tests for the logging module."""

import logging
import logging.handlers
from pathlib import Path

import pytest

from src.utils.logger import setup_logging
from src.utils.constants import LOGS_DIR


def test_setup_logging_creates_log_dir(tmp_path):
    """Test that setup_logging creates the logs directory."""
    # Temporarily override LOGS_DIR
    import src.utils.constants as constants
    original_logs_dir = constants.LOGS_DIR
    test_logs_dir = tmp_path / "logs"
    constants.LOGS_DIR = test_logs_dir

    try:
        setup_logging()
        assert test_logs_dir.exists()
        assert test_logs_dir.is_dir()
    finally:
        # Restore original
        constants.LOGS_DIR = original_logs_dir
        # Clean up handlers
        logging.getLogger().handlers.clear()


def test_setup_logging_console_handler(tmp_path):
    """Test that console handler is added with correct level."""
    import src.utils.constants as constants
    original_logs_dir = constants.LOGS_DIR
    test_logs_dir = tmp_path / "logs"
    constants.LOGS_DIR = test_logs_dir

    try:
        setup_logging(verbose=False)
        root_logger = logging.getLogger()
        console_handlers = [h for h in root_logger.handlers 
                          if isinstance(h, logging.StreamHandler) 
                          and not isinstance(h, logging.handlers.RotatingFileHandler)]
        assert len(console_handlers) == 1
        assert console_handlers[0].level == logging.INFO

        # Test verbose mode
        root_logger.handlers.clear()
        setup_logging(verbose=True)
        console_handlers = [h for h in root_logger.handlers 
                          if isinstance(h, logging.StreamHandler) 
                          and not isinstance(h, logging.handlers.RotatingFileHandler)]
        assert console_handlers[0].level == logging.DEBUG
    finally:
        constants.LOGS_DIR = original_logs_dir
        logging.getLogger().handlers.clear()


def test_setup_logging_file_handler(tmp_path):
    """Test that rotating file handler is added with correct settings."""
    import src.utils.constants as constants
    original_logs_dir = constants.LOGS_DIR
    test_logs_dir = tmp_path / "logs"
    constants.LOGS_DIR = test_logs_dir

    try:
        setup_logging()
        root_logger = logging.getLogger()
        file_handlers = [h for h in root_logger.handlers if isinstance(h, logging.handlers.RotatingFileHandler)]
        assert len(file_handlers) == 1

        fh = file_handlers[0]
        assert fh.maxBytes == 5 * 1024 * 1024  # 5 MB
        assert fh.backupCount == 3
        assert fh.level == logging.DEBUG
        assert fh.baseFilename.endswith("era5_cuaca.log")
    finally:
        constants.LOGS_DIR = original_logs_dir
        logging.getLogger().handlers.clear()


def test_setup_logging_no_duplicate_handlers(tmp_path):
    """Test that calling setup_logging twice does not add duplicate handlers."""
    import src.utils.constants as constants
    original_logs_dir = constants.LOGS_DIR
    test_logs_dir = tmp_path / "logs"
    constants.LOGS_DIR = test_logs_dir

    try:
        setup_logging()
        root_logger = logging.getLogger()
        initial_count = len(root_logger.handlers)

        setup_logging()  # Call again
        assert len(root_logger.handlers) == initial_count  # Should be same
    finally:
        constants.LOGS_DIR = original_logs_dir
        logging.getLogger().handlers.clear()


def test_setup_logging_formatter(tmp_path):
    """Test that handlers use the correct format string."""
    import src.utils.constants as constants
    original_logs_dir = constants.LOGS_DIR
    test_logs_dir = tmp_path / "logs"
    constants.LOGS_DIR = test_logs_dir

    try:
        setup_logging()
        root_logger = logging.getLogger()
        for handler in root_logger.handlers:
            formatter = handler.formatter
            assert formatter is not None
            fmt = formatter._fmt
            assert "%(asctime)s" in fmt
            assert "%(levelname)s" in fmt
            assert "%(name)s" in fmt
            assert "%(message)s" in fmt
    finally:
        constants.LOGS_DIR = original_logs_dir
        logging.getLogger().handlers.clear()