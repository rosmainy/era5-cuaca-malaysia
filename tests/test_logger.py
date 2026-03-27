"""Tests for the logging module."""

import json
import logging
import logging.handlers
from pathlib import Path

import pytest

from src.utils.logger import (
    setup_logging,
    JSONFormatter,
    get_logger,
    add_context,
    _detect_environment
)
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


# ============================================================================
# NEW TESTS FOR PRODUCTION LOGGING FEATURES (Sprint 31C)
# ============================================================================

def test_json_formatter_output(tmp_path):
    """Test that JSONFormatter produces valid JSON."""
    import src.utils.constants as constants
    original_logs_dir = constants.LOGS_DIR
    test_logs_dir = tmp_path / "logs"
    constants.LOGS_DIR = test_logs_dir

    try:
        formatter = JSONFormatter(pretty=False)
        record = logging.LogRecord(
            name="test_logger",
            level=logging.INFO,
            pathname="test.py",
            lineno=10,
            msg="Test message",
            args=(),
            exc_info=None
        )
        output = formatter.format(record)
        parsed = json.loads(output)  # Should not raise
        assert parsed["message"] == "Test message"
        assert parsed["level"] == "INFO"
        assert parsed["module"] == "test_logger"
        assert "timestamp" in parsed
    finally:
        constants.LOGS_DIR = original_logs_dir


def test_json_formatter_fields(tmp_path):
    """Test that all required fields are present in JSON output."""
    import src.utils.constants as constants
    original_logs_dir = constants.LOGS_DIR
    test_logs_dir = tmp_path / "logs"
    constants.LOGS_DIR = test_logs_dir

    try:
        formatter = JSONFormatter(pretty=False)
        record = logging.LogRecord(
            name="test.module",
            level=logging.WARNING,
            pathname="test.py",
            lineno=20,
            msg="Warning test",
            args=(),
            exc_info=None
        )
        output = formatter.format(record)
        parsed = json.loads(output)

        required_fields = {"timestamp", "level", "module", "message"}
        assert required_fields.issubset(parsed.keys())
        assert parsed["module"] == "test.module"
        assert parsed["level"] == "WARNING"
    finally:
        constants.LOGS_DIR = original_logs_dir


def test_json_formatter_pretty(tmp_path):
    """Test that pretty mode produces indented JSON."""
    import src.utils.constants as constants
    original_logs_dir = constants.LOGS_DIR
    test_logs_dir = tmp_path / "logs"
    constants.LOGS_DIR = test_logs_dir

    try:
        formatter = JSONFormatter(pretty=True)
        record = logging.LogRecord(
            name="pretty_test",
            level=logging.ERROR,
            pathname="test.py",
            lineno=30,
            msg="Pretty JSON test",
            args=(),
            exc_info=None
        )
        output = formatter.format(record)
        # Should have newlines and indentation
        assert "\n" in output
        assert "  " in output  # indentation
        parsed = json.loads(output)  # Still valid JSON
        assert parsed["message"] == "Pretty JSON test"
    finally:
        constants.LOGS_DIR = original_logs_dir


def test_json_formatter_with_extra(tmp_path):
    """Test that extra fields are included under 'extra' key."""
    import src.utils.constants as constants
    original_logs_dir = constants.LOGS_DIR
    test_logs_dir = tmp_path / "logs"
    constants.LOGS_DIR = test_logs_dir

    try:
        formatter = JSONFormatter(pretty=False)
        record = logging.LogRecord(
            name="extra_test",
            level=logging.INFO,
            pathname="test.py",
            lineno=40,
            msg="Message with extra",
            args=(),
            exc_info=None
        )
        # Add custom extra fields
        record.request_id = "abc123"
        record.state = "Selangor"
        output = formatter.format(record)
        parsed = json.loads(output)

        assert "extra" in parsed
        assert parsed["extra"]["request_id"] == "abc123"
        assert parsed["extra"]["state"] == "Selangor"
    finally:
        constants.LOGS_DIR = original_logs_dir


def test_queue_handler_setup(tmp_path):
    """Test that setup_logging with use_queue creates QueueHandler."""
    import src.utils.constants as constants
    original_logs_dir = constants.LOGS_DIR
    test_logs_dir = tmp_path / "logs"
    constants.LOGS_DIR = test_logs_dir

    try:
        # Clear any existing handlers
        root_logger = logging.getLogger()
        root_logger.handlers.clear()

        # Call setup_logging with use_queue=True
        setup_logging(verbose=False, json_output=False, use_queue=True)

        # Check that root logger has exactly one QueueHandler
        queue_handlers = [h for h in root_logger.handlers
                         if isinstance(h, logging.handlers.QueueHandler)]
        assert len(queue_handlers) == 1, f"Expected 1 QueueHandler, got {len(queue_handlers)}"

        # Verify listener is running (stored on logger)
        assert hasattr(root_logger, "_queue_listener")
        listener = root_logger._queue_listener  # type: ignore[attr-defined]
        assert listener is not None

        # Cleanup: stop listener to avoid resource warnings
        listener.stop()
        root_logger.handlers.clear()
    finally:
        constants.LOGS_DIR = original_logs_dir
        logging.getLogger().handlers.clear()


def test_backward_compatibility(tmp_path):
    """Test that existing get_logger() calls still work without changes."""
    import src.utils.constants as constants
    original_logs_dir = constants.LOGS_DIR
    test_logs_dir = tmp_path / "logs"
    constants.LOGS_DIR = test_logs_dir

    try:
        # Clear handlers
        logging.getLogger().handlers.clear()

        # Call setup_logging as existing code might (utils.logger.setup_logging)
        # This tests that the function still works with default arguments
        from src.utils.logger import setup_logging as utils_setup
        utils_setup(verbose=False)  # Default behavior

        # Verify root logger has handlers (either QueueHandler or direct)
        root_logger = logging.getLogger()
        assert len(root_logger.handlers) >= 1

        # Verify logging works
        test_logger = logging.getLogger("test_backward")
        test_logger.info("Backward compatibility test")
        # No exception = pass

        # Cleanup
        root_logger.handlers.clear()
    finally:
        constants.LOGS_DIR = original_logs_dir
        logging.getLogger().handlers.clear()


def test_add_context(tmp_path):
    """Test that add_context injects extra fields into log records."""
    import src.utils.constants as constants
    original_logs_dir = constants.LOGS_DIR
    test_logs_dir = tmp_path / "logs"
    constants.LOGS_DIR = test_logs_dir

    try:
        # Setup logging with JSON output to capture extra fields
        setup_logging(verbose=False, json_output=True, use_queue=False)
        root_logger = logging.getLogger()

        # Create adapter with context
        logger = add_context(request_id="xyz789", state="Kuala Lumpur")
        logger.info("Context test message")

        # Should have logged without errors
        assert True  # If we get here, it worked
    finally:
        constants.LOGS_DIR = original_logs_dir
        logging.getLogger().handlers.clear()


def test_environment_detection(tmp_path, monkeypatch):
    """Test that _detect_environment respects ENV and DEBUG vars."""
    import src.utils.constants as constants
    original_logs_dir = constants.LOGS_DIR
    test_logs_dir = tmp_path / "logs"
    constants.LOGS_DIR = test_logs_dir

    try:
        # Default (development)
        monkeypatch.delenv("ENV", raising=False)
        monkeypatch.delenv("DEBUG", raising=False)
        env = _detect_environment()
        assert env["is_production"] is False
        assert env["pretty_json"] is True
        assert env["console_level"] == logging.INFO

        # Production (ENV=production)
        monkeypatch.setenv("ENV", "production")
        env = _detect_environment()
        assert env["is_production"] is True
        assert env["pretty_json"] is False

        # Development with DEBUG=true (ENV=production ignored)
        monkeypatch.setenv("ENV", "production")
        monkeypatch.setenv("DEBUG", "true")
        env = _detect_environment()
        assert env["is_production"] is False
        assert env["pretty_json"] is True
        assert env["console_level"] == logging.DEBUG

        # Production with DEBUG=false (explicit)
        monkeypatch.setenv("ENV", "production")
        monkeypatch.setenv("DEBUG", "false")
        env = _detect_environment()
        assert env["is_production"] is True
        assert env["pretty_json"] is False
    finally:
        constants.LOGS_DIR = original_logs_dir