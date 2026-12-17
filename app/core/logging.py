import logging

LOG_FORMAT_DEBUG = "%(levelname)s - %(message)s - %(pathname)s - %(funcName)s:%(lineno)d"


def configure_logging(log_level: str = "ERROR") -> None:
    level = log_level.upper()
    if level not in {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}:
        level = "ERROR"
    if level == "DEBUG":
        logging.basicConfig(level=level, format=LOG_FORMAT_DEBUG)
    else:
        logging.basicConfig(level=level)
