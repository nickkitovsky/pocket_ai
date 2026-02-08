import logging
import logging.config
from typing import Any

from .config import settings

LOGGING_CONFIG: dict[str, Any] = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "default": {
            "format": settings.logger.format,
        },
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "level": settings.logger.console_log_level,
            "formatter": "default",
        },
        "file": {
            "class": "logging.handlers.RotatingFileHandler",
            "level": settings.logger.file_log_level,
            "formatter": "default",
            "filename": settings.dir.logs / "app.log",
            "maxBytes": 1024 * 1024 * 5,  # 5 MB
            "backupCount": 5,
            "encoding": "utf-8",
        },
    },
    "root": {
        "handlers": ["console", "file"],
        "level": settings.logger.console_log_level,
    },
}

logging.config.dictConfig(LOGGING_CONFIG)


def get_logger(
    name: str,
    *,
    console_level: str = settings.logger.console_log_level,
) -> logging.Logger:
    logger = logging.getLogger(name)
    for handler in logger.handlers:
        if isinstance(handler, logging.StreamHandler):
            handler.setLevel(console_level)
    return logger
