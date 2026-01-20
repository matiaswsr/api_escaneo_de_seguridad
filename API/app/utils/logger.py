import logging
import sys
from logging.handlers import RotatingFileHandler
from typing import Optional, Dict, Any

LOG_FILE = "api-seguridad.log"

def get_logger(name: str = "api-seguridad") -> logging.Logger:
    logger = logging.getLogger(name)

    if not logger.handlers:
        logger.setLevel(logging.INFO)
        formatter = logging.Formatter(
            fmt="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        # Handler de consola
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)

        # Handler de archivo con rotación
        file_handler = RotatingFileHandler(
            LOG_FILE,
            maxBytes=5 * 1024 * 1024,   # 5 MB
            backupCount=5,              # mantiene 5 archivos antiguos
            encoding="utf-8",
        )
        file_handler.setFormatter(formatter)

        logger.addHandler(console_handler)
        logger.addHandler(file_handler)
        logger.propagate = False
    return logger


def log_event(logger: logging.Logger, level: str, message: str, context: Optional[Dict[str, Any]] = None) -> None:
    payload = {"message": message}
    if context:
        payload.update({"context": context})
    if level.lower() == "debug":
        logger.debug(payload)
    elif level.lower() == "warning":
        logger.warning(payload)
    elif level.lower() == "error":
        logger.error(payload)
    else:
        logger.info(payload)