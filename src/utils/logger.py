"""Standardized logging configuration for ERA5 Cuaca Malaysia.

Production-grade logging with JSON formatting, non-blocking I/O, and context injection.
All features are opt-in to maintain backward compatibility.
"""

import json
import logging
import logging.handlers
import os
from datetime import datetime, timezone
from queue import Queue
from typing import Any, Optional

from . import constants


class _SafeRotatingFileHandler(logging.handlers.RotatingFileHandler):
    """RotatingFileHandler that falls back to append-only if rotation is blocked.

    On Windows the log can be held open by another process (editor, viewer).
    Renaming then fails; instead of printing a traceback for every record,
    disable rotation and keep writing to the current file.
    """

    def doRollover(self) -> None:
        try:
            super().doRollover()
        except OSError:
            self.maxBytes = 0
            if self.stream is None:
                self.stream = self._open()
            try:
                self.stream.seek(0, os.SEEK_END)
            except (ValueError, OSError):
                pass


class JSONFormatter(logging.Formatter):
    """Structured JSON log formatter for production environments.

    Outputs logs as JSON with consistent fields:
    - timestamp: ISO8601 UTC
    - level: Log level (DEBUG, INFO, etc.)
    - module: Logger name
    - message: Log message
    - extra: Any additional context fields (request_id, state, etc.)

    In development mode (pretty=True), outputs indented JSON for readability.
    In production, outputs compact JSON for efficient parsing.
    """

    def __init__(self, pretty: bool = False) -> None:
        """
        Initialize JSON formatter.

        Args:
            pretty: If True, indent JSON for human reading (dev mode).
                   If False, compact JSON for machine parsing (prod mode).
        """
        super().__init__()
        self.pretty = pretty

    def format(self, record: logging.LogRecord) -> str:
        """Format log record as JSON string."""
        # Build base log entry
        log_entry = {
            "timestamp": datetime.fromtimestamp(record.created, tz=timezone.utc).isoformat(),
            "level": record.levelname,
            "module": record.name,
            "message": record.getMessage(),
        }

        # Include exception info if present
        if record.exc_info:
            log_entry["exception"] = self.formatException(record.exc_info)
        if record.stack_info:
            log_entry["stack"] = self.formatStack(record.stack_info)

        # Include any extra attributes set via LoggerAdapter or extra kwarg
        # Exclude internal logging attributes
        standard_attrs = {"args", "asctime", "created", "exc_info", "exc_text",
                         "filename", "funcName", "levelname", "levelno", "lineno",
                         "module", "msecs", "message", "msg", "name", "pathname",
                         "process", "processName", "relativeCreated", "stack_info",
                         "thread", "threadName"}
        extra_attrs = {k: v for k, v in record.__dict__.items()
                      if k not in standard_attrs and not k.startswith("_")}
        if extra_attrs:
            log_entry["extra"] = extra_attrs

        # Output with or without indentation
        if self.pretty:
            return json.dumps(log_entry, indent=2, ensure_ascii=False)
        return json.dumps(log_entry, separators=(",", ":"), ensure_ascii=False)


def setup_queue_handler(logger: logging.Logger, handlers: list[logging.Handler]) -> None:
    """
    Wrap handlers in QueueHandler for non-blocking I/O.

    Uses Queue + QueueListener pattern:
    - Application logs to QueueHandler (fast, non-blocking)
    - QueueListener runs in background thread, drains queue to actual handlers
    - Ensures I/O never blocks main execution

    Args:
        logger: Logger to configure
        handlers: List of handlers (console, file, etc.) that do actual I/O
    """
    # Create internal queue (unbounded)
    log_queue = Queue(-1)

    # Create QueueListener that will drain queue to handlers in background
    listener = logging.handlers.QueueListener(log_queue, *handlers, respect_handler_level=True)
    listener.start()

    # Replace logger's handlers with single QueueHandler
    logger.handlers.clear()
    queue_handler = logging.handlers.QueueHandler(log_queue)
    logger.addHandler(queue_handler)

    # Store listener reference on logger for later cleanup
    logger._queue_listener = listener  # type: ignore[attr-defined]


def get_logger(name: Optional[str] = None,
               level: Optional[int] = None,
               json_output: bool = False) -> logging.Logger:
    """
    Get or create a logger with optional JSON formatting.

    Backward compatible with existing code:
    - Default behavior (json_output=False) matches old setup_logging()
    - Existing getLogger(__name__) patterns continue to work
    - No changes required to existing log calls

    Args:
        name: Logger name (default: root logger if None, or 'era5_cuaca' for main app)
        level: Override log level (DEBUG, INFO, etc.)
        json_output: If True, use JSONFormatter (default: False for backward compat)

    Returns:
        Configured logger instance
    """
    # Determine logger
    if name is None:
        logger = logging.getLogger()
    else:
        logger = logging.getLogger(name)

    # Set level if provided
    if level is not None:
        logger.setLevel(level)

    return logger


def add_context(**kwargs: Any) -> logging.LoggerAdapter:
    """
    Create a logger with extra context fields automatically injected.

    Usage:
        logger = add_context(request_id="abc123", state="Selangor")
        logger.info("Processing data")  # Log includes request_id and state

    The context fields appear in JSON output under "extra" key.

    Args:
        **kwargs: Arbitrary context fields to include in all log messages

    Returns:
        LoggerAdapter that injects the context
    """
    base_logger = logging.getLogger()
    return logging.LoggerAdapter(base_logger, {"extra_context": kwargs})


def _detect_environment() -> dict[str, Any]:
    """
    Detect environment configuration from environment variables.

    Returns:
        dict with keys:
        - is_production: bool (ENV=production and DEBUG not true)
        - pretty_json: bool (pretty-print JSON in dev mode)
        - console_level: int (DEBUG or INFO)
    """
    env = os.getenv("ENV", "development").lower()
    debug = os.getenv("DEBUG", "").lower() in ("true", "1", "yes")

    # Production only if ENV=production AND DEBUG is not explicitly true
    is_production = (env == "production") and not debug

    return {
        "is_production": is_production,
        "pretty_json": not is_production,  # pretty in dev, compact in prod
        "console_level": logging.DEBUG if debug else logging.INFO,
    }


def setup_logging(verbose: bool = False, json_output: bool = False,
                  use_queue: bool = False) -> None:
    """
    Configure root logger with console and rotating file handlers.

    This function maintains backward compatibility while adding new features:
    - json_output: Enable JSONFormatter (default: False for backward compat)
    - use_queue: Enable QueueHandler for non-blocking I/O (default: True)
    - Environment detection: DEBUG/ENV vars control dev vs prod behavior

    Args:
        verbose: If True, console shows DEBUG level. Otherwise INFO (unless DEBUG env).
        json_output: If True, use JSONFormatter instead of plain text.
        use_queue: If True, wrap handlers in QueueHandler for non-blocking I/O.
    """
    # Ensure logs directory exists
    logs_dir = constants.LOGS_DIR
    logs_dir.mkdir(parents=True, exist_ok=True)

    # Get environment settings
    env_config = _detect_environment()
    console_level = logging.DEBUG if verbose else env_config["console_level"]
    pretty_json = env_config["pretty_json"] or (not json_output)  # disable pretty if using plain text

    # Get root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.DEBUG)  # Capture everything

    # Avoid duplicate handlers if called twice (lesson #52)
    if root_logger.handlers:
        for handler in root_logger.handlers[:]:
            if isinstance(handler, (logging.StreamHandler, logging.handlers.RotatingFileHandler)):
                root_logger.removeHandler(handler)

    # Create handlers
    handlers = []

    # Console handler: INFO default, DEBUG if verbose or DEBUG env
    console_handler = logging.StreamHandler()
    console_handler.setLevel(console_level)
    handlers.append(console_handler)

    # Rotating file handler: always DEBUG, 5MB max, 3 backups
    log_file = logs_dir / "era5_cuaca.log"
    file_handler = _SafeRotatingFileHandler(
        filename=log_file,
        maxBytes=5 * 1024 * 1024,  # 5 MB
        backupCount=3,
        encoding='utf-8'
    )
    file_handler.setLevel(logging.DEBUG)
    handlers.append(file_handler)

    # Configure formatters and attach to handlers
    if json_output:
        # JSON formatter for both console and file in production
        json_formatter = JSONFormatter(pretty=pretty_json)
        console_handler.setFormatter(json_formatter)
        file_handler.setFormatter(json_formatter)
    else:
        # Plain text formatter (existing format)
        formatter = logging.Formatter(
            fmt="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
            datefmt=constants.LOG_DATE_FORMAT
        )
        console_handler.setFormatter(formatter)
        file_handler.setFormatter(formatter)

    # Wrap in QueueHandler if requested (non-blocking I/O)
    if use_queue:
        setup_queue_handler(root_logger, handlers)
    else:
        # Direct attachment (blocking I/O) - for debugging or simple use
        for handler in handlers:
            root_logger.addHandler(handler)

    logging.getLogger("era5_cuaca").info(
        "Logging initialized (verbose=%s, json=%s, queue=%s, env=%s)",
        verbose, json_output, use_queue, _detect_environment()
    )