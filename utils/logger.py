import logging
import os

LOGS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "logs")
LOG_FILE = os.path.join(LOGS_DIR, "etl.log")

_configured = False


def _configurar():
  
    global _configured
    if _configured:
        return

    os.makedirs(LOGS_DIR, exist_ok=True)

    formato = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setFormatter(formato)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formato)

    logger_raiz = logging.getLogger("etl")
    logger_raiz.setLevel(logging.INFO)
    logger_raiz.addHandler(file_handler)
    logger_raiz.addHandler(console_handler)
    logger_raiz.propagate = False

    _configured = True


def get_logger(nombre):
    
    _configurar()
    return logging.getLogger(f"etl.{nombre}")
