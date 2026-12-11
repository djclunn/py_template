import logging.config

LOGGING_CONFIG = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "for_console": {
            "format": "%(levelname)s | %(name)s | %(message)s",
        },
        "for_file": {
            "format": "%(asctime)s | %(levelname)s | %(name)s:%(lineno)d | %(message)s",
            "datefmt": "%Y-%m-%d %H:%M:%S",
        },
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "level": "INFO",
            "formatter": "for_console",
        },
        "file": {
            "class": "logging.RotatingFileHandler",
            "level": "INFO",
            "formatter": "for_file",
            "filename": "./filename.log",
            "maxBytes": 5 * 1024 * 1024,  # 5 MB
            "backupCount": 3,
            "encoding": "utf-8",
        },
    },
    "root": {
        "level": "INFO",
        "handlers": ["console"],
    },
}


def initialize_logging(level: str = "INFO") -> None:
    LOGGING_CONFIG["handlers"]["console"]["level"] = level
    LOGGING_CONFIG["root"]["level"] = level
    logging.config.dictConfig(LOGGING_CONFIG)
