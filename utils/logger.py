import logging, os
from logging.handlers import RotatingFileHandler
os.makedirs("logs", exist_ok=True)
def get_logger(name: str, level=logging.INFO) -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(level)
        fh = RotatingFileHandler(
            "logs/radar.log", maxBytes=5_000_000, backupCount=3)
        fh.setFormatter(logging.Formatter(
            "%(asctime)s | %(name)s | %(levelname)s | %(message)s"))
        sh = logging.StreamHandler()
        sh.setFormatter(logging.Formatter(
            "%(levelname)s | %(name)s | %(message)s"))
        logger.addHandler(fh)
        logger.addHandler(sh)
    return logger
