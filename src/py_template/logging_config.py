import logging.config

LOGGING_CONFIG = {
            "version": 1,
            "disable_existing_loggers": False,
            "formatters": {
                "console": {
                    "format": "%(levelname)s | %(name)s | %(message)s",
                },
                "file": {
                    "format": "%(asctime)s | %(levelname)s | %(name)s:%(lineno)d | %(message)s",
                    "datefmt": "%Y-%m-%d %H:%M:%S",
                },
            },
            "handlers": {
                "console": {
                    "class": "logging.StreamHandler",
                    "level": "INFO",
                    "formatter": "standard",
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
