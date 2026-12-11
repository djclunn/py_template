import logging.config
from logging.handlers import RotatingFileHandler
from pathlib import Path

# equivalent dict config I find more confusing
# LOGGING_CONFIG = {
#     "version": 1,
#     "disable_existing_loggers": False,
#     "formatters": {
#         "for_console": {
#             "format": "%(levelname)s | %(name)s | %(message)s",
#         },
#         "for_file": {
#             "format": "%(asctime)s | %(levelname)s | %(name)s:%(lineno)d | %(message)s",
#             "datefmt": "%Y-%m-%d %H:%M:%S",
#         },
#     },
#     "handlers": {
#         "console": {
#             "class": "logging.StreamHandler",
#             "level": "INFO",
#             "formatter": "for_console",
#         },
#         "file": {
#             "class": "logging.RotatingFileHandler",
#             "level": "INFO",
#             "formatter": "for_file",
#             "filename": "./filename.log",
#             "maxBytes": 5 * 1024 * 1024,  # 5 MB
#             "backupCount": 3,
#             "encoding": "utf-8",
#         },
#     },
#     "root": {
#         "level": "INFO",
#         "handlers": ["console"],
#     },
# }


def validate_level_str(level: str) -> int:
    # assuming loglevel is bound to the string value obtained from the
    # command line argument. Convert to upper case to allow the user to
    # specify --log=DEBUG or --log=debug
    numeric_level = getattr(logging, level.upper(), None)
    if not isinstance(numeric_level, int):
        raise ValueError("Invalid log level: %s" % level)
    return numeric_level


def get_console_handler(level: int):
    for_console = logging.Formatter("%(levelname)s | %(filename)s:%(lineno)d | %(message)s")
    console_handler = logging.StreamHandler()
    console_handler.setLevel(level)
    console_handler.setFormatter(for_console)
    return console_handler


def get_rotating_file_handler(level: int, log_path: Path | str):
    log_path = Path(log_path)
    for_file = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(filename)s:%(lineno)d | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    file_handler = RotatingFileHandler(
        filename=log_path,
        maxBytes=5 * 1024 * 1024,  # 5 MB
        backupCount=3,
        encoding="utf-8",
    )
    file_handler.setLevel(level)
    file_handler.setFormatter(for_file)
    return file_handler


def initialize_logging(
    level: int = logging.INFO,
    log_file: Path | str | None = None,
    file_logger_name: str | None = None,
) -> None:
    console_handler = get_console_handler(level=level)

    # root logger inherits messages from all the named loggers
    # this includes messages from 3rd party libraries
    root_logger = logging.getLogger()
    root_logger.setLevel(level)
    root_logger.handlers.clear()
    root_logger.addHandler(console_handler)

    if log_file:
        # will log in file what goes to root unless given a new name in file_logger_name
        # if given new name will only log in file messages that are sent to that named logger
        file_logger = logging.getLogger(file_logger_name)  # None is the same as root
        file_handler = get_rotating_file_handler(level=level, log_path=log_file)
        file_logger.addHandler(file_handler)
