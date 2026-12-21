import logging

from logging.handlers import RotatingFileHandler
from pathlib import Path

from system_diagnostics.exceptions import DirectoryError


logs_dir = Path(__file__).resolve().parent / "logs"


def setup_logging() -> logging.Logger:

    try:
        if logs_dir.exists():
            if not logs_dir.is_dir():
                raise DirectoryError("Le chemin de logs n'est pas un répertoire !")
        else:
            logs_dir.mkdir(parents=True, exist_ok=True)

    except OSError as err:
        raise DirectoryError("Erreur de creation de la repertoire des logs !") from err


    logger = logging.getLogger("system_diagnostics")
    logger.setLevel(logging.DEBUG)

    logger.propagate = True

    if logger.handlers:
        return logger


    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(filename)s | %(lineno)d | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )


    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)


    rotating_file_handler = RotatingFileHandler(
        filename=logs_dir / "application.log",
        maxBytes=5_000_000,
        backupCount=3,
        encoding="utf-8"
    )
    rotating_file_handler.setLevel(logging.DEBUG)
    rotating_file_handler.setFormatter(formatter)


    logger.addHandler(console_handler)
    logger.addHandler(rotating_file_handler)


    return logger


