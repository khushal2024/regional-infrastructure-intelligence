from __future__ import annotations

import json
import logging
import sys
from typing import Any


class JsonFormatter(logging.Formatter):
    """
    Formats log records as JSON objects.

    This makes logs easy to search, parse, and integrate
    with monitoring systems later.
    """

    def format(self, record: logging.LogRecord) -> str:

        log_data: dict[str, Any] = {
            "timestamp": self.formatTime(
                record,
                datefmt="%Y-%m-%dT%H:%M:%S",
            ),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }

        if hasattr(record, "event"):
            log_data["event"] = record.event

        if hasattr(record, "record_id"):
            log_data["record_id"] = record.record_id

        if hasattr(record, "field"):
            log_data["field"] = record.field

        if hasattr(record, "operation"):
            log_data["operation"] = record.operation

        if hasattr(record, "error"):
            log_data["error"] = record.error

        return json.dumps(log_data, default=str)


def get_logger(name: str = "regional_infrastructure") -> logging.Logger:
    """
    Create or retrieve the application logger.
    """

    logger = logging.getLogger(name)

    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(JsonFormatter())

    logger.addHandler(handler)

    logger.propagate = False

    return logger